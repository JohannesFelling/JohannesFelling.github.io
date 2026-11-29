#!/usr/bin/env python3
"""Valentin Englisch: „Übungsblätter für Schularbeit“ (Schularbeit 1.12.2026).
Quelle: 29 Fotos vom 29.11.2026 (Comparison of adjectives + Asking the way), Antworten NUR aus den Lösungsblättern
(Grammar-Lösungen Ex. 1–8, Klett Lösungen Übungsblatt 10, Lernwolf Musterlösung, levrai Lösung 1+2,
Perfect English Grammar / worksheets AD002 KEY). Liveworksheets-Karte hat kein Lösungsblatt: nur Punkte,
die eindeutig auf der Karte stehen und bei denen Valentins Antwort passt.
Baut valentin-en-uebung und hängt die Karten-Fragen zusätzlich an valentin-en-wege an
(darum NACH valentin_englisch_u4u5.py laufen lassen). Danach fragen_bauen.py."""
import json, os, random, re

HIER = os.path.dirname(os.path.abspath(__file__))
ZIEL = os.path.join(HIER, "material", "valentin", "englisch")
R = random.Random(11)
EN = "en-GB"
TERMIN = "2026-12-01"
F = []

def frage(st, **q):
    q.setdefault("sprache", EN)
    F.append(dict(q, stoff=st))

def offen(st, fr, kern, mindest, muster, art="Writing"):
    F.append(dict(typ="offen", art=art, frage=fr + "\n(Schreib auf Englisch.)", kern=[{"t": t, "w": w} for t, w in kern],
                  mindest=mindest, muster=muster, antwort=muster, erklaerung="", stoff=st, sprache=EN))

def varianten(*a):
    out = []
    for x in a:
        for y in (x, x.replace("’", "'"), x.replace("'", "’")):
            if y not in out: out.append(y)
    return out

def mit_the(form):
    """Superlativ: mit und ohne 'the' gelten lassen."""
    f = form[4:] if form.startswith("the ") else form
    return varianten("the " + f, f)

def luecke(st, art, satz, antw, opts=None, erkl=""):
    """satz mit ___ ; antw = Liste gültiger Antworten; opts → Auswahl, sonst Eingabe."""
    voll = erkl or satz.replace("___", antw[0])
    if opts:
        o = list(dict.fromkeys([antw[0]] + [x for x in opts if x not in antw]))[:4]
        frage(st, typ="auswahl", art=art, frage=f"Was passt in die Lücke?\n„{satz.replace('___', '_____')}“", optionen=o, antwort=antw[0], erklaerung=voll)
    else:
        frage(st, typ="eingabe", art=art, frage=f"Schreib die richtige Form in die Lücke:\n„{satz.replace('___', '_____')}“", antwort=varianten(*antw), erklaerung=voll)

def falsche(pos, komp, sup):
    """Ablenker: typische Fehler beim Steigern."""
    s = sup[4:] if sup.startswith("the ") else sup
    c = [pos, komp, s, "the " + s]
    if komp.startswith("more "):
        c += [pos + "er", pos + "est"]
    else:
        c += ["more " + komp, "more " + pos, "most " + pos]
    return c

PUNKTE = [
    "Grammar-Blatt: Regeln zur Steigerung (Gebrauch, Bildung, unregelmäßige Adjektive)",
    "Grammar Exercise 1: Steigerungstabelle (36 Adjektive)",
    "Grammar Exercise 2: Peter-Text – Adjektive finden und steigern",
    "Grammar Exercise 3–6: Tiere vergleichen, Superlative, positive – comparative – superlative",
    "Grammar Exercise 7: Übersetzen (Deutsch → Englisch)",
    "Grammar Exercise 8: Lückentext (cold, good, cheap, big, clean …)",
    "Perfect English Grammar Ex. 1 + worksheets B1 AD002 (Comparison of Adjectives)",
    "Klett Übungsblatt 10: Comparison of adjectives (Übung 1–4)",
    "Lernwolf + levrai Arbeitsblatt 1 & 2: Steigern und Vergleichen",
    "Asking for and giving directions: Stadtplan (Liveworksheets) + Prompt Cards A/B",
]

# ---------------- 0: Regeln ----------------
REG = [
    ("John is as tall as Bill.", "so groß wie", "Gleich → as … as"),
    ("John is taller than Bill.", "größer als", "Komparativ + than"),
    ("John is the tallest boy in his class.", "der größte", "Superlativ mit the"),
]
for s, de, e in REG:
    frage(0, typ="auswahl", art="Grammar · Gebrauch", frage=f"Was bedeutet der markierte Teil?\n„{s}“", optionen=[de, "so groß wie", "größer als", "der größte"] if de != "so groß wie" else [de, "größer als", "der größte", "am kleinsten"],
          antwort=de, erklaerung=f"{s} – {e}.", sprache="de-AT")
    F[-1]["optionen"] = list(dict.fromkeys(F[-1]["optionen"]))
REGEL_MC = [
    ("Wie steigert man einsilbige Adjektive wie „tall“?", "mit -er / -est", ["mit more / most", "gar nicht", "mit -ier / -iest"], "tall – taller – the tallest"),
    ("Wie steigert man mehrsilbige Adjektive wie „dangerous“?", "mit more / most", ["mit -er / -est", "mit -ier / -iest", "mit as / as"], "dangerous – more dangerous – the most dangerous"),
    ("Was passiert bei „big“?", "der Endkonsonant wird verdoppelt: bigger, biggest", ["more big, most big", "biger, bigest", "bigier, bigiest"], "Kurzer, betonter Vokal + ein Konsonant → Verdopplung."),
    ("Was passiert bei zweisilbigen Adjektiven auf -y wie „pretty“?", "y wird zu i: prettier, prettiest", ["more pretty, most pretty", "prettyer, prettyest", "prettier, most pretty"], "pretty – prettier – prettiest; happy – happier – happiest"),
    ("Was passiert beim stummen -e wie bei „nice“?", "das -e entfällt: nicer, nicest", ["niceer, niceest", "more nice, most nice", "nicier, niciest"], "Lernwolf Regel 1: stummes -e entfällt."),
    ("Mit welchem Wort vergleichst du beim Komparativ?", "than", ["as", "then", "that"], "taller than = größer als"),
    ("Welche Form folgt auf „than“, wenn nur ein Pronomen kommt?", "Objektform: me, you, him, her, us, them", ["Subjektform: I, he, she, we", "gar keine", "mein, dein, sein"], "Lernwolf Regel 5: He is taller than me."),
    ("Wie sagst du „so … wie“ auf Englisch?", "as … as", ["so … as", "as … than", "than … as"], "John is as tall as Bill."),
]
for fr, a, f, e in REGEL_MC:
    frage(0, typ="auswahl", art="Grammar · Bildung", frage=fr, optionen=[a] + f, antwort=a, erklaerung=e, sprache="de-AT")
IRREG = [("good", "gut", "better", "best"), ("bad", "schlecht", "worse", "worst"), ("many / much", "viel", "more", "most"),
         ("little", "wenig", "less", "least"), ("little", "klein", "smaller", "smallest")]
for p, de, k, s in IRREG:
    frage(0, typ="eingabe", art="Grammar · unregelmäßig", frage=f"Unregelmäßig: {p} ({de}) – ? – {s}\nWie heißt der Komparativ?", antwort=[k], erklaerung=f"{p} ({de}) – {k} – {s}")
    frage(0, typ="eingabe", art="Grammar · unregelmäßig", frage=f"Unregelmäßig: {p} ({de}) – {k} – ?\nWie heißt der Superlativ?", antwort=mit_the(s), erklaerung=f"{p} ({de}) – {k} – {s}")

# ---------------- 1: Exercise 1 Tabelle (Lösungen) ----------------
EX1 = [("small", "smaller", "the smallest"), ("beautiful", "more beautiful", "the most beautiful"), ("dark", "darker", "the darkest"),
       ("handsome", "more handsome", "the most handsome"), ("healthy", "healthier", "the healthiest"), ("careful", "more careful", "the most careful"),
       ("cool", "cooler", "the coolest"), ("interesting", "more interesting", "the most interesting"), ("fast", "faster", "the fastest"),
       ("happy", "happier", "the happiest"), ("intelligent", "more intelligent", "the most intelligent"), ("short", "shorter", "the shortest"),
       ("stupid", "more stupid", "the most stupid"), ("silly", "sillier", "the silliest"), ("fit", "fitter", "the fittest"),
       ("expensive", "more expensive", "the most expensive"), ("long", "longer", "the longest"), ("good", "better", "the best"),
       ("friendly", "friendlier", "the friendliest"), ("normal", "more normal", "the most normal"), ("ordinary", "more ordinary", "the most ordinary"),
       ("fascinating", "more fascinating", "the most fascinating"), ("hungry", "hungrier", "the hungriest"), ("slim", "slimmer", "the slimmest"),
       ("patient", "more patient", "the most patient"), ("inviting", "more inviting", "the most inviting"), ("easy", "easier", "the easiest"),
       ("thin", "thinner", "the thinnest"), ("boring", "more boring", "the most boring"), ("fat", "fatter", "the fattest"),
       ("bad", "worse", "the worst"), ("delicious", "more delicious", "the most delicious"), ("awesome", "more awesome", "the most awesome"),
       ("enormous", "more enormous", "the most enormous"), ("early", "earlier", "the earliest"), ("fabulous", "more fabulous", "the most fabulous")]
for i, (p, k, s) in enumerate(EX1):
    erk = f"{p} – {k} – {s}"
    if i % 2:
        frage(1, typ="eingabe", art="Exercise 1 · Komparativ", frage=f"Komparativ von „{p}“?", antwort=[k], erklaerung=erk)
        o = [s] + [x for x in falsche(p, k, s) if x not in (s, s[4:])][:3]
        frage(1, typ="auswahl", art="Exercise 1 · Superlativ", frage=f"Superlativ von „{p}“?", optionen=o, antwort=s, erklaerung=erk)
    else:
        o = [k] + [x for x in falsche(p, k, s) if x != k][:3]
        frage(1, typ="auswahl", art="Exercise 1 · Komparativ", frage=f"Komparativ von „{p}“?", optionen=o, antwort=k, erklaerung=erk)
        frage(1, typ="eingabe", art="Exercise 1 · Superlativ", frage=f"Superlativ von „{p}“? (mit the)", antwort=mit_the(s), erklaerung=erk)

# ---------------- 2: Exercise 2 Peter-Text ----------------
PETER = ("Peter is my best friend. He is the smartest boy in my class, so he gets excellent marks in all subjects. However, he is really bad at sports. "
         "He is a terrible football player. When we run in PE, he is always the slowest. Peter has a nice girlfriend, Jenny. "
         "She is the prettiest girl at our school, and she is also cooler than the other girls.")
EX2 = [("good", "better", "best", "best"), ("smart", "smarter", "smartest", "smartest"), ("excellent", "more excellent", "most excellent", "excellent"),
       ("bad", "worse", "worst", "bad"), ("terrible", "more terrible", "most terrible", "terrible"), ("slow", "slower", "slowest", "slowest"),
       ("nice", "nicer", "nicest", "nice"), ("pretty", "prettier", "prettiest", "prettiest"), ("cool", "cooler", "coolest", "cooler")]
for p, k, s, im_text in EX2:
    if im_text != p:
        frage(2, typ="eingabe", art="Exercise 2 · Grundform", frage=f"Im Peter-Text steht „{im_text}“. Wie heißt die Grundform?", antwort=[p], erklaerung=f"{p} – {k} – {s}")
    w = [x for x in ("k", "s") if (k if x == "k" else s) != im_text]
    for x in w:
        form = k if x == "k" else s
        name = "Komparativ" if x == "k" else "Superlativ"
        frage(2, typ="eingabe", art=f"Exercise 2 · {name}", frage=f"Peter-Text: Wie heißt der {name} von „{p}“?", antwort=[form] if x == "k" else mit_the(form), erklaerung=f"{p} – {k} – {s}")
frage(2, typ="auswahl", art="Exercise 2 · Text", frage=f"Lies den Text:\n„{PETER}“\nWelches Wort ist KEIN Adjektiv aus dem Text?", optionen=["football", "excellent", "terrible", "nice"], antwort="football", erklaerung="Die Adjektive: best, smartest, excellent, bad, terrible, slowest, nice, prettiest, cooler.")
frage(2, typ="auswahl", art="Exercise 2 · Text", frage=f"„{PETER}“\nWie wird Peter beim Laufen im Turnunterricht beschrieben?", optionen=["the slowest", "the fastest", "slower than Jenny", "excellent"], antwort="the slowest", erklaerung="When we run in PE, he is always the slowest.")
frage(2, typ="auswahl", art="Exercise 2 · Text", frage=f"„{PETER}“\nWie ist Jenny im Vergleich zu den anderen Mädchen?", optionen=["cooler", "the slowest", "more terrible", "smarter"], antwort="cooler", erklaerung="She is also cooler than the other girls.")

# ---------------- 3: Exercise 3–6 ----------------
EX3 = [("Elephants are ___ than zebras.", "bigger"), ("Lions are ___ than horses.", "more dangerous"), ("Horses are ___ than cows.", "faster"),
       ("Mice are ___ than cats.", "smaller"), ("Monkeys are ___ than cats.", "more intelligent")]
BANK3 = ["bigger", "more dangerous", "faster", "smaller", "more intelligent"]
for i, (s, a) in enumerate(EX3):
    if i % 2: luecke(3, "Exercise 3a · Comparative", "Word bank: big – dangerous – fast – small – intelligent\n" + s, [a])
    else: luecke(3, "Exercise 3a · Comparative", "big – dangerous – fast – small – intelligent\n" + s, [a], opts=[x for x in BANK3 if x != a])
EX4 = [("Whales are ___ animals in the world.", "the biggest"), ("Cheetahs (Geparden) are ___ animals.", "the fastest"),
       ("Monkeys, dolphins and parrots are some of ___ animals in the world.", "the most intelligent"), ("Bears and wolves are ___ animals in Europe.", "the most dangerous"),
       ("In my opinion, peacocks (Pfauen) are ___ birds.", "the most beautiful"), ("Chickens are ___ farm animals.", "the most important")]
BANK4 = [x for _, x in EX4]
for i, (s, a) in enumerate(EX4):
    if i % 2: luecke(3, "Exercise 4a · Superlative", "Word bank: big – important – fast – intelligent – beautiful – dangerous\n" + s, mit_the(a))
    else: luecke(3, "Exercise 4a · Superlative", "big – important – fast – intelligent – beautiful – dangerous\n" + s, [a], opts=[x for x in BANK4 if x != a])
EX5 = [("intelligent", "Nick is an ___ boy, but Ken is even more intelligent than him. Marcus is the most intelligent boy in their class.", "intelligent"),
       ("intelligent", "Nick is an intelligent boy, but Ken is even ___ than him. Marcus is the most intelligent boy in their class.", "more intelligent"),
       ("intelligent", "Nick is an intelligent boy, but Ken is even more intelligent than him. Marcus is ___ boy in their class.", "the most intelligent"),
       ("small", "Susan is a very ___ girl, but her little sister Sarah is even smaller than her.", "small"),
       ("small", "Susan is a very small girl, but her little sister Sarah is even ___ than her.", "smaller"),
       ("small", "And their cousin Sandy is ___ girl in the family.", "the smallest"),
       ("tidy", "My room is always very ___, but my brother's room is even tidier than mine.", "tidy"),
       ("tidy", "My room is always very tidy, but my brother's room is even ___ than mine.", "tidier"),
       ("tidy", "My mum's room is ___ room in our house.", "the tidiest")]
for i, (adj, s, a) in enumerate(EX5):
    full = {"intelligent": ("intelligent", "more intelligent", "the most intelligent"), "small": ("small", "smaller", "the smallest"), "tidy": ("tidy", "tidier", "the tidiest")}[adj]
    if i % 3 == 1: luecke(3, "Exercise 5 · positive – comparative – superlative", f"({adj}) {s}", [a], opts=[x for x in full if x != a] + falsche(*full))
    else: luecke(3, "Exercise 5 · positive – comparative – superlative", f"({adj}) {s}", mit_the(a) if a.startswith("the ") else [a])
EX6 = [("boring subject: Geography – Math – English", "boring", "Geography is a boring subject. Math is even more boring. And English is the most boring subject."),
       ("nice teacher: Miss Hunt – Mr. Miller – Mr. Parker", "nice", "Miss Hunt is nice, but Mr Miller is nicer. Mr. Parker is the nicest teacher at our school."),
       ("healthy food: bananas – apples – carrots", "healthy", "Bananas are healthy. Apples are healthier. Carrots are the healthiest."),
       ("interesting sport: basketball – rugby – football", "interesting", "Basketball is interesting. Rugby is more interesting. Football is the most interesting sport."),
       ("good actor: Brad Pitt – Angelina Jolie – Johnny Depp", "good", "Brad Pitt is a good actor, but Angelina Jolie is better, and Johnny Depp is the best.")]
FORMEN6 = {"boring": ("boring", "more boring", "most boring"), "nice": ("nice", "nicer", "nicest"), "healthy": ("healthy", "healthier", "healthiest"),
           "interesting": ("interesting", "more interesting", "most interesting"), "good": ("good", "better", "best")}
for stw, adj, muster in EX6:
    p, k, s = FORMEN6[adj]
    offen(3, f"Exercise 6: Write full sentences like in the example.\nBeispiel: tall man: Michael – Andrew – Steve → „Michael is a tall man, but Andrew is taller than him. Steve is the tallest.“\nJetzt du: {stw}",
          [(f"Grundform „{p}“", [rf"\b{p}\b"]), (f"Komparativ „{k}“", [re.escape(k)]), (f"Superlativ „the {s}“", [r"the " + re.escape(s)])], 3, muster)

# ---------------- 4: Exercise 7 Übersetzen ----------------
EX7 = [("Meine Tante ist größer als mein Onkel.", "My aunt is taller than my uncle.", "My aunt is ___ than my uncle.", "taller", ["higher", "more tall", "tallest"]),
       ("Hunde sind intelligenter als Kühe.", "Dogs are more intelligent than cows.", "Dogs are ___ than cows.", "more intelligent", ["intelligenter", "most intelligent", "more intelligenter"]),
       ("Herr Smith ist der netteste Lehrer an unserer Schule.", "Mr Smith is the nicest teacher at our school.", "Mr Smith is ___ teacher at our school.", "the nicest", ["the most nice", "the nicer", "nicest"]),
       ("Jane ist die intelligenteste Schülerin in meiner Klasse.", "Jane is the most intelligent pupil in my class.", "Jane is ___ pupil in my class.", "the most intelligent", ["the intelligentest", "the more intelligent", "most intelligent"]),
       ("Tom ist kleiner als sein Bruder.", "Tom is smaller than his brother.", "Tom is ___ than his brother.", "smaller", ["more small", "littler", "smallest"]),
       ("Ich bin so groß wie du.", "I'm as tall as you.", "I'm ___ you.", "as tall as", ["so tall as", "taller as", "as tall than"]),
       ("Er ist der beste Spieler im Team.", "He is the best player in the team.", "He is ___ player in the team.", "the best", ["the goodest", "the better", "the most good"]),
       ("Deine Erkältung (cold) ist schlimmer als gestern.", "Your cold is worse than yesterday.", "Your cold is ___ than yesterday.", "worse", ["badder", "more bad", "worst"]),
       ("Caroline ist das schönste Mädchen in der Stadt.", "Caroline is the prettiest girl in town.", "Caroline is ___ girl in town.", "the prettiest", ["the most pretty", "the prettyest", "the prettier"]),
       ("Er ist dümmer als ich.", "He is more stupid (dumber) than me.", "He is ___ than me.", "more stupid", ["stupider as", "most stupid", "more stupider"]),
       ("Unser Auto ist langsamer als Peters Auto.", "Our car is slower than Pete's (car).", "Our car is ___ than Pete's car.", "slower", ["more slow", "slowest", "slowlier"]),
       ("Das ist die heißeste Suppe, die ich je gegessen habe.", "This is the hottest soup I've ever eaten.", "This is ___ soup I've ever eaten.", "the hottest", ["the hotest", "the most hot", "the hotter"]),
       ("Sein letzter Film war so gut wie der erste.", "His last film was as good as the first.", "His last film was ___ the first.", "as good as", ["so good as", "as good than", "better as"])]
ALT7 = {"more stupid": ["more stupid", "dumber"], "I'm": None}
for i, (de, en, g, a, f) in enumerate(EX7):
    ant = ALT7.get(a) or ([a] + ([a[4:]] if a.startswith("the ") and False else []))
    frage(4, typ="eingabe", art="Exercise 7 · Übersetzen", frage=f"Übersetze: „{de}“\nErgänze: „{g.replace('___', '_____')}“", antwort=varianten(*ant), erklaerung=en)
    falsch = [g.replace("___", x) for x in f]
    frage(4, typ="auswahl", art="Exercise 7 · Übersetzen", frage=f"Welche Übersetzung ist richtig?\n„{de}“", optionen=[g.replace("___", a)] + falsch, antwort=g.replace("___", a), erklaerung=en)

# ---------------- 5: Exercise 8 Lückentext ----------------
EX8 = [("cold", "This summer was a lot ___ than the last one.", "colder"), ("warm", "I hope the next summer will be ___ than this one!", "warmer"),
       ("good", "This is the ___ chocolate cake I've ever tried.", "best"), ("old", "Yes, of course. I found it in this ___ cookbook.", "old"),
       ("cheap", "Let's buy this watch. It is ___ than the others.", "cheaper"), ("nice", "Yes, it is, but the others look much ___.", "nicer"),
       ("expensive", "And this one is not much ___ than that one; it only costs 5 dollars more.", "more expensive"),
       ("small", "There were three dogs in our garden. One was very ___.", "small"), ("big", "The other one was a little ___ than the first one.", "bigger"),
       ("big", "The last one was as ___ as the second dog.", "big"), ("clean", "We have cleaned the whole house. The kitchen is now as ___ as the bathroom.", "clean"),
       ("clean", "But the living room is a bit ___ than my brother's room because he is so untidy.", "cleaner"), ("clean", "My room is the ___ of all!", "cleanest")]
for i, (adj, s, a) in enumerate(EX8):
    if i % 2: luecke(5, "Exercise 8 · Fill in", f"({adj}) {s}", [a])
    else:
        opts = {"cold": ["colder", "coldest", "more cold"], "good": ["better", "goodest", "most good"], "cheap": ["cheapest", "more cheap", "cheap"],
                "expensive": ["expensiver", "most expensive", "expensive"], "big": ["biger", "biggest", "more big"], "clean": ["cleaner", "cleanest", "more clean"],
                "small": ["smaller", "smallest", "more small"]}[adj]
        luecke(5, "Exercise 8 · Fill in", f"({adj}) {s}", [a], opts=[x for x in opts if x != a] + [adj])

# ---------------- 6: Perfect English Grammar + AD002 ----------------
PEG = [("Dogs are ___ than rabbits.", "intelligent", "more intelligent"), ("Lucy is ___ than Ellie.", "old", "older"), ("Russia is far ___ than the UK.", "large", "larger"),
       ("My Latin class is ___ than my English class.", "boring", "more boring"), ("In the UK, the streets are generally ___ than the streets in the USA.", "narrow", "narrower"),
       ("London is ___ than Glasgow.", "busy", "busier"), ("Julie is ___ than her sister.", "quiet", "quieter"), ("Amanda is ___ than her classmates.", "ambitious", "more ambitious"),
       ("My garden is a lot ___ than this park.", "colourful", "more colourful"), ("His house is a bit ___ than a hotel.", "comfortable", "more comfortable")]
for i, (s, adj, a) in enumerate(PEG):
    if i % 2: luecke(6, "Perfect English Grammar · Comparative", f"({adj}) {s}", [a])
    else:
        o = [adj + "er" if not a.startswith("more") else "more " + adj + "er", "most " + adj, adj, "more " + adj if not a.startswith("more") else adj + "er"]
        luecke(6, "Perfect English Grammar · Comparative", f"({adj}) {s}", [a], opts=o)
AD = [("The Nile is one of ___ rivers in the world.", "long", ["the longest"]), ("This is ___ book I have ever read.", "interesting", ["the most interesting"]),
      ("A spider is sometimes ___ than a large snake.", "frightening", ["more frightening"]), ("Mr Harper is ___ teacher in the whole school.", "boring", ["the most boring"]),
      ("He is even ___ than my French teacher.", "boring", ["more boring"]), ("A bike path is usually ___ than the lane of a road.", "narrow", ["narrower"]),
      ("People say women are ___ than men.", "polite", ["more polite", "politer"]), ("A computer is much ___ than a pocket calculator.", "expensive", ["more expensive"]),
      ("My sister is not ___ her mother.", "tall", ["as tall as"]), ("Snowboarding is ___ than skiing.", "exciting", ["more exciting"]),
      ("Children usually have ___ money to spend than teenagers.", "little", ["less"]), ("July and August are normally ___ months of the year.", "hot", ["the hottest"]),
      ("Paul is ___ runner in our class.", "slow", ["the slowest"]), ("Nobody is ___ than he is.", "slow", ["slower"]),
      ("In this test she has made ___ mistakes than in the last one.", "few", ["fewer"]), ("Sandra is ___ girl I know.", "clever", ["the cleverest", "the most clever"]),
      ("The film I watched yesterday was ___ than the one on Saturday.", "interesting", ["more interesting"]), ("Peter is ___ player on our team.", "bad", ["the worst"]),
      ("English is not ___ German but more difficult than other languages.", "difficult", ["as difficult as"]), ("English is not as difficult as German but ___ other languages.", "difficult", ["more difficult than"]),
      ("Bill works ___ than ever.", "hard", ["harder"]), ("Mrs Simmons is ___ teacher I have ever met.", "polite", ["the most polite", "the politest"]),
      ("This chair is not ___ the one in the living room.", "comfortable", ["as comfortable as"])]
for i, (s, adj, a) in enumerate(AD):
    if i % 2 == 0:
        luecke(6, "worksheets AD002 · Comparison", f"({adj.upper()}) {s}", a)
    else:
        if a[0].startswith("the most"): o = [a[0][9:] and "the " + adj + "est", "the more " + adj, "most " + adj + "er"]
        elif a[0].startswith("the "): o = ["the most " + adj, a[0][4:].replace("est", "er"), "the " + adj]
        elif a[0].startswith("more "): o = [adj + "er", "most " + adj, "the most " + adj]
        elif a[0].startswith("as "): o = ["so " + adj + " as", "as " + adj + " than", "more " + adj + " as"]
        else: o = ["more " + adj, "most " + adj, adj]
        luecke(6, "worksheets AD002 · Comparison", f"({adj.upper()}) {s}", a, opts=o)

# ---------------- 7: Klett Übungsblatt 10 ----------------
KL1 = [("Carina • / Tina •• / Selina ••• (nice)", "Carina is nice, but Tina is nicer. Selina is the nicest of all.", ("nice", "nicer", "nicest")),
       ("Fred • / Steven •• / Thomas ••• (helpful)", "Fred is helpful, but Steven is more helpful. Thomas is the most helpful of all.", ("helpful", "more helpful", "most helpful")),
       ("The rat • / the tiger •• / the elephant ••• (big)", "The rat is big, but the tiger is bigger. The elephant is the biggest of all.", ("big", "bigger", "biggest")),
       ("soccer • / rock climbing •• / skydiving ••• (dangerous)", "Soccer is dangerous, but rock climbing is more dangerous. Skydiving is the most dangerous of all.", ("dangerous", "more dangerous", "most dangerous"))]
for stw, muster, (p, k, s) in KL1:
    offen(7, f"Klett Übung 1: Verwende die Steigerungsformen und bilde Sätze.\nBeispiel: David • / Pat •• / Simon ••• (fast) → „David is fast, but Pat is faster. Simon is the fastest of all.“\nJetzt du: {stw}",
          [(f"„{p}“", [rf"\b{p}\b"]), (f"„{k}“", [re.escape(k)]), (f"„the {s}“", [r"the " + re.escape(s)])], 3, muster)
    frage(7, typ="auswahl", art="Klett Übung 1", frage=f"Welcher Satz passt zu: {stw}?", optionen=[muster, muster.replace(k, "more " + p if not k.startswith("more") else p + "er", 1), muster.replace("the " + s, "the " + k), muster.replace(k, s, 1)],
          antwort=muster, erklaerung=muster)
    F[-1]["optionen"] = list(dict.fromkeys(F[-1]["optionen"]))
KL2 = [("pure", "purer", "purest"), ("hot", "hotter", "hottest"), ("happy", "happier", "happiest"), ("angry", "angrier", "angriest"), ("fat", "fatter", "fattest")]
for p, k, s in KL2:
    frage(7, typ="eingabe", art="Klett Übung 2 · Schreibweise", frage=f"Achte auf die Schreibweise! 1. Steigerung von „{p}“?", antwort=[k], erklaerung=f"{p} – {k} – {s}")
    frage(7, typ="eingabe", art="Klett Übung 2 · Schreibweise", frage=f"Achte auf die Schreibweise! 2. Steigerung von „{p}“?", antwort=mit_the(s), erklaerung=f"{p} – {k} – {s}")
KL3 = [("The green sweater •• / the blue sweater • (nice)", "The green sweater is nicer than the blue sweater.", ["The green sweater is as nice as the blue sweater.", "The green sweater isn't as nice as the blue sweater.", "The green sweater is nicest than the blue sweater."]),
       ("The book •• / the CD • (heavy)", "The book is heavier than the CD.", ["The book is as heavy as the CD.", "The book is more heavy than the CD.", "The book isn't as heavy as the CD."]),
       ("The mouse • / the elephant •• (intelligent)", "The mouse isn't as intelligent as the elephant.", ["The mouse is as intelligent as the elephant.", "The mouse is more intelligent than the elephant.", "The mouse is intelligenter than the elephant."]),
       ("The girl • / the woman • (nervous)", "The girl is as nervous as the woman.", ["The girl is more nervous than the woman.", "The girl isn't as nervous as the woman.", "The girl is as nervous than the woman."]),
       ("The cake • / the pudding •• (good)", "The cake is not as good as the pudding.", ["The cake is better than the pudding.", "The cake is as good as the pudding.", "The cake is not as gooder as the pudding."])]
for stw, a, f in KL3:
    frage(7, typ="auswahl", art="Klett Übung 3 · gleich oder ungleich?", frage=f"Gleich oder ungleich? (• = Punkte)\n{stw}", optionen=[a] + f, antwort=a,
          erklaerung=a + " – Gleiche Punktzahl → as … as; weniger Punkte → not as … as; mehr Punkte → Komparativ + than.")
KL4 = [("Oh, look at that shirt. It is much nicer ___ my red one!", None, ["than"], ["then", "as", "that"]),
       ("I know ___ shop ever!", "cool", ["the coolest"], ["the cooler", "the most cool", "cooler"]),
       ("This is not as ___ the green shirt.", "expensive", ["expensive as"], ["expensive than", "more expensive as", "expensiver as"]),
       ("Mmmmh. These potatoes taste ___ the noodles. They were terrible.", "good", ["better than"], ["gooder than", "better as", "best than"]),
       ("I think this bag is as ___ the suitcase.", "practical", ["practical as"], ["practical than", "more practical as", "practicaler as"]),
       ("The striped skirt makes me look ___ than I am.", "big", ["bigger"], ["biger", "more big", "biggest"]),
       ("This is the ___ film I have seen. Just look at its title!", "interesting", ["most interesting"], ["more interesting", "interestingest", "most interested"])]
for i, (s, adj, a, f) in enumerate(KL4):
    t = f"({adj}) {s}" if adj else s
    if i % 2: luecke(7, "Klett Übung 4", t, a)
    else: luecke(7, "Klett Übung 4", t, a, opts=f)

# ---------------- 8: Lernwolf + levrai ----------------
LW = [("cheap", "cheaper", "cheapest", "Regel 1: einsilbig → -er/-est"), ("nice", "nicer", "nicest", "Regel 1: stummes -e entfällt"), ("big", "bigger", "biggest", "Regel 1: Endkonsonant verdoppelt"),
      ("happy", "happier", "happiest", "Regel 2: -y wird zu -i-"), ("busy", "busier", "busiest", "Regel 2: -y wird zu -i-"), ("easy", "easier", "easiest", "Regel 2: -y wird zu -i-"),
      ("famous", "more famous", "most famous", "Regel 3: more / most"), ("careful", "more careful", "most careful", "Regel 3: more / most"), ("difficult", "more difficult", "most difficult", "Regel 3: more / most"),
      ("good", "better", "best", "Regel 4: unregelmäßig"), ("far", "further", "furthest", "Regel 4: unregelmäßig"), ("bad", "worse", "worst", "Regel 4: unregelmäßig"),
      ("much / many", "more", "most", "Regel 4: unregelmäßig"), ("few", "fewer", "fewest", "Regel 4: unregelmäßig"), ("near", "nearer", "nearest / next", "Regel 4: unregelmäßig")]
for i, (p, k, s, r) in enumerate(LW):
    if i % 2:
        frage(8, typ="eingabe", art="Lernwolf · Comparative", frage=f"Lernwolf-Tabelle: Comparative von „{p}“?", antwort=[k], erklaerung=f"{p} – {k} – {s} ({r})")
    else:
        sup = s.split(" / ")
        frage(8, typ="eingabe", art="Lernwolf · Superlative", frage=f"Lernwolf-Tabelle: Superlative von „{p}“?", antwort=varianten(*sum([mit_the(x) for x in sup], [])), erklaerung=f"{p} – {k} – {s} ({r})")
LWM = [("exciting", "\"I think London is the ___ town in the world.\"", ["most exciting"]), ("exciting", "\"No, I think New York is ___ than London!\"", ["more exciting"]),
       ("bad", "\"Don't you think these apples are ___ than those oranges?\"", ["worse"]), ("long", "In winter the nights are ___ than in summer.", ["longer"]),
       ("famous", "Is Donald Duck ___ than Mickey Mouse?", ["more famous"]), ("good", "Buy this car! It's the ___ you can get for your money.", ["best"]),
       ("fast", "A car is fast, but a train is ___ and a plane is the fastest.", ["faster"]), ("fast", "A car is fast, but a train is faster and a plane is the ___.", ["fastest"]),
       ("nice", "\"This shirt is very nice!\" – \"No, that shirt is much ___!\"", ["nicer"]), ("difficult", "English is difficult. Many people think German is ___!", ["more difficult"]),
       ("difficult", "But Japanese is the ___ language in the world.", ["most difficult"])]
for i, (adj, s, a) in enumerate(LWM):
    if i % 2: luecke(8, "Lernwolf · Musterlösung", f"({adj}) {s}", a)
    else:
        o = {"exciting": ["excitinger", "more exciting", "most exciting", "exciting"], "long": ["more long", "longest", "long"], "good": ["better", "goodest", "most good"],
             "fast": ["faster", "fastest", "more fast"], "difficult": ["more difficult", "most difficult", "difficulter"], "bad": ["badder", "worst", "more bad"],
             "famous": ["famouser", "most famous", "more famous"], "nice": ["more nice", "nicest", "nicer"]}[adj]
        luecke(8, "Lernwolf · Musterlösung", f"({adj}) {s}", a, opts=[x for x in o if x not in a])
LV1 = [("small", "This is the ___ car in the world.", "smallest"), ("small", "Peter is ___ than Lucy.", "smaller"), ("long", "Lily's hair is ___ than Lucy's.", "longer"),
       ("long", "Sue has the ___ hair.", "longest"), ("new", "My computer is ___ than yours.", "newer"), ("new", "Pete has the ___ computer.", "newest"),
       ("old", "My dad is ___ than your dad.", "older"), ("old", "Your dad is the ___.", "oldest")]
LV2 = [("fast", "The blue car is ___ than the red one.", "faster"), ("fast", "The green car is the ___.", "fastest"), ("hard", "French is ___ than English.", "harder"),
       ("hard", "German is the ___ subject.", "hardest"), ("cool", "The blue T-shirt is ___ than the yellow one.", "cooler"), ("cool", "Red is the ___ colour.", "coolest"),
       ("cold", "Autumn is ___ than summer.", "colder"), ("cold", "Winter is the ___ season.", "coldest"), ("dark", "This blue pen is ___ than the yellow one.", "darker"),
       ("dark", "The black pen is the ___.", "darkest"), ("clever", "Jake is ___ than Ben.", "cleverer"), ("clever", "Lucy is the ___.", "cleverest"),
       ("quick", "The Tube is ___ than the bus.", "quicker"), ("quick", "The DLR is the ___.", "quickest"), ("great", "Pete's song was ___ than Ben's.", "greater"),
       ("great", "But Jake's was the ___.", "greatest")]
for i, (adj, s, a) in enumerate(LV1 + LV2):
    blatt = "levrai Arbeitsblatt 1" if i < len(LV1) else "levrai Arbeitsblatt 2"
    if i % 2 == 0: luecke(8, blatt, f"({adj}) {s}", [a])
    else:
        andere = a[:-3] + "er" if a.endswith("est") else a[:-2] + "est"
        luecke(8, blatt, f"({adj}) {s}", [a], opts=[andere, "more " + adj, "most " + adj])
for p, k, s in [("long", "longer", "longest"), ("old", "older", "oldest"), ("fast", "faster", "fastest"), ("new", "newer", "newest"), ("quick", "quicker", "quickest")]:
    frage(8, typ="auswahl", art="levrai Arbeitsblatt 2 · Tabelle", frage=f"Setze Komparativ und Superlativ ein: {p} – ? – ?", optionen=[f"{k} – {s}", f"more {p} – most {p}", f"{k} – most {p}", f"{p}er – {p}st"],
          antwort=f"{k} – {s}", erklaerung=f"{p} – {k} – {s}")
    F[-1]["optionen"] = list(dict.fromkeys(F[-1]["optionen"]))

# ---------------- 9: Karten / Asking the way ----------------
KARTE_START = len(F)
KTF = [("The post office is between the travel's agent and the police station.", "F", "Das Post Office ist neben dem Travel's agent – die Police Station liegt nicht daneben."),
       ("The music shop is between the café and the toy shop.", "T", "Auf der Karte: La Donna café – music shop – toy shop."),
       ("The Italian restaurant is opposite the bus stop.", "T", "Bus stop und Italian restaurant liegen sich an der Kensington St. gegenüber."),
       ("The Red Star hotel is on Third Avenue.", "F", "Das Hotel Red Star ist an der Fleet St. / Clark St., nicht an der Third Avenue."),
       ("The park is on Parkhill Road.", "T", "Der Park liegt an der Parkhill Rd.")]
for s, a, e in KTF:
    frage(9, typ="auswahl", art="Map · True or False", frage=f"Stadtplan „Asking for and giving directions“ (Arbeitsblatt):\n„{s}“", optionen=["True", "False"], antwort="True" if a == "T" else "False", erklaerung=e)
for s, a, o in [("The Bookstore is ___ the History Museum and the supermarket.", ["between"], ["opposite", "next to", "behind"]),
                ("The Hospital is ___ the park.", ["opposite"], ["between", "behind", "in front of"]),
                ("The swimming pool is ___ the bakery.", ["next to"], ["between", "opposite", "far from"])]:
    luecke(9, "Map · Look at the map", s, a, opts=o)
frage(9, typ="eingabe", art="Map · Which place?", frage="Stadtplan: Start beim roten Punkt (you are here).\n„Can you tell me the way to the ___?“ – „Sure! Go straight ahead and at the fire station turn left into Clark Street. Go along Clark Street and at the shopping mall turn right. Go past the bakery and the garage and then you'll see it. It's opposite the school and next to the garage.“\nWelcher Ort ist gemeint?",
      antwort=["bank", "the bank", "Bank"], erklaerung="Die Bank liegt gegenüber der School und neben der Garage.")
frage(9, typ="eingabe", art="Map · Which place?", frage="Stadtplan: Start beim roten Punkt (you are here).\n„Excuse me, is there a ___ around here?“ – „Yes, it's very close. Go straight ahead and at the fire station turn left. Go along the street, past the hotel and the parking lot and there you are. It's on your left, opposite the swimming pool.“\nWelcher Ort ist gemeint?",
      antwort=["market", "the market", "Market"], erklaerung="Der Market liegt nach Hotel und Parking Lot, gegenüber dem Swimming pool.")
luecke(9, "Map · Complete the directions", "Excuse me, where is the Hospital? – Go ___ ahead …", ["straight"], opts=["right", "past", "along"])
luecke(9, "Map · Complete the directions", "… The Hospital is ___ your left, opposite the park.", ["on"], opts=["in", "at", "to"])
luecke(9, "Map · Complete the directions", "… The Hospital is on your left, ___ the park.", ["opposite"], opts=["between", "behind", "far"])
for fr, a, o, e in [("Prompt Card B: An welcher Straße liegt das Art Café?", "Queens Road", ["York Road", "Green Street", "Bridge Road"], "ART CAFE ist an der Queens Road eingezeichnet."),
                    ("Prompt Card B: An welcher Straße liegt das Post Office?", "Green Street", ["Queens Road", "York Road", "Baker Street"], "POST OFFICE steht an der Green Street."),
                    ("Prompt Card A: An welcher Straße liegt die Bank?", "Queens Road", ["Bridge Road", "Green Street", "York Road"], "Die BANK liegt an der Queens Road."),
                    ("Prompt Card A: An welcher Straße liegt der Supermarket?", "Bridge Road", ["Queens Road", "York Road", "Green Street"], "SUPERMARKET ist an der Bridge Road."),
                    ("Prompt Card A: Nach welchen Orten fragst du deinen Partner?", "Art Café, Post Office, Tourist Information Office", ["Art Museum, Supermarket, Bank", "Cinema, Car Park, Police Station", "Station, Playground, Fountain"], "Card A: The Art Café · The Post Office · The Tourist Information Office."),
                    ("Prompt Card B: Nach welchen Orten fragst du deinen Partner?", "Art Museum, Supermarket, Bank", ["Art Café, Post Office, Tourist Information Office", "Cinema, Car Park, Police Station", "Station, Playground, Fountain"], "Card B: The Art Museum · Supermarket · The Bank.")]:
    frage(9, typ="auswahl", art="Asking the way · Prompt Cards", frage=fr, optionen=[a] + o, antwort=a, erklaerung=e, sprache="de-AT")
offen(9, "Prompt Card (Asking the way – using a map): Beschreib den Weg von „You are here“ zum Supermarket. Verwende mindestens drei Richtungs-Phrasen.",
      [("go straight (ahead)", [r"straight"]), ("turn / go left oder right", [r"(turn|go) (left|right)", r"\b(left|right)\b"]), ("roundabout / Bridge Road", [r"round ?about", r"bridge road"]),
       ("Ziel (it's … / on your … / opposite …)", [r"it'?s", r"on your", r"opposite", r"you are"])], 3,
      "Go straight ahead to the roundabout. Go left at the roundabout, then go straight ahead and turn right into Bridge Road. Go straight ahead.", art="Speaking · Asking the way")
offen(9, "Brief an Tim (Valentins Übungstext): Tim fragt nach dem Weg von deinem Zuhause zur Schule. Schreib ihm den Weg in 4–6 Sätzen.",
      [("Anrede (Hi / Dear Tim)", [r"\bhi\b", r"dear", r"hello"]), ("turn left / right", [r"turn (left|right)"]), ("go straight ahead", [r"straight"]),
       ("go past / take the … right/left / round the corner", [r"past", r"take the", r"corner"]), ("Ziel (in front of / opposite / next to)", [r"in front of", r"opposite", r"next to", r"on your"])], 4,
      "Hi Tim, in your last letter you asked me the way from my home to my school. I go out of my house and turn left. I go straight ahead to Thalia Street. I turn left, go past the supermarket and take the second right. Then I go round the corner. I go straight ahead and I am in front of my school.")
KARTE_FRAGEN = [dict(q) for q in F[KARTE_START:]]

# ---------------- Test, Wissen, Podcast ----------------
def zieh(st, n, typ=None):
    p = [q for q in F if q["stoff"] == st and (typ is None or q["typ"] == typ)]
    return R.sample(p, min(n, len(p)))
test = zieh(0, 2) + zieh(1, 3) + zieh(2, 2) + zieh(3, 2) + zieh(4, 3) + zieh(5, 2) + zieh(6, 3) + zieh(7, 2, "auswahl") + zieh(8, 3) + zieh(9, 2, "auswahl")

def karte(t, kurz, problem, text, schritte, fehler, merke, stw):
    return {"titel": t, "kurz": kurz, "problem": problem, "text": text, "schritte": schritte, "fehler": fehler, "merke": merke, "stichworte": stw}
wissen = [
    karte("1 · Regeln zur Steigerung", "Gebrauch und Bildung", "Grammar-Blatt „Comparison of Adjectives – Steigerung der Adjektive“ und Lernwolf Regeln 1–5.",
          ["Gebrauch: John is as tall as Bill (so groß wie). John is taller than Bill (größer als). John is the tallest boy in his class (der größte).",
           "Einsilbige und zweisilbige auf -y: -er / -est. tall – taller – the tallest; pretty – prettier – the prettiest (y → i).",
           "Verdopplung bei kurzem, betontem Vokal: big – bigger – the biggest. Stummes -e entfällt: nice – nicer – nicest.",
           "Mehrsilbige: more / most: dangerous – more dangerous – the most dangerous.",
           "Unregelmäßig: good – better – best · bad – worse – worst · much/many – more – most · little (wenig) – less – least · little (klein) – smaller – smallest · far – further – furthest · few – fewer – fewest · near – nearer – nearest/next.",
           "Regel 5: Nach than steht ein Pronomen in der Objektform: than me / you / him / her / us / them."],
          ["Silben zählen.", "Endung prüfen (-y, -e, Konsonant).", "Steht than → Komparativ, steht the → Superlativ, gleich → as … as."],
          ["more taller ✗", "the most good ✗ → the best", "than I → than me"], "kurz: -er/-est · lang: more/most · good/bad merken", ["Regeln", "as … as", "than"]),
    karte("2 · Exercise 1: Steigerungstabelle", "36 Adjektive", "Grammar Exercise 1 (Lösungen).",
          [" · ".join(f"{p} – {k} – {s}" for p, k, s in EX1[:12]), " · ".join(f"{p} – {k} – {s}" for p, k, s in EX1[12:24]), " · ".join(f"{p} – {k} – {s}" for p, k, s in EX1[24:])],
          ["Zuerst die Gruppe bestimmen: -er oder more?", "Dann Schreibweise prüfen."], ["slim → slimmer (Doppel-m)", "fit → fitter", "thin → thinner", "early → earlier"],
          "Doppelt: fit, slim, thin, fat, big. y→i: healthy, happy, silly, friendly, hungry, easy, early.", ["Exercise 1"]),
    karte("3 · Exercise 2: Peter-Text", "Adjektive finden", "Grammar Exercise 2 (Lösung).",
          [PETER, "Tabelle: " + " · ".join(f"{p} – {k} – {s}" for p, k, s, _ in EX2)],
          ["Adjektive im Text unterstreichen.", "Grundform suchen: best → good, slowest → slow."], ["excellent und terrible: more / most."], "best kommt von good!", ["Exercise 2"]),
    karte("4 · Exercise 3–6: Tiere und Sätze", "Comparative, Superlative, positive – comparative – superlative", "Grammar Exercise 3a, 4a, 5, 6 (Lösungen).",
          ["Ex. 3a: " + " ".join(s.replace("___", a) for s, a in EX3), "Ex. 4a: " + " ".join(s.replace("___", a) for s, a in EX4),
           "Ex. 5: Nick is an intelligent boy, but Ken is even more intelligent than him. Marcus is the most intelligent boy in their class. Susan is a very small girl … Sarah is even smaller … Sandy is the smallest girl in the family. My room is always very tidy … my brother's room is even tidier … My mum's room is the tidiest room in our house.",
           "Ex. 6: Michael is a tall man, but Andrew is taller than him. Steve is the tallest. – " + " ".join(m for _, _, m in EX6)],
          ["Wie viele werden verglichen? 2 → Komparativ, alle → Superlativ."], ["„some of the most intelligent animals“ – mit the."], "even + Komparativ: even smaller", ["Exercise 3–6"]),
    karte("5 · Exercise 7: Übersetzen", "Deutsch → Englisch", "Grammar Exercise 7 (Lösung).",
          [f"{de} → {en}" for de, en, *_ in EX7], ["Vergleichswort finden: als → than, so … wie → as … as.", "Steigerungsform wählen."],
          ["als ≠ as! größer als = taller than", "so groß wie = as tall as (nicht „so tall as“)"], "als → than · so … wie → as … as", ["Übersetzen"]),
    karte("6 · Exercise 8: Lückentext", "Die richtige Form im Text", "Grammar Exercise 8 (Lösung).",
          [" ".join(s.replace("___", a) for _, s, a in EX8)], ["Signalwörter suchen: than, the, as … as, very."], ["as clean as – Grundform, nicht cleaner!"],
          "very / as … as → Grundform · than → Komparativ · the → Superlativ", ["Exercise 8"]),
    karte("7 · Perfect English Grammar + AD002", "Vergleichssätze ergänzen", "Perfect English Grammar Exercise 1 (Answers) + worksheets.english-grammar.at AD002 (KEY).",
          [" ".join(s.replace("___", a) for s, _, a in PEG), " ".join(s.replace("___", a[0]) for s, _, a in AD)],
          ["far / a lot / much / a bit vor dem Komparativ verstärken oder schwächen."], ["little → less (weniger Geld), few → fewer (weniger Fehler)."],
          "polite: more polite ODER politer – beides richtig.", ["Perfect English Grammar", "AD002"]),
    karte("8 · Klett Übungsblatt 10", "Übung 1–4", "Klett Sicher im Abi – Übungsblatt 10 (Lösungen).",
          ["Ü1: " + " ".join(m for _, m, _ in KL1), "Ü2: " + " · ".join(f"{p} – {k} – {s}" for p, k, s in KL2),
           "Ü3: " + " ".join(a for _, a, _ in KL3), "Ü4: a) than b) the coolest c) expensive as d) better than e) practical as f) bigger g) most interesting"],
          ["Punkte zählen: gleich viele → as … as; weniger → not as … as; mehr → -er than."], ["pure → purer (nur -r)", "hot → hotter"], "• = •  → as … as", ["Klett"]),
    karte("9 · Lernwolf + levrai", "Tabellen und Sätze", "Lernwolf Arbeitsblatt (Regeln 1–5, Musterlösung) + levrai Arbeitsblatt 1 und 2 (Lösung 1, 2).",
          ["Lernwolf: " + " · ".join(f"{p} – {k} – {s}" for p, k, s, _ in LW), "Musterlösung: " + " ".join(s.replace("___", a[0]) for _, s, a in LWM),
           "levrai 1: " + " ".join(s.replace("___", a) for _, s, a in LV1), "levrai 2: " + " ".join(s.replace("___", a) for _, s, a in LV2)],
          ["Grundform – Komparativ – Superlativ laut aufsagen."], ["clever → cleverer, cleverest"], "far – further – furthest; near – nearer – nearest/next", ["Lernwolf", "levrai"]),
    karte("10 · Asking for and giving directions", "Stadtplan und Prompt Cards", "Liveworksheets-Stadtplan (ohne Lösungsblatt – nur eindeutige Stellen) + Prompt Card A/B „Asking the way – using a map“.",
          ["True/False: " + " ".join(f"{s} ({'True' if a == 'T' else 'False'})" for s, a, _ in KTF),
           "The Bookstore is between the History Museum and the supermarket. The Hospital is opposite the park. The swimming pool is next to the bakery.",
           "Bank: opposite the school and next to the garage. Market: on your left, opposite the swimming pool.",
           "Card A fragt nach: Art Café, Post Office, Tourist Information Office. Card B fragt nach: Art Museum, Supermarket, Bank.",
           "Wichtige Wörter: opposite, between, next to, not far from, go straight ahead, turn left/right, go past, go along, on your left/right, roundabout."],
          ["Start „you are here“ suchen.", "Mit dem Finger den Weg gehen.", "Am Ende sagen, wo das Ziel ist."], ["between braucht zwei Orte: between A and B."],
          "Weg + Ziel: Go … turn … It's on your left, opposite …", ["Map", "Directions"]),
]
def folge(t, txt): return {"titel": t, "text": txt}
podcast = {"titel": "Übungsblätter für die Schularbeit – Podcast", "kurz": "Zehn kurze Folgen zu deinen Übungsblättern.", "kapitel": [
    folge("Folge 1 · Die Regeln", "Hallo Valentin! In diesem Podcast gehen wir deine Übungsblätter für die Schularbeit am Dienstag durch.\nZuerst die Regeln. Wenn zwei gleich sind, sagst du as … as: John is as tall as Bill.\nIst einer größer, kommt than: John is taller than Bill.\nUnd der Größte von allen bekommt the: John is the tallest boy in his class.\nKurze Wörter bekommen e r und e s t. Lange Wörter bekommen more und most.\nUnd merk dir die Ausnahmen: good, better, best. bad, worse, worst. little, less, least."),
    folge("Folge 2 · Die große Tabelle", "Folge zwei: die große Tabelle aus Exercise 1.\nAchte auf die Schreibweise. Bei fit, slim, thin, fat und big verdoppelt sich der letzte Buchstabe: fitter, slimmer, thinner, fatter, bigger.\nBei Wörtern auf y wird das y zu i: healthier, happier, sillier, friendlier, hungrier, easier, earlier.\nUnd lange Wörter wie beautiful, interesting, fascinating oder delicious bekommen more und the most."),
    folge("Folge 3 · Peter", "Folge drei: der Text über Peter.\nPeter is my best friend. He is the smartest boy in my class. Aber im Sport ist er schlecht: He is always the slowest.\nSeine Freundin Jenny is the prettiest girl at our school, and she is cooler than the other girls.\nDenk dran: best kommt von good, und worst kommt von bad."),
    folge("Folge 4 · Tiere vergleichen", "Folge vier: Tiere.\nElephants are bigger than zebras. Lions are more dangerous than horses. Horses are faster than cows. Mice are smaller than cats.\nUnd die Superlative: Whales are the biggest animals in the world. Cheetahs are the fastest animals. Bears and wolves are the most dangerous animals in Europe."),
    folge("Folge 5 · Übersetzen", "Folge fünf: Übersetzen.\nDas Wichtigste: als heißt than, nicht as. Meine Tante ist größer als mein Onkel: My aunt is taller than my uncle.\nAber so groß wie heißt as tall as: I'm as tall as you.\nUnd: Er ist der beste Spieler im Team: He is the best player in the team."),
    folge("Folge 6 · Der Lückentext", "Folge sechs: der Lückentext mit cold, good, cheap und clean.\nThis summer was a lot colder than the last one.\nThis is the best chocolate cake I've ever tried.\nThe kitchen is now as clean as the bathroom. Achtung: Nach as kommt die Grundform!\nAnd my room is the cleanest of all."),
    folge("Folge 7 · Sätze aus dem Internet-Blatt", "Folge sieben: die Sätze von Perfect English Grammar und dem B1-Blatt.\nDogs are more intelligent than rabbits. London is busier than Glasgow.\nThe Nile is one of the longest rivers in the world.\nChildren usually have less money than teenagers – little, less, least.\nAnd she has made fewer mistakes – few, fewer, fewest.\nBei polite und clever sind beide Formen richtig: politer oder more polite."),
    folge("Folge 8 · Klett", "Folge acht: das Klett-Blatt.\nCarina is nice, but Tina is nicer. Selina is the nicest of all.\nBei gleich vielen Punkten nimmst du as … as: The girl is as nervous as the woman.\nHat das erste Ding weniger Punkte, sagst du not as … as: The cake is not as good as the pudding.\nUnd die Schreibweise: hot, hotter, hottest. angry, angrier, angriest."),
    folge("Folge 9 · Lernwolf und levrai", "Folge neun: Lernwolf und levrai.\nI think London is the most exciting town in the world. In winter the nights are longer than in summer.\nA car is fast, but a train is faster and a plane is the fastest.\nUnd von levrai: Winter is the coldest season. The Tube is quicker than the bus. Jake is cleverer than Ben."),
    folge("Folge 10 · Der Stadtplan", "Letzte Folge: Wegbeschreibungen mit dem Stadtplan.\nThe Bookstore is between the History Museum and the supermarket.\nThe Hospital is opposite the park. The swimming pool is next to the bakery.\nWenn du einen Weg beschreibst: Go straight ahead, turn left, go past the hotel, and it's on your left, opposite the swimming pool.\nViel Erfolg bei der Schularbeit, Valentin!"),
]}

QUELLE = "Übungsblätter (Fotos 29.11.): Grammar Comparison of Adjectives Ex. 1–8 mit Lösungen, Perfect English Grammar, worksheets AD002, Klett Übungsblatt 10, Lernwolf, levrai 1+2, Liveworksheets-Stadtplan, Prompt Cards A/B"
BEREICHE = [{"titel": "Test: Regeln", "stoff": [0], "n": 8}, {"titel": "Test: Exercise 1 – Tabelle", "stoff": [1], "n": 12},
            {"titel": "Test: Exercise 2 – Peter", "stoff": [2], "n": 8}, {"titel": "Test: Exercise 3–6", "stoff": [3], "n": 10},
            {"titel": "Test: Exercise 7 – Übersetzen", "stoff": [4], "n": 10}, {"titel": "Test: Exercise 8 – Lückentext", "stoff": [5], "n": 10},
            {"titel": "Test: Perfect English Grammar + AD002", "stoff": [6], "n": 12}, {"titel": "Test: Klett Übungsblatt 10", "stoff": [7], "n": 10},
            {"titel": "Test: Lernwolf + levrai", "stoff": [8], "n": 12}, {"titel": "Test: Stadtplan & Asking the way", "stoff": [9], "n": 10}]
p = {"bereichstests": BEREICHE, "paket": "valentin-en-uebung", "kapitel": "Übungsblätter für Schularbeit", "datum": "2026-11-29", "quelle": QUELLE,
     "teststoff": {"termin": TERMIN, "titel": "Übungsblätter für Schularbeit", "quelle": QUELLE, "punkte": PUNKTE, "markiert": []},
     "fragen": F, "test": {"titel": "Test: Übungsblätter (alles)", "fragen": test}, "wissen": wissen, "podcast": podcast}
json.dump(p, open(os.path.join(ZIEL, "valentin-en-uebung.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
from collections import Counter
print("valentin-en-uebung", len(F), sorted(Counter(q["stoff"] for q in F).items()), Counter(q["typ"] for q in F), "Test", len(test))

# Karten-Fragen zusätzlich in die Wegbeschreibungs-Runde (Stoffpunkt 3 „Wegbeschreibungen verstehen“), hinten anhängen → IDs bleiben stabil
wp = os.path.join(ZIEL, "valentin-en-wege.json")
w = json.load(open(wp, encoding="utf-8"))
w["fragen"] = [q for q in w["fragen"] if not q.get("aus_uebung")]
for q in KARTE_FRAGEN:
    w["fragen"].append(dict(q, stoff=3, markiert=False, aus_uebung=True))
if "Übungsblätter" not in w["quelle"]:
    w["quelle"] += " + Übungsblätter (Stadtplan, Prompt Cards)"
json.dump(w, open(wp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("valentin-en-wege jetzt", len(w["fragen"]), "Fragen")
