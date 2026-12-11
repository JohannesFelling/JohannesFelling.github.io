#!/usr/bin/env python3
"""Valentin Mathe: Schulheft-Mitschrift 4.11.–2.12.2026 (21 Fotos, Wissen/Valentin/Mathe/Schulheft Dezember/).

Baut
  1) das neue Paket werkzeug/material/valentin/mathe/valentin-mathe-heft.json
     8 Stoffbereiche: Primzahlen · Primfaktorzerlegung · Teilermenge mit der PFZ · gemeinsame Teiler und ggT ·
     Vielfachenmenge und gemeinsame Vielfache · kgV · Brüche mit gleichem Nenner addieren/subtrahieren ·
     gemischte Zahlen mit gleichem Nenner addieren/subtrahieren.
     Je Bereich eigene Runde (Play-Knopf), eigener Test, Wissen-Karte und Podcast-Folge; dazu ein Probetest.
     KEINE Stoffabgrenzung der Schularbeit (22.12.) – darum ohne termin.
  2) Ergänzungen aus dem Heft im bestehenden Paket valentin-mx4stmq7 (Bruchzahlen): gemischte Zahlen durch Division,
     Vergleichen, Erweitern (mit 3, mit 5, auf Zwölftel, auf Hundertstel), Kürzen (mit 3, mit 5). Werden hinten angehängt
     (Feld "heft": true), alte Heft-Fragen vorher entfernt → IDs der übrigen Fragen bleiben gleich.

Aufgabentypen und Beispiele nur aus dem Heft; Zahlenvarianten derselben Aufgabentypen.
Hinweis: Im Heft steht kgV(30, 24, 18) = 1080 und 6/4 = 1 2/6 – richtig ist 360 bzw. 1 2/4 (in Wissen-Karte/Erklärung vermerkt).

Aufruf (aus lern-app/): python3 werkzeug/valentin_mathe_heft.py && python3 werkzeug/fragen_bauen.py
"""
import json, os, random
from math import gcd

HIER = os.path.dirname(os.path.abspath(__file__))
MAT = os.path.join(HIER, "material", "valentin", "mathe")
R = random.Random(1112)

def lcm(a, b): return a * b // gcd(a, b)
def ist_prim(n): return n > 1 and all(n % k for k in range(2, int(n ** 0.5) + 1))
PRIM200 = [p for p in range(2, 200) if ist_prim(p)]
def pfz(n):
    f, k = [], 2
    while n > 1:
        while n % k == 0: f.append(k); n //= k
        k += 1
    return f
def teiler(n): return [d for d in range(1, n + 1) if n % d == 0]
P = lambda fs: " · ".join(map(str, fs))
def prod_var(fs):
    s = [str(x) for x in fs]
    return list(dict.fromkeys(sep.join(s) for sep in ["·", " · ", "*", " * ", "x", " x ", "•", " • ", "⋅", " ⋅ ", ".", " . ", " mal ", " "]))
def menge_var(xs):
    s = [str(x) for x in xs]
    out = []
    for sep in [",", ", ", ";", "; ", " "]:
        b = sep.join(s); out += [b, "{" + b + "}", "{ " + b + " }"]
    return list(dict.fromkeys(out))
def br(z, n): return f"{z}/{n}"
def bruch_var(z, n): return [f"{z}/{n}", f"{z} / {n}"]
def gem(g, z, n): return f"{g} {z}/{n}" if z else str(g)
def gem_var(g, z, n):
    if z == 0: return [str(g)]
    return [f"{g} {z}/{n}", f"{g} {z} / {n}"]

SD = "de-AT"
fragen, gesehen = [], set()
def add(q, stoff):
    if q["frage"] in gesehen: return
    gesehen.add(q["frage"]); q["stoff"] = stoff; q["sprache"] = SD; fragen.append(q)
def A(frage, optionen, antwort, erkl, art, stoff, misch=True):
    optionen = list(dict.fromkeys(str(o) for o in optionen))
    assert str(antwort) in optionen, (frage, optionen, antwort)
    if misch: R.shuffle(optionen)
    add({"typ": "auswahl", "art": art, "frage": frage, "optionen": optionen, "antwort": str(antwort), "erklaerung": erkl}, stoff)
def E(frage, antwort, erkl, art, stoff, zahl=False):
    q = {"typ": "eingabe", "art": art, "frage": frage, "antwort": [str(a) for a in (antwort if isinstance(antwort, list) else [antwort])], "erklaerung": erkl}
    if zahl: q["zahl"] = True
    add(q, stoff)
def JN(frage, ja, erkl, art, stoff): A(frage, ["Ja", "Nein"], "Ja" if ja else "Nein", erkl, art, stoff, misch=False)
def O(frage, kern, mindest, muster, stoff):
    add({"typ": "offen", "art": "Frei antworten", "frage": frage, "kern": [{"t": t, "w": w} for t, w in kern], "mindest": mindest,
         "muster": muster, "antwort": muster}, stoff)

H_PRIM = "Schulheft 11. SÜ (4.11.): Primzahlen haben genau zwei Teiler, nämlich 1 und die Zahl selbst."
H_SIEB = "Schulheft 12. SÜ (9.11.): Mit dem Sieb des Eratosthenes alle Primzahlen bis 200."
H_PFZ = "Schulheft 13. SÜ (10.11.): Primfaktorzerlegung in Spaltenschreibweise."
H_TEIL = "Schulheft „Anwendung der PFZ: Auffinden aller Teiler einer Zahl“ (T100, T36)."
H_GGT = "Schulheft 14./15. SÜ (16./17.11.): gemeinsame Teiler, ggT mithilfe der PFZ."
H_VIEL = "Schulheft 16. SÜ (18.11.): Vielfachenmenge, gemeinsame Vielfache."
H_KGV = "Schulheft: kgV mithilfe der PFZ (Bsp. kgV(96, 88), 1.109 a, b)."
H_ADD = "Schulheft 21. SÜ (2.12.): Addition und Subtraktion von Bruchzahlen (2.113)."
H_GEM = "Schulheft 21. SÜ (2.12.): Addition von gemischten Zahlen mit gleichem Nenner."

def spalte(n):
    """Spaltenschreibweise wie im Heft als Text: 154 | 2 → 77 | 7 → 11 | 11 → 1"""
    t, s = n, []
    for p in pfz(n): s.append(f"{t} | {p}"); t //= p
    return " → ".join(s + ["1"])

# ======================================================================= 0 Primzahlen
S = 0
O("Erkläre, was eine Primzahl ist.", [("genau zwei Teiler", [r"(genau|nur) (zwei|2) teiler", r"zwei teiler", r"2 teiler"]), ("1 und die Zahl selbst", [r"\b1\b|eins", r"sich selbst|zahl selbst|selbst"])], 2,
  "Eine Primzahl ist eine Zahl, die genau zwei Teiler hat, nämlich 1 und die Zahl selbst.", S)
O("Nenne zwei Besonderheiten der Primzahlen aus deinem Heft.", [("2 ist die kleinste", [r"kleinst"]), ("2 ist die einzige gerade", [r"gerade"]),
  ("unendlich viele / keine größte", [r"unendlich|keine gr(ö|oe)(ß|ss)te|kein ende"]), ("kein Muster", [r"muster|regel"])], 2,
  "2 ist die kleinste und die einzige gerade Primzahl. Es gibt keine größte Primzahl, also unendlich viele. Primzahlen folgen keinem Muster.", S)
A("Wie viele Teiler hat eine Primzahl?", ["genau zwei", "genau einen", "genau drei", "beliebig viele"], "genau zwei", H_PRIM, "Definition", S)
A("Welche beiden Teiler hat jede Primzahl?", ["1 und die Zahl selbst", "1 und 2", "2 und die Zahl selbst", "nur die Zahl selbst"], "1 und die Zahl selbst", H_PRIM, "Definition", S)
E("Wie heißt die kleinste Primzahl?", "2", "Besonderheiten der Primzahlen (Heft): 2 ist die kleinste Primzahl.", "Besonderheiten", S, True)
E("Wie heißt die einzige gerade Primzahl?", "2", "Besonderheiten der Primzahlen (Heft): 2 ist die einzige gerade Primzahl. Jede andere gerade Zahl hat auch den Teiler 2.", "Besonderheiten", S, True)
A("Gibt es eine größte Primzahl?", ["Nein, es gibt unendlich viele Primzahlen.", "Ja, 199.", "Ja, 97.", "Ja, aber man kennt sie nicht."], "Nein, es gibt unendlich viele Primzahlen.", "Heft: Es gibt keine größte Primzahl bzw. es gibt unendlich viele Primzahlen.", "Besonderheiten", S)
A("Folgen die Primzahlen einem Muster?", ["Nein, Primzahlen folgen keinem Muster.", "Ja, jede zweite Zahl ist eine Primzahl.", "Ja, alle ungeraden Zahlen sind Primzahlen.", "Ja, sie kommen alle 6 Zahlen."], "Nein, Primzahlen folgen keinem Muster.", "Heft: Primzahlen folgen keinem Muster!", "Besonderheiten", S)
A("Mit welchem Verfahren habt ihr alle Primzahlen bis 200 gefunden?", ["mit dem Sieb des Eratosthenes", "mit der Vielfachenmenge", "mit dem Erweitern", "mit dem kgV"], "mit dem Sieb des Eratosthenes", H_SIEB, "Sieb", S)
JN("Ist 1 eine Primzahl?", False, "1 hat nur einen einzigen Teiler (die 1). Primzahlen haben genau zwei Teiler – darum ist 1 im Heft nicht eingekreist.", "Ist das eine Primzahl?", S)
for a, b in [("2 ist die kleinste Primzahl.", True), ("2 ist die einzige gerade Primzahl.", True), ("Alle ungeraden Zahlen sind Primzahlen.", False),
             ("Es gibt unendlich viele Primzahlen.", True), ("Die größte Primzahl ist 199.", False), ("Eine Primzahl hat genau zwei Teiler.", True),
             ("9 ist eine Primzahl, weil sie ungerade ist.", False), ("Primzahlen folgen einem festen Muster.", False), ("1 ist die kleinste Primzahl.", False)]:
    A(f"Richtig oder falsch? {a}", ["richtig", "falsch"], "richtig" if b else "falsch", "Heft, „Besonderheiten der Primzahlen“: 2 ist die kleinste und einzige gerade Primzahl, es gibt unendlich viele, sie folgen keinem Muster.", "Richtig oder falsch", S, misch=False)
E("Wie viele Primzahlen gibt es zwischen 1 und 25? (Zähl die eingekreisten Zahlen im Heft.)", "9", "2, 3, 5, 7, 11, 13, 17, 19, 23 – das sind 9 Primzahlen. Heft 11. SÜ.", "Primzahlen zählen", S, True)
E("Wie viele Primzahlen gibt es zwischen 1 und 50?", "15", "2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47 – das sind 15. " + H_SIEB, "Primzahlen zählen", S, True)
def grund_nicht_prim(n):
    d = next(k for k in range(2, n) if n % k == 0)
    return f"{n} = {d} · {n // d} – {n} hat also mehr als zwei Teiler (z. B. 1, {d}, {n // d}, {n})."
zahlen = list(range(2, 200))
R.shuffle(zahlen)
for n in zahlen[:75]:
    if ist_prim(n): JN(f"Ist {n} eine Primzahl?", True, f"{n} hat nur die Teiler 1 und {n}. {H_SIEB}", "Ist das eine Primzahl?", S)
    else: JN(f"Ist {n} eine Primzahl?", False, grund_nicht_prim(n), "Ist das eine Primzahl?", S)
for _ in range(22):
    p = R.choice(PRIM200[1:])
    nicht = R.sample([k for k in range(4, 200) if not ist_prim(k) and abs(k - p) < 40], 3)
    A(f"Welche dieser Zahlen ist eine Primzahl? {', '.join(map(str, sorted(nicht + [p])))}", sorted(nicht + [p]), p,
      f"{p} hat nur die Teiler 1 und {p}. " + " ".join(grund_nicht_prim(k).split(' – ')[0] + "." for k in nicht), "Primzahl finden", S, misch=False)
for _ in range(14):
    k = R.choice([x for x in range(9, 200) if not ist_prim(x) and x % 2 == 1])
    ps = R.sample([q for q in PRIM200 if q > 2 and abs(q - k) < 40], 3)
    A(f"Welche dieser Zahlen ist KEINE Primzahl? {', '.join(map(str, sorted(ps + [k])))}", sorted(ps + [k]), k, grund_nicht_prim(k), "Keine Primzahl", S, misch=False)
for n in R.sample(range(2, 190), 24):
    nxt = next(p for p in PRIM200 if p > n)
    E(f"Welche Primzahl kommt als nächste nach {n}?", str(nxt), f"Primzahlen bis 200 aus dem Sieb des Eratosthenes: … die nächste nach {n} ist {nxt}.", "Nächste Primzahl", S, True)

# ======================================================================= 1 Primfaktorzerlegung
S = 1
HEFT_PFZ = [12, 105, 154, 504, 16, 34, 96, 100, 36, 48, 600, 420, 490, 126, 84, 286, 70, 42, 14, 30, 24, 18, 8, 6, 88]
EXTRA = [20, 28, 40, 44, 45, 50, 54, 56, 60, 63, 66, 72, 75, 78, 80, 90, 98, 110, 120, 132, 144, 150, 168, 180, 196, 210, 225, 240, 250, 270, 300, 330, 360, 392, 450, 462, 540]
O("Was bedeutet Primfaktorzerlegung?", [("als Produkt", [r"produkt|mal|multipli"]), ("von Primzahlen", [r"primzahl|primfaktor"])], 2,
  "Jede Zahl, die keine Primzahl ist, lässt sich als Produkt von Primzahlen anschreiben. Das nennt man Primfaktorzerlegung.", S)
O("Beschreibe, wie man eine Zahl in der Spaltenschreibweise in Primfaktoren zerlegt.", [("durch kleinste Primzahl dividieren", [r"divid|teil|durch"]), ("Primzahl rechts", [r"rechts|daneben|strich"]), ("bis 1", [r"\b1\b|eins"])], 2,
  "Man schreibt die Zahl links vom Strich und dividiert sie durch die kleinste passende Primzahl, die rechts steht. Das Ergebnis kommt darunter. Das macht man so lange, bis 1 übrig bleibt. Die Zahlen rechts sind die Primfaktoren.", S)
A("Welcher Satz steht im Heft zur Primfaktorzerlegung?", ["Jede Zahl, die keine Primzahl ist, lässt sich als Produkt von Primzahlen anschreiben.", "Jede Zahl lässt sich als Summe von Primzahlen anschreiben.", "Nur gerade Zahlen kann man zerlegen.", "Primzahlen lassen sich weiter zerlegen."],
  "Jede Zahl, die keine Primzahl ist, lässt sich als Produkt von Primzahlen anschreiben.", H_PFZ, "Regel", S)
A("Warum schreibt man die PFZ meistens in der Spaltenschreibweise (mit Strich)?", ["Weil die Notation in einer Zeile eher schwierig ist.", "Weil es so vorgeschrieben ist.", "Weil sonst das Ergebnis falsch ist.", "Weil man dann nicht dividieren muss."],
  "Weil die Notation in einer Zeile eher schwierig ist.", "Heft: „Notation in Zeile eher schwierig ⇒“ – darum die Spalte: 154 | 2, 77 | 7, 11 | 11, 1.", "Spaltenschreibweise", S)
JN("Ist 2 · 2 · 4 eine richtige Primfaktorzerlegung von 16?", False, "4 ist keine Primzahl. Richtig: 16 = 2 · 2 · 2 · 2 (Heft 1.104 b).", "Richtig zerlegt?", S)
JN("Ist 3 · 35 schon die vollständige Primfaktorzerlegung von 105?", False, "35 ist keine Primzahl: 105 = 3 · 35 = 3 · 5 · 7 (Heft).", "Richtig zerlegt?", S)
JN("Ist 2 · 77 schon die vollständige Primfaktorzerlegung von 154?", False, "77 = 7 · 11, also 154 = 2 · 7 · 11 (Heft).", "Richtig zerlegt?", S)
alle = HEFT_PFZ + EXTRA
for n in alle:
    fs = pfz(n)
    E(f"Zerlege {n} in Primfaktoren. Schreib die Faktoren der Größe nach mit · dazwischen (z. B. 2·2·3).", prod_var(fs), f"{n} = {P(fs)}. Spalte: {spalte(n)}. {H_PFZ}", "PFZ anschreiben", S)
def falsche_pfz(n):
    fs = pfz(n); out = set()
    if len(fs) >= 2: out.add(P(fs[:-1])); out.add(P(fs + [fs[-1]]))
    if fs.count(2) >= 2:
        g = fs[:]; g.remove(2); g.remove(2); out.add(P(sorted(g + [4])))
    if fs.count(3) >= 1 and fs.count(2) >= 1:
        g = fs[:]; g.remove(2); g.remove(3); out.add(P(sorted(g + [6])))
    for p in [3, 5, 7]:
        g = sorted(fs + [p]); out.add(P(g))
    out.discard(P(fs))
    return list(out)
for n in R.sample(alle, 40):
    f = falsche_pfz(n)
    if len(f) < 3: continue
    A(f"Welche Primfaktorzerlegung von {n} ist richtig?", [P(pfz(n))] + R.sample(f, 3), P(pfz(n)), f"{n} = {P(pfz(n))}. Nur Primzahlen dürfen vorkommen, und das Produkt muss {n} ergeben.", "Richtige PFZ wählen", S)
for n in R.sample(alle, 20):
    E(f"Wie viele Primfaktoren hat {n}? (Gleiche Faktoren mehrfach zählen, z. B. 12 = 2·2·3 → 3)", str(len(pfz(n))), f"{n} = {P(pfz(n))} → {len(pfz(n))} Primfaktoren.", "Primfaktoren zählen", S, True)
for n in R.sample(alle, 18):
    E(f"Wie heißt der größte Primfaktor von {n}?", str(max(pfz(n))), f"{n} = {P(pfz(n))}.", "Größter Primfaktor", S, True)
for n in R.sample(alle, 18):
    p = pfz(n)[0]
    E(f"Spaltenschreibweise: {n} | {p}. Welche Zahl steht in der nächsten Zeile links?", str(n // p), f"{n} : {p} = {n // p}. Ganze Spalte: {spalte(n)}.", "Spaltenschreibweise", S, True)
for _ in range(10):
    fs = sorted(R.choice([[2, 2, 3], [2, 3, 5], [2, 2, 5], [3, 3, 7], [2, 7, 11], [2, 2, 2, 3, 3, 7], [3, 5, 7], [2, 2, 5, 5], [2, 3, 3, 5], [2, 2, 2, 11], [2, 5, 7], [3, 3, 5], [2, 2, 3, 7], [2, 3, 11], [5, 5, 3]]))
    n = 1
    for x in fs: n *= x
    E(f"Welche Zahl hat die Primfaktorzerlegung {P(fs)}?", str(n), f"{P(fs)} = {n}.", "Zahl aus PFZ", S, True)

# ======================================================================= 2 Teilermenge mit PFZ
S = 2
O("Wie findest du mit der PFZ alle Teiler einer Zahl? Beschreibe es am Beispiel 100.", [("PFZ aufschreiben", [r"pfz|prim|2 ?· ?2 ?· ?5 ?· ?5|2\*2\*5\*5"]), ("Primfaktoren kombinieren / multiplizieren", [r"multipli|mal|kombin|produkt|zusammen"]), ("1 und die Zahl selbst", [r"\b1\b|100"])], 2,
  "Zuerst zerlegt man 100 in Primfaktoren: 100 = 2 · 2 · 5 · 5. Dann multipliziert man die Primfaktoren auf alle möglichen Arten: 2 · 2 = 4, 2 · 5 = 10, 2 · 2 · 5 = 20, 5 · 5 = 25, 2 · 5 · 5 = 50, 2 · 2 · 5 · 5 = 100. Dazu kommen 1, 2 und 5. T100 = {1, 2, 4, 5, 10, 20, 25, 50, 100}.", S)
A("Was ist T36?", ["die Teilermenge von 36", "die Vielfachenmenge von 36", "der ggT von 3 und 6", "die PFZ von 36"], "die Teilermenge von 36", H_TEIL, "Begriffe", S)
JN("Gehören 1 und die Zahl selbst immer zur Teilermenge?", True, "Jede Zahl ist durch 1 und durch sich selbst teilbar. T100 beginnt mit 1 und endet mit 100.", "Begriffe", S)
T_ZAHLEN = [100, 36, 24, 16, 52, 39, 48, 12, 18, 20, 28, 30, 40, 42, 44, 45, 50, 54, 56, 60, 63, 64, 70, 72, 75, 80, 84, 90, 96, 98, 105, 126, 150]
for n in T_ZAHLEN[:26]:
    E(f"Gib die Teilermenge T{n} an (alle Teiler der Größe nach, mit Beistrich getrennt).", menge_var(teiler(n)), f"{n} = {P(pfz(n))} → T{n} = {{{', '.join(map(str, teiler(n)))}}}. {H_TEIL}", "Teilermenge angeben", S)
for n in T_ZAHLEN:
    E(f"Wie viele Teiler hat {n}?", str(len(teiler(n))), f"T{n} = {{{', '.join(map(str, teiler(n)))}}} → {len(teiler(n))} Teiler.", "Teiler zählen", S, True)
for n in R.sample(T_ZAHLEN, 26):
    t = teiler(n)
    if len(t) < 5: continue
    i = R.randrange(1, len(t) - 1)
    zeig = ", ".join("?" if j == i else str(x) for j, x in enumerate(t))
    E(f"Welcher Teiler fehlt? T{n} = {{{zeig}}}", str(t[i]), f"{n} = {P(pfz(n))}; {t[i]} · {n // t[i]} = {n}.", "Fehlender Teiler", S, True)
for _ in range(30):
    n = R.choice(T_ZAHLEN); d = R.choice(range(2, 26))
    E_ = n % d == 0
    JN(f"Ist {d} ein Teiler von {n}?", E_, (f"Ja: {n} : {d} = {n // d}." if E_ else f"Nein: {n} : {d} geht nicht ohne Rest. T{n} = {{{', '.join(map(str, teiler(n)))}}}."), "Teiler prüfen", S)
for n in R.sample(T_ZAHLEN, 18):
    t = teiler(n)
    f1 = [x for x in t if x != n]
    f2 = sorted(set(t) | {R.choice([k for k in range(2, n) if n % k])})
    f3 = [x for x in t if x not in (1,)]
    A(f"Welche Menge ist T{n}?", ["{" + ", ".join(map(str, x)) + "}" for x in [t, f1, f2, f3]], "{" + ", ".join(map(str, t)) + "}", f"{n} = {P(pfz(n))}. 1 und {n} gehören immer dazu.", "Teilermenge wählen", S)
for n in R.sample(T_ZAHLEN, 12):
    fs = pfz(n)
    if len(fs) < 3: continue
    a, b = fs[0], fs[-1]
    E(f"{n} = {P(fs)}. Welcher Teiler von {n} entsteht aus {a} · {b}?", str(a * b), f"{a} · {b} = {a * b} – ein Teiler von {n}, weil beide Faktoren in der PFZ vorkommen.", "Teiler aus PFZ", S, True)

# ======================================================================= 3 Gemeinsame Teiler und ggT
S = 3
O("Was bedeutet „teilerfremd“?", [("ggT ist 1", [r"ggt.*(1|eins)|gr(ö|oe)(ß|ss)te.*(1|eins)"]), ("keine gemeinsamen Primteiler / nur 1 gemeinsam", [r"kein.*gemeinsam|nur.*\b1\b|nur.*eins"])], 1,
  "Zwei Zahlen, deren ggT = 1 ist, nennt man teilerfremd. Sie haben keine gemeinsamen Primteiler, z. B. 105 und 286.", S)
O("Erkläre, wie man den ggT von 600 und 420 mit der PFZ findet.", [("beide Zahlen zerlegen", [r"zerleg|pfz|prim"]), ("gemeinsame Primfaktoren", [r"gemeinsam|beide|einkreis"]), ("multiplizieren → 60", [r"60|multipli|mal"])], 2,
  "Man zerlegt beide Zahlen in Primfaktoren: 600 = 2 · 2 · 2 · 3 · 5 · 5 und 420 = 2 · 2 · 3 · 5 · 7. Die gemeinsamen Primfaktoren kreist man ein: 2, 2, 3 und 5. Ihr Produkt ist der ggT: 2 · 2 · 3 · 5 = 60.", S)
A("Wofür steht ggT?", ["größter gemeinsamer Teiler", "ganz genauer Teiler", "gemeinsamer gerader Teiler", "größte gemeinsame Teilermenge"], "größter gemeinsamer Teiler", H_GGT, "Begriffe", S)
E("Gib die gemeinsamen Teiler von 24 und 16 an (der Größe nach, mit Beistrich).", menge_var([1, 2, 4, 8]), "T24 = {1, 2, 3, 4, 6, 8, 12, 24}, T16 = {1, 2, 4, 8, 16} → gemeinsame Teiler 1, 2, 4 und 8 (Heft 14. SÜ).", "Gemeinsame Teiler", S)
for a, b in [(36, 24), (18, 12), (20, 30), (40, 28), (45, 30), (48, 36), (60, 42), (54, 36), (56, 42), (72, 48), (50, 75), (64, 40)]:
    E(f"Gib die gemeinsamen Teiler von {a} und {b} an (der Größe nach, mit Beistrich).", menge_var([d for d in teiler(a) if b % d == 0]),
      f"T{a} = {{{', '.join(map(str, teiler(a)))}}}, T{b} = {{{', '.join(map(str, teiler(b)))}}}.", "Gemeinsame Teiler", S)
GGT2 = [(600, 420), (490, 126), (105, 286), (24, 16), (52, 39), (48, 36), (84, 48), (48, 36), (36, 84), (12, 18), (30, 45), (40, 64), (56, 98), (60, 90), (72, 120), (126, 210),
        (150, 225), (180, 252), (144, 108), (210, 330), (100, 75), (66, 110), (88, 132), (35, 64), (49, 15), (91, 26), (120, 84), (360, 300), (270, 450), (54, 81), (98, 70),
        (165, 110), (196, 84), (25, 36), (77, 121), (130, 78), (240, 180), (500, 350), (462, 330), (144, 96), (32, 27), (39, 65), (51, 85), (64, 80), (42, 70), (96, 88),
        (63, 105), (108, 72), (300, 420), (154, 110), (330, 220), (45, 28), (390, 260)]
for a, b in GGT2:
    g = gcd(a, b)
    erk = f"{a} = {P(pfz(a))}, {b} = {P(pfz(b))}. " + (f"Gemeinsame Primfaktoren: {P(pfz(g))} → ggT = {g}." if g > 1 else "Keine gemeinsamen Primfaktoren → ggT = 1, die Zahlen sind teilerfremd.")
    E(f"Berechne ggT({a}, {b}) mit der Primfaktorzerlegung.", str(g), erk, "ggT berechnen", S, True)
for a, b, c in [(84, 48, 36), (60, 90, 150), (24, 36, 60), (42, 70, 98), (30, 45, 75), (72, 108, 180), (48, 80, 112), (54, 90, 126), (40, 60, 100), (66, 110, 154), (36, 54, 90), (16, 24, 40)]:
    g = gcd(gcd(a, b), c)
    E(f"Berechne ggT({a}, {b}, {c}).", str(g), f"{a} = {P(pfz(a))}, {b} = {P(pfz(b))}, {c} = {P(pfz(c))}. In allen drei Zerlegungen: {P(pfz(g))} → ggT = {g}. (Heft: ggT von drei Zahlen, Bsp. ggT(84, 48, 36) = 12.)", "ggT von drei Zahlen", S, True)
for a, b in [(105, 286), (35, 64), (49, 15), (25, 36), (32, 27), (45, 28), (12, 18), (24, 16), (91, 26), (77, 121), (55, 84), (39, 65), (100, 63), (81, 40), (22, 35), (26, 45), (14, 21), (50, 75), (121, 100), (17, 51)]:
    g = gcd(a, b)
    JN(f"Sind {a} und {b} teilerfremd?", g == 1, f"{a} = {P(pfz(a))}, {b} = {P(pfz(b))} → ggT = {g}. " + ("Teilerfremd!" if g == 1 else "Nicht teilerfremd."), "Teilerfremd?", S)
for a, b in [(600, 420), (490, 126), (84, 48), (120, 84), (180, 252), (144, 108)]:
    g = gcd(a, b); fa, fb = pfz(a), pfz(b)
    rich = P(pfz(g))
    falsch = [P(sorted(set(fa) | set(fb))), P(sorted(fa + [x for x in fb if x not in fa])), P(pfz(g)[:-1]) if len(pfz(g)) > 1 else "1", P(sorted(pfz(g) + [fa[-1]]))]
    falsch = [x for x in dict.fromkeys(falsch) if x != rich][:3]
    A(f"{a} = {P(fa)} und {b} = {P(fb)}. Welche Primfaktoren kommen in BEIDEN Zerlegungen vor?", [rich] + falsch, rich, f"Gemeinsam eingekreist: {rich} → ggT({a}, {b}) = {g}.", "Gemeinsame Primfaktoren", S)
GRUPPEN = [(52, 39), (48, 36), (60, 45), (42, 28), (56, 35), (40, 24), (36, 27), (65, 39), (50, 30), (72, 54)]
for e, k in GRUPPEN:
    g = gcd(e, k)
    E(f"Bei einer Veranstaltung sind {e} Erwachsene und {k} Kinder. Alle sollen in gleich große Gruppen geteilt werden, in jeder Gruppe gleich viele Erwachsene bzw. Kinder. Wie viele Gruppen gibt es höchstens?", str(g),
      f"ggT({e}, {k}) = {g} → {g} Gruppen mit je {e // g} Erwachsenen und {k // g} Kindern. (Heft: 52 Erwachsene, 39 Kinder → 13 Gruppen mit 4 E und 3 K.)", "Textaufgabe Gruppen", S, True)
    E(f"{e} Erwachsene und {k} Kinder werden in möglichst viele gleiche Gruppen geteilt. Wie viele Kinder sind in jeder Gruppe?", str(k // g), f"ggT({e}, {k}) = {g} Gruppen → {k} : {g} = {k // g} Kinder pro Gruppe.", "Textaufgabe Gruppen", S, True)
for r, w in [(48, 36), (60, 40), (54, 36), (45, 30), (72, 48), (56, 42), (80, 60), (63, 42)]:
    g = gcd(r, w)
    E(f"Daniel bastelt für einen Adventkalender gleich große Mascherl. Er hat {r} cm rotes und {w} cm weißes Band. Die Mascherl sollen so groß wie möglich sein. Wie viele cm Band braucht ein Mascherl?", str(g),
      f"ggT({r}, {w}) = {g} → jedes Mascherl {g} cm. (Heft: 48 cm und 36 cm → 12 cm.)", "Textaufgabe Mascherl", S, True)
    E(f"Daniel hat {r} cm rotes und {w} cm weißes Band und bastelt möglichst große, gleich große Mascherl. Wie viele rote Mascherl kann er basteln?", str(r // g),
      f"ggT({r}, {w}) = {g} cm pro Mascherl → {r} : {g} = {r // g} rote und {w} : {g} = {w // g} weiße.", "Textaufgabe Mascherl", S, True)

# ======================================================================= 4 Vielfachenmenge, gemeinsame Vielfache
S = 4
O("Erkläre den Unterschied zwischen der Teilermenge und der Vielfachenmenge einer Zahl.", [("Teiler: Zahl ist durch sie teilbar / endlich", [r"teil|durch|endlich|kleiner"]), ("Vielfache: Zahl mal 1, 2, 3 … / unendlich", [r"mal|multipli|unendlich|gr(ö|oe)(ß|ss)er|einmaleins|reihe"])], 2,
  "Die Teilermenge enthält alle Zahlen, durch die die Zahl ohne Rest teilbar ist – sie ist endlich. Die Vielfachenmenge enthält die Zahl mal 1, mal 2, mal 3 usw. – sie geht unendlich weiter, z. B. V18 = {18, 36, 54, …}.", S)
A("Was ist V30?", ["die Vielfachenmenge von 30", "die Teilermenge von 30", "das kgV von 3 und 0", "die PFZ von 30"], "die Vielfachenmenge von 30", H_VIEL, "Begriffe", S)
A("Warum ist a · b sicher ein gemeinsames Vielfaches der Zahlen a und b?", ["Weil a · b in der Reihe von a und in der Reihe von b vorkommt.", "Weil a · b immer das kleinste gemeinsame Vielfache ist.", "Weil a · b ein Teiler von a ist.", "Weil a und b Primzahlen sind."],
  "Weil a · b in der Reihe von a und in der Reihe von b vorkommt.", "Heft: Die Zahl a · b ist mit Sicherheit ein Vielfaches der Zahlen a und b. Bsp.: 8 · 12 = 96. (Es muss aber nicht das kleinste sein!)", "Begriffe", S)
for n in [30, 24, 18, 6, 7, 8, 9, 12, 15, 25, 14, 16, 20, 11, 13]:
    E(f"Gib die ersten fünf Elemente der Vielfachenmenge V{n} an (mit Beistrich).", menge_var([n * k for k in range(1, 6)]) + [x + ", …" for x in menge_var([n * k for k in range(1, 6)])[:2]],
      f"V{n} = {{{', '.join(str(n * k) for k in range(1, 6))}, …}}. {H_VIEL}", "Vielfachenmenge", S)
for _ in range(26):
    n = R.choice([30, 24, 18, 6, 7, 8, 9, 12, 15, 25, 14, 16, 20, 11, 13, 17, 19, 21]); k = R.randint(3, 10)
    E(f"Welche Zahl steht an {k}. Stelle der Vielfachenmenge V{n}?", str(n * k), f"{k} · {n} = {n * k}.", "Element von V", S, True)
for _ in range(30):
    n = R.choice([30, 24, 18, 6, 7, 8, 9, 12, 15, 25, 14, 16, 20, 11]); m = R.randint(20, 300)
    ok = m % n == 0
    if R.random() < .45 and not ok: m = n * R.randint(2, 15); ok = True
    JN(f"Ist {m} ein Vielfaches von {n}?", ok, f"{m} : {n} = {m // n}" + (" – geht ohne Rest." if ok else f" Rest {m % n} – kein Vielfaches."), "Vielfaches prüfen", S)
for n in [18, 24, 30, 7, 9, 12, 15, 13, 16, 25, 14, 11]:
    v = [n * k for k in range(1, 8)]
    i = R.randrange(1, 6)
    E(f"Welche Zahl fehlt? V{n} = {{{', '.join('?' if j == i else str(x) for j, x in enumerate(v))}, …}}", str(v[i]), f"{i + 1} · {n} = {v[i]}.", "Fehlendes Vielfaches", S, True)
GV = [(30, 24), (24, 18), (30, 18), (8, 12), (6, 4), (4, 10), (6, 9), (8, 6), (10, 15), (12, 16), (9, 15), (14, 21), (20, 30), (6, 10), (12, 18)]
for a, b in GV:
    l = lcm(a, b)
    E(f"Nenne die ersten drei gemeinsamen Vielfachen von {a} und {b} (mit Beistrich).", menge_var([l, 2 * l, 3 * l]) + [x + ", …" for x in menge_var([l, 2 * l, 3 * l])[:2]],
      f"Gemeinsame Vielfache von {a} und {b}: {l}, {2 * l}, {3 * l}, … (Heft: 30 und 24: 120, 240, 360, …).", "Gemeinsame Vielfache", S)
    falsch = [a * b // 2 if (a * b // 2) % l else a + b, l + a, l + b, l // 2 if l % 2 == 0 and (l // 2) % a else a * b + a]
    falsch = [x for x in dict.fromkeys(falsch) if x % a or x % b][:3]
    if len(falsch) == 3:
        A(f"Welche Zahl ist ein gemeinsames Vielfaches von {a} und {b}?", [2 * l] + falsch, 2 * l, f"{2 * l} : {a} = {2 * l // a} und {2 * l} : {b} = {2 * l // b} – beides ohne Rest.", "Gemeinsames Vielfaches finden", S)
for a, b in [(8, 12), (6, 4), (30, 24), (5, 7), (9, 6), (10, 4), (12, 18), (3, 8), (14, 6), (15, 10)]:
    E(f"Welches gemeinsame Vielfache von {a} und {b} findest du sicher, ohne die Reihen aufzuschreiben?", str(a * b), f"{a} · {b} = {a * b} ist mit Sicherheit ein gemeinsames Vielfaches (Heft: 8 · 12 = 96).", "a · b", S, True)
E("Welches ist das kleinste gemeinsame Vielfache von 30, 24 und 18? (Heft: gemeinsame Vielfache 360, 720, …)", "360", "Heft 16. SÜ: 30, 24 und 18: 360, 720, … → das kleinste ist 360.", "Gemeinsame Vielfache", S, True)

# ======================================================================= 5 kgV
S = 5
O("Wie bestimmt man das kgV mit Hilfe der PFZ? Erkläre am Beispiel kgV(70, 42).", [("beide zerlegen", [r"zerleg|pfz|prim"]), ("alle Faktoren der einen + fehlende der anderen", [r"fehl|zus(ä|ae)tzlich|dazu|alle|nicht doppelt"]), ("Ergebnis 210", [r"210"])], 2,
  "Man zerlegt beide Zahlen: 70 = 2 · 5 · 7 und 42 = 2 · 3 · 7. Man nimmt alle Primfaktoren der einen Zahl und dazu die Faktoren der anderen, die noch fehlen (gemeinsame nur einmal): 2 · 5 · 7 · 3 = 210.", S)
A("Wofür steht kgV?", ["kleinstes gemeinsames Vielfaches", "kleinster gemeinsamer Teiler", "kürzestes gemeinsames Vielfaches", "kleinste gerade Vielfachenmenge"], "kleinstes gemeinsames Vielfaches", "Heft: Oft interessieren wir uns aber für das kleinste gemeinsame Vielfache: kgV.", "Begriffe", S)
A("Im Heft steht kgV(30, 24, 18) = 2 · 3 · 5 · 2 · 2 · 9 = 1080. Stimmt das?", ["Nein – 9 ist keine Primzahl, es fehlt nur noch ein 3er: 2 · 2 · 2 · 3 · 3 · 5 = 360.", "Ja, 1080 ist richtig.", "Nein, es ist 720.", "Nein, es ist 30 · 24 · 18."],
  "Nein – 9 ist keine Primzahl, es fehlt nur noch ein 3er: 2 · 2 · 2 · 3 · 3 · 5 = 360.", "30 = 2·3·5, 24 = 2·2·2·3, 18 = 2·3·3 → kgV = 2·2·2·3·3·5 = 360. Auch auf der Heftseite „Vielfachenmenge“ steht: gemeinsame Vielfache 360, 720, …", "Fehler finden", S)
KGV2 = [(4, 3), (96, 88), (42, 14), (70, 42), (8, 6), (30, 24), (24, 18), (30, 18), (8, 12), (6, 4), (10, 15), (12, 16), (9, 15), (14, 21), (20, 30), (6, 10), (12, 18),
        (18, 27), (16, 24), (15, 25), (36, 48), (45, 60), (28, 42), (35, 21), (22, 33), (40, 60), (48, 72), (25, 40), (50, 75), (60, 84), (54, 36), (63, 42), (26, 39), (3, 5),
        (7, 9), (11, 4), (32, 48), (21, 28), (44, 66), (56, 70), (80, 120), (90, 60), (27, 36), (100, 75), (66, 99), (84, 126), (120, 90), (34, 51), (64, 96), (30, 42)]
for a, b in KGV2:
    l = lcm(a, b)
    E(f"Berechne kgV({a}, {b}) mit der Primfaktorzerlegung.", str(l), f"{a} = {P(pfz(a))}, {b} = {P(pfz(b))} → kgV = {P(pfz(l))} = {l}. {H_KGV}", "kgV berechnen", S, True)
for a, b, c in [(30, 24, 18), (4, 6, 8), (6, 9, 12), (10, 12, 15), (8, 12, 18), (6, 10, 15), (12, 15, 20), (9, 12, 18), (14, 21, 28), (16, 24, 36), (5, 6, 8), (20, 30, 45)]:
    l = lcm(lcm(a, b), c)
    E(f"Berechne kgV({a}, {b}, {c}).", str(l), f"{a} = {P(pfz(a))}, {b} = {P(pfz(b))}, {c} = {P(pfz(c))} → kgV = {P(pfz(l))} = {l}.", "kgV von drei Zahlen", S, True)
for a, b in [(96, 88), (70, 42), (42, 14), (8, 6), (60, 84), (36, 48), (45, 60), (28, 42)]:
    l = lcm(a, b); r = P(pfz(l))
    falsch = [P(sorted(pfz(a) + pfz(b))), P(sorted(set(pfz(a)) & set(pfz(b)))) or "1", P(pfz(gcd(a, b))), P(pfz(l)[:-1])]
    falsch = [x for x in dict.fromkeys(falsch) if x != r][:3]
    A(f"{a} = {P(pfz(a))} und {b} = {P(pfz(b))}. Welches Produkt ist das kgV?", [r] + falsch, r, f"Alle Faktoren von {a} und dazu die, die bei {b} noch fehlen: {r} = {l}.", "kgV aus PFZ", S)
TAGE = ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"]
for x, y, tag in [(3, 4, "Mittwoch"), (2, 3, "Montag"), (4, 6, "Freitag"), (3, 5, "Dienstag"), (2, 5, "Donnerstag"), (4, 5, "Samstag"), (6, 8, "Mittwoch"), (3, 7, "Montag"), (5, 6, "Sonntag"), (2, 7, "Freitag"), (6, 9, "Dienstag"), (4, 10, "Montag")]:
    l = lcm(x, y); neu = TAGE[(TAGE.index(tag) + l) % 7]
    E(f"Timo hat jeden {x}. Tag Training, sein Freund jeden {y}. Tag. Heute ({tag}) haben sie gemeinsam Training. In wie vielen Tagen haben sie wieder gemeinsam Training?", str(l),
      f"kgV({x}, {y}) = {l} → in {l} Tagen. (Heft: jeden 3. und 4. Tag → kgV(4, 3) = 12.)", "Textaufgabe Training", S, True)
    A(f"Timo trainiert jeden {x}. Tag, sein Freund jeden {y}. Tag. Heute ist {tag} und beide haben Training. An welchem Wochentag ist das nächste gemeinsame Training?", TAGE, neu,
      f"kgV({x}, {y}) = {l} Tage. {tag} + {l} Tage = {neu}" + (" (nächste Woche)." if l >= 7 - TAGE.index(tag) else "."), "Textaufgabe Training", S, misch=False)
for a, b in [(8, 12), (6, 4), (30, 24), (10, 15), (12, 18), (14, 21)]:
    l = lcm(a, b)
    JN(f"Ist {a} · {b} = {a * b} das KLEINSTE gemeinsame Vielfache von {a} und {b}?", a * b == l, f"kgV({a}, {b}) = {l}." + ("" if a * b == l else f" {a * b} ist zwar ein gemeinsames Vielfaches, aber nicht das kleinste."), "kgV oder nur Vielfaches?", S)
for a, b in [(3, 4), (5, 7), (8, 9), (3, 8), (7, 4)]:
    JN(f"Ist kgV({a}, {b}) = {a} · {b} = {a * b}?", True, f"{a} und {b} sind teilerfremd – dann ist das kgV genau ihr Produkt {a * b}.", "kgV oder nur Vielfaches?", S)

# ======================================================================= 6 Brüche addieren/subtrahieren (gleicher Nenner)
S = 6
def bruch_antw(z, n, gekuerzt=False):
    g = gcd(z, n); out = []
    if not gekuerzt or g == 1: out += bruch_var(z, n)
    zk, nk = z // g, n // g
    out += [str(zk)] if nk == 1 else bruch_var(zk, nk)
    if zk > nk and nk > 1: out += gem_var(zk // nk, zk % nk, nk)
    return list(dict.fromkeys(out))
O("Wie addiert man zwei Brüche mit gleichem Nenner?", [("Zähler addieren", [r"z(ä|ae)hler.*(addier|plus|zusammen)|(addier|plus|zusammen).*z(ä|ae)hler"]), ("Nenner bleibt gleich", [r"nenner.*(bleib|gleich)|gleich.*nenner"])], 2,
  "Addiert man zwei Brüche mit gleichem Nenner, so werden die Zähler addiert. Der Nenner bleibt gleich, z. B. 4/15 + 6/15 = 10/15.", S)
A("Addiert man zwei Brüche mit gleichem Nenner, so …", ["werden die Zähler addiert, der Nenner bleibt gleich.", "werden Zähler und Nenner addiert.", "werden die Nenner addiert.", "wird über Kreuz multipliziert."], "werden die Zähler addiert, der Nenner bleibt gleich.", H_ADD, "Regel", S)
A("Welche Rechnung ist richtig?", ["5/12 + 2/12 = 7/12", "5/12 + 2/12 = 7/24", "5/12 + 2/12 = 10/12", "5/12 + 2/12 = 7/144"], "5/12 + 2/12 = 7/12", "2.113 aus dem Heft: Zähler 5 + 2 = 7, Nenner bleibt 12.", "Regel", S)
ADD = [(4, 6, 15), (1, 4, 5), (5, 2, 12), (3, 2, 8), (2, 3, 9)]
while len(ADD) < 70:
    n = R.choice([3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15, 16, 18, 20, 21, 24, 25, 30]); a = R.randint(1, n - 1); b = R.randint(1, n - 1)
    if (a, b, n) not in ADD and (b, a, n) not in ADD: ADD.append((a, b, n))
for i, (a, b, n) in enumerate(ADD):
    z = a + b; gk = i % 3 == 2 and gcd(z, n) > 1
    if gk:
        E(f"Berechne {br(a, n)} + {br(b, n)} und kürze das Ergebnis so weit wie möglich.", bruch_antw(z, n, True),
          f"{a} + {b} = {z} → {br(z, n)}" + (f" = {br(z // gcd(z, n), n // gcd(z, n))} (gekürzt durch {gcd(z, n)})." if gcd(z, n) > 1 else "."), "Addieren + kürzen", S)
    else:
        E(f"Berechne {br(a, n)} + {br(b, n)}.", bruch_antw(z, n), f"Zähler addieren: {a} + {b} = {z}, Nenner bleibt {n} → {br(z, n)}." + (f" Gekürzt: {br(z // gcd(z, n), n // gcd(z, n))}." if gcd(z, n) > 1 else ""), "Addieren", S)
SUB = []
while len(SUB) < 32:
    n = R.choice([3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 15, 16, 20, 24]); a = R.randint(2, n + 6); b = R.randint(1, a - 1)
    if (a, b, n) not in SUB: SUB.append((a, b, n))
for a, b, n in SUB:
    z = a - b
    E(f"Berechne {br(a, n)} − {br(b, n)}.", bruch_antw(z, n), f"Zähler subtrahieren: {a} − {b} = {z}, Nenner bleibt {n} → {br(z, n)}." + (f" Gekürzt: {br(z // gcd(z, n), n // gcd(z, n))}." if gcd(z, n) > 1 and z else ""), "Subtrahieren", S)
for a, b, n in R.sample(ADD, 12):
    z = a + b
    E(f"{br(a, n)} + {br(b, n)} = ?/{n}. Welcher Zähler kommt heraus?", str(z), f"{a} + {b} = {z}.", "Zähler finden", S, True)
for a, b, n in R.sample(ADD, 10):
    z = a + b; r = br(z, n)
    A(f"Was ergibt {br(a, n)} + {br(b, n)}?", [r, br(z, 2 * n), br(a * b, n), br(z, n * n)], r, f"Nur die Zähler addieren: {a} + {b} = {z}; Nenner bleibt {n}.", "Ergebnis wählen", S)

# ======================================================================= 7 gemischte Zahlen addieren/subtrahieren
S = 7
O("Erkläre, wie man 13 6/7 + 4 2/7 rechnet.", [("Ganze addieren", [r"ganz|13 ?\+ ?4|17"]), ("Brüche/Zähler addieren", [r"z(ä|ae)hler|8/7|6 ?\+ ?2|bruch"]), ("8/7 umwandeln → 18 1/7", [r"18 ?1/7|umwand|ein ganzes|1 1/7"])], 2,
  "Man addiert die Ganzen (13 + 4 = 17) und die Brüche (6/7 + 2/7 = 8/7). 8/7 ist ein unechter Bruch, also 1 1/7. Zusammen: 17 + 1 1/7 = 18 1/7.", S)
A("Wie rechnet man 1 5/12 + 1 1/12?", ["Ganze addieren und Brüche addieren: 2 6/12 = 2 1/2", "Alles mal 12 nehmen: 12/12", "Nur die Brüche addieren: 6/12", "Ganze mal Brüche: 5/12"], "Ganze addieren und Brüche addieren: 2 6/12 = 2 1/2", H_GEM, "Regel", S)
A("13 6/7 + 4 2/7 = 17 8/7. Wie schreibt man das Ergebnis richtig?", ["18 1/7", "17 8/7", "17 1/7", "18 8/7"], "18 1/7", "8/7 = 1 1/7, also 17 + 1 1/7 = 18 1/7 (Heft).", "Unechten Bruch umwandeln", S)
A("2 7/30 + 4 9/30 = 6 16/30. Wie lautet das Ergebnis vollständig gekürzt?", ["6 8/15", "6 16/30", "3 8/15", "6 4/15"], "6 8/15", "16/30 gekürzt durch 2 = 8/15 → 6 8/15 (Heft).", "Kürzen", S)
GEM = [(1, 5, 1, 1, 12), (2, 7, 4, 9, 30), (13, 6, 4, 2, 7)]
while len(GEM) < 66:
    n = R.choice([3, 4, 5, 6, 7, 8, 9, 10, 12, 14, 15, 16, 18, 20, 24, 30]); g1, g2 = R.randint(1, 15), R.randint(1, 9)
    a, b = R.randint(1, n - 1), R.randint(1, n - 1)
    if (g1, a, g2, b, n) not in GEM: GEM.append((g1, a, g2, b, n))
def gem_erg(G, z, n):
    G += z // n; z %= n; g = gcd(z, n) if z else 1
    return G, z // g, n // g
for i, (g1, a, g2, b, n) in enumerate(GEM):
    G, Z, N = gem_erg(g1 + g2, a + b, n)
    roh = f"{g1 + g2} {br(a + b, n)}"
    schritt = f"Ganze: {g1} + {g2} = {g1 + g2}; Brüche: {a}/{n} + {b}/{n} = {br(a + b, n)} → {roh}"
    if a + b >= n: schritt += f"; {br(a + b, n)} = {gem((a + b) // n, (a + b) % n, n)}"
    if (a + b) % n and gcd((a + b) % n, n) > 1: schritt += f"; kürzen durch {gcd((a + b) % n, n)}"
    if gem(G, Z, N) != roh: schritt += f" → {gem(G, Z, N)}"
    E(f"Berechne {gem(g1, a, n)} + {gem(g2, b, n)}. Schreib das Ergebnis als gemischte Zahl, vollständig gekürzt.", gem_var(G, Z, N), schritt + ".", "Gemischte Zahlen addieren", S)
for g1, a, g2, b, n in R.sample(GEM, 14):
    E(f"{gem(g1, a, n)} + {gem(g2, b, n)}: Wie viele Ganze hat das Ergebnis (nach dem Umwandeln)?", str(g1 + g2 + (a + b) // n), f"{g1} + {g2} = {g1 + g2}" + (f", plus 1 Ganzes aus {br(a + b, n)}" if a + b >= n else "") + f" = {g1 + g2 + (a + b) // n}.", "Ganze bestimmen", S, True)
SUBG = []
while len(SUBG) < 26:
    n = R.choice([3, 4, 5, 6, 7, 8, 9, 10, 12, 15, 16, 20]); g1 = R.randint(3, 15); g2 = R.randint(1, g1 - 1); a = R.randint(2, n - 1); b = R.randint(1, a - 1)
    if (g1, a, g2, b, n) not in SUBG: SUBG.append((g1, a, g2, b, n))
for g1, a, g2, b, n in SUBG:
    G, Z, N = gem_erg(g1 - g2, a - b, n)
    E(f"Berechne {gem(g1, a, n)} − {gem(g2, b, n)}. Schreib das Ergebnis vollständig gekürzt.", gem_var(G, Z, N) + ([] if Z else []),
      f"Ganze: {g1} − {g2} = {g1 - g2}; Brüche: {a}/{n} − {b}/{n} = {br(a - b, n)}" + (f"; gekürzt {br(Z, N)}" if N != n else "") + f" → {gem(G, Z, N)}.", "Gemischte Zahlen subtrahieren", S)
for g, z, n in [(17, 8, 7), (6, 16, 30), (2, 6, 12), (5, 9, 4), (3, 7, 5), (8, 12, 9), (4, 10, 8), (9, 15, 10), (1, 14, 6), (7, 20, 12)]:
    G, Z, N = gem_erg(g, z, n)
    E(f"Schreib {g} {br(z, n)} richtig als gemischte Zahl (Bruchteil kleiner als 1, gekürzt).", gem_var(G, Z, N), f"{br(z, n)} = {gem(z // n, z % n, n)}" + (f", gekürzt" if N != n else "") + f" → {gem(G, Z, N)}.", "Ergebnis richtig anschreiben", S)

# ======================================================================= Paket zusammenbauen
PUNKTE = ["Primzahlen (Definition, Besonderheiten, Sieb des Eratosthenes)", "Primfaktorzerlegung (PFZ, Spaltenschreibweise)",
          "Alle Teiler einer Zahl mit der PFZ (Teilermenge)", "Gemeinsame Teiler und ggT mit der PFZ (teilerfremd, Textaufgaben)",
          "Vielfachenmenge und gemeinsame Vielfache", "kgV mit der PFZ (Textaufgabe Training)",
          "Brüche mit gleichem Nenner addieren und subtrahieren", "Gemischte Zahlen mit gleichem Nenner addieren und subtrahieren"]
KURZ = ["Primzahlen", "Primfaktorzerlegung", "Teilermenge", "ggT", "Vielfache", "kgV", "Brüche addieren", "Gemischte Zahlen addieren"]

def grundstock(je):
    out = []
    for s in range(len(PUNKTE)):
        qs = [q for q in fragen if q["stoff"] == s and q["typ"] != "offen"]
        out += R.sample(qs, je)
    return json.loads(json.dumps(out))

WISSEN = [
 {"titel": "1 · Primzahlen", "kurz": "Genau zwei Teiler", "problem": "Schulheft 11. SÜ (4.11.) „Primzahlen und Primfaktorzerlegung“ und 12. SÜ (9.11.) Sieb des Eratosthenes.",
  "text": ["Primzahlen sind Zahlen, die genau zwei Teiler haben, nämlich 1 und die Zahl selbst. Beispiele aus dem Heft: 2, 3, 7, 19, 23.",
           "Besonderheiten: 2 ist die kleinste Primzahl. 2 ist die einzige gerade Primzahl. Es gibt keine größte Primzahl, also unendlich viele. Primzahlen folgen keinem Muster!",
           "1 ist keine Primzahl – sie hat nur einen Teiler.",
           "Mit dem Sieb des Eratosthenes habt ihr alle Primzahlen bis 200 gefunden: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139, 149, 151, 157, 163, 167, 173, 179, 181, 191, 193, 197, 199."],
  "schritte": ["Prüfe: Ist die Zahl gerade (und nicht 2)? Dann keine Primzahl.", "Endet sie auf 0 oder 5 (und ist nicht 5)? Dann teilbar durch 5.", "Quersumme durch 3 teilbar? Dann teilbar durch 3.", "Sonst mit 7, 11, 13 probieren."],
  "beispiel": "21 = 3 · 7 → keine Primzahl. 23 → nur 1 und 23 → Primzahl.", "fehler": ["1 als Primzahl zählen.", "Glauben, alle ungeraden Zahlen sind Primzahlen (9, 15, 21, 27 … sind es nicht)."],
  "merke": "Primzahl = genau zwei Teiler: 1 und sie selbst.", "video": "Primzahlen Sieb des Eratosthenes", "stichworte": ["Primzahl", "Eratosthenes"]},
 {"titel": "2 · Primfaktorzerlegung", "kurz": "Zahl als Produkt von Primzahlen", "problem": "Schulheft 13. SÜ (10.11.) „Primfaktorzerlegung“, 1.104 b–e.",
  "text": ["Jede Zahl, die keine Primzahl ist, lässt sich als Produkt von Primzahlen anschreiben.", "Beispiele aus dem Heft: 12 = 2 · 2 · 3; 105 = 3 · 35 = 3 · 5 · 7; 154 = 2 · 77 = 2 · 7 · 11; 504 = 2 · 2 · 2 · 3 · 3 · 7.",
           "Die Notation in einer Zeile ist eher schwierig – darum die Spaltenschreibweise: links die Zahl, rechts die Primzahl, durch die man dividiert, darunter das Ergebnis, bis 1 übrig bleibt.",
           "1.104: 16 = 2 · 2 · 2 · 2; 34 = 2 · 17; 96 = 2 · 2 · 2 · 2 · 2 · 3; 100 = 2 · 2 · 5 · 5."],
  "schritte": ["Zahl links vom Strich hinschreiben.", "Durch die kleinste passende Primzahl dividieren (2, 3, 5, 7, 11 …) – Primzahl rechts hinschreiben.", "Ergebnis darunter schreiben und wiederholen.", "Bei 1 aufhören. Die rechten Zahlen sind die Primfaktoren."],
  "beispiel": "154 | 2 → 77 | 7 → 11 | 11 → 1 ⇒ 154 = 2 · 7 · 11", "fehler": ["Eine Nicht-Primzahl (4, 6, 9) als Faktor stehen lassen.", "Zu früh aufhören (105 = 3 · 35 ist noch nicht fertig)."],
  "merke": "Rechts dürfen nur Primzahlen stehen – unten muss 1 stehen.", "video": "Primfaktorzerlegung Spaltenschreibweise", "stichworte": ["Primfaktor", "PFZ"]},
 {"titel": "3 · Alle Teiler mit der PFZ", "kurz": "Teilermenge T", "problem": "Schulheft „Anwendung der PFZ: ① Auffinden aller Teiler einer Zahl“ (T100, T36).",
  "text": ["Bsp.: Gib die Teilermenge der Zahl 100 an. PFZ: 100 = 2 · 2 · 5 · 5.", "Jetzt kombiniert man die Primfaktoren: 2 · 2 = 4, 2 · 5 = 10, 2 · 2 · 5 = 20, 5 · 5 = 25, 2 · 5 · 5 = 50, 2 · 2 · 5 · 5 = 100. Dazu 1, 2 und 5.",
           "T100 = {1, 2, 4, 5, 10, 20, 25, 50, 100}.", "Bsp.: 36 = 2 · 2 · 3 · 3 → T36 = {1, 2, 3, 4, 6, 9, 12, 18, 36}."],
  "schritte": ["PFZ aufschreiben.", "1 und jeden einzelnen Primfaktor notieren.", "Alle Produkte aus zwei, drei, … Faktoren bilden.", "Der Größe nach ordnen – die Zahl selbst ist der größte Teiler."],
  "beispiel": "T36 = {1, 2, 3, 4, 6, 9, 12, 18, 36}", "fehler": ["1 oder die Zahl selbst vergessen.", "Gleiche Teiler doppelt aufschreiben."], "merke": "Teiler kommen paarweise: 4 · 25 = 100, 2 · 50 = 100 …",
  "video": "Teilermenge mit Primfaktorzerlegung", "stichworte": ["Teilermenge", "Teiler"]},
 {"titel": "4 · Gemeinsame Teiler und ggT", "kurz": "größter gemeinsamer Teiler", "problem": "Schulheft 14. SÜ (16.11.) „Gemeinsamer Teiler / größter gemeinsamer Teiler“ und 15. SÜ (17.11.) „Ermitteln des ggT mithilfe der PFZ“.",
  "text": ["Zwei natürliche Zahlen können gemeinsame Teiler haben. T24 = {1, 2, 3, 4, 6, 8, 12, 24}, T16 = {1, 2, 4, 8, 16} → gemeinsame Teiler 1, 2, 4 und 8; der größte ist 8.",
           "Mit der PFZ: 600 = 2 · 2 · 2 · 3 · 5 · 5 und 420 = 2 · 2 · 3 · 5 · 7. Gemeinsame Primfaktoren einkreisen: ggT(600, 420) = 2 · 2 · 3 · 5 = 60. Ebenso ggT(490, 126) = 2 · 7 = 14.",
           "105 und 286 haben keine gemeinsamen Primteiler. Der ggT ist daher 1. Man nennt zwei Zahlen, deren ggT = 1 ist, teilerfremd.",
           "ggT von drei (oder mehr) Zahlen: ggT(84, 48, 36) = 2 · 2 · 3 = 12.",
           "Textaufgaben: 52 Erwachsene und 39 Kinder → ggT = 13 → 13 Gruppen mit 4 Erwachsenen und 3 Kindern. Daniel: 48 cm rotes und 36 cm weißes Band → ggT = 12 → Mascherl mit 12 cm, 4 rote und 3 weiße."],
  "schritte": ["Alle Zahlen in Primfaktoren zerlegen.", "Primfaktoren einkreisen, die in ALLEN Zerlegungen vorkommen.", "Die eingekreisten multiplizieren = ggT.", "Kein gemeinsamer Faktor → ggT = 1 (teilerfremd)."],
  "beispiel": "ggT(490, 126): 490 = 2 · 5 · 7 · 7, 126 = 2 · 3 · 3 · 7 → 2 · 7 = 14", "fehler": ["Alle Faktoren multiplizieren statt nur die gemeinsamen (das wäre fast das kgV).", "Einen gemeinsamen Faktor doppelt nehmen, der in einer Zahl nur einmal vorkommt."],
  "merke": "ggT: nur das, was alle gemeinsam haben. Textaufgabe mit „möglichst groß“ und „aufteilen“ → ggT.", "video": "ggT mit Primfaktorzerlegung", "stichworte": ["ggT", "teilerfremd"]},
 {"titel": "5 · Vielfachenmenge und gemeinsame Vielfache", "kurz": "V30, V24, V18", "problem": "Schulheft 16. SÜ (18.11.): „Bestimme die Vielfachenmenge der Zahl 30, 24 und 18 (jeweils die ersten 10 Elemente)“.",
  "text": ["V30 = {30, 60, 90, 120, 150, 180, 210, 240, 270, 300, …}", "V24 = {24, 48, 72, 96, 120, 144, 168, 192, 216, 240, …}", "V18 = {18, 36, 54, 72, 90, 108, 126, 144, 162, 180, …}",
           "Gemeinsame Vielfache: 30 und 24: 120, 240, 360, … · 24 und 18: 72, 144, 216, 288, 360, … · 30 und 18: 90, 180, 270, 360, … · 30, 24 und 18: 360, 720, …",
           "Die Zahl a · b ist mit Sicherheit ein Vielfaches der Zahlen a und b. Bsp.: 8, 12 ⇒ ein gemeinsames Vielfaches: 8 · 12 = 96.",
           "Achtung: In der Heft-Zeile V24 haben sich Rechenfehler eingeschlichen – richtig ist die Reihe oben (immer + 24)."],
  "schritte": ["Vielfachenmenge = Einmaleins-Reihe: Zahl · 1, · 2, · 3 …", "Für gemeinsame Vielfache die Reihen vergleichen und gleiche Zahlen einkreisen."],
  "beispiel": "V18 = {18, 36, 54, 72, …}", "fehler": ["Vielfache und Teiler verwechseln.", "a · b für das kleinste gemeinsame Vielfache halten (8 · 12 = 96, aber das kgV ist 24)."],
  "merke": "Vielfachenmengen sind unendlich – darum „…“ am Ende.", "video": "Vielfachenmenge gemeinsame Vielfache", "stichworte": ["Vielfach"]},
 {"titel": "6 · kgV mit der PFZ", "kurz": "kleinstes gemeinsames Vielfaches", "problem": "Schulheft: „Oft interessieren wir uns aber für das kleinste gemeinsame Vielfache: kgV“, „Bestimmen des kgV mit Hilfe der PFZ“, 1.109 a, b.",
  "text": ["Timo hat jeden 3. Tag Training, sein Freund jeden 4. Tag. Heute (Mittwoch) haben sie gemeinsam Training. kgV(4, 3) = 12 → in 12 Tagen, am Montag nächste Woche.",
           "Mit der PFZ: 96 = 2 · 2 · 2 · 2 · 2 · 3, 88 = 2 · 2 · 2 · 11 → kgV = 2 · 2 · 2 · 2 · 2 · 3 · 11 = 1056.",
           "kgV(42, 14) = 2 · 3 · 7 = 42 · kgV(70, 42) = 2 · 5 · 7 · 3 = 210 · kgV(8, 6) = 2 · 2 · 2 · 3 = 24.",
           "kgV(30, 24, 18): 30 = 2 · 3 · 5, 24 = 2 · 2 · 2 · 3, 18 = 2 · 3 · 3 → 2 · 2 · 2 · 3 · 3 · 5 = 360. Achtung: Im Heft steht 1080 – dort wurde 9 statt nur einem weiteren 3er genommen. Richtig ist 360 (siehe auch Heftseite „30, 24 und 18: 360, 720, …“)."],
  "schritte": ["Alle Zahlen in Primfaktoren zerlegen.", "Alle Primfaktoren der ersten Zahl nehmen.", "Von den anderen nur die Faktoren dazunehmen, die noch fehlen.", "Multiplizieren = kgV."],
  "beispiel": "kgV(70, 42) = 2 · 5 · 7 · 3 = 210", "fehler": ["Gemeinsame Faktoren doppelt nehmen (dann kommt ein zu großes Vielfaches heraus).", "Nicht-Primzahlen wie 9 in die Rechnung schreiben."],
  "merke": "Textaufgabe mit „wann wieder gleichzeitig“ → kgV. Teilerfremde Zahlen: kgV = Produkt.", "video": "kgV mit Primfaktorzerlegung", "stichworte": ["kgV"]},
 {"titel": "7 · Brüche mit gleichem Nenner addieren und subtrahieren", "kurz": "Zähler rechnen, Nenner bleibt", "problem": "Schulheft 21. SÜ (2.12.) „Addition und Subtraktion von Bruchzahlen und gemischten Zahlen“, 2.113.",
  "text": ["Addiert man zwei Brüche mit gleichem Nenner, so werden die Zähler addiert. Der Nenner bleibt gleich.", "Bsp.: 4/15 + 6/15 = 10/15 (gekürzt 2/3).",
           "2.113: 5/12 + 2/12 = 7/12 · 3/8 + 2/8 = 5/8 · 2/9 + 3/9 = 5/9.", "Beim Subtrahieren genauso: Zähler minus Zähler, Nenner bleibt."],
  "schritte": ["Prüfen: gleicher Nenner?", "Zähler addieren (oder subtrahieren).", "Nenner abschreiben.", "Wenn möglich kürzen; unechten Bruch in gemischte Zahl verwandeln."],
  "beispiel": "4/15 + 6/15 = 10/15 = 2/3", "fehler": ["Auch die Nenner addieren (5/12 + 2/12 ist NICHT 7/24)."], "merke": "Gleicher Nenner: nur oben rechnen!", "video": "Brüche gleichnamig addieren", "stichworte": ["Addition", "Subtraktion", "gleichnamig"]},
 {"titel": "8 · Gemischte Zahlen mit gleichem Nenner", "kurz": "Ganze + Ganze, Bruch + Bruch", "problem": "Schulheft 21. SÜ (2.12.) „Addition von gemischten Zahlen (mit gleichem Nenner)“.",
  "text": ["Ganze und Brüche getrennt addieren.", "1 5/12 + 1 1/12 = 2 6/12 = 2 1/2.", "2 7/30 + 4 9/30 = 6 16/30 = 6 8/15.", "13 6/7 + 4 2/7 = 17 8/7 = 18 1/7 – denn 8/7 ist mehr als ein Ganzes."],
  "schritte": ["Ganze addieren.", "Brüche addieren (Zähler + Zähler, Nenner bleibt).", "Ist der Bruch unecht: ein Ganzes herausziehen.", "Bruchteil kürzen."],
  "beispiel": "13 6/7 + 4 2/7 = 17 8/7 = 18 1/7", "fehler": ["17 8/7 stehen lassen.", "Am Ende das Kürzen vergessen (6 16/30 → 6 8/15)."], "merke": "Im Ergebnis ist der Bruchteil immer kleiner als 1 und gekürzt.", "video": "gemischte Zahlen addieren gleicher Nenner", "stichworte": ["gemischte Zahl"]},
]

POD = [
 {"titel": "Folge 1 · Primzahlen", "text": "Hallo Valentin! Heute geht es um besondere Zahlen. Die Primzahlen.\nEine Primzahl hat genau zwei Teiler. Die Eins und sich selbst.\nNimm die Sieben. Sie ist nur durch eins und durch sieben teilbar. Also Primzahl.\nUnd die Neun? Neun ist drei mal drei. Also keine Primzahl.\nJetzt die Besonderheiten aus deinem Heft.\nZwei ist die kleinste Primzahl. Und die einzige gerade.\nEs gibt keine größte Primzahl. Es gibt unendlich viele.\nUnd Primzahlen folgen keinem Muster. Man muss sie also wirklich prüfen.\nAchtung, Falle! Die Eins ist keine Primzahl. Sie hat nur einen einzigen Teiler.\nMit dem Sieb des Eratosthenes habt ihr alle Primzahlen bis zweihundert gefunden.\nDie ersten solltest du auswendig können. Zwei, drei, fünf, sieben, elf, dreizehn, siebzehn, neunzehn, dreiundzwanzig."},
 {"titel": "Folge 2 · Primfaktorzerlegung", "text": "Jede Zahl, die keine Primzahl ist, kann man als Produkt von Primzahlen anschreiben.\nDas heißt Primfaktorzerlegung. Kurz PFZ.\nZwölf ist zwei mal zwei mal drei.\nHundertfünf ist drei mal fünf mal sieben.\nIn einer Zeile ist das eher schwierig. Darum schreibt ihr es in einer Spalte.\nLinks die Zahl. Rechts die Primzahl, durch die du teilst.\nHundertvierundfünfzig durch zwei. Das gibt siebenundsiebzig.\nSiebenundsiebzig durch sieben. Das gibt elf.\nElf durch elf. Das gibt eins. Fertig!\nAlso hundertvierundfünfzig gleich zwei mal sieben mal elf.\nAchtung, Falle! Rechts dürfen nur Primzahlen stehen. Eine Vier oder eine Neun hat dort nichts verloren.\nUnd hör erst auf, wenn unten die Eins steht."},
 {"titel": "Folge 3 · Alle Teiler finden", "text": "Mit der PFZ findest du alle Teiler einer Zahl.\nBeispiel hundert. Hundert ist zwei mal zwei mal fünf mal fünf.\nJetzt kombinierst du. Zwei mal zwei ist vier. Zwei mal fünf ist zehn.\nZwei mal zwei mal fünf ist zwanzig. Fünf mal fünf ist fünfundzwanzig.\nZwei mal fünf mal fünf ist fünfzig. Und alle zusammen hundert.\nDazu kommen eins, zwei und fünf.\nDie Teilermenge von hundert ist also: eins, zwei, vier, fünf, zehn, zwanzig, fünfundzwanzig, fünfzig, hundert.\nBei sechsunddreißig genauso. Zwei mal zwei mal drei mal drei.\nDie Teiler sind eins, zwei, drei, vier, sechs, neun, zwölf, achtzehn und sechsunddreißig.\nTipp: Teiler kommen immer paarweise. Vier mal neun ist sechsunddreißig. So vergisst du keinen."},
 {"titel": "Folge 4 · ggT", "text": "Zwei Zahlen können gemeinsame Teiler haben.\nVierundzwanzig und sechzehn haben eins, zwei, vier und acht gemeinsam.\nDer größte davon ist acht. Das ist der ggT. Der größte gemeinsame Teiler.\nMit der PFZ geht es schneller. Du zerlegst beide Zahlen.\nDann kreist du ein, was in beiden vorkommt. Und das multiplizierst du.\nBei sechshundert und vierhundertzwanzig sind das zwei, zwei, drei und fünf. Also sechzig.\nHaben zwei Zahlen gar nichts gemeinsam, ist der ggT eins. Dann heißen sie teilerfremd.\nWie hundertfünf und zweihundertsechsundachtzig.\nJetzt die Textaufgabe. Zweiundfünfzig Erwachsene und neununddreißig Kinder sollen in gleiche Gruppen.\nDer ggT ist dreizehn. Also dreizehn Gruppen. Mit je vier Erwachsenen und drei Kindern.\nMerke: Aufteilen und möglichst groß. Das ist fast immer ein ggT."},
 {"titel": "Folge 5 · Vielfache", "text": "Jetzt drehen wir es um. Vielfache!\nDie Vielfachenmenge ist einfach die Einmaleins-Reihe.\nAchtzehn, sechsunddreißig, vierundfünfzig, zweiundsiebzig und so weiter.\nSie hört nie auf. Darum schreibst du am Ende drei Punkte.\nZwei Zahlen haben gemeinsame Vielfache.\nDreißig und vierundzwanzig treffen sich bei hundertzwanzig, zweihundertvierzig, dreihundertsechzig.\nEin Trick aus deinem Heft: a mal b ist sicher ein gemeinsames Vielfaches.\nAcht mal zwölf ist sechsundneunzig. Das passt in beide Reihen.\nAber Achtung, Falle! Es muss nicht das kleinste sein."},
 {"titel": "Folge 6 · kgV", "text": "Meistens interessiert uns das kleinste gemeinsame Vielfache. Das kgV.\nTimo hat jeden dritten Tag Training. Sein Freund jeden vierten.\nHeute ist Mittwoch, und beide trainieren. Wann wieder?\nDas kgV von drei und vier ist zwölf. Also in zwölf Tagen. Am Montag nächste Woche.\nMit der PFZ: Du nimmst alle Faktoren der ersten Zahl.\nVon der zweiten Zahl nimmst du nur, was noch fehlt.\nSiebzig ist zwei mal fünf mal sieben. Zweiundvierzig ist zwei mal drei mal sieben.\nEs fehlt nur die drei. Also zwei mal fünf mal sieben mal drei. Zweihundertzehn.\nAchtung bei dreißig, vierundzwanzig und achtzehn! Im Heft steht tausendachtzig.\nRichtig ist dreihundertsechzig. Da fehlt nur noch ein Dreier, keine Neun.\nMerke: Wann wieder gleichzeitig? Das ist ein kgV."},
 {"titel": "Folge 7 · Brüche addieren", "text": "Jetzt wieder Brüche. Gleicher Nenner, das ist leicht.\nDu addierst nur die Zähler. Der Nenner bleibt gleich.\nVier Fünfzehntel plus sechs Fünfzehntel. Das sind zehn Fünfzehntel.\nFünf Zwölftel plus zwei Zwölftel. Sieben Zwölftel.\nWarum bleibt der Nenner? Er sagt nur, wie groß die Stücke sind.\nDu legst Stücke derselben Größe zusammen. Die Größe ändert sich nicht.\nBeim Minus genauso. Nur die Zähler abziehen.\nAchtung, Falle! Nie die Nenner addieren.\nUnd am Ende schauen: Kann ich kürzen? Zehn Fünfzehntel sind zwei Drittel."},
 {"titel": "Folge 8 · Gemischte Zahlen addieren", "text": "Zum Schluss gemischte Zahlen.\nDu rechnest Ganze und Brüche getrennt.\nEin fünf Zwölftel plus ein ein Zwölftel. Ganze: zwei. Brüche: sechs Zwölftel.\nZwei sechs Zwölftel. Gekürzt zwei ein Halb.\nJetzt die Falle. Dreizehn sechs Siebtel plus vier zwei Siebtel.\nGanze: siebzehn. Brüche: acht Siebtel.\nAcht Siebtel ist mehr als ein Ganzes! Also ein ein Siebtel.\nDas Ergebnis ist achtzehn ein Siebtel.\nDenk daran: Der Bruchteil muss am Ende kleiner als eins sein. Und gekürzt.\nKurz zusammengefasst: Primzahlen, PFZ, Teiler, ggT, Vielfache, kgV und Brüche addieren.\nÜbe jeden Bereich mit seinem Play-Knopf. Dann den Test zu jedem Bereich. Und am Schluss den Probetest. Du schaffst das!"},
]

paket = {
    "paket": "valentin-mathe-heft",
    "kapitel": "Schulheft: Primzahlen, ggT, kgV, Brüche addieren",
    "datum": "2026-12-11",
    "quelle": "Mathe-Schulheft 4.11.–2.12.2026 (21 Fotos): Primzahlen, PFZ, Teilermenge, ggT, Vielfache, kgV, Addition/Subtraktion von Brüchen und gemischten Zahlen",
    "teststoff": {"titel": "Schulheft: Primzahlen bis Brüche addieren", "quelle": "Mathe-Schulheft 4.11.–2.12.2026 (keine Stoffabgrenzung der Schularbeit)", "punkte": PUNKTE, "markiert": []},
    "bereichstests": [{"titel": f"Test: {k}", "stoff": [i], "n": 10} for i, k in enumerate(KURZ)],
    "fragen": fragen,
    "test": {"titel": "Probetest Schulheft (Primzahlen bis Brüche addieren)", "fragen": grundstock(2)},
    "wissen": WISSEN,
    "podcast": {"titel": "Schulheft-Podcast: Primzahlen bis Brüche", "kurz": "Acht kurze Folgen zu deinem Mathe-Heft.", "kapitel": POD},
}
with open(os.path.join(MAT, "valentin-mathe-heft.json"), "w", encoding="utf-8") as f:
    json.dump(paket, f, ensure_ascii=False, indent=1)
from collections import Counter
print("Heft-Paket je Bereich:", sorted(Counter(q["stoff"] for q in fragen).items()), "gesamt", len(fragen))

# ======================================================================= Ergänzung Bruchzahlen-Paket (valentin-mx4stmq7)
BP = os.path.join(MAT, "valentin-mx4stmq7.json")
bp = json.load(open(BP, encoding="utf-8"))
bp["fragen"] = [q for q in bp["fragen"] if not q.get("heft")]
alt = {q["frage"] for q in bp["fragen"]}
neu = []
def addb(q, stoff):
    if q["frage"] in alt: return
    alt.add(q["frage"]); q.update(stoff=stoff, sprache=SD, heft=True); neu.append(q)
def EB(frage, antwort, erkl, art, stoff, zahl=False):
    q = {"typ": "eingabe", "art": art, "frage": frage, "antwort": antwort if isinstance(antwort, list) else [antwort], "erklaerung": erkl}
    if zahl: q["zahl"] = True
    addb(q, stoff)
def AB(frage, optionen, antwort, erkl, art, stoff):
    optionen = list(dict.fromkeys(optionen)); assert antwort in optionen; R.shuffle(optionen)
    addb({"typ": "auswahl", "art": art, "frage": frage, "optionen": optionen, "antwort": antwort, "erklaerung": erkl}, stoff)
HB = "Schulheft „Bruchzahlen“"
# gemischte Zahlen (stoff 3): durch Division mit Rest
for z, n in [(11, 6), (7, 3), (9, 2), (37, 31), (49, 20), (7, 6), (15, 12), (10, 6), (13, 4), (23, 5), (29, 8), (17, 3), (41, 9), (26, 7), (19, 2), (33, 10), (47, 6), (55, 12), (61, 11), (38, 5)]:
    EB(f"Verwandle {z}/{n} in eine gemischte Zahl (Zähler durch Nenner dividieren).", gem_var(z // n, z % n, n), f"{z} : {n} = {z // n} Rest {z % n} → {gem(z // n, z % n, n)}. {HB}: „Man muss den Zähler durch den Nenner dividieren.“", "Division mit Rest", 3)
for g, z, n in [(1, 5, 11), (2, 4, 7), (3, 2, 5), (1, 2, 3), (1, 3, 4), (4, 1, 6), (2, 5, 9), (5, 3, 8), (3, 7, 10), (6, 2, 3)]:
    EB(f"Verwandle {gem(g, z, n)} in einen unechten Bruch.", bruch_var(g * n + z, n), f"{g} · {n} + {z} = {g * n + z} → {br(g * n + z, n)}. {HB}: Man muss das Ganze in Zähler des Nenners umwandeln.", "In unechten Bruch", 3)
AB("Im Heft steht 6/4 = 1 2/6. Was ist richtig?", ["6/4 = 1 2/4", "6/4 = 1 2/6", "6/4 = 2 1/4", "6/4 = 1 4/6"], "6/4 = 1 2/4", "6 : 4 = 1 Rest 2 → 1 2/4 (der Nenner bleibt 4). Im Heft hat sich ein Schreibfehler eingeschlichen.", "Fehler finden", 3)
# Vergleichen (stoff 4)
for zs, ns, txt in [((2, 2, 2, 2), (10, 8, 6, 3), "gleicher Zähler"), ((3, 3, 3, 3), (15, 9, 4, 2), "gleicher Zähler"), ((1, 3, 4, 7), (8, 8, 8, 8), "gleicher Nenner"), ((1, 2, 4, 5), (6, 6, 6, 6), "gleicher Nenner"),
                    ((5, 5, 5, 5), (12, 9, 7, 3), "gleicher Zähler"), ((2, 5, 7, 9), (11, 11, 11, 11), "gleicher Nenner"), ((4, 4, 4, 4), (13, 9, 5, 3), "gleicher Zähler"), ((1, 3, 6, 8), (10, 10, 10, 10), "gleicher Nenner")]:
    fr = [br(z, n) for z, n in zip(zs, ns)]
    mix = fr[:]; R.shuffle(mix)
    AB(f"Ordne der Größe nach (kleinster zuerst): {', '.join(mix)}", [" < ".join(fr), " < ".join(fr[::-1]), " < ".join([fr[1], fr[0], fr[3], fr[2]])], " < ".join(fr),
       f"{txt.capitalize()}: " + ("Der Bruch mit dem größeren Nenner ist kleiner – das Ganze ist in mehr Teile geteilt." if txt == "gleicher Zähler" else "Der Bruch mit dem kleineren Zähler ist kleiner.") + f" {HB}, „Das Vergleichen von Bruchzahlen“.", "Ordnen", 4)
for a, b in [((3, 7), (3, 5)), ((5, 9), (5, 6)), ((2, 11), (2, 13)), ((7, 12), (5, 12)), ((4, 9), (7, 9)), ((6, 15), (6, 10))]:
    x, y = br(*a), br(*b); gr = x if a[0] / a[1] > b[0] / b[1] else y
    AB(f"Welcher Bruch ist größer: {x} oder {y}?", [x, y], gr, f"{HB}: gleicher Zähler → kleinerer Nenner ist größer; gleicher Nenner → größerer Zähler ist größer.", "Vergleichen", 4)
# Erweitern (stoff 5)
for z, n, k in [(5, 7, 3), (2, 6, 3), (7, 10, 3), (9, 8, 3), (3, 9, 5), (5, 8, 5), (2, 4, 5), (4, 7, 5), (8, 2, 2), (5, 3, 3), (6, 13, 3), (3, 4, 4), (7, 6, 6), (2, 9, 9), (5, 7, 11), (4, 12, 10), (3, 8, 4), (2, 3, 6), (4, 5, 3), (7, 9, 5), (1, 6, 5), (5, 11, 3)]:
    EB(f"Erweitere {br(z, n)} mit {k}.", bruch_var(z * k, n * k), f"Zähler und Nenner mal {k}: {br(z, n)} = {br(z * k, n * k)}. {HB} „Erweitern von Brüchen“ (Erweiterungszahl {k}).", "Erweitern mit …", 5)
for z, n, ziel in [(3, 2, 12), (4, 6, 12), (9, 3, 12), (7, 4, 12), (5, 6, 12), (1, 3, 12), (4, 20, 100), (8, 50, 100), (3, 4, 100), (6, 25, 100), (7, 20, 100), (1, 2, 100), (9, 10, 100), (3, 5, 100), (11, 25, 100), (1, 4, 12)]:
    EB(f"Erweitere {br(z, n)} auf {'Zwölftel' if ziel == 12 else 'Hundertstel'}. Wie heißt der neue Zähler?", str(z * ziel // n), f"{ziel} : {n} = {ziel // n} → Erweiterungszahl {ziel // n}: {br(z, n)} = {br(z * ziel // n, ziel)}. ({HB}: „auf Zwölftel“, „auf Hundertstel“.)", "Erweitern auf …", 5, True)
AB("Was passiert mit dem Wert eines Bruchs beim Erweitern?", ["Er bleibt gleich.", "Er wird größer.", "Er wird kleiner.", "Er verdoppelt sich."], "Er bleibt gleich.", f"{HB}: Der Wert des Bruches bleibt beim Erweitern gleich! Nur die Einteilung des Ganzen wird verfeinert.", "Erweitern", 5)
AB("Welche Zahl darf die Erweiterungszahl NICHT sein?", ["0", "1", "2", "10"], "0", f"{HB}: Zähler und Nenner werden mit derselben Zahl, die nicht 0 sein darf, multipliziert.", "Erweitern", 5)
# Kürzen (stoff 6)
for z, n, k in [(6, 9, 3), (9, 15, 3), (21, 30, 3), (33, 39, 3), (5, 15, 5), (25, 30, 5), (35, 45, 5), (50, 55, 5), (81, 90, 9), (4, 16, 4), (9, 24, 3), (4, 8, 2), (12, 27, 3), (15, 40, 5), (18, 33, 3), (20, 35, 5)]:
    EB(f"Kürze {br(z, n)} mit {k}.", bruch_var(z // k, n // k), f"Zähler und Nenner durch {k}: {br(z, n)} = {br(z // k, n // k)}. {HB} „Kürzen von Brüchen“ (Kürzungszahl {k}).", "Kürzen mit …", 6)
for z, n in [(10, 12), (25, 30), (6, 18), (21, 28), (48, 50), (9, 45), (15, 60), (180, 1000), (8, 12), (14, 35), (16, 24), (12, 30)]:
    g = gcd(z, n)
    EB(f"Kürze {br(z, n)} so weit wie möglich.", bruch_var(z // g, n // g), f"Größte Kürzungszahl = {g}: {br(z, n)} = {br(z // g, n // g)}." + (" (Im Heft steht 6/18 = 2/6 – man kann aber noch weiter kürzen.)" if (z, n) == (6, 18) else "") + f" {HB}, Übungen f).", "Vollständig kürzen", 6)
AB("Was passiert beim Kürzen mit der Einteilung des Ganzen?", ["Sie wird gröber.", "Sie wird feiner.", "Sie bleibt genau gleich.", "Das Ganze wird kleiner."], "Sie wird gröber.", f"{HB}: Im Gegensatz zum Erweitern wird hier die Einteilung des Ganzen gröber. Der Wert bleibt gleich!", "Kürzen", 6)
bp["fragen"] += neu
with open(BP, "w", encoding="utf-8") as f:
    json.dump(bp, f, ensure_ascii=False, indent=1)
print("Bruchzahlen-Paket: +", len(neu), "Heft-Fragen, gesamt", len(bp["fragen"]))
