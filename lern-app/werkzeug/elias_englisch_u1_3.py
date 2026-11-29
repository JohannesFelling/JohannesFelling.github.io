#!/usr/bin/env python3
"""Baut das Material-Paket Elias Englisch „Units 1–3“ (1. Schularbeit 4.12.2026).
Quelle: 5 Fotos Vocabulary Unit 01–03 (elias_englisch_vokabeln.txt) + Tafelbild-Stoffabgrenzung.
Ausgabe: werkzeug/material/elias/englisch/elias-mx1nekm4.json – danach fragen_bauen.py laufen lassen."""
import json, os, random, re, itertools

HIER = os.path.dirname(os.path.abspath(__file__))
PAKET = "elias-mx1nekm4"
R = random.Random(41)
EN = "en-GB"

V = []
for z in open(os.path.join(HIER, "elias_englisch_vokabeln.txt"), encoding="utf-8"):
    z = z.rstrip("\n")
    if not z or z.startswith("#"): continue
    u, en, de, ex = z.split("|")
    V.append(dict(u=int(u) - 1, en=en, de=de, ex=ex or None))

PUNKTE = [
    "Topics Unit 1 – Wortschatz (Freundschaft, Beziehungen, Internat & Schüleraustausch)",
    "Topics Unit 2 – Wortschatz (Freizeit, Konzentration, Statistik & Diskussion)",
    "Topics Unit 3 – Wortschatz (Schule, Schulsysteme, Aussehen & Charakter, Technik)",
    "Language in Use: banked gap fill (Lückentext mit Wortauswahl)",
    "Language in Use: word formation (Wortbildung)",
    "Listening: multiple choice, multiple matching",
    "Reading: multiple matching, multiple choice",
    "Writing: blog post, blog comment",
]

def kern_de(de):  # erster Bedeutungsteil, für Synonym-Erkennung
    return re.split(r"[,;]", de.replace("hier: ", ""))[0].strip().lower()

def zeige_en(en): return en

def varianten(en):
    """Erlaubte Schreibweisen für eine englische Eingabe."""
    t = en.replace("…", "").strip()
    # optionale Klammerteile
    teile = re.split(r"(\([^)]*\))", t)
    basis = [""]
    for p in teile:
        if p.startswith("("):
            inner = p[1:-1]
            basis = [b + x for b in basis for x in ("", inner)]
        else:
            basis = [b + p for b in basis]
    out = set()
    for b in basis:
        toks = b.split()
        opts = []
        for tk in toks:
            if tk in ("sb.", "sb"): opts.append(["", "sb", "somebody", "someone"])
            elif tk in ("sth.", "sth"): opts.append(["", "sth", "something"])
            elif tk == "sb.'s": opts.append(["sb's", "somebody's", "someone's", "my", "his", "her", "your"])
            elif tk in ("sb./sth.", "sb./sth"): opts.append(["", "sb", "sth", "somebody", "something"])
            else: opts.append([tk])
        for combo in itertools.product(*opts):
            s = " ".join(x for x in combo if x).strip().rstrip(".")
            s = re.sub(r"\s+", " ", s)
            if not s: continue
            out.add(s)
            if s.startswith("to "): out.add(s[3:])
    return sorted(out)

def eingabe_tauglich(en):
    if "/" in en or "…" in en or en.endswith("."): return False
    w = re.sub(r"\(.*?\)|sb\.'s|sb\.|sth\.", "", en).split()
    return len(w) <= 4

F = []
def add(**q): F.append(q)

# ---------- 1–3: Wortschatz je Unit ----------
for i, v in enumerate(V):
    gleich = [w for w in V if w is not v and (kern_de(w["de"]) == kern_de(v["de"]) or w["en"] == v["en"])]
    pool = [w for w in V if w["u"] == v["u"] and w is not v and w not in gleich]
    # EN → DE (Auswahl)
    falsch = R.sample(pool, 3)
    add(typ="auswahl", art=f"Unit {v['u']+1} · EN → DE", frage=f"Was heißt „{v['en']}“ auf Deutsch?",
        optionen=[v["de"]] + [w["de"] for w in falsch], antwort=v["de"],
        erklaerung=f"{v['en']} = {v['de']}" + (f" – Beispiel aus dem Buch: „{v['ex'].replace('[','').replace(']','')}“" if v["ex"] else ""),
        stoff=v["u"])
    # DE → EN
    if eingabe_tauglich(v["en"]):
        ant = varianten(v["en"])
        for w in gleich:
            if eingabe_tauglich(w["en"]): ant += varianten(w["en"])
        add(typ="eingabe", art=f"Unit {v['u']+1} · DE → EN", frage=f"Wie heißt „{v['de']}“ auf Englisch?",
            antwort=list(dict.fromkeys(ant)), erklaerung=f"{v['de']} = {v['en']}", stoff=v["u"], sprache=EN)
        F[-1]["antwort"] = list(dict.fromkeys([v["en"]] + F[-1]["antwort"]))  # Buchform zuerst (Anzeige „Richtig ist“)
    else:
        falsch = R.sample(pool, 3)
        add(typ="auswahl", art=f"Unit {v['u']+1} · DE → EN", frage=f"Wie heißt „{v['de']}“ auf Englisch?",
            optionen=[v["en"]] + [w["en"] for w in falsch], antwort=v["en"], erklaerung=f"{v['de']} = {v['en']}", stoff=v["u"], sprache=EN)

# ---------- 4: Banked gap fill (Buchsätze) ----------
lueck = [v for v in V if v["ex"]]
for k, v in enumerate(lueck):
    m = re.search(r"\[(.+?)\]", v["ex"]); wort = m.group(1)
    satz = v["ex"].replace(m.group(0), "_____")
    andere = [w for w in lueck if w is not v and re.search(r"\[(.+?)\]", w["ex"]).group(1).lower() != wort.lower()]
    bank = [wort] + [re.search(r"\[(.+?)\]", w["ex"]).group(1) for w in R.sample(andere, 4 if k % 2 else 3)]
    if k % 2 == 0:
        add(typ="auswahl", art="Language in Use · banked gap fill", frage=f"Welches Wort passt in die Lücke?\n„{satz}“",
            optionen=bank, antwort=wort, erklaerung=f"{v['en']} = {v['de']} (Unit {v['u']+1})", stoff=3, sprache=EN)
    else:
        R.shuffle(bank)
        add(typ="eingabe", art="Language in Use · banked gap fill", frage=f"Word bank: {' · '.join(bank)}\nSchreib das passende Wort in die Lücke:\n„{satz}“",
            antwort=[wort], erklaerung=f"{v['en']} = {v['de']} (Unit {v['u']+1})", stoff=3, sprache=EN)

# ---------- 5: Word formation (nur Wörter aus Unit 1–3) ----------
WF = [
    ("THOUGHT", "thoughtful", "It was very _____ of you to send me a card.", 1),
    ("HONEST", "dishonest", "Someone who often lies is _____.", 1),
    ("PATIENT", "impatient", "Don't be so _____! The bus will come soon.", 1),
    ("CONFIDENCE", "confident", "After a lot of practice she felt _____ before the big test.", 1),
    ("RELY", "reliable", "You can always depend on Andy. She is very _____.", 1),
    ("SUPPORT", "supportive", "Good friends are always _____ when you have a problem.", 1),
    ("ADDICT", "addicted", "Some teenagers are _____ to their phones.", 1),
    ("SLIGHT", "slightly", "I'm only _____ nervous before the test.", 1),
    ("STRANGE", "strangers", "Never give your address to _____ on the internet.", 1),
    ("EMPLOY", "employees", "The company has more than 200 _____.", 1),
    ("BEHAVE", "behaviour", "His _____ in class was really rude.", 1),
    ("PRIVATE", "privacy", "Please leave the room and give me some _____.", 1),
    ("GRATE", None, None, 1),
    ("DISTRACT", "distracted", "I lose focus when I get _____ by my phone.", 2),
    ("CHEER", "cheerful", "She is always happy and _____.", 2),
    ("FOCUS", "focused", "You have to stay _____ during the whole exam.", 2),
    ("PLEASE", "pleased", "The teacher's really _____ with your work.", 2),
    ("IMPORTANT", "importance", "Never forget the _____ of a good friend.", 2),
    ("ENTERTAIN", "entertainment", "This is my favourite source of _____.", 2),
    ("KNOW", "knowledge", "You need some _____ of chess for this game.", 2),
    ("CHALLENGE", "challenging", "The task was _____, but we did it.", 2),
    ("EXPECT", "expected", "The results were better than _____.", 2),
    ("SATISFY", "satisfying", "Finishing a difficult puzzle is very _____.", 2),
    ("INCREASE", "increasingly", "The internet is _____ important in our lives.", 2),
    ("PERCENT", "percentage", "What _____ of people plays video games?", 2),
    ("REPRESENT", "representative", "Every class sends one _____ to the panel discussion.", 2),
    ("EXHIBIT", "exhibition", "We saw an _____ about robotics at the museum.", 2),
    ("SIGNIFY", "significant", "There was a _____ change in the figures this year.", 2),
    ("UNDERSTAND", "understanding", "My dad tried very hard to be _____.", 3),
    ("MOST", "mostly", "There are _____ boys in our class.", 3),
    ("ABSOLUTE", "absolutely", "You're _____ right!", 3),
    ("APPEAR", "appearance", "Don't judge people by their _____.", 3),
    ("HELP", "helpless", "I feel so _____ – I wish I could do something.", 3),
    ("USE", "useless", "This old laptop is _____. It can't be fixed.", 3),
    ("VALUE", "valuable", "Some things needn't be expensive to be _____ to you.", 3),
    ("DISAPPOINT", "disappointed", "I was really _____ when my friend let me down.", 3),
    ("ANNOY", "annoyed", "I'm _____ because my brother always takes my things.", 3),
    ("TERROR", "terrified", "As a child, I was _____ of the dark.", 3),
    ("FRIGHT", "frightened", "The little dog was _____ of the thunder.", 3),
    ("FURY", "furious", "She was _____ when she saw the broken window.", 3),
    ("SELF", "selfish", "Don't be so _____ – share your sweets with your sister!", 3),
    ("PRIDE", "proud", "He is _____ of his school marks.", 3),
    ("DISGUST", "disgusting", "This food is _____. I can't eat it.", 3),
    ("FREEZE", "freezing", "Brr! It's _____ cold outside!", 3),
    ("CONFUSE", "confusing", "The new regulations are really _____. Nobody understands them.", 3),
    ("FASHION", "old-fashioned", "My grandpa's mobile phone is very _____.", 3),
    ("EDUCATE", "education", "A good _____ is important for your future.", 3),
    ("EDUCATION", "educational", "Will smaller class sizes improve _____ standards?", 3),
    ("PREPARE", "preparation", "Good _____ is the key to passing an exam.", 3),
    ("RESEARCH", "researcher", "The _____ is developing a new medicine.", 3),
    ("POLITICS", "politician", "The _____ talked about new laws for schools.", 3),
    ("COMPARE", "comparatively", "Our school is _____ large.", 3),
    ("OPTION", "optional", "The debating club is _____. You don't have to go.", 3),
    ("REVISE", "revision", "I have to do some _____ for the test tomorrow.", 3),
    ("ENTER", "entrance", "You have to pass an _____ exam to go to this school.", 3),
    ("PUNCTUAL", "punctual", None, 3),
]
for basis, wort, satz, u in WF:
    if not wort or not satz: continue
    ant = [wort] + ([wort.replace("-", " ")] if "-" in wort else [])
    add(typ="eingabe", art="Language in Use · word formation",
        frage=f"Word formation: Bilde aus dem Wort in Großbuchstaben das passende Wort.\n„{satz}“ ({basis})",
        antwort=ant, erklaerung=f"{basis} → {wort} (Unit {u})", stoff=4, sprache=EN)

# ---------- 6: Listening (Satz wird vorgelesen) ----------
L = [
    ("He felt anxious before the big test.", "How did he feel before the test?", "nervous", ["confident", "cheerful", "bored"], "mc"),
    ("I know I can believe Fred. He's never let me down.", "What does the speaker think about Fred?", "Fred is reliable.", ["Fred is selfish.", "Fred tells on people.", "Fred is a stranger."], "mc"),
    ("My cat always cheers me up when I'm having a bad day.", "What does the cat do?", "It makes the speaker happier.", ["It makes the speaker angry.", "It keeps the speaker awake.", "It gets lost on bad days."], "mc"),
    ("His parents tried to talk him out of getting a tattoo.", "What did his parents want?", "They didn't want him to get a tattoo.", ["They wanted a tattoo too.", "They paid for his tattoo.", "They didn't notice his tattoo."], "mc"),
    ("It took me a while to get used to driving on the left.", "What does the speaker say?", "At first, driving on the left was difficult.", ["Driving on the left was easy from the start.", "The speaker never drives.", "The speaker drives on the right now."], "mc"),
    ("Is Jeff a day student or does he board?", "What does the speaker want to know?", "whether Jeff lives at the school", ["whether Jeff likes board games", "whether Jeff is ill", "whether Jeff is a teacher"], "mc"),
    ("I'm really looking forward to our holiday in Greece.", "How does the speaker feel about the holiday?", "happy and excited", ["worried", "disappointed", "fed up"], "mc"),
    ("This is where we used to eat ice cream when I was a kid.", "What does the speaker mean?", "They often ate ice cream there in the past.", ["They eat ice cream there every day now.", "They have never been there.", "They want to open an ice cream shop."], "mc"),
    ("By the time I got back, everyone was asleep.", "What happened?", "When the speaker came home, everyone was sleeping.", ["Everyone was waiting for the speaker.", "The speaker fell asleep first.", "Nobody was at home."], "mc"),
    ("We won't reach L.A. until 3 a.m.", "When will they arrive in L.A.?", "at 3 o'clock at night", ["at 3 o'clock in the afternoon", "They are already there.", "They left L.A. at 3 a.m."], "mc"),
    ("She suggested going to the Italian restaurant for her birthday.", "What did she do?", "She had an idea where to go for her birthday.", ["She cooked Italian food.", "She forgot her birthday.", "She complained about the restaurant."], "mc"),
    ("What about tonight? I'd be in favour of going to the cinema.", "What does the speaker want to do tonight?", "go to the cinema", ["stay at home", "go to a restaurant", "watch TV"], "mc"),
    ("I'm trying to concentrate on my book, but the TV is too loud.", "What is the problem?", "The TV distracts the speaker.", ["The book is boring.", "The TV is broken.", "The speaker is writing a book."], "mc"),
    ("She passed the exam. In fact, she got an A on it.", "How did she do in the exam?", "very well", ["She failed.", "She didn't take it.", "only just enough"], "mc"),
    ("On average, teenagers spend five hours a day on the internet.", "What does the speaker say?", "Normally, teenagers are online for about five hours a day.", ["Every teenager is online exactly five hours.", "Teenagers are online five days a week.", "Teenagers spend five minutes online."], "mc"),
    ("I'll be a little late; I have to run a few errands first.", "Why will the speaker be late?", "The speaker has to do some jobs first.", ["The speaker is going jogging.", "The speaker is ill.", "The speaker missed the bus."], "mc"),
    ("Apart from tests, I really enjoy going to school.", "What does the speaker think about school?", "The speaker likes school, but not tests.", ["The speaker likes tests most.", "The speaker hates school.", "The speaker doesn't go to school."], "mc"),
    ("I'm fed up with homework. I'll go and watch TV now.", "How does the speaker feel about homework?", "The speaker has had enough of it.", ["The speaker loves homework.", "The speaker has no homework.", "The speaker is proud of the homework."], "mc"),
    ("Sam has been absent from school for three days now.", "What do we learn about Sam?", "Sam hasn't been at school for three days.", ["Sam has been at school for three days.", "Sam is new at the school.", "Sam is three days late with homework."], "mc"),
    ("I spent last night cramming for the test. I hope I'll do well.", "What did the speaker do last night?", "studied a lot for the test", ["went to a party", "slept in", "took the test"], "mc"),
    ("The test was so hard that only fifteen people passed it.", "What do we learn about the test?", "It was difficult and many people failed.", ["Everybody passed it.", "It was very easy.", "Only fifteen people took it."], "mc"),
    ("My parents limit my screen time to two hours a day.", "What is the rule?", "The speaker may use screens for two hours a day at most.", ["The speaker must use screens for two hours.", "The speaker has no screen time.", "The parents use screens for two hours."], "mc"),
    ("I'm not at all worried about getting bad grades.", "How does the speaker feel about grades?", "relaxed", ["terrified", "furious", "disappointed"], "mc"),
    # Multiple matching: Was passt zur Aussage?
    ("Don't punish us for not wearing the school uniform.", "Multiple matching: Worum geht es?", "school rules", ["free time", "the weather", "a birthday"], "mm"),
    ("Friends don't tell on each other!", "Multiple matching: Worum geht es?", "friendship", ["school subjects", "computers", "a holiday"], "mm"),
    ("My laptop couldn't be fixed.", "Multiple matching: Worum geht es?", "a technical problem", ["a school trip", "a new friend", "a diet"], "mm"),
    ("We always have to do what Linda says. She's so bossy.", "Multiple matching: Welches Wort beschreibt Linda?", "bossy", ["shy", "patient", "easy-going"], "mm"),
    ("Why do you have to be so mean to them?", "Multiple matching: Was kritisiert die Person?", "unkind behaviour", ["being late", "bad grades", "a messy room"], "mm"),
    ("My class is going on a field trip next week.", "Multiple matching: Worum geht es?", "a school excursion", ["a sports competition", "an exam", "a computer problem"], "mm"),
    ("You can study law at university.", "Multiple matching: Worum geht es?", "education", ["leisure activities", "the weather", "friendship"], "mm"),
]
for txt, fr, ok, falsch, a in L:
    add(typ="auswahl", art="Listening · " + ("multiple choice" if a == "mc" else "multiple matching"),
        frage=f"🎧 Tippe auf „Anhören“ und hör genau zu.\n{fr}", hoeren=txt,
        optionen=[ok] + falsch, antwort=ok, erklaerung="Satz aus dem Vocabulary (Units 1–3).", stoff=5, sprache=EN)

# ---------- 7: Reading ----------
RD = [
    ("Being bullied by her classmates was hard for Elisa.", "What happened to Elisa?", "Her classmates were mean to her.", ["She was the best in class.", "She bullied her classmates.", "She changed schools."]),
    ("They always provide food and drinks for their guests.", "What do the guests get?", "food and drinks", ["nothing", "presents", "a room"]),
    ("The staff are not happy about the changes.", "Who is unhappy?", "the people who work there", ["the guests", "the students", "the parents"]),
    ("I think I'd like to study abroad one day.", "What would the writer like to do?", "study in another country", ["study at home", "stop studying", "teach abroad"]),
    ("I have relatives in the USA.", "Who lives in the USA?", "members of the writer's family", ["the writer's teachers", "strangers", "the writer"]),
    ("After our phone call, I had to reflect on the things she said.", "What did the writer do after the call?", "thought about what she said", ["forgot what she said", "called her again", "told on her"]),
    ("Don't let go of my hand, OK?", "What does the speaker want?", "Keep holding my hand.", ["Let go of my hand.", "Give me your hand later.", "Wash your hands."]),
    ("The fire fighters rescued a man from a burning building.", "What did the fire fighters do?", "They saved a man.", ["They started a fire.", "They looked for a building.", "They punished a man."]),
    ("Try to keep this advice in mind when you do the task.", "What should you do?", "remember the advice", ["forget the advice", "give advice", "do a different task"]),
    ("Our house has a big garden, but we never make use of it.", "What is true about the garden?", "They never use it.", ["They use it every day.", "It is very small.", "They want to sell it."]),
    ("Texting is very popular among young people.", "Who likes texting?", "many young people", ["only old people", "nobody", "only teachers"]),
    ("The food, for instance, wasn't bad at all.", "What does the writer say about the food?", "It was quite good.", ["It was disgusting.", "There was no food.", "It was too expensive."]),
    ("My favourite snack consists of rice and vegetables.", "What is in the snack?", "rice and vegetables", ["meat and rice", "only vegetables", "ice cream"]),
    ("The school requires you to wear a white shirt.", "What is the rule?", "You must wear a white shirt.", ["You can't wear a white shirt.", "You can wear what you want.", "Only teachers wear white shirts."]),
    ("He always shows off his new clothes.", "What does he do?", "He wants everyone to see his new clothes.", ["He hides his new clothes.", "He gives his clothes away.", "He never buys new clothes."]),
    ("I came across an interesting article.", "How did the writer find the article?", "by chance", ["The teacher gave it to him.", "The writer wrote it.", "The writer was looking for it for weeks."]),
    ("The parents take turns driving the kids to school.", "Who drives the kids?", "the parents, one after the other", ["always the same parent", "the kids themselves", "a bus driver"]),
    ("Austria is divided into nine areas.", "What do we learn about Austria?", "It has nine parts.", ["It has nine neighbours.", "It has nine big cities.", "It is very small."]),
    ("In addition to the flat in Rome, they have a villa in Miami.", "What do they have?", "a flat in Rome and a villa in Miami", ["only a flat in Rome", "only a villa in Miami", "a villa in Rome"]),
    ("Only few students take a foreign language as an elective.", "What is true?", "Not many students choose a foreign language.", ["All students must learn a foreign language.", "Most students choose a foreign language.", "There are no foreign languages at school."]),
    ("He competed with many other candidates for the job.", "What did he do?", "He tried to get the job against many others.", ["He gave the job to others.", "He was the only candidate.", "He left his job."]),
]
for txt, fr, ok, falsch in RD:
    add(typ="auswahl", art="Reading · multiple choice", frage=f"Read: „{txt}“\n{fr}",
        optionen=[ok] + falsch, antwort=ok, erklaerung="Satz aus dem Vocabulary (Units 1–3).", stoff=6, sprache=EN)
MM = [
    ("Tom never lies, not even when it's difficult.", "honest"),
    ("Anna is always on time for every lesson.", "punctual"),
    ("You can always count on Jake. He never lets you down.", "reliable"),
    ("Mia waits calmly, even when the bus is very late.", "patient"),
    ("Ben only thinks about himself and never shares.", "selfish"),
    ("Lisa loves meeting new people and talking to everyone.", "outgoing"),
    ("Max is relaxed about everything and never makes a fuss.", "easy-going"),
    ("Our teacher has lots of rules and gives extra homework if you break them.", "strict"),
    ("Sam never says please or thank you.", "rude"),
    ("Emma jumped into the cold water to rescue a little dog.", "brave"),
    ("Grandpa sent me a card because he knew I was sad.", "thoughtful"),
    ("Leo studies every evening and always does his homework.", "hard-working"),
    ("Jenny is in a bad mood all the time.", "bad-tempered"),
    ("Paul always tells everybody what to do.", "bossy"),
]
alle_adj = [w for _, w in MM]
for txt, w in MM:
    falsch = R.sample([x for x in alle_adj if x != w], 3)
    add(typ="auswahl", art="Reading · multiple matching", frage=f"Read: „{txt}“\nWhich word matches the person?",
        optionen=[w] + falsch, antwort=w, erklaerung=f"{w} – siehe Vocabulary Unit 1/3.", stoff=6, sprache=EN)

# ---------- 8: Writing (offen, englisch) ----------
def rx(*w): return list(w)
OFFEN = [
    (7, "Blog post: Write 3–4 sentences about your best friend. Use at least three of these: to depend on, to stand by, to have sth. in common, to keep a secret, reliable, honest.",
     [("to depend on", rx(r"depend")), ("to stand by", rx(r"stand(s|ing)? by", r"stood by")), ("to have sth. in common", rx(r"in common")),
      ("to keep a secret", rx(r"(keep|keeps|kept) (a |my |our )?secret")), ("reliable", rx(r"reliable")), ("honest", rx(r"honest"))], 3,
     "My best friend is Max. We have a lot in common – we both love football. I can always depend on him and he is very honest. He always stands by me and he can keep a secret."),
    (7, "Blog comment: A blogger writes „Schools should require uniforms.“ Write a comment (2–4 sentences): give your opinion, a reason and an example. Use: to be in favour of / I can't go along with that / besides / for instance / therefore.",
     [("Meinung (I'm in favour of … / I can't go along with …)", rx(r"in favour", r"go along with", r"I (don't )?(think|agree)")), ("Begründung (besides / therefore / because)", rx(r"besides", r"therefore", r"because")),
      ("Beispiel (for instance)", rx(r"for instance", r"for example")), ("Thema Uniform", rx(r"uniform"))], 3,
     "I can't go along with that. Students should be allowed to wear what they like. Besides, uniforms are often outdated. For instance, at my school we don't wear uniforms and nobody makes a fuss."),
    (7, "Blog post: Write about your free time (3–4 sentences). Use at least three of these: leisure activity, used to, to sleep in, to relax, time off, to socialise.",
     [("leisure activity", rx(r"leisure")), ("used to", rx(r"used to")), ("to sleep in", rx(r"sle(e|p)p?s? in", r"slept in")), ("to relax", rx(r"relax")),
      ("time off", rx(r"time off")), ("to socialise", rx(r"sociali[sz]e"))], 3,
     "My favourite leisure activity is football. I used to play tennis, but now I prefer football. On Sundays I sleep in and relax. I like to socialise with my friends after school."),
    (7, "Blog comment: Your friend writes „I'm so anxious about my new school.“ Answer with 2–4 sentences and give some advice. Use: to fit in, to cheer sb. up, to calm down, to make new friends / to hang out.",
     [("to fit in", rx(r"fit in")), ("to cheer up", rx(r"cheer")), ("to calm down", rx(r"calm")), ("Rat geben (you should / don't worry)", rx(r"should", r"don'?t worry", r"advice", r"try to")),
      ("to hang out / friends", rx(r"hang(s|ing)? out", r"friend"))], 3,
     "Don't worry, you will fit in quickly! Try to calm down and just be yourself. You should join a club and hang out with your classmates. I'm sure they will cheer you up."),
    (7, "Blog post: Describe your school (3–4 sentences). Use at least three of these: core subject, elective, extracurricular activity, strict, to attend, field trip.",
     [("core subject", rx(r"core subject")), ("elective", rx(r"elective")), ("extracurricular activity", rx(r"extracurricular")), ("strict", rx(r"strict")),
      ("to attend", rx(r"attend")), ("field trip", rx(r"field trip"))], 3,
     "I attend a grammar school in Austria. My core subjects are German, English and Maths. Our teachers are quite strict. I take Spanish as an elective, and next week we are going on a field trip."),
    (7, "Blog comment: „Teenagers spend too much time online.“ Do you agree? Write 2–4 sentences. Use: on average, at least, in fact, to limit, increasingly.",
     [("on average", rx(r"on average")), ("at least", rx(r"at least")), ("in fact", rx(r"in fact")), ("to limit", rx(r"limit")), ("increasingly", rx(r"increasingly"))], 3,
     "I partly agree. On average, teenagers spend at least three hours a day online. In fact, the internet is increasingly important for school too. But parents should limit screen time."),
    (7, "Blog post: Give tips for preparing for a test (3–4 sentences). Use at least three of these: to revise, to cram, to do some revision, to concentrate on, to lose focus, to get distracted, to pass.",
     [("revise / revision", rx(r"revis")), ("to cram", rx(r"cram")), ("to concentrate on", rx(r"concentrat")), ("to lose focus", rx(r"lose focus", r"lost focus")),
      ("distracted", rx(r"distract")), ("to pass", rx(r"pass"))], 3,
     "Start to revise a week before the test – don't cram the night before. Put your phone away, so you don't get distracted. Concentrate on one topic at a time. Then you will pass the test."),
    (7, "Blog comment: Your online lesson didn't work. Write 2–3 sentences about the problems. Use at least two of these: to mute/unmute the microphone, to reboot the computer, flickering, to blur the background, to fix.",
     [("mute / unmute", rx(r"mute")), ("reboot", rx(r"reboot")), ("flickering", rx(r"flicker")), ("blur the background", rx(r"blur")), ("fix", rx(r"fix"))], 2,
     "First I forgot to unmute my microphone. Then the screen was flickering, so I had to reboot the computer. In the end my dad fixed it."),
    (0, "Use „to let sb. down“ in your own sentence (Unit 1).",
     [("let … down", rx(r"\blet(s|ting)? (\w+ )?down"))], 1, "My best friend has never let me down."),
    (0, "Use „to look forward to sth.“ in your own sentence (Unit 1).",
     [("look(ing) forward to", rx(r"look(s|ing|ed)? forward to"))], 1, "I'm really looking forward to the Christmas holidays."),
    (1, "Use „to get stuck“ in your own sentence (Unit 2).",
     [("get / got stuck", rx(r"(get|gets|got|getting) stuck"))], 1, "We got stuck in the mud on our way home."),
    (1, "Use „to be allowed to“ in your own sentence (Unit 2).",
     [("(not) allowed to", rx(r"allowed to"))], 1, "We aren't allowed to use our phones in class."),
    (2, "Use „to be fed up with sth.“ in your own sentence (Unit 3).",
     [("fed up with", rx(r"fed up with"))], 1, "I'm fed up with the rain."),
    (2, "Use „apart from“ in your own sentence (Unit 3).",
     [("apart from", rx(r"apart from"))], 1, "Apart from Maths, I like all my subjects."),
]
for st, fr, kern, mindest, muster in OFFEN:
    add(typ="offen", art="Writing · " + ("blog post" if "post" in fr.split(":")[0] else "blog comment") if st == 7 else "Eigener Satz",
        frage=fr + "\n(Schreib auf Englisch.)", kern=[{"t": t, "w": w} for t, w in kern], mindest=mindest,
        muster=muster, antwort=muster, erklaerung="", stoff=st, sprache=EN)

# ---------- Test (Vorlage; testZiehen stellt jedes Mal neu zusammen) ----------
def zieh(st, n, typ=None):
    p = [q for q in F if q["stoff"] == st and (typ is None or q["typ"] == typ)]
    return R.sample(p, n)
test = zieh(0, 3) + zieh(1, 3) + zieh(2, 3) + zieh(3, 3) + zieh(4, 3) + zieh(5, 2) + zieh(6, 2) + zieh(7, 1, "offen")

# ---------- Wissen: eine Karte je Punkt der Stoffabgrenzung ----------
def liste(u, n=None):
    return [f"{v['en']} – {v['de']}" for v in V if v["u"] == u][:n]
def gruppen(u, k=8):
    l = liste(u); return [" · ".join(l[i:i+k]) for i in range(0, len(l), k)]
wissen = [
    {"titel": "1 · Unit 1 – Wortschatz", "kurz": "Freundschaft, Beziehungen, Internat & Schüleraustausch",
     "problem": "Stoffabgrenzung: „topics: U 1–3“. Hier alle Vokabeln aus Unit 01 (Vocabulary-Seiten im Buch).",
     "text": gruppen(0), "schritte": ["Englisch abdecken, Deutsch lesen, Englisch sagen.", "Bei Verben das „sb./sth.“ mitlernen (to let sb. down, to talk sb. out of sth.).", "Die Beispielsätze aus dem Buch laut lesen – sie kommen im Lückentext vor."],
     "fehler": ["to tell on sb. = jmdn. verpetzen (nicht „erzählen“).", "to care for sb. heißt hier „jmdn. gernhaben“.", "kind = freundlich (nicht „Kind“)."],
     "merke": "Phrasal verbs ganz lernen: let down, cheer up, calm down, catch up, turn on, stand by.", "stichworte": ["Unit 1"]},
    {"titel": "2 · Unit 2 – Wortschatz", "kurz": "Freizeit, Konzentration, Statistik & Diskussion",
     "problem": "Stoffabgrenzung: „topics: U 1–3“. Hier alle Vokabeln aus Unit 02, soweit auf den Fotos lesbar.",
     "text": gruppen(1), "schritte": ["Wörter für Statistik zusammen lernen: bar chart, percentage, figure, on average, at least, among.", "Diskussions-Wörter: panel discussion, representative, to suggest, benefit, to be in favour of.", "Bildbeschreibung: foreground/background, upper/lower left/right corner, to appear."],
     "fehler": ["used to do sth. = früher getan haben (nicht „gewohnt sein“ – das ist to get used to sth. aus Unit 1).", "by the time heißt hier „als“.", "move heißt hier (Schach-)Zug."],
     "merke": "Zahlen beschreiben: on average · at least · among · percentage · figures.", "stichworte": ["Unit 2"]},
    {"titel": "3 · Unit 3 – Wortschatz", "kurz": "Schule, Schulsysteme, Aussehen & Charakter, Technik",
     "problem": "Stoffabgrenzung: „topics: U 1–3“. Hier alle Vokabeln aus Unit 03.",
     "text": gruppen(2), "schritte": ["Schulwörter BE/AE paarweise lernen: primary/elementary school, secondary/high school, headteacher/principal, caretaker/janitor, form teacher/homeroom teacher.", "Charakter-Adjektive mit Gegenteil lernen: brave – frightened, outgoing – shy, easy-going – bossy.", "Verbindungswörter fürs Schreiben: besides, for instance, therefore, whether, no matter what, apart from, in addition to."],
     "fehler": ["to argue sth. heißt hier „etw. begründen“.", "mean = gemein; mute = stumm.", "grade (AE) = Jahrgang oder Schulnote; form (BE) = Klasse."],
     "merke": "Gefühle steigern: frightened → terrified, annoyed → furious.", "stichworte": ["Unit 3"]},
    {"titel": "4 · Language in Use: banked gap fill", "kurz": "Lückentext mit Wortauswahl",
     "problem": "Stoffabgrenzung: „LiU: banked gap fill“. Du bekommst eine Wortliste (word bank) und setzt die Wörter in die Lücken.",
     "text": ["Geübt wird mit den Beispielsätzen aus dem Vocabulary (Units 1–3).", "Achte auf die Form: Vergangenheit (rescued, slid, achieved), Mehrzahl (relatives, errands, figures), -ing (cramming).", "Beispiel: „We got _____ in traffic.“ → stuck. „By the _____ I got back, everyone was asleep.“ → time."],
     "schritte": ["Ganzen Satz lesen.", "Wortart überlegen: Nomen, Verb, Adjektiv?", "Wort aus der Bank einsetzen und Form prüfen.", "Satz nochmal lesen – klingt er richtig?"],
     "fehler": ["Form vergessen (rescue statt rescued).", "Wort zweimal verwenden – jedes Wort aus der Bank passt meist nur einmal."],
     "merke": "Erst die Wortart, dann das Wort.", "stichworte": ["gap fill"]},
    {"titel": "5 · Language in Use: word formation", "kurz": "Aus einem Wort ein neues bilden",
     "problem": "Stoffabgrenzung: „LiU: word formation“. Aus dem Wort in GROSSBUCHSTABEN bildest du das Wort, das in den Satz passt.",
     "text": ["Alle Lösungen sind Wörter aus Unit 1–3.", "Adjektive: THOUGHT → thoughtful, HELP → helpless, USE → useless, VALUE → valuable, RELY → reliable, SUPPORT → supportive, SELF → selfish.",
              "Gegenteil mit dis-/im-: HONEST → dishonest, PATIENT → impatient (steht im Buch als „opp.“).", "Nomen: IMPORTANT → importance, APPEAR → appearance, KNOW → knowledge, BEHAVE → behaviour, PREPARE → preparation, ENTERTAIN → entertainment, EDUCATE → education.",
              "Gefühle (-ed) und Dinge (-ing): annoyed, disappointed, frightened, terrified, pleased, distracted – aber confusing, challenging, satisfying, disgusting.", "Adverbien: INCREASE → increasingly, MOST → mostly, ABSOLUTE → absolutely, SLIGHT → slightly, COMPARE → comparatively.",
              "Personen: RESEARCH → researcher, POLITICS → politician, EMPLOY → employee, STRANGE → stranger, REPRESENT → representative."],
     "schritte": ["Welche Wortart braucht die Lücke?", "Endung wählen (-ful, -less, -able, -ance, -ment, -ion, -ly, -er).", "Mehrzahl oder Gegenteil (dis-/im-) nötig?"],
     "fehler": ["-ed und -ing verwechseln: I'm confused – it's confusing.", "behaviour mit „our“ (britisch)."],
     "merke": "Person fühlt -ed, Sache ist -ing.", "stichworte": ["word formation", "Großbuchstaben"]},
    {"titel": "6 · Listening", "kurz": "multiple choice, multiple matching",
     "problem": "Stoffabgrenzung: „L: multiple choice, multiple matching“. Die App liest Sätze aus dem Vocabulary vor, du wählst die passende Antwort.",
     "text": ["Multiple choice: Nach dem Hören die richtige von vier Antworten wählen.", "Multiple matching: Aussage einem Thema oder einer Person zuordnen.", "Die Antworten verwenden oft andere Wörter als der Text: „He's never let me down“ → „Fred is reliable“."],
     "schritte": ["Frage und Antworten zuerst lesen.", "Auf „Anhören“ tippen.", "Nochmal anhören – oder 🐢 langsam.", "Antwort wählen, die dieselbe Bedeutung hat."],
     "fehler": ["Antwort wählen, nur weil ein Wort aus dem Text darin vorkommt."], "merke": "Bedeutung zählt, nicht gleiche Wörter.", "stichworte": ["Listening", "Anhören"]},
    {"titel": "7 · Reading", "kurz": "multiple matching, multiple choice",
     "problem": "Stoffabgrenzung: „R: multiple matching, multiple choice“. Geübt mit den Beispielsätzen aus dem Vocabulary und Personenbeschreibungen mit den Adjektiven aus Unit 1 und 3.",
     "text": ["Multiple choice: Satz lesen, die Antwort mit derselben Bedeutung wählen.", "Multiple matching: Beschreibung → passendes Wort, z. B. „never lies“ → honest, „always on time“ → punctual, „always tells everybody what to do“ → bossy."],
     "schritte": ["Text genau lesen.", "Schlüsselwörter suchen.", "Falsche Antworten ausschließen."],
     "fehler": ["Nur den Anfang des Satzes lesen."], "merke": "Schlüsselwort finden – dann passt meist nur eine Antwort.", "stichworte": ["Reading", "Read:"]},
    {"titel": "8 · Writing: blog post, blog comment", "kurz": "Mit den Wörtern aus Unit 1–3 schreiben",
     "problem": "Stoffabgrenzung: „W: blog post, blog comment“. Die App prüft, ob du die verlangten Wörter aus Unit 1–3 verwendest, und zeigt eine Musterlösung.",
     "text": ["Blog post = du schreibst selbst über ein Thema (Freund, Freizeit, Schule, Lerntipps).", "Blog comment = du antwortest auf den Beitrag von jemand anderem und sagst deine Meinung.",
              "Meinung: I'm in favour of … / I can't go along with that.", "Begründen und Beispiele: besides, therefore, for instance, in fact, apart from, in addition to."],
     "schritte": ["Aufgabe lesen: post oder comment?", "Die verlangten Wörter abhaken.", "Meinung – Grund – Beispiel.", "Am Ende nochmal durchlesen."],
     "fehler": ["Die vorgegebenen Wörter nicht verwenden.", "Nur Stichworte statt ganzer Sätze."],
     "merke": "Meinung – Grund – Beispiel.", "stichworte": ["Writing", "blog"]},
]

# ---------- Podcast: eine Folge je Punkt ----------
def pod_vok(u, intro):
    l = [v for v in V if v["u"] == u]
    t = [intro]
    for v in l[::3]:
        t.append(f"{v['en'].replace('sb.', 'somebody').replace('sth.', 'something')}. Das heißt: {v['de'].replace('jmdm.', 'jemandem').replace('jmdn.', 'jemanden').replace('jmds.', 'jemandes').replace('etw.', 'etwas')}.")
        if v["ex"]: t.append("Im Buch steht: " + v["ex"].replace("[", "").replace("]", ""))
    t.append("Das war nur ein Teil. Die ganze Liste findest du in der Wissen-Karte, und in den Übungen kommen alle Wörter dran.")
    return "\n".join(t)
podcast = {"titel": "Englisch-Schularbeit 4.12. – Podcast", "kurz": "Acht kurze Folgen, genau nach der Stoffabgrenzung an der Tafel.", "kapitel": [
    {"titel": "Folge 1 · Unit 1 Wortschatz", "text": pod_vok(0, "Servus Elias! Willkommen zum Englisch-Podcast für die Schularbeit am Freitag, 4. Dezember.\nAn der Tafel stand: Topics Unit 1 bis 3, Niveau B1. Wir fangen mit Unit 1 an: Freundschaft und Beziehungen.\nIch sage das englische Wort, dann die deutsche Bedeutung. Sprich das Englische laut mit.")},
    {"titel": "Folge 2 · Unit 2 Wortschatz", "text": pod_vok(1, "Folge zwei: Unit 2. Hier geht es um Freizeit, Konzentration und um Zahlen und Diagramme.")},
    {"titel": "Folge 3 · Unit 3 Wortschatz", "text": pod_vok(2, "Folge drei: Unit 3. Schule, Schulsysteme in England und Amerika, Aussehen, Charakter und Computer.")},
    {"titel": "Folge 4 · Banked gap fill", "text": "Folge vier: Language in Use, der Lückentext mit Wortauswahl.\nDu bekommst eine Liste mit Wörtern, die sogenannte word bank, und einen Text mit Lücken.\nZuerst liest du den ganzen Satz. Dann überlegst du: Fehlt ein Nomen, ein Verb oder ein Adjektiv?\nDann suchst du das Wort in der Liste und schaust auf die Form. Ein Beispiel aus dem Buch: The fire fighters, Lücke, a man from a burning building. Die Antwort ist rescued, in der Vergangenheit.\nNoch eins: We got, Lücke, in traffic. Richtig: stuck.\nUnd: By the, Lücke, I got back, everyone was asleep. Richtig: time.\nMerke: Erst die Wortart, dann das Wort, dann die Form."},
    {"titel": "Folge 5 · Word formation", "text": "Folge fünf: Word formation, also Wortbildung.\nIn Großbuchstaben steht ein Wort, und du musst daraus das passende Wort für den Satz machen.\nAdjektive bekommen oft Endungen: thought wird thoughtful, help wird helpless, use wird useless, value wird valuable, rely wird reliable.\nDas Gegenteil steht im Buch mit opp.: honest, dishonest. Patient, impatient.\nNomen: important wird importance, appear wird appearance, know wird knowledge, prepare wird preparation, entertain wird entertainment.\nGanz wichtig: Eine Person fühlt sich annoyed, disappointed oder terrified, mit e d. Eine Sache ist confusing, challenging oder disgusting, mit i n g.\nAdverbien enden auf l y: increasingly, mostly, absolutely, slightly.\nUnd Personen: researcher, politician, employee, stranger."},
    {"titel": "Folge 6 · Listening", "text": "Folge sechs: Listening. Bei der Schularbeit gibt es multiple choice und multiple matching.\nTipp eins: Lies zuerst die Fragen und die Antworten, bevor du zuhörst.\nTipp zwei: Die richtige Antwort sagt oft dasselbe mit anderen Wörtern. Wenn jemand sagt: He's never let me down, dann ist die Antwort: He is reliable.\nTipp drei: Vorsicht bei Antworten, in denen genau ein Wort aus dem Text vorkommt. Das ist oft die Falle.\nIn der App tippst du auf Anhören. Mit der Schildkröte hörst du es langsamer."},
    {"titel": "Folge 7 · Reading", "text": "Folge sieben: Reading, wieder multiple matching und multiple choice.\nBeim multiple matching ordnest du Beschreibungen zu. Zum Beispiel: Tom never lies. Das passt zu honest. Anna is always on time: punctual. Paul always tells everybody what to do: bossy.\nBeim multiple choice liest du einen Satz und wählst die Antwort mit derselben Bedeutung. I came across an interesting article heißt: Ich habe den Artikel zufällig gefunden.\nSuch Schlüsselwörter und schließ falsche Antworten aus."},
    {"titel": "Folge 8 · Writing", "text": "Letzte Folge: Writing. Laut Tafel kommen ein blog post und ein blog comment.\nBeim blog post schreibst du selbst über ein Thema, zum Beispiel über deinen besten Freund, deine Freizeit oder deine Schule.\nBeim blog comment antwortest du auf einen Beitrag und sagst deine Meinung.\nNimm Wörter aus den Units: I'm in favour of, oder: I can't go along with that. Zum Begründen: besides, therefore, for instance, in fact.\nDas Rezept: Meinung, Grund, Beispiel.\nViel Erfolg bei der Schularbeit, Elias!"},
]}

paket = {
    "paket": PAKET, "kapitel": "Units 1–3 – Schularbeit 4.12.", "datum": "2026-11-29",
    "quelle": "Vocabulary Unit 01–03 (5 Buchfotos) + Tafelbild Stoffabgrenzung",
    "teststoff": {"termin": "2026-12-04", "titel": "1. Englisch-Schularbeit am 4.12.", "quelle": "Tafelbild (Foto vom 29.11.): topics U 1–3, B1", "punkte": PUNKTE},
    "fragen": F, "test": {"titel": "Probe-Schularbeit Englisch 4.12. – Units 1–3", "fragen": test},
    "wissen": wissen, "podcast": podcast,
}
ziel = os.path.join(HIER, "material", "elias", "englisch", PAKET + ".json")
os.makedirs(os.path.dirname(ziel), exist_ok=True)
json.dump(paket, open(ziel, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
from collections import Counter
print(len(V), "Vokabeln,", len(F), "Fragen", Counter(q["stoff"] for q in F), Counter(q["typ"] for q in F), "Test", len(test))
