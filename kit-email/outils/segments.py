#!/usr/bin/env python3
"""Segments de délivrabilité (voir references/delivrabilite.md). Crée ou met à jour, sans rien envoyer :

  [Actifs 30 jours] / [Actifs 60 jours] / [Actifs 90 jours]
      = abonné email ET (a ouvert OU cliqué OU commandé OU rejoint une liste dans les N jours)
        ET pas « 3 emails reçus en 30 jours sans aucune ouverture » ET (dès qu'elle existe) jamais en rebond
  [Exclusion - 3 reçus 0 ouvert (30 j)]   à exclure de chaque campagne
  [Exclusion - rebonds]                   créé seulement quand la métrique « Bounced Email » existe
                                          (après le premier envoi du compte) : relancer le script ce jour-là.

    python3 outils/segments.py "Newsletter"            # nom(s) de la ou des listes d'inscription
"""
import sys
import klaviyo_api as k


def compte(metric, op, val, jours=None):
    tf = ({"type": "date", "operator": "in-the-last", "unit": "day", "quantity": jours}
          if jours else {"type": "date", "operator": "alltime"})
    return {"type": "profile-metric", "metric_id": metric, "measurement": "count",
            "measurement_filter": {"type": "numeric", "operator": op, "value": val},
            "timeframe_filter": tf, "metric_filters": None}


ABONNE = {"type": "profile-marketing-consent",
          "consent": {"channel": "email", "can_receive_marketing": True,
                      "consent_status": {"subscription": "subscribed", "filters": None}}}


def main(noms_listes):
    opened, clicked = k.metric_id("Opened Email", "Klaviyo"), k.metric_id("Clicked Email", "Klaviyo")
    received, placed = k.metric_id("Received Email", "Klaviyo"), k.metric_id("Placed Order")
    bounced = k.metric_id("Bounced Email", "Klaviyo")
    listes = {l["attributes"]["name"]: l["id"] for l in k.get_all("lists/")}
    ids = [listes[n] for n in noms_listes if n in listes]
    manque = [n for n in noms_listes if n not in listes]
    if manque:
        raise SystemExit(f"listes introuvables : {manque} — listes du compte : {sorted(listes)}")
    if not (opened and received):
        print("Le compte n'a encore rien envoyé : pas de métrique Opened/Received Email. "
              "Les segments seront créés sur l'inscription et la commande seulement ; relancer après le 1er envoi.")

    def actifs(n):
        ou = [compte(m, "greater-than", 0, n) for m in (opened, clicked, placed) if m]
        ou += [{"type": "profile-group-membership", "is_member": True, "group_ids": [i],     # une liste par condition
                "timeframe_filter": {"type": "date", "operator": "in-the-last", "unit": "day", "quantity": n}} for i in ids]
        g = [{"conditions": [ABONNE]}, {"conditions": ou}]
        if opened and received:
            g.append({"conditions": [compte(received, "less-than", 3, 30), compte(opened, "greater-than", 0, 30)]})
        if bounced:
            g.append({"conditions": [compte(bounced, "equals", 0)]})
        return {"condition_groups": g}

    voulus = {f"[Actifs {n} jours]": actifs(n) for n in (30, 60, 90)}
    if opened and received:
        voulus["[Exclusion - 3 reçus 0 ouvert (30 j)]"] = {"condition_groups": [
            {"conditions": [compte(received, "greater-than", 2, 30)]}, {"conditions": [compte(opened, "equals", 0, 30)]}]}
    if bounced:
        voulus["[Exclusion - rebonds]"] = {"condition_groups": [{"conditions": [compte(bounced, "greater-than", 0)]}]}

    existants = {s["attributes"]["name"]: s["id"] for s in k.get_all("segments/")}
    for nom, definition in voulus.items():
        attrs = {"name": nom, "definition": definition}
        if nom in existants:
            sid = existants[nom]
            k.request(f"segments/{sid}/", method="PATCH", body={"data": {"type": "segment", "id": sid, "attributes": attrs}})
            print("mis à jour", sid, nom)
        else:
            r = k.request("segments/", method="POST", body={"data": {"type": "segment", "attributes": attrs}})
            print("créé", r["data"]["id"], nom)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    main(sys.argv[1:])
