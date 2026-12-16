"""New cards, 16 Dec 2026. Appends to content/cards/*.json (skips ids that already exist)."""
import json
from common import *
SEP = lambda slug, title: S(title, "Stanford Encyclopedia of Philosophy", f"https://plato.stanford.edu/entries/{slug}/")
BRIT = lambda title, path: S(title, "Encyclopaedia Britannica", f"https://www.britannica.com/{path}")
GALLICA = S("Éditions anciennes numérisées", "Gallica — BnF", "https://gallica.bnf.fr")

new = {
"books": [
 dict(card("bk-021", "books", ("Cicéron, Des devoirs", "Cicero, On Duties"),
  ("Écrit en 44 av. J.-C., dans les mois qui suivent l'assassinat de César, le traité Des devoirs est adressé par Cicéron à son fils Marcus, qui étudie à Athènes. S'inspirant des stoïciens, il y distingue l'honnête et l'utile, et soutient qu'il ne peut y avoir de véritable conflit entre eux : ce qui est malhonnête ne saurait être vraiment utile, en politique comme ailleurs. Cicéron est assassiné l'année suivante sur ordre de Marc Antoine. Le livre, l'un des premiers textes antiques imprimés, fut un manuel de morale pour les élites de la Renaissance.",
   "Written in 44 BC, in the months after Caesar's assassination, the treatise On Duties is addressed by Cicero to his son Marcus, who was studying in Athens. Drawing on the Stoics, he distinguishes the honourable from the useful and argues that there can be no real conflict between them: what is dishonourable cannot be truly useful, in politics as elsewhere. Cicero was murdered the following year on Mark Antony's orders. The book, one of the first ancient texts to be printed, became a moral handbook for the elites of the Renaissance."),
  ("Pour Cicéron, l'utile ne s'oppose jamais à l'honnête.", "For Cicero, the useful never truly clashes with the honourable."),
  quiz(("À qui Cicéron adresse-t-il le traité Des devoirs ?", "To whom does Cicero address On Duties?"),
       [("À son ami Atticus", "His friend Atticus"), ("À son fils Marcus", "His son Marcus"), ("À Brutus", "Brutus"), ("À Octave", "Octavian")],
       1, ("Marcus étudiait alors la philosophie à Athènes.", "Marcus was then studying philosophy in Athens.")),
  [BRIT("Cicero", "biography/Cicero"), GALLICA],
  tags=["antiquité", "rome", "pouvoir"]),
  book={"author": "Cicéron", "year": "44 av. J.-C.", "originalTitle": "De officiis"}),
],
"geopolitics": [
 card("geo-021", "geopolitics", ("Les îles Kouriles", "The Kuril Islands"),
  ("L'archipel des Kouriles s'étire entre l'île japonaise d'Hokkaidō et la péninsule russe du Kamtchatka. L'Union soviétique s'en empare à la fin de la Seconde Guerre mondiale, en 1945. Le Japon revendique les quatre îles les plus méridionales, qu'il appelle « Territoires du Nord » ; Moscou les considère comme acquises légitimement à l'issue de la guerre. En 1956, une déclaration commune met fin à l'état de guerre et prévoit la restitution de deux îles après la signature d'un traité de paix, qui n'a jamais été conclu.",
   "The Kuril archipelago stretches between the Japanese island of Hokkaido and Russia's Kamchatka Peninsula. The Soviet Union seized it at the end of the Second World War, in 1945. Japan claims the four southernmost islands, which it calls the “Northern Territories”; Moscow regards them as legitimately acquired at the end of the war. In 1956 a joint declaration ended the state of war and provided for two islands to be returned once a peace treaty was signed, but none has ever been concluded."),
  ("Quatre îles qui empêchent depuis 1945 une paix en bonne et due forme.", "Four islands that have blocked a formal peace since 1945."),
  quiz(("Quel texte mit fin à l'état de guerre entre le Japon et l'URSS ?", "Which document ended the state of war between Japan and the USSR?"),
       [("Le traité de San Francisco (1951)", "The Treaty of San Francisco (1951)"), ("Les accords de Yalta (1945)", "The Yalta agreements (1945)"), ("La déclaration commune de 1956", "The 1956 Joint Declaration"), ("Le traité de Portsmouth (1905)", "The Treaty of Portsmouth (1905)")],
       2, ("L'URSS n'avait pas signé le traité de San Francisco.", "The USSR had not signed the Treaty of San Francisco.")),
  [BRIT("Kuril Islands", "place/Kuril-Islands")],
  facts_as_of="2026-12-16", tags=["asie", "japon", "russie"]),
],
"music": [
 card("mus-021", "music", ("Schubert et le lied", "Schubert and the Lied"),
  ("Viennois mort à trente et un ans, Franz Schubert (1797–1828) a composé plus de six cents lieder, ces mélodies pour voix et piano sur des poèmes allemands. À dix-huit ans, il met en musique Le Roi des aulnes de Goethe, où le piano galope sous la voix d'un enfant qui meurt. Ses cycles, La Belle Meunière et Le Voyage d'hiver, sur des poèmes de Wilhelm Müller, racontent l'errance et le désespoir. Admiré d'un cercle d'amis réunis lors des « schubertiades », il fut porteur de flambeau aux funérailles de Beethoven et repose près de lui.",
   "A Viennese who died at thirty-one, Franz Schubert (1797–1828) wrote more than six hundred Lieder, songs for voice and piano on German poems. At eighteen he set Goethe's Erlkönig, in which the piano gallops beneath the voice of a dying child. His cycles, Die schöne Müllerin and Winterreise, on poems by Wilhelm Müller, tell of wandering and despair. Admired by a circle of friends who gathered for “Schubertiades”, he was a torchbearer at Beethoven's funeral and lies near him."),
  ("Six cents mélodies en une vie de trente et un ans.", "Six hundred songs in a life of thirty-one years."),
  quiz(("De quel poète est Le Roi des aulnes mis en musique par Schubert ?", "Who wrote the poem Erlkönig that Schubert set to music?"),
       [("Goethe", "Goethe"), ("Schiller", "Schiller"), ("Heine", "Heine"), ("Wilhelm Müller", "Wilhelm Müller")],
       0, ("Müller est l'auteur des poèmes du Voyage d'hiver.", "Müller wrote the poems of Winterreise.")),
  [BRIT("Franz Schubert", "biography/Franz-Schubert"), S("Schubert", "Philharmonie de Paris", "https://philharmoniedeparis.fr")],
  tags=["romantisme", "lied", "vienne"]),
],
"philosophy": [
 card("ph-021", "philosophy", ("Bergson et la durée", "Bergson and duration"),
  ("Pour Henri Bergson (1859–1941), le temps des horloges, découpé en instants identiques, n'est qu'une image de l'espace. Le temps vécu, la « durée », est au contraire continu et qualitatif : chaque moment se fond dans le suivant, comme les notes d'une mélodie. Cette idée, exposée dès 1889 dans l'Essai sur les données immédiates de la conscience, mène à L'Évolution créatrice (1907) et à son « élan vital ». Ses cours au Collège de France attiraient les foules, et il reçut le prix Nobel de littérature en 1927.",
   "For Henri Bergson (1859–1941), clock time, cut into identical instants, is merely an image of space. Lived time, “duration”, is by contrast continuous and qualitative: each moment melts into the next, like the notes of a melody. This idea, set out as early as 1889 in Time and Free Will, led to Creative Evolution (1907) and its “élan vital”. His lectures at the Collège de France drew crowds, and he received the Nobel Prize in Literature in 1927."),
  ("Le temps vécu n'est pas celui des horloges.", "Lived time is not clock time."),
  quiz(("Quel prix Bergson reçut-il en 1927 ?", "Which prize did Bergson receive in 1927?"),
       [("Le prix Goncourt", "The Prix Goncourt"), ("Le prix Nobel de la paix", "The Nobel Peace Prize"), ("Le prix Nobel de littérature", "The Nobel Prize in Literature"), ("Le prix de Rome", "The Prix de Rome")],
       2, ("Un philosophe distingué par le Nobel de littérature : le cas est rare.", "A philosopher honoured with the Nobel for literature: a rare case.")),
  [SEP("bergson", "Henri Bergson")], tags=["xxe", "france", "temps"]),
],
"politics": [
 card("pol-021", "politics", ("L'impeachment aux États-Unis", "Impeachment in the United States"),
  ("La Constitution américaine permet de destituer le président pour « trahison, corruption ou autres crimes et délits graves ». La Chambre des représentants vote la mise en accusation à la majorité simple ; le Sénat juge, sous la présidence du chef de la Cour suprême, et doit réunir les deux tiers des sénateurs présents pour condamner. Andrew Johnson en 1868, Bill Clinton en 1998 et Donald Trump à deux reprises ont été mis en accusation, mais aucun n'a été destitué ; Richard Nixon a démissionné en 1974 avant le vote. Procédure judiciaire ou arme politique : le débat revient à chaque fois.",
   "The US Constitution allows the President to be removed for “treason, bribery, or other high crimes and misdemeanors”. The House of Representatives votes to impeach by simple majority; the Senate tries the case, with the Chief Justice presiding, and needs two thirds of the senators present to convict. Andrew Johnson in 1868, Bill Clinton in 1998 and Donald Trump twice were impeached, but none was removed; Richard Nixon resigned in 1974 before the vote. Judicial procedure or political weapon: the debate returns every time."),
  ("Mis en accusation, oui ; destitué, jamais encore.", "Impeached, yes; removed, never yet."),
  quiz(("Quelle majorité faut-il au Sénat pour destituer le président ?", "What Senate majority is needed to remove the President?"),
       [("La majorité simple", "A simple majority"), ("Les trois cinquièmes", "Three fifths"), ("Les deux tiers", "Two thirds"), ("L'unanimité", "Unanimity")],
       2, ("La Chambre, elle, met en accusation à la majorité simple.", "The House impeaches by simple majority.")),
  [S("Impeachment", "United States Senate", "https://www.senate.gov"), S("Constitution Annotated", "Library of Congress", "https://www.loc.gov")],
  tags=["états-unis", "institutions", "débat"]),
],
}

import pathlib
root = pathlib.Path(__file__).resolve().parent.parent
for topic, cards in new.items():
    p = root / "cards" / f"{topic}.json"
    data = json.loads(p.read_text())
    ids = {c["id"] for c in data}
    added = [c for c in cards if c["id"] not in ids]
    data += added
    p.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print(topic, "+", len(added))
