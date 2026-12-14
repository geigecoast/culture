"""New cards, 14 Dec 2026. Appends to content/cards/*.json (skips ids that already exist)."""
import json
from common import *
BRIT = lambda title, path: S(title, "Encyclopaedia Britannica", f"https://www.britannica.com/{path}")
GALLICA = S("Éditions anciennes numérisées", "Gallica — BnF", "https://gallica.bnf.fr")

new = {
"art": [
 card("art-020", "art", ("Canova, le marbre néoclassique", "Canova, neoclassical marble"),
  ("Né en 1757 à Possagno, en Vénétie, Antonio Canova devient le plus célèbre sculpteur de l'Europe néoclassique : son marbre, poli à l'extrême, semble avoir la douceur de la chair. Sa Psyché ranimée par le baiser de l'Amour est au Louvre ; il sculpte pour Napoléon et représente sa sœur Pauline Borghèse en Vénus victorieuse, à demi allongée. En 1815, le pape l'envoie à Paris récupérer les œuvres d'art enlevées à Rome par les armées françaises. Il meurt à Venise en 1822.",
   "Born in 1757 at Possagno in the Veneto, Antonio Canova became the most celebrated sculptor of Neoclassical Europe: his marble, polished to the extreme, seems to have the softness of flesh. His Psyche Revived by Cupid's Kiss is in the Louvre; he sculpted for Napoleon and portrayed his sister Pauline Borghese as a reclining Venus Victrix. In 1815 the Pope sent him to Paris to recover the works of art taken from Rome by the French armies. He died in Venice in 1822."),
  ("Le marbre rendu aussi tendre que la peau.", "Marble made as tender as skin."),
  quiz(("Quelle sœur de Napoléon Canova représenta-t-il en Vénus ?", "Which of Napoleon's sisters did Canova portray as Venus?"),
       [("Caroline", "Caroline"), ("Élisa", "Élisa"), ("Hortense", "Hortense"), ("Pauline", "Pauline")],
       3, ("La statue est conservée à la galerie Borghèse, à Rome.", "The statue is in the Galleria Borghese in Rome.")),
  [BRIT("Antonio Canova", "biography/Antonio-Canova"), S("Psyché ranimée par le baiser de l'Amour", "Musée du Louvre", "https://www.louvre.fr")],
  tags=["néoclassicisme", "sculpture", "italie"]),
],
"books": [
 dict(card("bk-020", "books", ("Madame de La Fayette, La Princesse de Clèves", "Madame de La Fayette, The Princess of Cleves"),
  ("Publié sans nom d'auteur en 1678 et attribué à Madame de La Fayette, amie de La Rochefoucauld, La Princesse de Clèves se déroule à la cour d'Henri II, que le roman décrit comme le sommet de la magnificence et de la galanterie. Mariée au prince de Clèves, qu'elle estime sans l'aimer, Mlle de Chartres s'éprend du duc de Nemours ; elle avoue cette passion à son mari, puis, devenue veuve, refuse d'épouser Nemours. Ce roman des passions retenues, où tout se joue dans les regards et les silences, est souvent tenu pour le premier roman psychologique moderne.",
   "Published anonymously in 1678 and attributed to Madame de La Fayette, a friend of La Rochefoucauld, The Princess of Cleves is set at the court of Henry II, which the novel portrays as the height of magnificence and gallantry. Married to the Prince of Cleves, whom she esteems without loving, Mademoiselle de Chartres falls for the Duke of Nemours; she confesses this passion to her husband, then, once widowed, refuses to marry Nemours. This novel of restrained passions, where everything plays out in glances and silences, is often seen as the first modern psychological novel."),
  ("À la cour, la passion se tait et se devine.", "At court, passion keeps silent and is guessed at."),
  quiz(("À la cour de quel roi se déroule La Princesse de Clèves ?", "At the court of which king is The Princess of Cleves set?"),
       [("Henri II", "Henry II"), ("François Ier", "Francis I"), ("Henri IV", "Henry IV"), ("Louis XIV", "Louis XIV")],
       0, ("Le roman paraît sous Louis XIV mais se situe un siècle plus tôt.", "The novel appeared under Louis XIV but is set a century earlier.")),
  [BRIT("Madame de La Fayette", "biography/Madame-de-La-Fayette"), GALLICA],
  tags=["xviie", "haute société", "roman"]),
  book={"author": "Madame de La Fayette", "year": "1678", "originalTitle": "La Princesse de Clèves"}),
],
"history": [
 card("his-020", "history", ("Le Grand Schisme d'Occident (1378–1417)", "The Western Schism (1378–1417)"),
  ("Après près de soixante-dix ans à Avignon, la papauté regagne Rome en 1377. L'année suivante, l'élection d'Urbain VI, contestée, pousse des cardinaux à élire un second pape, Clément VII, qui s'installe à Avignon. La chrétienté se divise : la France et ses alliés suivent Avignon, l'Empire et l'Angleterre Rome. Le concile de Pise, en 1409, ajoute même un troisième pape. Il faut le concile de Constance pour rétablir l'unité, avec l'élection de Martin V en 1417.",
   "After nearly seventy years in Avignon, the papacy returned to Rome in 1377. The following year the disputed election of Urban VI led cardinals to elect a second pope, Clement VII, who settled in Avignon. Christendom split: France and its allies followed Avignon, the Empire and England followed Rome. The Council of Pisa, in 1409, even added a third pope. It took the Council of Constance to restore unity, with the election of Martin V in 1417."),
  ("Deux papes, puis trois : la crise qui ébranla l'Église.", "Two popes, then three: the crisis that shook the Church."),
  quiz(("Quel concile mit fin au Grand Schisme ?", "Which council ended the Western Schism?"),
       [("Le concile de Trente", "The Council of Trent"), ("Le concile de Constance", "The Council of Constance"), ("Le concile de Nicée", "The Council of Nicaea"), ("Le concile de Latran", "The Lateran Council")],
       1, ("Le concile de Trente, au XVIe siècle, répondit à la Réforme.", "The Council of Trent, in the 16th century, answered the Reformation.")),
  [BRIT("Western Schism", "event/Western-Schism"), S("Palais des Papes", "Avignon Tourisme", "https://www.palais-des-papes.com")],
  tags=["moyen âge", "église", "avignon"]),
],
"music": [
 card("mus-020", "music", ("Berlioz, la Symphonie fantastique", "Berlioz, the Symphonie fantastique"),
  ("Créée à Paris en 1830, la Symphonie fantastique d'Hector Berlioz porte un sous-titre : « Épisode de la vie d'un artiste ». Un jeune musicien, épris d'une femme idéale, s'empoisonne à l'opium et rêve : un bal, une scène aux champs, sa propre marche au supplice, puis un sabbat de sorcières où résonne le Dies irae. La bien-aimée revient de mouvement en mouvement sous la forme d'une même mélodie, l'« idée fixe ». Berlioz l'écrivit sous l'emprise de sa passion pour l'actrice shakespearienne Harriet Smithson, qu'il épousa en 1833.",
   "First performed in Paris in 1830, Hector Berlioz's Symphonie fantastique bears a subtitle: “Episode in the Life of an Artist”. A young musician, in love with an ideal woman, poisons himself with opium and dreams: a ball, a scene in the fields, his own march to the scaffold, then a witches' sabbath in which the Dies irae rings out. The beloved returns from movement to movement as the same melody, the “idée fixe”. Berlioz wrote it in the grip of his passion for the Shakespearean actress Harriet Smithson, whom he married in 1833."),
  ("Une symphonie qui raconte une histoire, et une obsession.", "A symphony that tells a story, and an obsession."),
  quiz(("Comment s'appelle le thème qui représente la bien-aimée ?", "What is the theme representing the beloved called?"),
       [("Le leitmotiv", "The leitmotif"), ("L'ostinato", "The ostinato"), ("L'idée fixe", "The idée fixe"), ("La basse continue", "The basso continuo")],
       2, ("Le leitmotiv est le procédé que développera Wagner.", "The leitmotif is the device Wagner would develop.")),
  [BRIT("Hector Berlioz", "biography/Hector-Berlioz"), S("Symphonie fantastique", "Philharmonie de Paris", "https://philharmoniedeparis.fr")],
  tags=["romantisme", "symphonie", "france"]),
],
"politics": [
 card("pol-019", "politics", ("D'où viennent la gauche et la droite ?", "Where do left and right come from?"),
  ("À la fin d'août 1789, l'Assemblée constituante débat du droit de veto à accorder au roi. Les députés favorables à un veto fort se regroupent à la droite du président de séance, ses adversaires à sa gauche. La disposition des bancs devient une géographie politique : la gauche associée au changement et à l'égalité, la droite à l'ordre et à la tradition. Le clivage s'est répandu dans le monde entier ; certains le jugent dépassé par de nouvelles lignes de fracture, d'autres y voient toujours la grille de lecture la plus utile.",
   "At the end of August 1789, the Constituent Assembly debated what veto power to grant the King. Deputies in favour of a strong veto gathered to the right of the presiding officer, its opponents to his left. The seating plan became a political geography: the left associated with change and equality, the right with order and tradition. The divide has spread across the world; some think it outdated by new fault lines, others still see it as the most useful lens."),
  ("Une affaire de place dans une salle, devenue clivage universel.", "A matter of seating in a hall, turned into a universal divide."),
  quiz(("Sur quelle question les députés se répartirent-ils à gauche et à droite en 1789 ?", "Over which question did deputies divide into left and right in 1789?"),
       [("L'abolition des privilèges", "The abolition of privileges"), ("Le veto royal", "The royal veto"), ("La Déclaration des droits de l'homme", "The Declaration of the Rights of Man"), ("La constitution civile du clergé", "The Civil Constitution of the Clergy")],
       1, ("Les partisans du veto s'assirent à droite du président.", "Supporters of the veto sat to the president's right.")),
  [S("Vie publique", "Direction de l'information légale et administrative", "https://www.vie-publique.fr"), S("Histoire de l'Assemblée", "Assemblée nationale", "https://www.assemblee-nationale.fr")],
  tags=["france", "révolution", "débat"]),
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
