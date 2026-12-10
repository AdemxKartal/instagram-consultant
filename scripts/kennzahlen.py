#!/usr/bin/env python3
"""Kennzahlen je Beitragstyp aus data/<JJJJ-MM-TT>/posts.csv (nur Standardbibliothek).

Aufruf:  python3 scripts/kennzahlen.py [JJJJ-MM-TT] [--tage 90] [--alle]

Ohne Datum wird der jüngste Ordner unter data/ genommen. Ausgegeben werden je Beitragstyp
(kind) der Median, die Anzahl der Beiträge dahinter und die Spanne für die Signal-Metriken
(Reichweite, Reichweite pro Follower, Shares, Saves, Watchtime, Skip-Rate), dazu jeder Beitrag
im Zeitraum mit seiner Abweichung vom Median seines Typs. Beiträge, die zum Abrufzeitpunkt
jünger als 48 Stunden waren, werden markiert und aus den Medianen herausgehalten (Insights
laufen bis zu 48 Stunden nach). Mit --alle zählen sie trotzdem mit.
"""

import csv
import datetime as dt
import json
import os
import statistics
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
METRIKEN = [
    ("reach", "Reichweite", "{:.0f}"),
    ("reach_per_follower", "Reichweite/Follower", "{:.2f}"),
    ("shares", "Shares", "{:.0f}"),
    ("share_rate", "Shares/erreicht", "{:.2%}"),
    ("saved", "Saves", "{:.0f}"),
    ("save_rate", "Saves/erreicht", "{:.2%}"),
    ("comments", "Kommentare", "{:.0f}"),
    ("avg_watch_time_s", "Ø Wiedergabezeit s", "{:.1f}"),
    ("reels_skip_rate", "Skip-Rate %", "{:.0f}"),
]


def zahl(s):
    try:
        return float(s)
    except (TypeError, ValueError):
        return None


def main(argv):
    tage = 90
    alle = False
    datum = None
    args = list(argv)
    while args:
        a = args.pop(0)
        if a == "--tage":
            tage = int(args.pop(0))
        elif a == "--alle":
            alle = True
        else:
            datum = a
    if datum is None:
        ordner = sorted(d for d in os.listdir(os.path.join(ROOT, "data")) if d[:2] == "20")
        if not ordner:
            sys.exit("Kein Datenordner unter data/ gefunden.")
        datum = ordner[-1]
    pfad = os.path.join(ROOT, "data", datum)
    report = json.load(open(os.path.join(pfad, "fetch_report.json")))
    abgerufen = dt.datetime.fromisoformat(report["fetched_at"])
    seit = abgerufen - dt.timedelta(days=tage)
    frisch_ab = abgerufen - dt.timedelta(hours=48)

    zeilen = []
    for r in csv.DictReader(open(os.path.join(pfad, "posts.csv"), encoding="utf-8")):
        ts = dt.datetime.fromisoformat(r["timestamp"].replace("+0000", "+00:00"))
        if ts < seit or r.get("insights_missing") == "_all":
            continue
        r["_ts"] = ts
        r["_frisch"] = ts > frisch_ab
        zeilen.append(r)

    print(f"Datenstand: {abgerufen:%d.%m.%Y %H:%M} UTC  |  Zeitraum: letzte {tage} Tage ab {seit:%d.%m.%Y}")
    if report.get("warnings"):
        print("Warnungen aus fetch_report.json:")
        for w in report["warnings"]:
            print("  -", w)
    print()

    for kind in sorted({r["kind"] for r in zeilen}):
        grp = [r for r in zeilen if r["kind"] == kind]
        basis = grp if alle else [r for r in grp if not r["_frisch"]]
        hinweis = " (Referenz dünn: unter 5 Beiträge)" if len(basis) < 5 else ""
        print(f"== {kind}: {len(grp)} Beiträge, {len(basis)} in der Referenz{hinweis}")
        mediane = {}
        for key, name, fmt in METRIKEN:
            werte = [zahl(r[key]) for r in basis]
            werte = [w for w in werte if w is not None]
            if not werte:
                continue
            med = statistics.median(werte)
            mediane[key] = med
            print(f"   {name:20} Median {fmt.format(med):>8}  (n={len(werte)}, Spanne {fmt.format(min(werte))} – {fmt.format(max(werte))})")
        print()
        for r in sorted(grp, key=lambda r: r["_ts"]):
            teile = []
            for key, name, fmt in METRIKEN[:7]:
                w = zahl(r[key])
                if w is None or key not in mediane:
                    continue
                med = mediane[key]
                abw = f"{(w - med) / med:+.0%}" if med else "–"
                teile.append(f"{name.split('/')[0]} {fmt.format(w)} ({abw})")
            frisch = "  [<48h, vorläufig]" if r["_frisch"] else ""
            print(f"   {r['_ts']:%d.%m.} {r['permalink']}{frisch}")
            print("      " + " · ".join(teile))
        print()


if __name__ == "__main__":
    main(sys.argv[1:])
