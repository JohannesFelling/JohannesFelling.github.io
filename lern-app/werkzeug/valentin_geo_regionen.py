#!/usr/bin/env python3
"""Valentin Geografie: Wiederholung Mittel-, West-, Nord- und Südeuropa (Fr 11.12.2026; Osteuropa kommt nicht – Johannes 8.12.).

Baut das Paket werkzeug/material/valentin/geografie/valentin-geo-regionen.json.
Grundlage ist NUR das vorhandene Europa-Paket (valentin-geo-europa.json): dessen Länderliste
(karte_laender: Name, Hauptstadt, Region), die Antwort-Varianten der Hauptstädte und die
SVG-Karte (europa.json). Lage-Fragen = Nachbarländer, wie sie auf der Karte zu sehen sind.

Einteilung (wie im Europa-Paket vom 21.11.):
  Mitteleuropa: Deutschland, Österreich, Schweiz, Liechtenstein, Polen, Tschechien, Slowakei, Ungarn, Slowenien
  Westeuropa:  Vereinigtes Königreich, Irland, Frankreich, Belgien, Niederlande, Luxemburg
  Nordeuropa:  Island, Norwegen, Schweden, Finnland, Dänemark
  Südeuropa:   Portugal, Spanien, Italien, Griechenland, Malta, Zypern + Südosteuropa (Kroatien, Bosnien und Herzegowina,
               Serbien, Montenegro, Kosovo, Nordmazedonien, Albanien, Rumänien, Bulgarien)
Slowenien und Südosteuropa werden nicht nach der Region gefragt (Zuordnung schwankt). Malta/Zypern ohne Kartenfragen (zu klein/abseits).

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

SUEDOST = ["Kroatien", "Bosnien und Herzegowina", "Serbien", "Montenegro", "Kosovo", "Nordmazedonien", "Albanien", "Rumänien", "Bulgarien"]
REG = {
    "Mitteleuropa": ["Deutschland", "Österreich", "Schweiz", "Liechtenstein", "Polen", "Tschechien", "Slowakei", "Ungarn", "Slowenien"],
    "Westeuropa": ["Vereinigtes Königreich", "Irland", "Frankreich", "Belgien", "Niederlande", "Luxemburg"],
    "Nordeuropa": ["Island", "Norwegen", "Schweden", "Finnland", "Dänemark"],
    "Südeuropa": ["Portugal", "Spanien", "Italien", "Griechenland", "Malta", "Zypern"] + SUEDOST,
}
OHNE_REGIONSFRAGE = {"Slowenien"} | set(SUEDOST)
OHNE_KARTE = {"Malta", "Zypern"}
OST = ["Russland", "Ukraine", "Belarus", "Moldau"]  # nur als Ablenker („gehört nicht dazu“)
NORD = []
REGION_VON = {n: r for r, ls in REG.items() for n in ls}
for n in OST: REGION_VON[n] = "Osteuropa"
STOFF = {r: i for i, r in enumerate(REG)}
REGIONEN = list(REG)

# Nachbarländer (Landgrenzen, wie auf der Karte); UNKLAR = Grenze nur über Kaliningrad → nie als Ablenker
NACHBAR = {
    "Island": [], "Malta": [], "Zypern": [],
    "Norwegen": ["Schweden", "Finnland", "Russland"],
    "Schweden": ["Norwegen", "Finnland"],
    "Finnland": ["Schweden", "Norwegen", "Russland"],
    "Dänemark": ["Deutschland"],
    "Portugal": ["Spanien"],
    "Spanien": ["Portugal", "Frankreich"],
    "Italien": ["Frankreich", "Schweiz", "Österreich", "Slowenien"],
    "Griechenland": ["Albanien", "Nordmazedonien", "Bulgarien"],
    "Kroatien": ["Slowenien", "Ungarn", "Serbien", "Bosnien und Herzegowina", "Montenegro"],
    "Bosnien und Herzegowina": ["Kroatien", "Serbien", "Montenegro"],
    "Serbien": ["Ungarn", "Rumänien", "Bulgarien", "Nordmazedonien", "Kosovo", "Montenegro", "Bosnien und Herzegowina", "Kroatien"],
    "Montenegro": ["Kroatien", "Bosnien und Herzegowina", "Serbien", "Kosovo", "Albanien"],
    "Kosovo": ["Serbien", "Montenegro", "Albanien", "Nordmazedonien"],
    "Nordmazedonien": ["Kosovo", "Serbien", "Bulgarien", "Griechenland", "Albanien"],
    "Albanien": ["Montenegro", "Kosovo", "Nordmazedonien", "Griechenland"],
    "Rumänien": ["Ungarn", "Ukraine", "Moldau", "Bulgarien", "Serbien"],
    "Bulgarien": ["Rumänien", "Serbien", "Nordmazedonien", "Griechenland"],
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
    L, H = f"{n} · Lage", f"{n} · Hauptstadt"
    q = []
    e = f"{Nom(n)} liegt in {reg} – Hauptstadt {cap}." if n not in OHNE_REGIONSFRAGE else f"{Nom(n)} – Hauptstadt {cap}." + (" Südosteuropa." if n in SUEDOST else "")
    # Lage auf der Karte
    q.append(frage(typ="karte", art="Karte", land=cid, frage=f"Tippe auf der Karte auf: {n}", antwort=n, erklaerung=e, stoff=st, thema=L))
    q.append(frage(typ="karte", art="Karte", land=cid, frage=f"Tippe auf das Land mit der Hauptstadt {cap}.", antwort=n, erklaerung=f"{cap} ist die Hauptstadt {von(n)}.", stoff=st, thema=L))
    q.append(frage(typ="auswahl", art="Karte", karte=cid, frage="Welches Land ist auf der Karte markiert?", optionen=opts(n, andere), antwort=n, erklaerung=f"Das ist {nom(n)} (Hauptstadt {cap}).", stoff=st, thema=L))
    q.append(frage(typ="eingabe", art="Karte", karte=cid, frage="Wie heißt das markierte Land? Tippe den Namen ein.", antwort=lv(n), erklaerung=f"Das ist {nom(n)} (Hauptstadt {cap}).", stoff=st, thema=L))
    q.append(frage(typ="auswahl", art="Karte", karte=cid, frage="Welche Hauptstadt hat das markierte Land?", optionen=opts(cap, caps_reg), antwort=cap, erklaerung=f"Markiert ist {nom(n)} – Hauptstadt {cap}.", stoff=st, thema=H))
    q.append(frage(typ="eingabe", art="Karte", karte=cid, frage="Wie heißt die Hauptstadt des markierten Landes?", antwort=CAP[n], erklaerung=f"Markiert ist {nom(n)} – Hauptstadt {cap}.", stoff=st, thema=H))
    if n in OHNE_KARTE: q = []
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
        q.append(frage(typ="auswahl", art="Region", frage=f"Zu welcher Großregion gehört {nom(n)}?", optionen=REGIONEN, antwort=reg, erklaerung=f"{Nom(n)} gehört zu {reg}.", stoff=st, thema=L))
        falsch = R.choice([r for r in REGIONEN if r != reg])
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
         "Tschechien": "tschech", "Rumänien": "rumän|ruman", "Bosnien und Herzegowina": "bosni", "Nordmazedonien": "mazedon", "Griechenland": "griech", "Dänemark": "dänemark|daenemark|danemark", "Slowakei": "slowak", "Slowenien": "slowen", "Schweiz": "schweiz"}.get(n, n.lower()[:6])
    return {"t": n, "w": [w]}

def kern_hs(n):
    return {"t": f"{hs(n)} ({n})", "w": ["|".join(v.lower() for v in CAP[n])]}

def region_fragen(reg):
    st, ls = STOFF[reg], REG[reg]
    q = []
    klar = [x for x in ls if x not in OHNE_REGIONSFRAGE]
    fremd = [x for r, l in REG.items() if r != reg for x in l if x not in OHNE_REGIONSFRAGE] + OST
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
    mind = max(3, len(ls) - 2) if len(ls) < 10 else len(ls) - 4
    extra = " (mit Südosteuropa)" if reg == "Südeuropa" else ""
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

PUNKTE = ["Mitteleuropa: Länder, Lage und Hauptstädte",
          "Westeuropa: Länder, Lage und Hauptstädte",
          "Nordeuropa: Länder, Lage und Hauptstädte",
          "Südeuropa (mit Südosteuropa): Länder, Lage und Hauptstädte"]

def karte_wissen(reg, i):
    ls = REG[reg]
    nb_txt = [f"{Nom(x)} grenzt an {', '.join(NACHBAR[x])}." if NACHBAR[x] else f"{Nom(x)} ist eine Insel – keine Landgrenze." for x in ls]
    return {"titel": f"{i + 1} · {reg}", "kurz": f"{len(ls)} Länder – Lage, Hauptstädte, Nachbarn", "karte": True,
            "problem": f"Teststoff „{PUNKTE[i]}“ für die Wiederholung am Freitag 11.12. Grundlage: Europa-Wiederholung vom 23.11. und die Europakarte.",
            "text": [", ".join(f"{x} ({hs(x)})" for x in ls) + "."] + nb_txt,
            "schritte": ["Tippe auf der Karte jedes Land an und sag laut die Hauptstadt dazu.", "Starte beim größten Land und arbeite dich zu den Nachbarn vor.", "Übe dann mit dem Play-Knopf nur dieses Gebiet."],
            "fehler": {"Nordeuropa": ["Schweden und Schweiz verwechseln – Schweden liegt im Norden, Hauptstadt Stockholm.", "Norwegen ist der lange Streifen am Meer (Oslo), Schweden liegt daneben (Stockholm).", "Island ist eine Insel weit draußen im Atlantik."],
                       "Südeuropa": ["Malta und Zypern sind kleine Inseln im Mittelmeer.", "Slowakei/Slowenien nicht mit Serbien verwechseln – Serbien: Belgrad.", "Kosovo (Priština) und Nordmazedonien (Skopje) liegen nebeneinander."],
                       "Westeuropa": ["Luxemburg: Land und Hauptstadt heißen gleich.", "Die Hauptstadt der Niederlande ist Amsterdam.", "Irland und Vereinigtes Königreich teilen sich eine Insel – nur diese eine Landgrenze."],
                       "Mitteleuropa": ["Slowakei (Osten von Österreich, Bratislava) und Slowenien (Süden, Ljubljana) nicht verwechseln.", "Schweiz – Hauptstadt Bern, nicht Zürich.", "Liechtenstein liegt zwischen Schweiz und Österreich."]}[reg],
            "merke": {"Nordeuropa": "Nordeuropa: Island, Norwegen, Schweden, Finnland, Dänemark.",
                      "Südeuropa": "Südeuropa: Portugal, Spanien, Italien, Griechenland, Malta, Zypern – dazu Südosteuropa auf dem Balkan.",
                      "Westeuropa": "Westeuropa: Vereinigtes Königreich, Irland, Frankreich, Belgien, Niederlande, Luxemburg.",
                      "Mitteleuropa": "Österreich hat 8 Nachbarn: Deutschland, Tschechien, Slowakei, Ungarn, Slowenien, Italien, Schweiz, Liechtenstein."}[reg],
            "video": f"{reg} Länder und Hauptstädte", "stichworte": [reg] + ls}

POD = [
 {"titel": "Mitteleuropa – rund um Österreich", "text":
  "Hallo Valentin! Am Freitag ist die Wiederholung. Vier Gebiete kommen dran: Mitteleuropa, Westeuropa, Nordeuropa und Südeuropa.\nWir starten zu Hause. In Mitteleuropa.\n"
  "Österreich, Hauptstadt Wien. Und rundherum unsere Nachbarn.\nIm Norden Deutschland mit Berlin. Und Tschechien mit Prag.\nIm Osten die Slowakei mit Bratislava. Und Ungarn mit Budapest.\n"
  "Im Westen die Schweiz mit Bern. Und das winzige Liechtenstein mit Vaduz.\nIm Süden Slowenien mit Ljubljana. Und Italien, das gehört aber schon zu Südeuropa.\n"
  "Nördlich von Tschechien und der Slowakei liegt noch Polen. Hauptstadt Warschau.\nAchtung, Falle! Slowakei und Slowenien. Slowakei im Osten, Bratislava. Slowenien im Süden, Ljubljana.\nNeun Länder hat Mitteleuropa."},
 {"titel": "Westeuropa", "text":
  "Jetzt reisen wir in den Westen. Bis ans Meer.\nIm Atlantik liegen zwei Länder auf Inseln. Das Vereinigte Königreich mit London. Und Irland mit Dublin.\n"
  "Die beiden haben nur eine einzige Landgrenze. Die zwischen Irland und dem Vereinigten Königreich.\n"
  "Auf dem Festland ist Frankreich das größte Land. Hauptstadt Paris.\nNördlich davon drei kleine Länder. Belgien mit Brüssel. Die Niederlande mit Amsterdam. Und Luxemburg.\n"
  "Luxemburg ist leicht. Die Hauptstadt heißt auch Luxemburg.\nSechs Länder hat Westeuropa. Zähl mit: Vereinigtes Königreich, Irland, Frankreich, Belgien, Niederlande, Luxemburg."},
 {"titel": "Nordeuropa", "text":
  "Jetzt geht es nach Norden. Über Deutschland kommen wir nach Dänemark. Hauptstadt Kopenhagen.\n"
  "Dann übers Meer nach Skandinavien. Auf der großen Halbinsel liegen Norwegen und Schweden.\nNorwegen ist der lange Streifen am Meer, Hauptstadt Oslo. Schweden liegt daneben, Hauptstadt Stockholm.\n"
  "Rechts davon kommt Finnland. Hauptstadt Helsinki.\nUnd ganz weit draußen im Atlantik liegt die Insel Island. Hauptstadt Reykjavík.\n"
  "Achtung, Falle! Schweden und Schweiz klingen ähnlich. Schweden ist im Norden, die Schweiz in Mitteleuropa.\nFünf Länder hat Nordeuropa."},
 {"titel": "Südeuropa und der Balkan", "text":
  "Zum Schluss in den warmen Süden. Ans Mittelmeer.\nGanz im Westen liegt Portugal mit Lissabon. Daneben Spanien mit Madrid.\nDann der Stiefel: Italien mit Rom. Und im Osten Griechenland mit Athen.\n"
  "Im Meer liegen zwei kleine Inselstaaten. Malta mit Valletta. Und Zypern mit Nikosia.\n"
  "Auf der Balkanhalbinsel, also in Südosteuropa, gibt es viele Länder. Kroatien mit Zagreb. Bosnien und Herzegowina mit Sarajevo. Serbien mit Belgrad.\n"
  "Montenegro mit Podgorica. Kosovo mit Priština. Nordmazedonien mit Skopje. Albanien mit Tirana.\nUnd am Schwarzen Meer Rumänien mit Bukarest und Bulgarien mit Sofia.\n"
  "Kurz zusammengefasst: Mitteleuropa neun Länder, Westeuropa sechs, Nordeuropa fünf, Südeuropa mit dem Balkan fünfzehn.\nÜbe jedes Gebiet mit seinem Play-Knopf. Dann machst du den Test zu jedem Gebiet. Und am Schluss den Probetest. Viel Erfolg am Freitag!"},
]

paket = {
    "paket": "valentin-geo-regionen",
    "kapitel": "Wiederholung Mittel-, West-, Nord- und Südeuropa",
    "datum": "2026-12-08",
    "quelle": "Europa-Wiederholung vom 23.11. (Länder, Hauptstädte, Regionen) und Europakarte der App",
    "teststoff": {"termin": "2026-12-11", "titel": "Wiederholung Mittel-, West-, Nord- und Südeuropa", "quelle": "Angabe von Papa (8.12.)", "punkte": PUNKTE},
    "bereichstests": [{"titel": f"Test: {r}", "stoff": [i], "n": 10} for i, r in enumerate(REG)],
    "fragen": fragen,
    "test": {"titel": "Probetest Mittel-, West-, Nord- und Südeuropa", "fragen": grundstock([0, 1, 2, 3], 4)},
    "wissen": [karte_wissen(r, i) for i, r in enumerate(REG)],
    "podcast": {"titel": "Europa-Reise: Mitte, West, Nord, Süd", "kurz": "Drei kurze Folgen zur Wiederholung am Freitag – am besten mit der Karte daneben.", "kapitel": POD},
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
