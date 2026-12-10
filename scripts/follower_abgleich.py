#!/usr/bin/env python3
"""Follower-Abgleich auf Namensebene aus dem Instagram-Datenexport (nur Standardbibliothek).

Die Instagram-API gibt die Follower-Liste nicht heraus, nur Zählwerte. Namen gibt es
ausschließlich über den eigenen Datenexport:
  Instagram-App → Profil → Menü → Deine Aktivität → Deine Informationen herunterladen
  (bzw. Accounts Center → Deine Informationen und Berechtigungen → Deine Informationen
  herunterladen) → „Einige deiner Informationen" → „Follower und Gefolgte" → Format JSON.
Der Export kommt als ZIP per Mail/Download, meist innerhalb weniger Stunden, maximal 48 h.

Aufruf:
  python3 scripts/follower_abgleich.py <export.zip oder entpackter Ordner> [--datum JJJJ-MM-TT]

Das Skript legt data/follower/<JJJJ-MM-TT>.json an (Follower und Gefolgte als Namensliste)
und vergleicht mit dem jeweils vorherigen Stand: neue Follower, verlorene Follower,
neu Gefolgte, Entfolgte, dazu „folgt mir, ich folge nicht zurück" und umgekehrt.

data/follower/ steht in .gitignore: Die Dateien enthalten Namen fremder Personen und
dürfen nicht ins öffentliche Repo.
"""

import datetime as dt
import json
import os
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ZIEL = os.path.join(ROOT, "data", "follower")


def entmoji(s):
    """Instagram exportiert Umlaute/Emoji oft als Latin-1-Mojibake; zurückwandeln, wenn möglich."""
    try:
        return s.encode("latin-1").decode("utf-8")
    except (UnicodeEncodeError, UnicodeDecodeError):
        return s


def namen_aus(obj):
    """Alle string_list_data[].value in einem Export-JSON einsammeln (Struktur variiert leicht)."""
    gefunden = set()
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k == "string_list_data" and isinstance(v, list):
                for e in v:
                    if isinstance(e, dict) and e.get("value"):
                        gefunden.add(entmoji(e["value"]).strip().lower())
            else:
                gefunden |= namen_aus(v)
    elif isinstance(obj, list):
        for e in obj:
            gefunden |= namen_aus(e)
    return gefunden


def lade_export(pfad):
    """Liest followers_*.json und following.json aus ZIP oder Ordner."""
    follower, gefolgte = set(), set()
    quellen = []

    def verarbeite(name, daten):
        base = os.path.basename(name).lower()
        if not base.endswith(".json"):
            return
        if base.startswith("followers"):
            follower.update(namen_aus(json.loads(daten)))
            quellen.append(name)
        elif base == "following.json":
            gefolgte.update(namen_aus(json.loads(daten)))
            quellen.append(name)

    if zipfile.is_zipfile(pfad):
        with zipfile.ZipFile(pfad) as z:
            for n in z.namelist():
                if "followers_and_following" in n or os.path.basename(n).lower().startswith(("followers", "following")):
                    verarbeite(n, z.read(n).decode("utf-8", errors="replace"))
    elif os.path.isdir(pfad):
        for d, _, files in os.walk(pfad):
            for f in files:
                p = os.path.join(d, f)
                if f.lower().endswith(".json") and f.lower().startswith(("followers", "following")):
                    verarbeite(p, open(p, encoding="utf-8", errors="replace").read())
    else:
        sys.exit(f"Weder ZIP noch Ordner: {pfad}")

    if not quellen:
        sys.exit("Keine followers_*.json / following.json gefunden. Export im Format JSON anfordern "
                 "(HTML-Export wird nicht gelesen) und den Bereich 'Follower und Gefolgte' einschließen.")
    return follower, gefolgte, quellen


def vorheriger_stand(datum):
    if not os.path.isdir(ZIEL):
        return None, None
    alt = sorted(f[:-5] for f in os.listdir(ZIEL) if f.endswith(".json") and f[:-5] < datum)
    if not alt:
        return None, None
    d = json.load(open(os.path.join(ZIEL, alt[-1] + ".json"), encoding="utf-8"))
    return alt[-1], d


def liste(titel, namen):
    print(f"\n{titel} ({len(namen)}):")
    for n in sorted(namen):
        print("   ", n)
    if not namen:
        print("    –")


def main(argv):
    if not argv:
        sys.exit(__doc__)
    datum = dt.date.today().isoformat()
    pfad = None
    args = list(argv)
    while args:
        a = args.pop(0)
        if a == "--datum":
            datum = args.pop(0)
        else:
            pfad = a
    follower, gefolgte, quellen = lade_export(pfad)
    os.makedirs(ZIEL, exist_ok=True)
    stand = {"datum": datum, "follower": sorted(follower), "gefolgte": sorted(gefolgte), "quellen": quellen}
    with open(os.path.join(ZIEL, datum + ".json"), "w", encoding="utf-8") as f:
        json.dump(stand, f, ensure_ascii=False, indent=1)

    print(f"Stand {datum}: {len(follower)} Follower, {len(gefolgte)} Gefolgte  (gespeichert unter data/follower/{datum}.json)")
    alt_datum, alt = vorheriger_stand(datum)
    if alt is None:
        print("Kein früherer Stand vorhanden. Ab dem nächsten Export zeigt das Skript Zu- und Abgänge.")
    else:
        alt_f, alt_g = set(alt["follower"]), set(alt["gefolgte"])
        print(f"Vergleich mit {alt_datum}: Follower {len(alt_f)} → {len(follower)} ({len(follower) - len(alt_f):+d})")
        liste("Neue Follower", follower - alt_f)
        liste("Verlorene Follower", alt_f - follower)
        liste("Neu gefolgt", gefolgte - alt_g)
        liste("Entfolgt", alt_g - gefolgte)
    liste("Folgen mir, ich folge nicht zurück", follower - gefolgte)
    liste("Ich folge, sie folgen nicht zurück", gefolgte - follower)


if __name__ == "__main__":
    main(sys.argv[1:])
