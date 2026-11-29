#!/usr/bin/env python3
"""Valentin Englisch: MORE! 2 Workbook Unit 4 „What an animal!“ + Unit 5 „Where's the supermarket?“
(15 Fotos vom 29.11.2026, gelb markierte Teile der Unit-Übersichten = „unterstrichen“).
Baut zwei Pakete:
  valentin-en-u4u5  – 2. Englisch-Schularbeit 1.12.
  valentin-en-wege  – eigene Runde „Phrases für Wegbeschreibungen“
Danach valentin_englisch_uebungsblaetter.py (hängt Stadtplan-Fragen an valentin-en-wege an) und fragen_bauen.py laufen lassen."""
import json, os, random

HIER = os.path.dirname(os.path.abspath(__file__))
ZIEL = os.path.join(HIER, "material", "valentin", "englisch")
R = random.Random(7)
EN = "en-GB"
TERMIN = "2026-12-01"

def frage(liste, st, markiert, **q):
    q.setdefault("sprache", EN)
    liste.append(dict(q, stoff=st, markiert=markiert))

def offen(liste, st, markiert, fr, kern, mindest, muster):
    liste.append(dict(typ="offen", art="Writing", frage=fr + "\n(Schreib auf Englisch.)", kern=[{"t": t, "w": w} for t, w in kern],
                      mindest=mindest, muster=muster, antwort=muster, erklaerung="", stoff=st, markiert=markiert, sprache=EN))

def vok_paar(liste, st, mk, en, de, pool, ex=None, art="Vocabulary", eing=True):
    """EN→DE (Auswahl) und DE→EN (Eingabe oder Auswahl)."""
    andere = [p for p in pool if p[0] != en and p[1] != de]
    f = R.sample(andere, 3)
    frage(liste, st, mk, typ="auswahl", art=art + " · EN → DE", frage=f"Was heißt „{en}“ auf Deutsch?",
          optionen=[de] + [x[1] for x in f], antwort=de, erklaerung=f"{en} = {de}" + (f" – „{ex}“" if ex else ""), sprache="de-AT")
    ohne_to = en[3:] if en.startswith("to ") else en
    if eing:
        ant = list(dict.fromkeys([en, ohne_to, en.replace("'", "’")]))
        frage(liste, st, mk, typ="eingabe", art=art + " · DE → EN", frage=f"Wie heißt „{de}“ auf Englisch?", antwort=ant, erklaerung=f"{de} = {en}")
    else:
        f = R.sample(andere, 3)
        frage(liste, st, mk, typ="auswahl", art=art + " · DE → EN", frage=f"Wie heißt „{de}“ auf Englisch?",
              optionen=[en] + [x[0] for x in f], antwort=en, erklaerung=f"{de} = {en}")

def luecke(liste, st, mk, satz, wort, bank, art, erkl=""):
    """Satz mit [Lücke]; abwechselnd Auswahl / Eingabe mit Wortliste."""
    import re
    s = re.sub(r"\[.+?\]", "_____", satz)
    falsch = [b for b in bank if b.lower() != wort.lower()]
    opts = [wort] + R.sample(falsch, min(3, len(falsch)))
    if len(liste) % 2:
        frage(liste, st, mk, typ="auswahl", art=art, frage=f"Welches Wort passt in die Lücke?\n„{s}“", optionen=opts, antwort=wort, erklaerung=erkl or satz.replace("[", "").replace("]", ""))
    else:
        R.shuffle(opts)
        frage(liste, st, mk, typ="eingabe", art=art, frage=f"Word bank: {' · '.join(opts)}\nSchreib das passende Wort in die Lücke:\n„{s}“", antwort=[wort], erklaerung=erkl or satz.replace("[", "").replace("]", ""))

# =====================================================================
# Paket A: Unit 4 + 5
# =====================================================================
A = []
PUNKTE_A = [
    "Unit 4 Vocabulary: Animals (Word File: Säugetiere, Vögel, Reptilien, Insekten)",
    "Unit 4 Vocabulary: Adjectives to describe animals + MORE Words and Phrases (S. 36–37)",
    "Unit 4 Grammar: Comparatives / as … as / Superlatives",
    "Unit 4 Reading: Ricky's Blog – My safari trip",
    "Unit 4 Listening & Dialogue: Haustiere beschreiben und vergleichen",
    "Unit 4 Writing: Writing about animals and comparing them",
    "Unit 5 Vocabulary: Buildings",
    "Unit 5 MORE Words and Phrases (S. 44–45)",
    "Unit 5 Grammar: Prepositions of place",
]
MARK_A = [0, 1, 3, 5, 6]          # gelb markiert auf der Unit-Übersicht
mk = lambda i: i in MARK_A

# ---- 0: Animals (Word File) ----
TIERE = [("giraffe", "Giraffe", "mammal"), ("antelope", "Antilope", "mammal"), ("chimpanzee", "Schimpanse", "mammal"),
         ("bat", "Fledermaus", "mammal"), ("rhino", "Nashorn", "mammal"), ("cheetah", "Gepard", "mammal"),
         ("whale", "Wal", "mammal"), ("dolphin", "Delfin", "mammal"), ("mosquito", "Stechmücke, Gelse", "insect"),
         ("pigeon", "Taube", "bird"), ("parrot", "Papagei", "bird"), ("ostrich", "Strauß (Vogel)", "bird"),
         ("anaconda", "Anakonda", "reptile"), ("crocodile", "Krokodil", "reptile")]
GRUPPE = {"mammal": "MAMMALS (Säugetiere)", "bird": "BIRDS (Vögel)", "reptile": "REPTILES (Reptilien)", "insect": "INSECTS (Insekten)"}
pool = [(e, d) for e, d, _ in TIERE]
for e, d, g in TIERE:
    vok_paar(A, 0, True, e, d, pool, art="Animals")
    frage(A, 0, True, typ="auswahl", art="Animals · Word File", frage=f"Zu welcher Gruppe gehört „{e}“ im Word File?",
          optionen=list(GRUPPE.values()), antwort=GRUPPE[g], erklaerung=f"{e} steht im Word File bei {GRUPPE[g]}.", sprache="de-AT")
frage(A, 0, True, typ="eingabe", art="Animals", frage="Wie heißt „Pavian“ auf Englisch? (Ricky's Blog)", antwort=["baboon", "a baboon"], erklaerung="baboon = Pavian")
frage(A, 0, True, typ="eingabe", art="Animals", frage="Wie heißt „Vogelspinne“ auf Englisch? (Ricky's Blog)", antwort=["tarantula", "a tarantula"], erklaerung="tarantula = Vogelspinne")

# ---- 1: Adjectives + MORE Words S. 36–37 ----
MORE4 = [
    ("(two days) ago", "vor (zwei Tagen)", "Two days [ago], I saw a crocodile."),
    ("farmer", "Bauer/Bäuerin", "A [farmer] saw a huge crocodile."),
    ("human", "Mensch", "I wanted to show the animal that not all [humans] are bad."),
    ("incredible", "unglaublich", "That's an [incredible] but true story."),
    ("dangerous", "gefährlich", "The taipan snake can be very [dangerous]."),
    ("hairy", "haarig, stark behaart", "My pet rat has got lots of fur. It's very [hairy]."),
    ("heavy", "schwer", "This bag is too [heavy]. I can't carry it."),
    ("strong", "stark", "I'm not as [strong] as my best friend."),
    ("climate change", "Klimawandel", "Many animals die because of [climate change]."),
    ("fast", "schnell", "Cheetahs can run very [fast]."),
    ("female", "weiblich; Weibchen (Tierwelt)", "The [female] is dark green."),
    ("male", "männlich", "The [male] toad is golden red."),
    ("nobody", "niemand", "[Nobody] knows why the paradise parrot became extinct."),
    ("scientist", "Wissenschaftler/Wissenschaftlerin", "I want to become a [scientist] and study animals."),
    ("to die out", "aussterben", "Many animals are [dying] out."),
    ("less", "weniger", "The rhino was fast, but [less] than 60 km/h."),
    ("to carry", "tragen; hier: übertragen", "Mosquitos can [carry] malaria."),
    ("centimetre", "Zentimeter", "One [centimetre] is 10 millimetres."),
    ("desert", "Wüste", "There are no [deserts] in England."),
    ("to die", "sterben", "Millions of people [die] from malaria."),
    ("mammal", "Säugetier", "Elephants and lions are [mammals]."),
    ("ton", "Tonne (1000 kg)", "One [ton] is 1000 kg."),
    ("venomous", "giftig", "A [venomous] animal produces poison to kill other animals."),
    ("to weigh", "wiegen", "A python can [weigh] up to 100 kg."),
    ("length", "Länge", "The maximum [length] is 6 m."),
    ("speed", "Geschwindigkeit, Tempo", "Their [speed] on land is 8 km/h."),
    ("intelligent", "intelligent", "Dolphins are very [intelligent] animals."),
    ("reason", "Grund", "Is there a [reason] why you don't want to come over?"),
    ("to share", "teilen; zeigen", "[Share] your notes with a partner."),
    ("luck", "Glück", "What animal can bring us [luck]?"),
    ("powerful", "mächtig, kräftig", "Rhinos are very [powerful] animals."),
    ("smart", "schlau", "Cats are very [smart] animals."),
    ("truck", "Lastwagen", "A rhino can be bigger than a [truck]."),
    ("forever", "für immer", "We want to be best friends [forever]."),
    ("to protect", "(be)schützen", "Our stones can [protect] you."),
]
pool = [(e, d) for e, d, _ in MORE4]
bank4 = [__import__("re").search(r"\[(.+?)\]", s).group(1) for _, _, s in MORE4]
for e, d, s in MORE4:
    vok_paar(A, 1, True, e, d, pool, ex=s.replace("[", "").replace("]", ""), art="MORE Words", eing=(e != "(two days) ago"))
    w = __import__("re").search(r"\[(.+?)\]", s).group(1)
    luecke(A, 1, True, s, w, bank4, "MORE Words · Lückensatz")
# Adjektive aus dem Workbook zum Beschreiben von Tieren
ADJ = [("hairy", "Tom: Dogs are too ___. They leave hair all over the house.", "Dogs are too hairy. They leave hair all over the house."),
       ("cute", "Hamsters are so ___.", "Hamsters are so cute."),
       ("dangerous", "Ricky: My dad told me that rhinos normally aren't very ___ animals.", "rhinos normally aren't very dangerous animals"),
       ("blind", "Ricky: Rhinos are almost ___ and so they can't see well.", "Rhinos are almost blind"),
       ("strong", "Ricky: Male baboons are ___ and they aren't very friendly!", "male baboons are strong"),
       ("intelligent", "Will: Because cats are very ___.", "Because cats are very intelligent.")]
for w, s, l in ADJ:
    frage(A, 1, True, typ="eingabe", art="Adjectives to describe animals", frage=f"Ergänze das Adjektiv:\n„{s}“", antwort=[w], erklaerung=f"„{l}“")

# ---- 2: Grammar ----
FORMEN = [("good", "better", "the best"), ("interesting", "more interesting", "the most interesting"), ("exciting", "more exciting", "the most exciting"),
          ("long", "longer", "the longest"), ("old", "older", "the oldest"), ("heavy", "heavier", "the heaviest"), ("tall", "taller", "the tallest"),
          ("clever", "cleverer", "the cleverest"), ("fast", "faster", "the fastest"), ("short", "shorter", "the shortest"), ("young", "younger", "the youngest"),
          ("slow", "slower", "the slowest"), ("intelligent", "more intelligent", "the most intelligent"), ("venomous", "more venomous", "the most venomous"),
          ("popular", "more popular", "the most popular"), ("ugly", "uglier", "the ugliest"), ("big", "bigger", "the biggest"), ("friendly", "friendlier", "the friendliest"),
          ("easy", "easier", "the easiest"), ("dangerous", "more dangerous", "the most dangerous"), ("strong", "stronger", "the strongest"),
          ("expensive", "more expensive", "the most expensive"), ("cute", "cuter", "the cutest"), ("powerful", "more powerful", "the most powerful")]
for a, k, s in FORMEN:
    ak = [k] + (["more clever"] if a == "clever" else [])
    frage(A, 2, False, typ="eingabe", art="Grammar · Comparative", frage=f"Comparative von „{a}“?", antwort=ak, erklaerung=f"{a} → {k} → {s}")
    frage(A, 2, False, typ="eingabe", art="Grammar · Superlative", frage=f"Superlative von „{a}“? (mit „the“)", antwort=[s, s[4:]] + (["the most clever"] if a == "clever" else []), erklaerung=f"{a} → {k} → {s}")
# Ex 9 Harry Potter
HP = [("I think that The Chamber of Secrets is a ___ book than The Order of the Phoenix. (good)", "better"),
      ("The Chamber of Secrets is ___ (interesting) and more exciting than The Order of the Phoenix.", "more interesting"),
      ("The Chamber of Secrets is more interesting and ___ (exciting) than The Order of the Phoenix.", "more exciting"),
      ("And The Order of the Phoenix is much ___. (long)", "longer"),
      ("Well, The Philosopher's Stone film isn't as ___ the book. (good)", "good as"),
      ("I really like the books much ___ than the films. (good)", "better"),
      ("Well, The Goblet of Fire was ___ than The Chamber of Secrets. (good)", "better"),
      ("And The Chamber of Secrets was ___ than The Prisoner of Azkaban. (exciting)", "more exciting")]
for s, w in HP:
    frage(A, 2, False, typ="eingabe", art="Grammar · as … as / comparative", frage=f"Ergänze (Workbook Ex. 9):\n„{s}“", antwort=[w], erklaerung=w)
# Ex 11 Superlatives (circle the correct word)
SUP = [("Ostriches are ___ than people.", "faster", "fastest"), ("The taipan is the ___ snake in the world.", "most venomous", "venomous"),
       ("The anaconda is one of the ___ snakes in the world.", "longest", "longer"), ("This book about animals is the ___.", "best", "better"),
       ("Gorillas are ___ than chimpanzees.", "bigger", "biggest"), ("Cheetahs are ___ than rhinos.", "faster", "fastest"),
       ("Spike was the ___ dog in the dog show.", "ugliest", "uglier"), ("The cat is the ___ pet in the UK.", "most popular", "popular")]
for s, r, f in SUP:
    frage(A, 2, False, typ="auswahl", art="Grammar · Superlatives", frage=f"Circle the correct word:\n„{s}“", optionen=[r, f], antwort=r,
          erklaerung="Mit „than“ → Comparative. Mit „the“ → Superlative.")
# Ex 10 Ronnie & Reggie
RR = "Tabelle: Ronnie – 22.3.2012, 50 kg, 1.56 m, Zeugnis A+, 100 m in 18 s · Reggie – 22.3.2012, 52 kg, 1.56 m, Zeugnis C-, 100 m in 16 s."
RRQ = [("old", "Ronnie is as old as Reggie.", ["Ronnie is older than Reggie.", "Reggie is older than Ronnie."]),
       ("heavy", "Reggie is heavier than Ronnie.", ["Ronnie is heavier than Reggie.", "Ronnie is as heavy as Reggie."]),
       ("tall", "Ronnie is as tall as Reggie.", ["Ronnie is taller than Reggie.", "Reggie is taller than Ronnie."]),
       ("clever", "Ronnie is cleverer than Reggie.", ["Reggie is cleverer than Ronnie.", "Reggie is as clever as Ronnie."]),
       ("fast", "Reggie is faster than Ronnie.", ["Ronnie is faster than Reggie.", "Ronnie is as fast as Reggie."]),
       ("fast", "Ronnie isn't as fast as Reggie.", ["Ronnie is as fast as Reggie.", "Reggie isn't as fast as Ronnie."]),
       ("clever", "Reggie isn't as clever as Ronnie.", ["Reggie is as clever as Ronnie.", "Ronnie isn't as clever as Reggie."])]
for a, r, f in RRQ:
    frage(A, 2, False, typ="auswahl", art="Grammar · as … as", frage=f"{RR}\nWelcher Satz stimmt? ({a})", optionen=[r] + f, antwort=r, erklaerung=r)
# Ex 12 Triplets
TR = "Tabelle: Harry – geboren 10.20 a.m., All C's, 47 kg, 100 m in 12.5 s · Barry – 10.50 a.m., All B's, 43 kg, 18 s · Larry – 11.40 a.m., All A's, 53 kg, 14.6 s. (Larry is the tallest.)"
TRQ = [("Who is the oldest?", "Harry"), ("Who is the youngest?", "Larry"), ("Who is the most intelligent?", "Larry"), ("Who is the heaviest?", "Larry"),
       ("Who is the fastest?", "Harry"), ("Who is the slowest?", "Barry"), ("Who is the lightest?", "Barry")]
for f, r in TRQ:
    frage(A, 2, False, typ="auswahl", art="Grammar · Superlatives", frage=f"{TR}\n{f}", optionen=["Harry", "Barry", "Larry"], antwort=r, erklaerung=f"{r} is the {f.split('the ')[1].rstrip('?')}.")
TRS = [("Harry", "old"), ("Larry", "young"), ("Larry", "heavy"), ("Harry", "fast"), ("Barry", "slow"), ("Larry", "intelligent")]
for n, a in TRS:
    s = [x[2] for x in FORMEN if x[0] == a][0]
    frage(A, 2, False, typ="eingabe", art="Grammar · Superlatives", frage=f"{TR}\nErgänze: „{n} is ___.“ ({a})", antwort=[s], erklaerung=f"{n} is {s}.")
# Grammar open (Ex 13)
for q in ["Who is the tallest person in your family?", "What is the best thing in your bedroom?", "What is the most interesting animal in the world?"]:
    offen(A, 2, False, f"Answer the question for you (Workbook Ex. 13): {q}", [("Satz mit Superlativ (the …est / the most …)", [r"the \w+est", r"the most \w+", r"the best"])], 1,
          {"Who is the tallest person in your family?": "My dad is the tallest person in my family.",
           "What is the best thing in your bedroom?": "The best thing in my bedroom is my computer.",
           "What is the most interesting animal in the world?": "I think the most interesting animal in the world is the dolphin."}[q])

# ---- 3: Reading Ricky's Blog ----
BLOG = [("Ricky really liked the birds.", "True", "False"), ("The rhino was more than 2 metres tall.", "False", "True"),
        ("Rhinos aren't usually very dangerous.", "True", "False")]
for s, r, f in BLOG:
    frage(A, 3, True, typ="auswahl", art="Reading · True/False", frage=f"Ricky's Blog: True or False?\n„{s}“", optionen=["True", "False"], antwort=r, erklaerung="Steht so im Blog." if r == "True" else "Der Rhino war about 1.5 metres high.")
RB = [("What was not on the rhino's back?", "small mice", ["birds", "insects"]),
      ("What was the second animal Ricky saw?", "baboons", ["rhinos", "spiders"]),
      ("Why is it not a good idea to go too close to baboons?", "they are dangerous", ["they take your food", "they are shy"]),
      ("Who does Ricky believe to be more intelligent than rhinos?", "baboons", ["birds", "the guide"]),
      ("Where was the spider?", "in his parents' room", ["in the car", "on the rhino's back"]),
      ("What did Ricky's mum do with the spider?", "She picked it up and put it outside.", ["She screamed.", "She killed it."]),
      ("Where did Ricky go on safari?", "Kenya", ["South Africa", "England"]),
      ("When did they go on safari?", "last year", ["last week", "two days ago"]),
      ("How high was the rhino?", "about 1.5 metres", ["about 2.5 metres", "about 1 metre"]),
      ("How heavy can a rhino sometimes be?", "2,000 kilograms", ["200 kilograms", "20,000 kilograms"]),
      ("Why can't rhinos see well?", "They are almost blind.", ["They are too heavy.", "They sleep in the day."]),
      ("What do the birds eat?", "very small insects from the rhino's skin", ["grass", "small mice"]),
      ("What was the spider like?", "big, black and hairy", ["small and green", "small and white"]),
      ("Who was really scared of the spider?", "Ricky's dad", ["Ricky's mum", "the guide"]),
      ("What kind of animal was the spider?", "a tarantula", ["a mosquito", "a baboon"])]
for f, r, falsch in RB:
    frage(A, 3, True, typ="auswahl", art="Reading · Ricky's Blog", frage=f"Ricky's Blog – My safari trip:\n{f}", optionen=[r] + falsch, antwort=r, erklaerung="Steht in Ricky's Blog (Workbook S. 34).")
offen(A, 3, True, "Ricky's Blog: Write 2–3 sentences about the baboons. What did Ricky think and why do you have to be careful?",
      [("baboons looked nice / friendly", [r"nice", r"friendly"]), ("male baboons are strong / not friendly / dangerous", [r"strong", r"not (very )?friendly", r"dangerous"]),
       ("intelligent / more intelligent than rhinos", [r"intelligent"])], 2,
      "Ricky thought the baboons looked nice and friendly. But you have to be careful, because male baboons are strong and they aren't very friendly. Ricky thinks baboons are more intelligent than rhinos.")

# ---- 4: Listening & Dialogue (Haustier) ----
JW = ["Jill: What animal do you think would make the best pet?", "Will: I think a cat would be great.", "Jill: Why do you think that?",
      "Will: Because cats are very intelligent.", "Jill: Are you sure about that? I think dogs are more intelligent.", "Will: No way. Cats are more intelligent than dogs."]
for i in range(len(JW) - 1):
    falsch = [x for j, x in enumerate(JW) if j not in (i, i + 1)]
    frage(A, 4, False, typ="auswahl", art="Dialogue · Jill & Will", frage=f"Was kommt als Nächstes?\n„{JW[i]}“", optionen=[JW[i + 1]] + R.sample(falsch, 2), antwort=JW[i + 1], erklaerung="Reihenfolge laut Workbook Ex. 17A.")
TOM = [("Tom: Let's choose a pet for our house.", "Great idea. Let's get a dog."), ("Tom: A dog? No way!", "Why not?"),
       ("Tom: Dogs are too hairy. They leave hair all over the house.", "OK, so what do you want?"),
       ("Tom: A cat, of course, cats are really cool.", "But they are hairy, too – and dogs are friendlier than cats."),
       ("Tom: Yes, but dogs need a lot of time. Cats are easier to look after.", "If you want an easy pet, let's get a fish.")]
BOX = ["Why not?", "I don't like animals.", "But they are hairy, too – and dogs are friendlier than cats.", "OK, so what do you want?", "Hamsters are so cute.",
       "If you want an easy pet, let's get a fish.", "Let's ask Mum and Dad.", "Great idea. Let's get a dog."]
for t, r in TOM:
    frage(A, 4, False, typ="auswahl", art="Dialogue · Tom & Ruby", frage=f"Was antwortet Ruby?\n„{t}“", optionen=[r] + R.sample([b for b in BOX if b != r], 3), antwort=r, erklaerung="Workbook Ex. 17B.")
for t, r in TOM:
    frage(A, 4, False, typ="auswahl", art="Listening · Tom & Ruby", frage="🎧 Hör zu: Welche Antwort von Ruby passt?", hoeren=t.split(": ", 1)[1],
          optionen=[r] + R.sample([b for b in BOX if b != r], 3), antwort=r, erklaerung="Workbook Ex. 17B.")
frage(A, 4, False, typ="auswahl", art="Dialogue · Tom & Ruby", frage="Welches Haustier wählen Tom und Ruby am Ende?", optionen=["a fish", "a dog", "a cat", "a hamster"], antwort="a fish", erklaerung="Tom: A fish. That's a good idea!")
frage(A, 4, False, typ="auswahl", art="Dialogue · Tom & Ruby", frage="Warum will Tom keinen Hund?", optionen=["Dogs are too hairy.", "Dogs are too slow.", "Dogs are dangerous.", "Dogs are too expensive."], antwort="Dogs are too hairy.", erklaerung="Dogs are too hairy. They leave hair all over the house.")

# ---- 5: Writing about animals ----
offen(A, 5, True, "Writing A: Write a short text (about 50 words) about an animal you like. Use at least one comparative and one superlative. Write about what the animal looks like (colour, size) and why you like it.",
      [("Comparative (…er than / more … than)", [r"\w+er than", r"more \w+ than", r"better than"]), ("Superlative (the …est / the most …)", [r"the \w+est", r"the most \w+", r"the best"]),
       ("Aussehen (colour / size)", [r"black|white|grey|gray|brown|green|red|yellow|orange|blue|colou?r", r"big|small|tall|long|size|heavy"]), ("why you like it (because …)", [r"because", r"like"])], 3,
      "I like cheetahs. They are yellow with black spots and they are not very big. Cheetahs are the fastest animals on land. They are faster than lions. I like them because they are beautiful and very fast.")
offen(A, 5, True, "Writing B: Choose two animals and write which one you would like most as a pet (80–100 words). Think about what each animal is like and why one animal is better than the other.",
      [("zwei Tiere genannt", [r"(dog|cat|fish|hamster|rat|parrot|rabbit|horse|tortoise).*(dog|cat|fish|hamster|rat|parrot|rabbit|horse|tortoise)"]),
       ("Comparative (…er than / more … than)", [r"\w+er than", r"more \w+ than", r"better than"]), ("why one is better (because …)", [r"because", r"so "]),
       ("as … as", [r"as \w+ as"])], 3,
      "I would like a dog or a cat as a pet. Cats are very smart and they are easier to look after than dogs. But dogs are friendlier than cats and you can play with them. A dog needs a lot of time, but I think a dog is the best pet. Dogs are not as hairy as some cats. I'd like a dog because it is more fun.")
offen(A, 5, True, "Write three sentences comparing two animals from the Word File (e.g. cheetah – rhino). Use a comparative, a superlative and as … as.",
      [("Comparative", [r"\w+er than", r"more \w+ than"]), ("Superlative", [r"the \w+est", r"the most \w+"]), ("as … as", [r"as \w+ as"])], 2,
      "A cheetah is faster than a rhino. A rhino is heavier than a cheetah. A whale is the biggest animal, and a dolphin isn't as big as a whale.")
for a1, a2, adj in [("cheetah", "rhino", "fast"), ("whale", "dolphin", "big"), ("ostrich", "pigeon", "big"), ("mosquito", "crocodile", "small")]:
    k = [x[1] for x in FORMEN if x[0] == adj] or ["smaller"]
    frage(A, 5, True, typ="eingabe", art="Writing · comparing", frage=f"Vergleiche: „A {a1} is ___ than a {a2}.“ ({adj})", antwort=k, erklaerung=f"A {a1} is {k[0]} than a {a2}.")

# ---- 6: Buildings ----
BUILD = [("restaurant", "Restaurant"), ("music shop", "Musikgeschäft"), ("hospital", "Krankenhaus"), ("supermarket", "Supermarkt"), ("bank", "Bank"),
         ("railway station", "Bahnhof"), ("church", "Kirche"), ("police station", "Polizeistation"), ("cinema", "Kino"), ("chemist's", "Apotheke/Drogerie"),
         ("tourist office", "Tourismusbüro"), ("post office", "Postamt")]
for e, d in BUILD:
    vok_paar(A, 6, True, e, d, BUILD, art="Buildings")
SAETZE = [("I've got a cold. Can you go to the [chemist's] for me?", "chemist's"), ("We haven't got any food. Please go to the [supermarket].", "supermarket"),
          ("I want to see the latest Disney film. Let's go to the [cinema].", "cinema"), ("I haven't got any money left. I need a [bank].", "bank"),
          ("Somebody stole my passport. Where's the nearest [police station]?", "police station"), ("I need some stamps. Is there a [post office] around here?", "post office"),
          ("I don't want to cook today. Let's go to the [restaurant].", "restaurant"), ("We should make a tour with a river boat. Let's ask at the [tourist office].", "tourist office"),
          ("I don't have a car. Let's go to the [railway station] and take the train to York.", "railway station"), ("The ambulance drives to the [hospital].", "hospital")]
bankB = [e for e, _ in BUILD]
for s, w in SAETZE:
    luecke(A, 6, True, s, w, bankB, "Buildings · Lückensatz")
for i, (e, _) in enumerate(BUILD):
    p = ["They're", "I'm", "She's", "They're", "They're", "She's", "He's", "They're", "We're", "She's", "They're", "He's"][i]
    frage(A, 6, True, typ="auswahl", art="Listening · Buildings", frage="🎧 Hör zu: Wohin geht die Person?", hoeren=f"{p} going to the {e}.",
          optionen=[e] + R.sample([x for x in bankB if x != e], 3), antwort=e, erklaerung=f"„{p} going to the {e}.“ (Workbook Ex. 1)")

# ---- 7: MORE Words S. 44–45 ----
MORE5 = [("to cross", "überqueren", "We have to [cross] the street."), ("map", "(Land-)Karte", "You can see where you are on the [map]."),
         ("second", "zweiter/zweite/zweites; Sekunde", "Take the [second] right."), ("to go straight on", "geradeaus weitergehen", "Go straight [on], then turn left."),
         ("airport", "Flughafen", "His son picked him up from the [airport]."), ("to change trains", "umsteigen", "We have to [change] trains at Waterloo Station."),
         ("most of the time", "meistens", "In Ireland, it rains most of the [time]."), ("pocket", "Tasche (bei Kleidungsstücken)", "He put his ticket into his coat [pocket]."),
         ("slow", "langsam", "Tortoises are [slow] animals."), ("somewhere", "irgendwo", "He hoped to see his son [somewhere]."),
         ("underground", "U-Bahn", "They went into London by [underground]."), ("market square", "Marktplatz", "We can meet on [market square]."),
         ("simply", "einfach", "Then [simply] go ahead."), ("comment", "Kommentar", "Who wrote the positive [comment]?"),
         ("to comment", "kommentieren", "You can [comment] on the postings."), ("feedback", "Feedback", "You can give positive and negative [feedback]."),
         ("guest", "Gast", "She invited ten [guests] to dinner."), ("to offer", "anbieten", None), ("opening", "Eröffnung", "There is a new shopping centre [opening]."),
         ("positive", "positiv", None), ("review", "Rezension", None), ("the worst", "der/die/das schlechteste", None)]
pool5 = [(e, d) for e, d, _ in MORE5]
bank5 = [__import__("re").search(r"\[(.+?)\]", s).group(1) for _, _, s in MORE5 if s]
for e, d, s in MORE5:
    vok_paar(A, 7, False, e, d, pool5, ex=s.replace("[", "").replace("]", "") if s else None, art="MORE Words", eing=e not in ("feedback", "positive"))
    if s: luecke(A, 7, False, s, __import__("re").search(r"\[(.+?)\]", s).group(1), bank5, "MORE Words · Lückensatz")

# ---- 8: Prepositions of place ----
PREP = [("opposite", "gegenüber"), ("behind", "hinter"), ("next to", "neben"), ("in front of", "vor"), ("on the corner of", "an der Ecke von")]
for e, d in PREP:
    vok_paar(A, 8, False, e, d, PREP + [("round the corner", "um die Ecke"), ("over there", "dort drüben")], art="Prepositions of place")
PS = [("The bookshop is [next to] the music shop.", "next to"), ("It's right over there [opposite] the church.", "opposite"),
      ("The church is [behind] the bank.", "behind"), ("The post office is right [in front of] you.", "in front of"),
      ("The café is [on the corner of] High Street and Hill Street.", "on the corner of"), ("Central Park is [on the corner of] Oak Lane and High Street.", "on the corner of"),
      ("Oak Lane Park is [behind] the bookshop.", "behind"), ("Cross the street and go as far as the cinema. The bank is next [door].", "door"),
      ("The bank's just [round] the corner from there.", "round"), ("Go past the post office, turn right at the Station Hotel and there, [in front of] you, is the railway station.", "in front of")]
for s, w in PS:
    luecke(A, 8, False, s, w, [p[0] for p in PREP] + ["round", "door"], "Prepositions of place")

# =====================================================================
# Paket B: Phrases für Wegbeschreibungen (eigene Runde)
# =====================================================================
B = []
PUNKTE_B = [
    "Nach dem Weg fragen und danken (Excuse me, how do I get to …?)",
    "Richtungen: go straight ahead, turn left/right, take the second right, go past, cross, as far as …",
    "Wo ist es? opposite, next to, round the corner, on your left, in front of you …",
    "Wegbeschreibungen verstehen (Dialoge, Edinburgh-Karte)",
    "Writing: a text message with directions",
]
MARK_B = [1, 2, 4]
FRAGEN = [("Excuse me, how do I get to the railway station?", "Entschuldigung, wie komme ich zum Bahnhof?"),
          ("Excuse me, I'm trying to find the hospital.", "Entschuldigung, ich versuche das Krankenhaus zu finden."),
          ("Excuse me, I'm looking for a bank.", "Entschuldigung, ich suche eine Bank."),
          ("Excuse me, can you tell me the way to the post office?", "Entschuldigung, können Sie mir den Weg zum Postamt sagen?"),
          ("Excuse me, where's the nearest bank?", "Entschuldigung, wo ist die nächste Bank?"),
          ("Maple Road? How do I get there?", "Maple Road? Wie komme ich dorthin?"),
          ("Where's that?", "Wo ist das?"), ("Thank you.", "Danke."), ("You're welcome.", "Gern geschehen."), ("No problem.", "Kein Problem."),
          ("That's easy.", "Das ist einfach."), ("It's a 20-minute walk.", "Es sind 20 Minuten zu Fuß.")]
RICHT = [("go straight ahead", "geradeaus gehen"), ("go straight on", "geradeaus weitergehen"), ("turn left", "links abbiegen"), ("turn right", "rechts abbiegen"),
         ("take the second right", "die zweite Straße rechts nehmen"), ("take the second left", "die zweite Straße links nehmen"), ("take the first right", "die erste Straße rechts nehmen"),
         ("go past the traffic lights", "an der Ampel vorbeigehen"), ("go past", "vorbeigehen"), ("cross the street", "die Straße überqueren"), ("cross the bridge", "die Brücke überqueren"),
         ("go through the park", "durch den Park gehen"), ("go as far as the cinema", "bis zum Kino gehen"), ("follow this road", "dieser Straße folgen"),
         ("walk along Lauriston Place", "den Lauriston Place entlanggehen"), ("go to the traffic lights", "bis zur Ampel gehen"), ("go out of the car park", "aus dem Parkplatz hinausgehen")]
WO = [("opposite", "gegenüber"), ("next to", "neben"), ("round the corner", "um die Ecke"), ("as far as", "bis (zu)"), ("on your left", "auf der linken Seite"),
      ("on your right", "auf der rechten Seite"), ("in front of you", "vor dir"), ("over there", "dort drüben"), ("next door", "nebenan"), ("at the end of the street", "am Ende der Straße"),
      ("behind", "hinter"), ("on the corner of", "an der Ecke von")]
for e, d in FRAGEN:
    vok_paar(B, 0, False, e, d, FRAGEN, art="Asking the way", eing=False)
for e, d in RICHT:
    vok_paar(B, 1, True, e, d, RICHT, art="Directions")
for e, d in WO:
    vok_paar(B, 2, True, e, d, WO, art="Directions · Wo?")
# Hören: Anweisung → Bedeutung
for e, d in RICHT[:11] + WO[:5]:
    st = 1 if (e, d) in RICHT else 2
    pool = RICHT if st == 1 else WO
    frage(B, st, True, typ="auswahl", art="Listening · Directions", frage="🎧 Hör zu: Was bedeutet die Anweisung?", hoeren=e[0].upper() + e[1:] + ".",
          optionen=[d] + [x[1] for x in R.sample([p for p in pool if p[0] != e], 3)], antwort=d, erklaerung=f"{e} = {d}", sprache="de-AT")
# Ex 5: circle the correct answer
EX5 = [("The railway station? OK. Go ___ this road.", "straight ahead", "left"), ("Go ___ the large supermarket on your left.", "as far as", "until"),
       ("After the supermarket, ___ the second right.", "take", "go"), ("After about 20 metres, turn ___ again.", "right", "ahead"),
       ("Go ___ the post office.", "past", "down"), ("Turn ___ at the Station Hotel and there, in front of you, is the railway station.", "right", "on")]
for s, r, f in EX5:
    frage(B, 3, False, typ="auswahl", art="Dialogue · Ex. 5", frage=f"„Excuse me? How do I get to the railway station?“\nCircle the correct answer:\n„{s}“", optionen=[r, f], antwort=r, erklaerung="Workbook Ex. 5.")
# Ex 6: complete the dialogues
EX6 = [("Excuse me, where's the nearest bank? – [Cross] the street and go as far as the cinema.", "Cross"),
       ("Excuse me, where's the nearest bank? – Cross the street and go as [far] as the cinema. The bank is next door.", "far"),
       ("Excuse me, where's the railway station? – Go [straight] ahead and take the second right.", "straight"),
       ("Excuse me, where's the railway station? – Go straight ahead and take the [second] right.", "second"),
       ("Excuse me, where's the nearest post office? – [Turn] left, go as far as the cinema and turn right.", "Turn"),
       ("Excuse me, where's the nearest post office? – Turn left, go as far as the cinema and turn [right].", "right"),
       ("Excuse me, where's the Chelsea Hotel? – Go straight [ahead]. Go past the shopping centre and take the first right.", "ahead"),
       ("Excuse me, where's the Chelsea Hotel? – Go straight ahead. Go past the shopping centre and [take] the first right.", "take"),
       ("Excuse me, where's the tourist office? – It's right over there [opposite] the church.", "opposite")]
for s, w in EX6:
    luecke(B, 1 if w not in ("opposite",) else 2, True, s, w, ["cross", "ahead", "opposite", "straight", "right", "second", "turn", "take", "far"], "Directions · Ex. 6")
# Ex 7: word order
EX7 = [("straight / go / ahead.", "Go straight ahead."), ("the / left. / take / second", "Take the second left."), ("past / right. / the / go / turn / park / and", "Go past the park and turn right."),
       ("the / left. / cinema / on / the / is", "The cinema is on the left."), ("there. / bank / the / is / over", "The bank is over there."),
       ("the / as / as / post / go / office. / far", "Go as far as the post office."), ("tourist / right / the / office. / turn / at", "Turn right at the tourist office."),
       ("bridge / river. / cross / the / over / the", "Cross the bridge over the river.")]
for w, s in EX7:
    frage(B, 1 if "cinema is" not in s and "over there" not in s else 2, True, typ="eingabe", art="Directions · Satzbau", frage=f"Put the words in the correct order:\n{w}", antwort=[s], erklaerung=s)
# Dialoge 14A / 14B: was kommt als Nächstes?
D14A = ["Man: Excuse me, I'm looking for a bank.", "Woman: A bank? OK, so go to the shopping centre …", "Man: Where's that?",
        "Woman: Just follow this road. It's on your left. At the shopping centre turn right …", "Man: OK, so right at the shopping centre.",
        "Woman: Yes, and the bank's just round the corner from there.", "Man: Thank you.", "Woman: You're welcome."]
D14B = ["Man: Excuse me, can you tell me the way to the post office?", "Woman: The post office? There's one in Maple Road.", "Man: Maple Road? How do I get there?",
        "Woman: Do you see the traffic lights up there?", "Man: Yes …", "Woman: Go to the traffic lights, turn right, go straight ahead and then turn left.",
        "Man: So that's right, straight ahead, then left.", "Woman: Yes, and then you're in Maple Road. The post office is right in front of you.", "Man: Thank you."]
for D, n in ((D14A, "14A"), (D14B, "14B")):
    for i in range(len(D) - 1):
        falsch = [x for j, x in enumerate(D) if j not in (i, i + 1)]
        frage(B, 3, False, typ="auswahl", art=f"Dialogue · Ex. {n}", frage=f"Was kommt als Nächstes?\n„{D[i]}“", optionen=[D[i + 1]] + R.sample(falsch, 2), antwort=D[i + 1], erklaerung=f"Reihenfolge laut Workbook Ex. {n}.")
frage(B, 3, False, typ="auswahl", art="Dialogue · Ex. 14B", frage="Dialog 14B: Wo ist das Postamt?", optionen=["in Maple Road", "next to the church", "behind the bank", "at the traffic lights"], antwort="in Maple Road", erklaerung="There's one in Maple Road.")
frage(B, 3, False, typ="auswahl", art="Dialogue · Ex. 14A", frage="Dialog 14A: Wo ist die Bank?", optionen=["just round the corner from the shopping centre", "opposite the church", "next to the cinema", "in Maple Road"], antwort="just round the corner from the shopping centre", erklaerung="The bank's just round the corner from there.")
# Edinburgh (Reading Ex. 11)
EDA = ["Go out of the car park and turn right into Lauriston Place.", "Walk along Lauriston Place.", "Turn left into Forrest Road and then take the second right.",
       "At the end of Chambers Street, turn left into South Bridge.", "Go straight ahead."]
for i in range(len(EDA) - 1):
    frage(B, 3, False, typ="auswahl", art="Reading · Edinburgh A", frage=f"Edinburgh, Text A: Was kommt nach\n„{EDA[i]}“?", optionen=[EDA[i + 1]] + R.sample([x for j, x in enumerate(EDA) if j not in (i, i + 1)], 2), antwort=EDA[i + 1], erklaerung="Reihenfolge laut Text A.")
EDB = [("Where do you turn right at the end of Lauriston Place?", "into Potterow", ["into Forrest Road", "into High Street"]),
       ("What do you cross in text B?", "Nicolson Street", ["the bridge", "Princes Street"]),
       ("When you get to Pleasance, you …", "turn left", ["turn right", "go back"]),
       ("What does High Street become?", "Canongate", ["Lauriston Place", "Chambers Street"]),
       ("What is on your left on Canongate?", "Canongate Kirk", ["the Scottish Parliament Building", "the post office"]),
       ("What is on your right on Canongate?", "the Scottish Parliament Building", ["Canongate Kirk", "the castle"])]
for f, r, falsch in EDB:
    frage(B, 3, False, typ="auswahl", art="Reading · Edinburgh B", frage=f"Edinburgh, Text B: {f}", optionen=[r] + falsch, antwort=r, erklaerung="Steht in Text B (Workbook S. 40).")
# Writing text message
ZIELE = ["the nearest supermarket", "your school", "the nearest bus stop", "the post office", "your favourite shop", "the railway station"]
for z in ZIELE[:4]:
    offen(B, 4, True, f"Write a text message to a friend explaining the way from your home to {z}.",
          [("Richtung (go straight ahead / turn left / turn right)", [r"straight (ahead|on)", r"turn (left|right)"]), ("take the first/second …", [r"take the (first|second|third)", r"go past", r"cross"]),
           ("Ort (opposite / next to / on your left/right / round the corner / in front of)", [r"opposite", r"next to", r"on (your|the) (left|right)", r"round the corner", r"in front of", r"as far as"]),
           ("Gruß / Freund ansprechen (Hi … / See you)", [r"\bhi\b", r"hello", r"see you", r"bye", r"love"])], 3,
          f"Hi Tom! To get to {z.replace('your ', 'my ')}, go out of my house and turn left. Go straight ahead and take the second right. Go past the church and cross the street. It's opposite the bank. See you!")
offen(B, 4, True, "Look at the map of Edinburgh (Workbook S. 40). Write directions from the car park to the castle. (Use at least three direction phrases.)",
      [("turn left / right", [r"turn (left|right)"]), ("go straight ahead / walk along", [r"straight", r"walk along", r"follow"]), ("into … / at the end of …", [r"into", r"at the end of"]),
       ("Ziel (castle / in front of you / on your …)", [r"castle", r"in front of", r"on your"])], 3,
      "Go out of the car park and turn right into Lauriston Place. Walk along Lauriston Place and turn left. Go straight ahead and the castle is in front of you.")
for e, d in [("Excuse me, how do I get to …?", "nach dem Weg fragen"), ("Excuse me, I'm trying to find …", "nach dem Weg fragen"), ("Excuse me, I'm looking for …", "nach dem Weg fragen")]:
    pass

# =====================================================================
# Test, Wissen, Podcast
# =====================================================================
def zieh(L, st, n, typ=None):
    p = [q for q in L if q["stoff"] == st and (typ is None or q["typ"] == typ)]
    return R.sample(p, min(n, len(p)))
testA = zieh(A, 0, 3) + zieh(A, 1, 3) + zieh(A, 2, 4) + zieh(A, 3, 2) + zieh(A, 4, 1) + zieh(A, 5, 1, "offen") + zieh(A, 6, 2) + zieh(A, 7, 2) + zieh(A, 8, 2)
testB = zieh(B, 0, 2) + zieh(B, 1, 5) + zieh(B, 2, 3) + zieh(B, 3, 3) + zieh(B, 4, 1, "offen")

def karte(t, kurz, problem, text, schritte, fehler, merke, stw, markiert):
    return {"titel": t, "kurz": kurz, "problem": problem, "text": text, "schritte": schritte, "fehler": fehler, "merke": merke, "stichworte": stw, "markiert": markiert}
U = " (gelb unterstrichen)"
wissenA = [
    karte("1 · Animals (Word File)", "Tiernamen und ihre Gruppen", "Unit-Übersicht: „Vocabulary: Animals“" + U + ".",
          ["MAMMALS (Säugetiere): giraffe, antelope, chimpanzee, bat (Fledermaus), rhino (Nashorn), cheetah (Gepard), whale (Wal), dolphin (Delfin).",
           "BIRDS (Vögel): pigeon (Taube), parrot (Papagei), ostrich (Strauß).", "REPTILES (Reptilien): anaconda, crocodile.", "INSECTS (Insekten): mosquito (Stechmücke).",
           "Aus Ricky's Blog: baboon = Pavian, tarantula = Vogelspinne."],
          ["Tiere nach Gruppen lernen.", "Schwierige Schreibweisen merken: chimpanzee, cheetah, ostrich, mosquito."], ["bat ist eine Fledermaus, kein Vogel – sie ist ein mammal."],
          "Mammals – birds – reptiles – insects.", ["Animals"], True),
    karte("2 · Adjectives & MORE Words (S. 36–37)", "Tiere beschreiben", "Unit-Übersicht: „Vocabulary: Adjectives to describe animals“" + U + ".",
          [f"{e} – {d}" for e, d, _ in MORE4[:12]] + [" · ".join(f"{e} – {d}" for e, d, _ in MORE4[12:24]), " · ".join(f"{e} – {d}" for e, d, _ in MORE4[24:])],
          ["Adjektive zu Tieren: dangerous, hairy, heavy, strong, fast, intelligent, powerful, smart, venomous, incredible.", "Die Beispielsätze laut lesen – sie kommen als Lückensätze."],
          ["venomous = giftig (nicht „wütend“).", "to die out = aussterben, to die = sterben."], "Tiere beschreiben: size, colour, fast/slow, dangerous, intelligent.", ["MORE Words", "Adjectives"], True),
    karte("3 · Comparatives / as … as / Superlatives", "Vergleichen", "Unit-Übersicht: „Grammar: Comparatives / as … as / Superlatives“ (nicht unterstrichen).",
          ["Kurze Adjektive: + -er / the + -est: fast – faster – the fastest, old – older – the oldest.", "Auf -y: heavy – heavier – the heaviest, ugly, easy, friendly, hairy.",
           "Doppelter Mitlaut: big – bigger – the biggest.", "Lange Adjektive: more / the most: interesting, exciting, intelligent, venomous, popular, dangerous, expensive.",
           "Unregelmäßig: good – better – the best.", "Gleich: as … as (Ronnie is as tall as Reggie). Nicht gleich: not as … as (Ronnie isn't as fast as Reggie)."],
          ["Mit „than“ → Comparative.", "Mit „the“ → Superlative.", "Gleich groß/alt → as … as."], ["more faster ✗ → faster ✓", "the most best ✗ → the best ✓"],
          "than → -er/more · the → -est/most · gleich → as … as", ["Grammar", "Comparative", "Superlative", "as … as"], False),
    karte("4 · Reading: Ricky's Blog", "My safari trip (Workbook S. 34)", "Unit-Übersicht: „Reading“" + U + ".",
          ["Last year Ricky went on safari to Kenya. He saw lots of brilliant birds and really liked them.", "The rhino was about 1.5 metres high; sometimes a rhino can weigh 2,000 kg. Rhinos normally aren't very dangerous. They are almost blind.",
           "Small grey and white birds sat on the rhino's back and ate very small insects from its skin.", "Later they saw baboons. Male baboons are strong and not very friendly – be careful! Ricky thinks baboons are more intelligent than rhinos.",
           "In his parents' room at the hotel there was a big, black, hairy tarantula. Dad was scared, Mum picked it up and put it outside."],
          ["Frage lesen, Schlüsselwort suchen.", "Im Text die Stelle finden.", "True/False: genau auf Zahlen achten (1.5 m, nicht 2 m)."], ["Small mice waren NICHT auf dem Rücken des Nashorns."],
          "Zahlen und Namen genau lesen.", ["Ricky's Blog", "Reading"], True),
    karte("5 · Listening & Dialogue: Haustiere", "Tiere beschreiben und vergleichen", "Unit-Übersicht: Listening/Speaking (nicht unterstrichen).",
          ["Jill & Will: What animal do you think would make the best pet? – I think a cat would be great. – Why do you think that? – Because cats are very intelligent.",
           "Tom & Ruby: Let's choose a pet. – Great idea. Let's get a dog. – A dog? No way! – Why not? – Dogs are too hairy. – OK, so what do you want? – A cat … – But they are hairy, too – and dogs are friendlier than cats. – … Cats are easier to look after. – If you want an easy pet, let's get a fish. – A fish. That's a good idea!"],
          ["Auf Fragewörter achten: Why …? → Because …"], ["„No way!“ heißt „Auf keinen Fall!“"], "Meinung + Grund: I think … because …", ["Dialogue", "Tom & Ruby", "Jill & Will"], False),
    karte("6 · Writing about animals", "Tiere beschreiben und vergleichen", "Unit-Übersicht: „Writing about animals and comparing them“" + U + ".",
          ["A: ca. 50 Wörter über ein Tier, das du magst – mindestens ein Comparative und ein Superlative. Schreib, wie es aussieht (colour, size) und warum du es magst.",
           "B: Zwei Tiere vergleichen – welches wäre das bessere Haustier (80–100 Wörter)? Wie ist jedes Tier, warum ist eines besser?"],
          ["Tier nennen.", "Aussehen: colour, size.", "Vergleich: faster than …, the biggest …, as … as …", "Grund: because …"], ["Kein Comparative oder Superlative verwendet."],
          "Aussehen – Vergleich – Grund.", ["Writing"], True),
    karte("7 · Buildings", "Gebäude in der Stadt", "Unit-Übersicht: „Vocabulary: Phrases for giving directions / Buildings“" + U + ".",
          [" · ".join(f"{e} – {d}" for e, d in BUILD), "Workbook Ex. 3: chemist's (cold), supermarket (food), cinema (film), bank (money), police station (passport), post office (stamps), restaurant (don't cook), tourist office (river boat tour), railway station (train), hospital (ambulance)."],
          ["Zu jedem Gebäude merken, was man dort macht."], ["chemist's mit Apostroph."], "Wo bekomme ich was? stamps → post office, money → bank.", ["Buildings"], True),
    karte("8 · MORE Words and Phrases (S. 44–45)", "Weitere Wörter aus Unit 5", "Liste „MORE Words and Phrases“ (die unteren Zeilen auf dem Foto sind unscharf und fehlen hier).",
          [" · ".join(f"{e} – {d}" for e, d, _ in MORE5[:11]), " · ".join(f"{e} – {d}" for e, d, _ in MORE5[11:])],
          ["Beispielsätze laut lesen."], ["second = zweiter, aber auch Sekunde."], "to change trains = umsteigen.", ["MORE Words"], False),
    karte("9 · Prepositions of place", "Wo ist etwas?", "Unit-Übersicht: „Grammar: Directions (prepositions of place)“ (nicht unterstrichen).",
          ["opposite – gegenüber", "behind – hinter", "next to – neben", "in front of – vor", "on the corner of – an der Ecke von", "Beispiele: The bookshop is next to the music shop. The café is on the corner of High Street and Hill Street. It's right over there opposite the church."],
          ["Bild genau anschauen.", "Präposition wählen."], ["in front of ≠ opposite (vor ≠ gegenüber)."], "next to · opposite · behind · in front of · on the corner of", ["Prepositions"], False),
]
wissenB = [
    karte("Wege 1 · Nach dem Weg fragen", "Höflich fragen und danken", "Workbook Ex. 12, 14 (Asking for and giving directions).",
          [f"{e} – {d}" for e, d in FRAGEN], ["Immer mit „Excuse me“ beginnen.", "Am Ende: Thank you. – You're welcome. / No problem."], ["„Where is the nearest …?“ – nicht „next“."],
          "Excuse me, how do I get to …?", ["Asking the way"], False),
    karte("Wege 2 · Richtungen", "So beschreibst du den Weg", "Unit-Übersicht: „Phrases for giving directions“" + U + ". Bilder Workbook S. 38 und S. 44.",
          [f"{e} – {d}" for e, d in RICHT], ["Verb zuerst: Go … / Turn … / Take … / Cross …", "Reihenfolge: then, after the …, at the end of …"],
          ["take the second right = die zweite Straße rechts (nicht zweimal rechts abbiegen)."], "Go straight ahead – turn left – take the second right.", ["Directions"], True),
    karte("Wege 3 · Wo ist es?", "Das Ziel beschreiben", "Bilder Workbook S. 44: round the corner, as far as, opposite, next to" + U + ".",
          [f"{e} – {d}" for e, d in WO], ["Am Schluss sagen, wo das Ziel ist: It's opposite the church. / It's on your left."], ["as far as = bis (zu), nicht „so weit wie“ beim Weg."],
          "It's on your left – opposite – next to – round the corner.", ["Wo?"], True),
    karte("Wege 4 · Wegbeschreibungen verstehen", "Dialoge und Edinburgh-Karte", "Workbook Ex. 5, 6, 14 und Reading S. 40 (nicht unterstrichen).",
          ["Ex. 5: Go straight ahead this road. Go as far as the large supermarket on your left. After the supermarket, take the second right. After about 20 metres, turn right again. Go past the post office, turn right at the Station Hotel and there, in front of you, is the railway station.",
           "Ex. 14B: Do you see the traffic lights up there? Go to the traffic lights, turn right, go straight ahead and then turn left. Then you're in Maple Road. The post office is right in front of you.",
           "Edinburgh A: Go out of the car park and turn right into Lauriston Place. Walk along Lauriston Place. Turn left into Forrest Road and then take the second right. At the end of Chambers Street, turn left into South Bridge. Go straight ahead."],
          ["Beim Zuhören mitzeichnen: Pfeile für links/rechts/geradeaus."], ["left und right verwechseln."], "Mitzeichnen hilft.", ["Dialogue", "Edinburgh"], False),
    karte("Wege 5 · Writing: text message", "Eine Nachricht mit Wegbeschreibung", "Unit-Übersicht: „Writing a text message with directions“" + U + ".",
          ["Aufgabe A: Schreib einem Freund eine Nachricht, wie man von deinem Zuhause zu einem Ort kommt: nearest supermarket, your school, nearest bus stop, post office, favourite shop, railway station.",
           "Aufgabe B: Auf der Edinburgh-Karte vom car park zum Royal Museum of Scotland oder zur Castle."],
          ["Begrüßung (Hi …!).", "Start: Go out of my house and turn …", "2–4 Schritte mit Richtungen.", "Ziel: It's opposite / next to / on your left.", "Gruß: See you!"],
          ["Nur „turn left“ schreiben, ohne zu sagen, wo das Ziel ist."], "Hi – Weg in Schritten – wo ist es – See you!", ["text message", "Writing"], True),
]
def folge(t, txt): return {"titel": t, "text": txt}
podA = {"titel": "2. Englisch-Schularbeit 1.12. – Podcast", "kurz": "Neun kurze Folgen zu Unit 4 und 5.", "kapitel": [
    folge("Folge 1 · Animals", "Hallo Valentin! Willkommen zum Englisch-Podcast für die Schularbeit am Dienstag, 1. Dezember.\nDie gelb unterstrichenen Teile sind besonders wichtig. Das sind die Vokabeln, das Reading und das Writing.\nWir starten mit den Tieren aus dem Word File.\nMammals, also Säugetiere: giraffe, antelope, chimpanzee, bat – die Fledermaus, rhino – das Nashorn, cheetah – der Gepard, whale – der Wal, und dolphin – der Delfin.\nBirds, also Vögel: pigeon – die Taube, parrot – der Papagei, und ostrich – der Strauß.\nReptiles: anaconda und crocodile.\nUnd ein insect: mosquito, die Stechmücke."),
    folge("Folge 2 · Adjektive und MORE Words", "Folge zwei: Wörter, mit denen du Tiere beschreibst. Auch das ist unterstrichen.\ndangerous heißt gefährlich. hairy heißt haarig. heavy heißt schwer. strong heißt stark. fast heißt schnell.\nintelligent ist intelligent, smart heißt schlau, powerful heißt kräftig, und venomous heißt giftig.\nincredible heißt unglaublich.\nUnd noch ein paar Wörter: to die out heißt aussterben, climate change ist der Klimawandel, mammal ist ein Säugetier, scientist ein Wissenschaftler, to weigh heißt wiegen, length ist die Länge, und speed die Geschwindigkeit."),
    folge("Folge 3 · Vergleichen", "Folge drei: Grammatik. Vergleichen.\nBei kurzen Adjektiven hängst du e r an: fast, faster. Und für das Allerbeste: the fastest.\nWörter auf y: heavy, heavier, the heaviest.\nBei big verdoppelst du das g: bigger, the biggest.\nLange Wörter bekommen more und the most: more interesting, the most interesting.\nGood ist besonders: better, the best.\nUnd wenn zwei gleich sind: as tall as. Ronnie is as tall as Reggie.\nMerke: Steht than dabei, brauchst du den Comparative. Steht the davor, den Superlative."),
    folge("Folge 4 · Ricky's Blog", "Folge vier: das Reading, Ricky's Blog. Unterstrichen!\nRicky war letztes Jahr auf Safari in Kenia. Er mochte die Vögel sehr.\nDas Nashorn war ungefähr eineinhalb Meter hoch, und ein Nashorn kann manchmal zweitausend Kilo wiegen. Nashörner sind normalerweise nicht sehr gefährlich, und sie sind fast blind.\nAuf dem Rücken saßen kleine graue und weiße Vögel, die winzige Insekten fressen.\nDann sah Ricky Paviane, auf Englisch baboons. Die Männchen sind stark und nicht freundlich. Ricky glaubt, Paviane sind intelligenter als Nashörner.\nUnd im Hotelzimmer der Eltern war eine große, schwarze, haarige Vogelspinne. Papa hatte Angst, Mama hat sie einfach hinausgetragen."),
    folge("Folge 5 · Haustier-Dialoge", "Folge fünf: die Dialoge.\nJill fragt: What animal do you think would make the best pet? Will sagt: a cat, because cats are very intelligent.\nTom und Ruby suchen ein Haustier. Ruby will einen Hund, aber Tom sagt: No way! Dogs are too hairy.\nTom will eine Katze. Ruby sagt: But they are hairy, too, and dogs are friendlier than cats.\nAm Ende sagt Ruby: If you want an easy pet, let's get a fish. Und Tom findet das eine gute Idee."),
    folge("Folge 6 · Writing über Tiere", "Folge sechs: Writing. Unterstrichen!\nAufgabe A: Schreib ungefähr fünfzig Wörter über ein Tier, das du magst. Verwende mindestens einen Comparative und einen Superlative. Beschreib Farbe und Größe und sag, warum du das Tier magst.\nAufgabe B: Vergleiche zwei Tiere und schreib, welches das bessere Haustier wäre.\nDas Rezept: Aussehen, Vergleich, Grund. Zum Beispiel: Cheetahs are the fastest animals. They are faster than lions. I like them because they are beautiful."),
    folge("Folge 7 · Buildings", "Folge sieben: Gebäude, Unit 5. Unterstrichen!\nrestaurant, music shop, hospital ist das Krankenhaus, supermarket, bank, railway station ist der Bahnhof, church die Kirche, police station die Polizei, cinema das Kino, chemist's die Apotheke, tourist office das Tourismusbüro, und post office das Postamt.\nMerke dir, wofür man hingeht: Briefmarken, stamps, gibt es im post office. Geld in der bank. Und wenn du erkältet bist, gehst du zum chemist's."),
    folge("Folge 8 · MORE Words Unit 5", "Folge acht: weitere Wörter aus Unit 5.\nto cross heißt überqueren. map ist die Karte. second heißt zweiter, aber auch Sekunde. to go straight on heißt geradeaus weitergehen.\nairport ist der Flughafen, to change trains heißt umsteigen, most of the time heißt meistens, pocket ist die Tasche an der Kleidung, slow heißt langsam, somewhere irgendwo, underground die U-Bahn, und market square der Marktplatz."),
    folge("Folge 9 · Prepositions of place", "Letzte Folge: Wo ist etwas?\nopposite heißt gegenüber. behind heißt hinter. next to heißt neben. in front of heißt vor. on the corner of heißt an der Ecke von.\nZum Beispiel: The bookshop is next to the music shop. Und: It's right over there, opposite the church.\nViel Erfolg bei der Schularbeit, Valentin!"),
]}
podB = {"titel": "Phrases für Wegbeschreibungen – Podcast", "kurz": "Fünf kurze Folgen zum Weg beschreiben.", "kapitel": [
    folge("Folge 1 · Nach dem Weg fragen", "Hallo Valentin! In diesem Podcast geht es nur um Wegbeschreibungen.\nSo fragst du höflich: Excuse me, how do I get to the railway station? Oder: Excuse me, I'm looking for a bank. Oder: Excuse me, can you tell me the way to the post office?\nUnd zum Schluss: Thank you. Die Antwort ist: You're welcome, oder: No problem."),
    folge("Folge 2 · Richtungen", "Folge zwei: Richtungen. Das ist unterstrichen.\nGo straight ahead heißt geradeaus gehen. Turn left heißt links abbiegen, turn right rechts abbiegen.\nTake the second right heißt: Nimm die zweite Straße rechts.\nGo past heißt vorbeigehen, zum Beispiel: go past the traffic lights.\nCross the street heißt die Straße überqueren, cross the bridge die Brücke überqueren.\nGo through the park heißt durch den Park gehen. Und go as far as the cinema heißt: geh bis zum Kino."),
    folge("Folge 3 · Wo ist es?", "Folge drei: Wo ist das Ziel?\nopposite heißt gegenüber. next to heißt neben. round the corner heißt um die Ecke.\nIt's on your left heißt: Es ist auf der linken Seite. It's right in front of you: Es ist direkt vor dir.\nUnd over there heißt dort drüben."),
    folge("Folge 4 · Wegbeschreibungen verstehen", "Folge vier: ganze Wegbeschreibungen.\nHör dir das an: The railway station? OK. Go straight ahead this road. Go as far as the large supermarket on your left. After the supermarket, take the second right. After about twenty metres, turn right again. Go past the post office, turn right at the Station Hotel, and there, in front of you, is the railway station.\nTipp: Zeichne beim Zuhören Pfeile mit. Links, rechts, geradeaus."),
    folge("Folge 5 · Text message schreiben", "Letzte Folge: eine Textnachricht mit Wegbeschreibung. Unterstrichen!\nSo geht's: Hi Tom! Dann der Weg in Schritten: Go out of my house and turn left. Go straight ahead and take the second right. Go past the church. Dann sag, wo das Ziel ist: The supermarket is opposite the bank. Und zum Schluss: See you!"),
]}

def ausgeben(pid, kapitel, fragen, titel, quelle, punkte, mark, test, ttitel, wissen, podcast, bereiche):
    p = {"bereichstests": bereiche, "paket": pid, "kapitel": kapitel, "datum": "2026-11-29", "quelle": quelle,
         "teststoff": {"termin": TERMIN, "titel": titel, "quelle": quelle, "punkte": punkte, "markiert": mark},
         "fragen": fragen, "test": {"titel": ttitel, "fragen": test}, "wissen": wissen, "podcast": podcast}
    os.makedirs(ZIEL, exist_ok=True)
    json.dump(p, open(os.path.join(ZIEL, pid + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    from collections import Counter
    print(pid, len(fragen), "Fragen", sorted(Counter(q["stoff"] for q in fragen).items()), Counter(q["typ"] for q in fragen), "Test", len(test))

ausgeben("valentin-en-u4u5", "MORE! 2 Unit 4 & 5 – Schularbeit 1.12.", A, "2. Englisch-Schularbeit am 1.12.", "MORE! 2 Workbook Unit 4 (S. 32–37) + Unit 5 (S. 38–45), Fotos vom 29.11.",
         PUNKTE_A, MARK_A, testA, "Probe-Schularbeit 1.12. – Unit 4 & 5", wissenA, podA, [
    {"titel": "Test: Animals (Unit 4)", "stoff": [0], "n": 10}, {"titel": "Test: Adjectives & MORE Words (Unit 4)", "stoff": [1], "n": 12},
    {"titel": "Test: Comparatives / as … as / Superlatives", "stoff": [2], "n": 12}, {"titel": "Test: Reading – Ricky's Blog", "stoff": [3], "n": 8},
    {"titel": "Test: Dialogue – Haustiere", "stoff": [4], "n": 6}, {"titel": "Test: Writing about animals", "stoff": [5], "n": 5},
    {"titel": "Test: Buildings (Unit 5)", "stoff": [6], "n": 10}, {"titel": "Test: MORE Words (Unit 5)", "stoff": [7], "n": 10},
    {"titel": "Test: Prepositions of place", "stoff": [8], "n": 8}])
ausgeben("valentin-en-wege", "Phrases für Wegbeschreibungen", B, "Phrases für Wegbeschreibungen", "MORE! 2 Workbook Unit 5 (S. 38–45)",
         PUNKTE_B, MARK_B, testB, "Test: Wegbeschreibungen (alles)", wissenB, podB, [
    {"titel": "Test: Nach dem Weg fragen", "stoff": [0], "n": 8}, {"titel": "Test: Richtungen (Directions)", "stoff": [1], "n": 12},
    {"titel": "Test: Wo ist es? (opposite, next to …)", "stoff": [2], "n": 10}, {"titel": "Test: Wegbeschreibungen verstehen", "stoff": [3], "n": 10},
    {"titel": "Test: Text message mit Wegbeschreibung", "stoff": [4], "n": 3}])
