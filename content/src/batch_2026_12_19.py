"""New cards, 19 Dec 2026. Appends to content/cards/*.json (skips ids that already exist)."""
import json
from common import *
SEP = lambda slug, title: S(title, "Stanford Encyclopedia of Philosophy", f"https://plato.stanford.edu/entries/{slug}/")
BRIT = lambda title, path: S(title, "Encyclopaedia Britannica", f"https://www.britannica.com/{path}")
GALLICA = S("Éditions anciennes numérisées", "Gallica — BnF", "https://gallica.bnf.fr")

new = {
"art": [
 card("art-024", "art", ("Chardin, la poésie des choses", "Chardin, the poetry of things"),
  ("Jean Siméon Chardin (1699–1779) entre à l'Académie royale en 1728 comme peintre d'animaux et de fruits, en présentant La Raie, aujourd'hui au Louvre. Loin des grands sujets d'histoire, il peint des natures mortes, des cuisines, des enfants absorbés dans leurs jeux, des servantes au travail, avec une lumière douce et une matière grenue. Le philosophe Diderot, dans ses Salons, admire cette magie du quotidien. À la fin de sa vie, il se tourne vers le pastel et laisse de saisissants autoportraits.",
   "Jean Siméon Chardin (1699–1779) entered the Royal Academy in 1728 as a painter of animals and fruit, presenting The Ray, now in the Louvre. Far from grand history subjects, he painted still lifes, kitchens, children absorbed in their games and servants at work, with soft light and a granular surface. The philosopher Diderot, in his Salons, admired this magic of everyday life. Late in life he turned to pastel and left striking self-portraits."),
  ("Une cruche, un verre d'eau, et toute la lumière du monde.", "A jug, a glass of water, and all the light in the world."),
  quiz(("Quel tableau Chardin présente-t-il pour entrer à l'Académie en 1728 ?", "Which painting did Chardin present to enter the Academy in 1728?"),
       [("Le Bénédicité", "Saying Grace"), ("La Raie", "The Ray"), ("Le Château de cartes", "The House of Cards"), ("La Pourvoyeuse", "The Return from Market")],
       1, ("Le tableau est conservé au Louvre.", "The painting is kept in the Louvre.")),
  [BRIT("Jean-Siméon Chardin", "biography/Jean-Simeon-Chardin"), S("La Raie", "Musée du Louvre", "https://www.louvre.fr")],
  tags=["xviiie", "nature morte", "peinture"]),
],
"books": [
 dict(card("bk-023", "books", ("Madame de Sévigné, Lettres", "Madame de Sévigné, Letters"),
  ("Quand sa fille, devenue comtesse de Grignan, part pour la Provence en 1671, Marie de Rabutin-Chantal, marquise de Sévigné (1626–1696), commence avec elle une correspondance qui durera un quart de siècle. Nouvelles de la cour et de Paris, procès de Fouquet, suicide du maître d'hôtel Vatel à Chantilly, lectures, chagrins et tendresse : ces lettres vives et spirituelles, jamais destinées à la publication, ne paraissent qu'après sa mort, à partir de 1725. Elles sont devenues le modèle de l'art épistolaire français.",
   "When her daughter, now Countess of Grignan, left for Provence in 1671, Marie de Rabutin-Chantal, Marquise de Sévigné (1626–1696), began a correspondence with her that would last a quarter of a century. News of the court and of Paris, Fouquet's trial, the suicide of the steward Vatel at Chantilly, books, sorrows and tenderness: these lively, witty letters, never meant for publication, appeared only after her death, from 1725. They became the model of French letter-writing."),
  ("Le Grand Siècle raconté au jour le jour, d'une mère à sa fille.", "The Grand Siècle told day by day, from a mother to her daughter."),
  quiz(("À qui sont adressées la plupart des lettres de Madame de Sévigné ?", "To whom are most of Madame de Sévigné's letters addressed?"),
       [("À Louis XIV", "Louis XIV"), ("À sa fille", "Her daughter"), ("À La Rochefoucauld", "La Rochefoucauld"), ("À Fouquet", "Fouquet")],
       1, ("Sa fille, Madame de Grignan, vivait en Provence.", "Her daughter, Madame de Grignan, lived in Provence.")),
  [BRIT("Marie de Rabutin-Chantal, marquise de Sévigné", "biography/Marie-de-Rabutin-Chantal-marquise-de-Sevigne"), GALLICA],
  tags=["xviie", "haute société", "correspondance"]),
  book={"author": "Madame de Sévigné", "year": "1671–1696", "originalTitle": "Lettres"}),
],
"geopolitics": [
 card("geo-023", "geopolitics", ("Les Malouines", "The Falkland Islands"),
  ("Dans l'Atlantique Sud, l'archipel des Malouines est sous administration britannique depuis 1833 ; l'Argentine, qui les appelle Malvinas, en revendique la souveraineté. Le 2 avril 1982, la junte militaire argentine les envahit ; le Royaume-Uni de Margaret Thatcher envoie une force navale, et les troupes argentines capitulent le 14 juin. La défaite précipite la chute de la junte. Lors d'un référendum en 2013, les habitants ont voté à 99,8 % pour rester un territoire britannique, mais Buenos Aires maintient sa revendication.",
   "In the South Atlantic, the Falkland Islands have been under British administration since 1833; Argentina, which calls them the Malvinas, claims sovereignty over them. On 2 April 1982 Argentina's military junta invaded; Margaret Thatcher's United Kingdom sent a naval task force, and the Argentine troops surrendered on 14 June. The defeat hastened the junta's fall. In a 2013 referendum the inhabitants voted by 99.8% to remain a British territory, but Buenos Aires maintains its claim."),
  ("Une guerre de dix semaines, une revendication intacte.", "A ten-week war, an undiminished claim."),
  quiz(("Quel nom les Argentins donnent-ils aux Malouines ?", "What do Argentines call the Falkland Islands?"),
       [("Las Malvinas", "Las Malvinas"), ("Tierra del Fuego", "Tierra del Fuego"), ("Las Georgias", "Las Georgias"), ("Patagonia", "Patagonia")],
       0, ("Le nom vient des marins de Saint-Malo, d'où aussi « Malouines ».", "The name comes from sailors from Saint-Malo, as does the French “Malouines”.")),
  [BRIT("Falkland Islands", "place/Falkland-Islands"), BRIT("Falkland Islands War", "event/Falkland-Islands-War")],
  facts_as_of="2026-12-19", tags=["atlantique sud", "royaume-uni", "argentine"]),
],
"music": [
 card("mus-023", "music", ("Mozart, Don Giovanni", "Mozart, Don Giovanni"),
  ("Créé à Prague le 29 octobre 1787, Don Giovanni est le deuxième opéra né de la collaboration de Mozart avec le librettiste Lorenzo Da Ponte, après Les Noces de Figaro. Le séducteur impénitent y collectionne les conquêtes, que son valet Leporello énumère dans le célèbre « air du catalogue ». Mais il a tué le Commandeur, dont la statue vient le chercher pour l'entraîner en enfer. Mêlant comique et terreur, l'œuvre est qualifiée de « dramma giocoso » ; Kierkegaard lui consacra des pages célèbres dans Ou bien… ou bien.",
   "First performed in Prague on 29 October 1787, Don Giovanni is the second opera born of Mozart's collaboration with the librettist Lorenzo Da Ponte, after The Marriage of Figaro. The unrepentant seducer collects conquests, which his servant Leporello lists in the famous “catalogue aria”. But he has killed the Commendatore, whose statue comes to drag him down to hell. Blending comedy and terror, the work is called a “dramma giocoso”; Kierkegaard devoted famous pages to it in Either/Or."),
  ("Le séducteur face à la statue du Commandeur.", "The seducer facing the Commendatore's statue."),
  quiz(("Dans quelle ville Don Giovanni fut-il créé ?", "In which city was Don Giovanni first performed?"),
       [("Vienne", "Vienna"), ("Salzbourg", "Salzburg"), ("Milan", "Milan"), ("Prague", "Prague")],
       3, ("Les Noces de Figaro y avaient triomphé l'année précédente.", "The Marriage of Figaro had triumphed there the year before.")),
  [BRIT("Wolfgang Amadeus Mozart", "biography/Wolfgang-Amadeus-Mozart"), S("Mozarteum Salzburg", "Internationale Stiftung Mozarteum", "https://mozarteum.at")],
  tags=["classique", "opéra", "mozart"]),
],
"philosophy": [
 card("ph-023", "philosophy", ("Thomas d'Aquin, la foi et la raison", "Thomas Aquinas, faith and reason"),
  ("Dominicain, élève d'Albert le Grand et maître à l'université de Paris, Thomas d'Aquin (1225–1274) entreprend de concilier la philosophie d'Aristote, redécouverte en Occident, avec la foi chrétienne : la raison et la révélation, venant toutes deux de Dieu, ne peuvent se contredire. Sa Somme théologique, restée inachevée, propose notamment cinq « voies » pour démontrer l'existence de Dieu. Peu avant sa mort, il cesse d'écrire, jugeant que tout ce qu'il avait écrit lui semblait « comme de la paille ». Canonisé en 1323, il est le « Docteur angélique ».",
   "A Dominican, pupil of Albert the Great and master at the University of Paris, Thomas Aquinas (1225–1274) set out to reconcile the philosophy of Aristotle, rediscovered in the West, with Christian faith: reason and revelation, both coming from God, cannot contradict each other. His Summa Theologiae, left unfinished, notably proposes five “ways” to demonstrate the existence of God. Shortly before his death he stopped writing, saying that all he had written seemed to him “like straw”. Canonised in 1323, he is the “Angelic Doctor”."),
  ("La raison et la foi, deux chemins vers une même vérité.", "Reason and faith, two paths to the same truth."),
  quiz(("Quel philosophe antique Thomas d'Aquin cherche-t-il à concilier avec la foi ?", "Which ancient philosopher did Aquinas seek to reconcile with faith?"),
       [("Platon", "Plato"), ("Aristote", "Aristotle"), ("Épicure", "Epicurus"), ("Plotin", "Plotinus")],
       1, ("Thomas l'appelle simplement « le Philosophe ».", "Thomas calls him simply “the Philosopher”.")),
  [SEP("aquinas", "Saint Thomas Aquinas")], tags=["moyen âge", "scolastique", "foi"]),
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
