#!/usr/bin/env python3
"""Valentin Geografie: Wiederholung Ost-, West- und Mitteleuropa (Fr 11.12.2026).

Baut das Paket werkzeug/material/valentin/geografie/valentin-geo-regionen.json.
Grundlage ist NUR das vorhandene Europa-Paket (valentin-geo-europa.json): dessen Länderliste
(karte_laender: Name, Hauptstadt, Region), die Antwort-Varianten der Hauptstädte und die
SVG-Karte (europa.json). Lage-Fragen = Nachbarländer, wie sie auf der Karte zu sehen sind.

Einteilung (wie im Europa-Paket vom 21.11.):
  Osteuropa:   Russland, Ukraine, Belarus, Moldau + Baltikum (Estland, Lettland, Litauen)
  Westeuropa:  Vereinigtes Königreich, Irland, Frankreich, Belgien, Niederlande, Luxemburg
  Mitteleuropa: Deutschland, Österreich, Schweiz, Liechtenstein, Polen, Tschechien, Slowakei, Ungarn, Slowenien
Baltikum und Slowenien werden nicht nach der Region gefragt (Zuordnung schwankt).

Aufruf (aus lern-app/): python3 werkzeug/valentin_geo_regionen.py && python3 werkzeug/fragen_bauen.py
"""
import json, os, random, itertools

HIER = os.path.dirname(os.path.abspath(__file__))
MAT = os.path.join(HIER, "material", "valentin", "geografie")
ALT = json.load(open(os.path.join(MAT, "valentin-geo-europa.json"), encoding="utf-8"))
R = random.Random(1211)

LAND = {k["name"]: k for k in ALT["karte_laender"]}
CAP = {}  # Hauptstadt-Varianten aus dem Europa-Paket
for f in ALT["fragen"]:
    if f.get("art") == "Hauptstadt" and f["typ"] == "eingabe": CAP[f["thema"]] = f["antwort"]
LAND_VAR = {"Vereinigtes Königreich": ["Vereinigtes Königreich", "Großbritannien", "Grossbritannien", "UK", "England"],
            "Belarus": ["Belarus", "Weißrussland", "Weissrussland"], "Moldau": ["Moldau", "Moldawien", "Moldova", "Republik Moldau"],
            "Niederlande": ["Niederlande", "Holland"], "Tschechien": ["Tschechien", "Tschechische Republik"]}
ART = {"Schweiz": ("die Schweiz", "der Schweiz"), "Slowakei": ("die Slowakei", "der Slowakei"), "Ukraine": ("die Ukraine", "der Ukraine"),
       "Niederlande": ("die Niederlande", "den Niederlanden"), "Vereinigtes Königreich": ("das Vereinigte Königreich", "dem Vereinigten Königreich")}
nom = lambda n: ART.get(n, (n, n))[0]
dat = lambda n: ART.get(n, (n, n))[1]
von = lambda n: "vom Vereinigten Königreich" if n == "Vereinigtes Königreich" else "von " + dat(n)
Nom = lambda n: nom(n)[0].upper() + nom(n)[1:]
lv = lambda n: LAND_VAR.get(n, [n])
hs = lambda n: LAND[n]["hauptstadt"]

REG = {
    "Osteuropa": ["Russland", "Ukraine", "Belarus", "Moldau", "Estland", "Lettland", "Litauen"],
    "Westeuropa": ["Vereinigtes Königreich", "Irland", "Frankreich", "Belgien", "Niederlande", "Luxemburg"],
    "Mitteleuropa": ["Deutschland", "Österreich", "Schweiz", "Liechtenstein", "Polen", "Tschechien", "Slowakei", "Ungarn", "Slowenien"],
}
OHNE_REGIONSFRAGE = {"Estland", "Lettland", "Litauen", "Slowenien"}
NORD = ["Island", "Norwegen", "Schweden", "Finnland", "Dänemark"]
REGION_VON = {n: r for r, ls in REG.items() for n in ls}
for n in NORD: REGION_VON[n] = "Nordeuropa"
STOFF = {"Osteuropa": 0, "Westeuropa": 1, "Mitteleuropa": 2}

# Nachbarländer (Landgrenzen, wie auf der Karte); UNKLAR = Grenze nur über Kaliningrad → nie als Ablenker
NACHBAR = {
    "Russland": ["Finnland", "Norwegen", "Estland", "Lettland", "Belarus", "Ukraine"],
    "Ukraine": ["Russland", "Belarus", "Polen", "Slowakei", "Ungarn", "Rumänien", "Moldau"],
    "Belarus": ["Russland", "Ukraine", "Polen", "Litauen", "Lettland"],
    "Moldau": ["Ukraine", "Rumänien"],
    "Estland": ["Russland", "Lettland"],
    "Lettland": ["Estland", "Litauen", "Russland", "Belarus"],
    "Litauen": ["Lettland", "Belarus", "Polen"],
    "Vereinigtes Königreich": ["Irland"],
    "Irland": ["Vereinigtes Königreich"],
    "Frankreich": ["Belgien", "Luxemburg", "Deutschland", "Schweiz", "Italien", "Spanien"],
    "Belgien": ["Frankreich", "Luxemburg", "Deutschland", "Niederlande"],
    "Niederlande": ["Belgien", "Deutschland"],
    "Luxemburg": ["Belgien", "Deutschland", "Frankreich"],
    "Deutschland": ["Dänemark", "Polen", "Tschechien", "Österreich", "Schweiz", "Frankreich", "Luxemburg", "Belgien", "Niederlande"],
    "Österreich": ["Deutschland", "Tschechien", "Slowakei", "Ungarn", "Slowenien", "Italien", "Schweiz", "Liechtenstein"],
    "Schweiz": ["Deutschland", "Österreich", "Liechtenstein", "Italien", "Frankreich"],
    "Liechtenstein": ["Schweiz", "Österreich"],
    "Polen": ["Deutschland", "Tschechien", "Slowakei", "Ukraine", "Belarus", "Litauen"],
    "Tschechien": ["Deutschland", "Polen", "Slowakei", "Österreich"],
    "Slowakei": ["Tschechien", "Polen", "Ukraine", "Ungarn", "Österreich"],
    "Ungarn": ["Österreich", "Slowakei", "Ukraine", "Rumänien", "Serbien", "Kroatien", "Slowenien"],
    "Slowenien": ["Österreich", "Italien", "Ungarn", "Kroatien"],
}
UNKLAR = {"Russland": {"Litauen", "Polen"}, "Litauen": {"Russland"}, "Polen": {"Russland"}}
UMGEBUNG = sorted(set(LAND) - {"Malta", "Zypern"})

def opts(richtig, pool, k=3):
    pool = [p for p in dict.fromkeys(pool) if p != richtig]
    o = R.sample(pool, min(k, len(pool))) + [richtig]; R.shuffle(o); return o

def frage(**kw):
    kw.setdefault("sprache", "de-AT"); return kw

def land_fragen(n, reg):
    st, cap, cid = STOFF[reg], hs(n), LAND[n]["id"]
    andere = [x for x in REG[reg] if x != n]
    caps_reg = [hs(x) for x in andere]
    caps_alle = [hs(x) for x in REG["Osteuropa"] + REG["Westeuropa"] + REG["Mitteleuropa"] + NORD if x != n]
    L, H = f"{n} · Lage", f"{n} · Hauptstadt"
    q = []
    e = f"{Nom(n)} liegt in {reg} – Hauptstadt {cap}." if n not in OHNE_REGIONSFRAGE else f"{Nom(n)} – Hauptstadt {cap}." + (" Baltikum." if n in ("Estland", "Lettland", "Litauen") else "")
    # Lage auf der Karte
    q.append(frage(typ="karte", art="Karte", land=cid, frage=f"Tippe auf der Karte auf: {n}", antwort=n, erklaerung=e, stoff=st, thema=L))
    q.append(frage(typ="karte", art="Karte", land=cid, frage=f"Tippe auf das Land mit der Hauptstadt {cap}.", antwort=n, erklaerung=f"{cap} ist die Hauptstadt {von(n)}.", stoff=st, thema=L))
    q.append(frage(typ="auswahl", art="Karte", karte=cid, frage="Welches Land ist auf der Karte markiert?", optionen=opts(n, andere), antwort=n, erklaerung=f"Das ist {nom(n)} (Hauptstadt {cap}).", stoff=st, thema=L))
    q.append(frage(typ="eingabe", art="Karte", karte=cid, frage="Wie heißt das markierte Land? Tippe den Namen ein.", antwort=lv(n), erklaerung=f"Das ist {nom(n)} (Hauptstadt {cap}).", stoff=st, thema=L))
    q.append(frage(typ="auswahl", art="Karte", karte=cid, frage="Welche Hauptstadt hat das markierte Land?", optionen=opts(cap, caps_reg), antwort=cap, erklaerung=f"Markiert ist {nom(n)} – Hauptstadt {cap}.", stoff=st, thema=H))
    q.append(frage(typ="eingabe", art="Karte", karte=cid, frage="Wie heißt die Hauptstadt des markierten Landes?", antwort=CAP[n], erklaerung=f"Markiert ist {nom(n)} – Hauptstadt {cap}.", stoff=st, thema=H))
    # Hauptstadt
    q.append(frage(typ="eingabe", art="Hauptstadt", frage=f"Wie heißt die Hauptstadt {von(n)}?", antwort=CAP[n], erklaerung=f"Die Hauptstadt {von(n)} ist {cap}.", stoff=st, thema=H))
    q.append(frage(typ="auswahl", art="Hauptstadt", frage=f"Welche Stadt ist die Hauptstadt {von(n)}?", optionen=opts(cap, caps_reg), antwort=cap, erklaerung=f"Die Hauptstadt {von(n)} ist {cap}.", stoff=st, thema=H))
    q.append(frage(typ="auswahl", art="Hauptstadt", frage=f"Welches Land hat die Hauptstadt {cap}?", optionen=opts(n, andere), antwort=n, erklaerung=f"{cap} ist die Hauptstadt {von(n)}.", stoff=st, thema=H))
    q.append(frage(typ="eingabe", art="Hauptstadt", frage=f"{cap} ist die Hauptstadt von welchem Land?", antwort=lv(n), erklaerung=f"{cap} ist die Hauptstadt {von(n)}.", stoff=st, thema=H))
    q.append(frage(typ="auswahl", art="Richtig oder falsch", frage=f"Stimmt das? {cap} ist die Hauptstadt {von(n)}.", optionen=["richtig", "falsch"], antwort="richtig", erklaerung=f"Richtig: {cap} ist die Hauptstadt {von(n)}.", stoff=st, thema=H))
    for falsch in R.sample(caps_reg, 2 if n != "Luxemburg" else 1):
        q.append(frage(typ="auswahl", art="Richtig oder falsch", frage=f"Stimmt das? {falsch} ist die Hauptstadt {von(n)}.", optionen=["richtig", "falsch"], antwort="falsch", erklaerung=f"Falsch: Die Hauptstadt {von(n)} ist {cap}.", stoff=st, thema=H))
    # Region
    if n not in OHNE_REGIONSFRAGE:
        q.append(frage(typ="auswahl", art="Region", frage=f"Zu welcher Großregion gehört {nom(n)}?", optionen=["Osteuropa", "Westeuropa", "Mitteleuropa", "Nordeuropa"], antwort=reg, erklaerung=f"{Nom(n)} gehört zu {reg}.", stoff=st, thema=L))
        falsch = R.choice([r for r in ("Osteuropa", "Westeuropa", "Mitteleuropa") if r != reg])
        q.append(frage(typ="auswahl", art="Richtig oder falsch", frage=f"Stimmt das? {Nom(n)} gehört zu {falsch}.", optionen=["richtig", "falsch"], antwort="falsch", erklaerung=f"Falsch: {Nom(n)} gehört zu {reg}.", stoff=st, thema=L))
    # Nachbarn (Lage)
    nb = NACHBAR[n]
    nicht = [x for x in UMGEBUNG if x != n and x not in nb and x not in UNKLAR.get(n, set())]
    nahe = [x for x in nicht if x in REG[reg] or any(x in NACHBAR.get(y, []) for y in nb)] or nicht
    for x in nb[:4] if len(nb) > 2 else nb:
        q.append(frage(typ="auswahl", art="Nachbarland", frage=f"Welches dieser Länder grenzt an {nom(n)}?", optionen=opts(x, nahe if len(nahe) >= 3 else nicht), antwort=x,
                       erklaerung=f"{Nom(x)} ist ein Nachbarland {von(n)}. Alle Nachbarn: {', '.join(nb)}.", stoff=st, thema=L))
    if len(nb) >= 3:
        x = R.choice(nahe)
        q.append(frage(typ="auswahl", art="Nachbarland", frage=f"Welches Land grenzt NICHT an {nom(n)}?", optionen=opts(x, nb), antwort=x,
                       erklaerung=f"{Nom(x)} ist kein Nachbar {von(n)}. Die Nachbarn sind: {', '.join(nb)}.", stoff=st, thema=L))
    return q

def kern(n):
    w = {"Vereinigtes Königreich": "königreich|koenigreich|großbritannien|grossbritannien|england|uk\\b", "Belarus": "belarus|weißrussland|weissrussland",
         "Moldau": "moldau|moldawien|moldova", "Niederlande": "niederlande|holland", "Österreich": "österreich|oesterreich|osterreich",
         "Tschechien": "tschech", "Dänemark": "dänemark|daenemark|danemark", "Slowakei": "slowak", "Slowenien": "slowen", "Schweiz": "schweiz"}.get(n, n.lower()[:6])
    return {"t": n, "w": [w]}

def kern_hs(n):
    return {"t": f"{hs(n)} ({n})", "w": ["|".join(v.lower() for v in CAP[n])]}

def region_fragen(reg):
    st, ls = STOFF[reg], REG[reg]
    q = []
    klar = [x for x in ls if x not in OHNE_REGIONSFRAGE]
    fremd = [x for r, l in REG.items() if r != reg for x in l if x not in OHNE_REGIONSFRAGE] + NORD
    # Wer gehört nicht dazu?
    kombis = list(itertools.combinations(klar, 3)); R.shuffle(kombis)
    fr = fremd[:]; R.shuffle(fr)
    for i, k in enumerate(kombis[:8]):
        x = fr[i % len(fr)]
        o = list(k) + [x]; R.shuffle(o)
        q.append(frage(typ="auswahl", art="Wer gehört nicht dazu?", frage=f"Welches Land gehört NICHT zu {reg}?", optionen=o, antwort=x,
                       erklaerung=f"{Nom(x)} gehört zu {REGION_VON[x]}. {', '.join(k)} gehören zu {reg}.", stoff=st))
    # Welches Land liegt in …
    for i, x in enumerate(R.sample(klar, min(5, len(klar)))):
        o = R.sample(fremd, 3) + [x]; R.shuffle(o)
        q.append(frage(typ="auswahl", art="Region", frage=f"Welches dieser Länder liegt in {reg}?", optionen=o, antwort=x,
                       erklaerung=f"{Nom(x)} gehört zu {reg}. " + " ".join(f"{y}: {REGION_VON[y]}." for y in o if y != x), stoff=st))
    # Welche Hauptstadt liegt in …
    for x in R.sample(ls, min(5, len(ls))):
        o = [hs(y) for y in R.sample(fremd, 3)] + [hs(x)]; R.shuffle(o)
        q.append(frage(typ="auswahl", art="Hauptstadt", frage=f"Welche dieser Hauptstädte liegt in {reg}?", optionen=o, antwort=hs(x),
                       erklaerung=f"{hs(x)} ist die Hauptstadt {von(x)} ({reg}).", stoff=st))
    # Offene Fragen
    mind = max(3, len(ls) - 2)
    extra = " (mit dem Baltikum)" if reg == "Osteuropa" else ""
    q.append(frage(typ="offen", art="Frei antworten", frage=f"Nenne die Länder von {reg}{extra}.", kern=[kern(x) for x in ls], mindest=mind,
                   muster=f"{', '.join(ls[:-1])} und {ls[-1]}.", antwort=f"{', '.join(ls[:-1])} und {ls[-1]}.", stoff=st))
    q.append(frage(typ="offen", art="Frei antworten", frage=f"Nenne die Hauptstädte der Länder von {reg}{extra}.", kern=[kern_hs(x) for x in ls], mindest=mind,
                   muster=", ".join(f"{x}: {hs(x)}" for x in ls) + ".", antwort=", ".join(f"{x}: {hs(x)}" for x in ls) + ".", stoff=st))
    for x in [y for y in ls if len(NACHBAR[y]) >= 4][:2]:
        nb = NACHBAR[x]
        q.append(frage(typ="offen", art="Frei antworten", frage=f"Nenne mindestens {len(nb) - 2} Nachbarländer {von(x)}.", kern=[kern(y) for y in nb], mindest=len(nb) - 2,
                       muster=f"{Nom(x)} grenzt an {', '.join(nb[:-1])} und {nb[-1]}.", antwort=f"{Nom(x)} grenzt an {', '.join(nb[:-1])} und {nb[-1]}.", stoff=st))
    return q

fragen = []
for reg in REG:
    for n in REG[reg]: fragen += land_fragen(n, reg)
    fragen += region_fragen(reg)
# Gesamt: Region bestimmen über alle drei Gebiete
for n in [x for r in REG for x in REG[r] if x not in OHNE_REGIONSFRAGE]:
    pass  # schon in land_fragen enthalten

# Doppelte vermeiden
seen, uniq = set(), []
for q in fragen:
    k = (q["frage"], q.get("land") or q.get("karte") or "", str(q["antwort"]))
    if k not in seen: seen.add(k); uniq.append(q)
fragen = uniq

def grundstock(stoffe, n):
    out = []
    for st in stoffe:
        qs = [q for q in fragen if q["stoff"] == st]
        themen = set()
        for q in R.sample(qs, len(qs)):
            if q["typ"] == "offen" or q.get("thema") in themen: continue
            themen.add(q.get("thema")); out.append(q)
            if len([o for o in out if o["stoff"] == st]) >= n: break
    return out

PUNKTE = ["Osteuropa (mit Baltikum): Länder, Lage und Hauptstädte",
          "Westeuropa: Länder, Lage und Hauptstädte",
          "Mitteleuropa: Länder, Lage und Hauptstädte"]

def karte_wissen(reg, i):
    ls = REG[reg]
    nb_txt = [f"{Nom(x)} grenzt an {', '.join(NACHBAR[x])}." for x in ls]
    return {"titel": f"{i + 1} · {reg}", "kurz": f"{len(ls)} Länder – Lage, Hauptstädte, Nachbarn", "karte": True,
            "problem": f"Teststoff „{PUNKTE[i]}“ für die Wiederholung am Freitag 11.12. Grundlage: Europa-Wiederholung vom 23.11. und die Europakarte.",
            "text": [", ".join(f"{x} ({hs(x)})" for x in ls) + "."] + nb_txt,
            "schritte": ["Tippe auf der Karte jedes Land an und sag laut die Hauptstadt dazu.", "Starte beim größten Land und arbeite dich zu den Nachbarn vor.", "Übe dann mit dem Play-Knopf nur dieses Gebiet."],
            "fehler": {"Osteuropa": ["Lettland und Litauen vertauschen – von Norden nach Süden: Estland, Lettland, Litauen.", "Belarus heißt auch Weißrussland, Hauptstadt Minsk.", "Moldau liegt zwischen Ukraine und Rumänien."],
                       "Westeuropa": ["Luxemburg: Land und Hauptstadt heißen gleich.", "Die Hauptstadt der Niederlande ist Amsterdam.", "Irland und Vereinigtes Königreich teilen sich eine Insel – nur diese eine Landgrenze."],
                       "Mitteleuropa": ["Slowakei (Osten von Österreich, Bratislava) und Slowenien (Süden, Ljubljana) nicht verwechseln.", "Schweiz – Hauptstadt Bern, nicht Zürich.", "Liechtenstein liegt zwischen Schweiz und Österreich."]}[reg],
            "merke": {"Osteuropa": "Osteuropa: Russland, Ukraine, Belarus, Moldau – dazu das Baltikum: Estland, Lettland, Litauen.",
                      "Westeuropa": "Westeuropa: Vereinigtes Königreich, Irland, Frankreich, Belgien, Niederlande, Luxemburg.",
                      "Mitteleuropa": "Österreich hat 8 Nachbarn: Deutschland, Tschechien, Slowakei, Ungarn, Slowenien, Italien, Schweiz, Liechtenstein."}[reg],
            "video": f"{reg} Länder und Hauptstädte", "stichworte": [reg] + ls}

POD = [
 {"titel": "Osteuropa und das Baltikum", "text":
  "Hallo Valentin! Am Freitag ist die Wiederholung. Drei Gebiete kommen dran: Osteuropa, Westeuropa und Mitteleuropa.\nWir starten im Osten.\n"
  "Das größte Land ist Russland. Hauptstadt Moskau.\nSüdlich davon liegt die Ukraine. Hauptstadt Kiew.\nZwischen Russland, Ukraine und Polen liegt Belarus. Manche sagen Weißrussland. Hauptstadt Minsk.\n"
  "Ganz klein, eingeklemmt zwischen Ukraine und Rumänien: Moldau. Die Hauptstadt heißt Chișinău. Sprich: Kischinau.\n"
  "Jetzt hinauf zur Ostsee. Dort liegen die drei baltischen Staaten. Von Norden nach Süden: Estland, Lettland, Litauen.\nEstland hat Tallinn. Lettland hat Riga. Litauen hat Vilnius.\n"
  "Achtung, Falle! Lettland liegt in der Mitte. Litauen ganz unten.\nMerk dir: vier große Länder und drei kleine an der Ostsee. Sieben Länder für Osteuropa."},
 {"titel": "Westeuropa", "text":
  "Jetzt reisen wir in den Westen. Bis ans Meer.\nIm Atlantik liegen zwei Länder auf Inseln. Das Vereinigte Königreich mit London. Und Irland mit Dublin.\n"
  "Die beiden haben nur eine einzige Landgrenze. Die zwischen Irland und dem Vereinigten Königreich.\n"
  "Auf dem Festland ist Frankreich das größte Land. Hauptstadt Paris.\nNördlich davon drei kleine Länder. Belgien mit Brüssel. Die Niederlande mit Amsterdam. Und Luxemburg.\n"
  "Luxemburg ist leicht. Die Hauptstadt heißt auch Luxemburg.\nAchtung, Falle! Bei den Niederlanden ist es Amsterdam. Nicht eine andere große Stadt.\n"
  "Sechs Länder hat Westeuropa. Zähl mit: Vereinigtes Königreich, Irland, Frankreich, Belgien, Niederlande, Luxemburg."},
 {"titel": "Mitteleuropa – rund um Österreich", "text":
  "Zum Schluss kommen wir nach Hause. Nach Mitteleuropa.\nÖsterreich, Hauptstadt Wien. Und rundherum unsere Nachbarn.\n"
  "Im Norden Deutschland mit Berlin. Und Tschechien mit Prag.\nIm Osten die Slowakei mit Bratislava. Und Ungarn mit Budapest.\nIm Westen die Schweiz mit Bern. Und das winzige Liechtenstein mit Vaduz.\n"
  "Im Süden Slowenien mit Ljubljana. Und Italien, aber das gehört zu Südeuropa.\nNördlich von Tschechien und der Slowakei liegt noch Polen. Hauptstadt Warschau.\n"
  "Achtung, Falle! Slowakei und Slowenien. Slowakei im Osten, Bratislava. Slowenien im Süden, Ljubljana.\n"
  "Kurz zusammengefasst: Osteuropa hat sieben Länder, Westeuropa sechs, Mitteleuropa neun.\nÜbe jedes Gebiet mit seinem Play-Knopf. Dann machst du den Test zu jedem Gebiet. Und am Schluss den Gesamttest. Viel Erfolg am Freitag!"},
]

paket = {
    "paket": "valentin-geo-regionen",
    "kapitel": "Wiederholung Ost-, West- und Mitteleuropa",
    "datum": "2026-12-08",
    "quelle": "Europa-Wiederholung vom 23.11. (Länder, Hauptstädte, Regionen) und Europakarte der App",
    "teststoff": {"termin": "2026-12-11", "titel": "Wiederholung Ost-, West- und Mitteleuropa", "quelle": "Angabe von Papa (8.12.)", "punkte": PUNKTE},
    "bereichstests": [{"titel": "Test: Osteuropa", "stoff": [0], "n": 10}, {"titel": "Test: Westeuropa", "stoff": [1], "n": 10}, {"titel": "Test: Mitteleuropa", "stoff": [2], "n": 10}],
    "fragen": fragen,
    "test": {"titel": "Probetest Ost-, West- und Mitteleuropa", "fragen": grundstock([0, 1, 2], 5)},
    "wissen": [karte_wissen(r, i) for i, r in enumerate(REG)],
    "podcast": {"titel": "Europa-Reise: Ost, West, Mitte", "kurz": "Drei kurze Folgen zur Wiederholung am Freitag – am besten mit der Karte daneben.", "kapitel": POD},
}
txt = json.dumps(paket, ensure_ascii=False, indent=1)
for a, b in [("Die Niederlande gehört", "Die Niederlande gehören"), ("gehört die Niederlande", "gehören die Niederlande"), ("Die Niederlande liegt", "Die Niederlande liegen"),
             ("Die Niederlande ist", "Die Niederlande sind"), ("Die Niederlande grenzt", "Die Niederlande grenzen"), ("Markiert ist die Niederlande", "Markiert sind die Niederlande"),
             ("Das ist die Niederlande", "Das sind die Niederlande")]:
    txt = txt.replace(a, b)
with open(os.path.join(MAT, "valentin-geo-regionen.json"), "w", encoding="utf-8") as f:
    f.write(txt)
from collections import Counter
print("Fragen je Gebiet:", Counter(PUNKTE[q["stoff"]].split(":")[0] for q in fragen), "gesamt", len(fragen))
