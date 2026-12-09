"""New cards, 9 Dec 2026. Appends to content/cards/*.json (skips ids that already exist)."""
import json
from common import *
SEP = lambda slug, title: S(title, "Stanford Encyclopedia of Philosophy", f"https://plato.stanford.edu/entries/{slug}/")
BRIT = lambda title, path: S(title, "Encyclopaedia Britannica", f"https://www.britannica.com/{path}")

new = {
"geopolitics": [
 card("geo-016", "geopolitics", ("Le Svalbard et le traité de 1920", "Svalbard and the 1920 Treaty"),
  ("Archipel arctique situé à mi-chemin entre la Norvège continentale et le pôle Nord, le Svalbard relève de la souveraineté norvégienne en vertu du traité signé à Paris en 1920. Ce traité garantit pourtant aux ressortissants de tous les États signataires un droit égal à y pêcher, chasser ou exploiter les mines : la Russie y extrait ainsi du charbon à Barentsburg. Il interdit aussi d'y installer des bases navales ou des fortifications. Entre souveraineté nationale et droits partagés, l'archipel est un poste d'observation des rivalités arctiques.",
   "An Arctic archipelago halfway between mainland Norway and the North Pole, Svalbard falls under Norwegian sovereignty by virtue of the treaty signed in Paris in 1920. Yet the treaty guarantees nationals of every signatory state an equal right to fish, hunt or mine there: Russia thus extracts coal at Barentsburg. It also forbids naval bases or fortifications. Between national sovereignty and shared rights, the archipelago is a vantage point on Arctic rivalries."),
  ("Une souveraineté norvégienne, des droits partagés.", "Norwegian sovereignty, shared rights."),
  quiz(("Quel pays exerce sa souveraineté sur le Svalbard ?", "Which country holds sovereignty over Svalbard?"),
       [("Le Danemark", "Denmark"), ("La Russie", "Russia"), ("L'Islande", "Iceland"), ("La Norvège", "Norway")],
       3, ("Le Danemark exerce, lui, sa souveraineté sur le Groenland.", "Denmark, for its part, holds sovereignty over Greenland.")),
  [BRIT("Svalbard", "place/Svalbard"), S("The Governor of Svalbard", "Sysselmesteren på Svalbard", "https://www.sysselmesteren.no")],
  facts_as_of="2026-12-09", tags=["arctique", "norvège", "droit international"]),
],
"history": [
 card("his-016", "history", ("Le sac de Rome (1527)", "The Sack of Rome (1527)"),
  ("Le 6 mai 1527, les troupes impériales de Charles Quint, impayées et mutinées, parmi lesquelles de nombreux lansquenets allemands acquis à Luther, prennent d'assaut Rome ; leur chef, le connétable de Bourbon, est tué au pied des murailles. Le pape Clément VII se réfugie au château Saint-Ange, tandis que la garde suisse se sacrifie pour couvrir sa fuite. Pendant des mois, la ville est pillée. Le sac marque la fin de l'âge d'or de la Renaissance romaine ; chaque 6 mai, les nouvelles recrues de la garde suisse prêtent serment en mémoire de ce jour.",
   "On 6 May 1527, the imperial troops of Charles V, unpaid and mutinous, among them many German Landsknechte won over to Luther, stormed Rome; their commander, the Constable of Bourbon, was killed at the foot of the walls. Pope Clement VII took refuge in Castel Sant'Angelo while the Swiss Guard sacrificed itself to cover his flight. For months the city was plundered. The sack marked the end of the golden age of the Roman Renaissance; every 6 May, new Swiss Guard recruits take their oath in memory of that day."),
  ("Le jour où l'armée d'un empereur catholique pilla la ville du pape.", "The day a Catholic emperor's army plundered the Pope's city."),
  quiz(("Où le pape Clément VII se réfugia-t-il ?", "Where did Pope Clement VII take refuge?"),
       [("Au palais du Latran", "In the Lateran Palace"), ("Au château Saint-Ange", "In Castel Sant'Angelo"), ("À Avignon", "In Avignon"), ("À Castel Gandolfo", "At Castel Gandolfo")],
       1, ("Un passage fortifié, le Passetto, relie le Vatican au château.", "A fortified passage, the Passetto, links the Vatican to the castle.")),
  [BRIT("Sack of Rome", "event/Sack-of-Rome-1527"), S("La Garde suisse pontificale", "Saint-Siège", "https://www.vatican.va")],
  tags=["renaissance", "rome", "xvie"]),
],
"music": [
 card("mus-016", "music", ("Gluck et la réforme de l'opéra", "Gluck and the reform of opera"),
  ("Lassé des opéras où la virtuosité des chanteurs prime tout, Christoph Willibald Gluck (1714–1787) veut que la musique serve le drame. Son Orfeo ed Euridice, créé à Vienne en 1762 sur un livret de Calzabigi, frappe par sa simplicité ; la préface d'Alceste en fait un manifeste. À Paris, à partir d'Iphigénie en Aulide (1774), ses tragédies déchaînent une querelle entre « gluckistes » et partisans de l'Italien Piccinni. Berlioz et Wagner se réclameront de lui.",
   "Weary of operas in which singers' virtuosity outweighed everything, Christoph Willibald Gluck (1714–1787) wanted music to serve the drama. His Orfeo ed Euridice, first performed in Vienna in 1762 to a libretto by Calzabigi, was striking in its simplicity; the preface to Alceste turned it into a manifesto. In Paris, from Iphigénie en Aulide (1774) onwards, his tragedies set off a quarrel between “Gluckists” and supporters of the Italian Piccinni. Berlioz and Wagner would claim him as a forebear."),
  ("Rendre l'opéra au drame, contre le culte de la voix.", "Giving opera back to drama, against the cult of the voice."),
  quiz(("À quel compositeur italien les Parisiens opposèrent-ils Gluck ?", "Which Italian composer did Parisians set against Gluck?"),
       [("Pergolèse", "Pergolesi"), ("Vivaldi", "Vivaldi"), ("Piccinni", "Piccinni"), ("Scarlatti", "Scarlatti")],
       2, ("La querelle des gluckistes et des piccinnistes agita Paris dans les années 1770.", "The quarrel between Gluckists and Piccinnists stirred Paris in the 1770s.")),
  [BRIT("Christoph Willibald Gluck", "biography/Christoph-Willibald-Gluck"), S("Gluck", "Philharmonie de Paris", "https://philharmoniedeparis.fr")],
  tags=["classique", "opéra", "vienne"]),
],
"philosophy": [
 card("ph-016", "philosophy", ("Pic de la Mirandole, la dignité de l'homme", "Pico della Mirandola, the dignity of man"),
  ("En 1486, le jeune humaniste Jean Pic de la Mirandole (1463–1494) propose de débattre publiquement à Rome de neuf cents thèses empruntées à toutes les traditions, de Platon à la Kabbale. Le pape Innocent VIII suspend la dispute et condamne plusieurs thèses. Le discours prévu pour l'ouvrir, connu sous le titre De la dignité de l'homme, est devenu le manifeste de la Renaissance : Dieu n'a assigné à l'homme aucune place fixe, il peut s'abaisser jusqu'aux bêtes ou s'élever jusqu'au divin.",
   "In 1486 the young humanist Giovanni Pico della Mirandola (1463–1494) proposed to debate publicly in Rome nine hundred theses drawn from every tradition, from Plato to the Kabbalah. Pope Innocent VIII suspended the disputation and condemned several theses. The speech meant to open it, known as the Oration on the Dignity of Man, became the manifesto of the Renaissance: God assigned man no fixed place; he can sink to the level of beasts or rise to the divine."),
  ("L'homme n'a pas de nature fixe : il se fait lui-même.", "Man has no fixed nature: he makes himself."),
  quiz(("Combien de thèses Pic voulait-il défendre à Rome ?", "How many theses did Pico want to defend in Rome?"),
       [("Quatre-vingt-quinze", "Ninety-five"), ("Neuf cents", "Nine hundred"), ("Douze", "Twelve"), ("Trois cents", "Three hundred")],
       1, ("Les 95 thèses sont celles de Luther, en 1517.", "The 95 theses are Luther's, from 1517.")),
  [SEP("pico-della-mirandola", "Giovanni Pico della Mirandola")], tags=["renaissance", "italie", "humanisme"]),
],
"politics": [
 card("pol-016", "politics", ("Le Conseil d'État", "The Conseil d'État"),
  ("Créé par Bonaparte en 1799 et installé au Palais-Royal, le Conseil d'État joue un double rôle. Il conseille le gouvernement, qui doit le consulter sur les projets de loi et certains décrets ; et il est la plus haute juridiction administrative, qui juge en dernier ressort les litiges entre les citoyens et l'administration. Certains critiquent ce cumul des fonctions de conseiller et de juge ; ses défenseurs répondent que ces fonctions sont exercées par des formations distinctes et que l'institution a forgé une grande partie du droit administratif français.",
   "Created by Bonaparte in 1799 and housed in the Palais-Royal, the Conseil d'État plays a double role. It advises the government, which must consult it on bills and certain decrees; and it is the highest administrative court, ruling in the last instance on disputes between citizens and the administration. Some criticise this combination of adviser and judge; its defenders reply that the two functions are carried out by separate formations and that the institution shaped much of French administrative law."),
  ("Conseiller du gouvernement et juge de l'administration.", "Adviser to the government and judge of the administration."),
  quiz(("Qui a créé le Conseil d'État sous sa forme moderne ?", "Who created the Conseil d'État in its modern form?"),
       [("Bonaparte", "Bonaparte"), ("Louis XIV", "Louis XIV"), ("Napoléon III", "Napoleon III"), ("Charles de Gaulle", "Charles de Gaulle")],
       0, ("Il fut institué par la Constitution de l'an VIII, en 1799.", "It was established by the Constitution of Year VIII, in 1799.")),
  [S("Le Conseil d'État", "Conseil d'État", "https://www.conseil-etat.fr"), S("Vie publique", "Direction de l'information légale et administrative", "https://www.vie-publique.fr")],
  tags=["france", "institutions", "droit"]),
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
