"""New cards, 11 Dec 2026. Appends to content/cards/*.json (skips ids that already exist)."""
import json
from common import *
BRIT = lambda title, path: S(title, "Encyclopaedia Britannica", f"https://www.britannica.com/{path}")
GALLICA = S("Éditions anciennes numérisées", "Gallica — BnF", "https://gallica.bnf.fr")

new = {
"art": [
 card("art-018", "art", ("Velázquez, Les Ménines", "Velázquez, Las Meninas"),
  ("Peintre de la cour de Philippe IV d'Espagne pendant près de quarante ans, Diego Velázquez (1599–1660) achève en 1656 Les Ménines, aujourd'hui au Prado. Au centre, l'infante Marguerite entourée de ses demoiselles d'honneur, les « meninas », et de deux nains ; à gauche, le peintre lui-même devant sa toile ; au fond, un miroir reflète le roi et la reine, qui se tiennent là où nous sommes. Qui regarde qui ? Ce jeu vertigineux a fasciné les peintres, jusqu'à Picasso qui en tira en 1957 une série de cinquante-huit variations.",
   "Court painter to Philip IV of Spain for nearly forty years, Diego Velázquez (1599–1660) completed Las Meninas in 1656; it hangs today in the Prado. In the centre, the Infanta Margarita surrounded by her maids of honour, the “meninas”, and two dwarfs; on the left, the painter himself before his canvas; at the back, a mirror reflects the King and Queen, who stand where we stand. Who is looking at whom? This dizzying game has fascinated painters, down to Picasso, who drew from it a series of fifty-eight variations in 1957."),
  ("Un tableau où le spectateur prend la place du roi.", "A painting in which the viewer takes the King's place."),
  quiz(("Que montre le miroir au fond des Ménines ?", "What does the mirror at the back of Las Meninas show?"),
       [("Le peintre", "The painter"), ("L'infante", "The Infanta"), ("Le roi et la reine", "The King and Queen"), ("Un dieu antique", "An ancient god")],
       2, ("Le couple royal pose, semble-t-il, là où se tient le spectateur.", "The royal couple seem to be posing where the viewer stands.")),
  [BRIT("Diego Velázquez", "biography/Diego-Velazquez"), S("Las Meninas", "Museo Nacional del Prado", "https://www.museodelprado.es")],
  tags=["baroque", "espagne", "peinture"]),
],
"geopolitics": [
 card("geo-018", "geopolitics", ("Le Cachemire, région disputée", "Kashmir, a disputed region"),
  ("En 1947, lors de la partition de l'Inde britannique, le maharaja du Cachemire, à majorité musulmane, rattache son État à l'Inde alors que des combattants venus du Pakistan l'envahissent. Depuis, la région est partagée et disputée : l'Inde et le Pakistan s'y sont affrontés en 1947, en 1965 et en 1999, et la Chine en contrôle une partie, l'Aksai Chin. New Delhi tient le rattachement pour légal ; Islamabad réclame l'autodétermination promise par des résolutions de l'ONU. En 2019, l'Inde a supprimé l'autonomie particulière de sa partie du territoire.",
   "In 1947, at the partition of British India, the Maharaja of Muslim-majority Kashmir joined his state to India as fighters from Pakistan invaded it. Ever since, the region has been divided and disputed: India and Pakistan fought over it in 1947, 1965 and 1999, and China controls part of it, Aksai Chin. New Delhi regards the accession as legal; Islamabad calls for the self-determination promised by UN resolutions. In 2019 India abolished the special autonomy of its part of the territory."),
  ("Une frontière disputée entre trois puissances nucléaires.", "A border disputed between three nuclear powers."),
  quiz(("Comment s'appelle la ligne qui sépare les zones indienne et pakistanaise du Cachemire ?", "What is the line dividing the Indian- and Pakistani-held parts of Kashmir called?"),
       [("La ligne Durand", "The Durand Line"), ("La ligne de contrôle", "The Line of Control"), ("La ligne McMahon", "The McMahon Line"), ("La ligne Radcliffe", "The Radcliffe Line")],
       1, ("Elle fut fixée par l'accord de Simla en 1972.", "It was set by the Simla Agreement in 1972.")),
  [BRIT("Kashmir", "place/Kashmir-region-Indian-subcontinent")],
  facts_as_of="2026-12-11", tags=["asie", "inde", "pakistan"]),
],
"history": [
 card("his-018", "history", ("Le sacre de Napoléon (1804)", "Napoleon's coronation (1804)"),
  ("Le 2 décembre 1804, à Notre-Dame de Paris, Napoléon Bonaparte est sacré empereur des Français en présence du pape Pie VII, venu de Rome pour l'occasion. Au moment décisif, il se couronne lui-même, puis couronne l'impératrice Joséphine : il ne doit son pouvoir qu'à lui-même. Le peintre Jacques-Louis David immortalise la scène dans une toile immense, aujourd'hui au Louvre, où il choisit de montrer le couronnement de Joséphine. Un an plus tard, jour pour jour, l'empereur triomphe à Austerlitz.",
   "On 2 December 1804, in Notre-Dame de Paris, Napoleon Bonaparte was crowned Emperor of the French in the presence of Pope Pius VII, who had come from Rome for the occasion. At the decisive moment he crowned himself, then crowned the Empress Joséphine: he owed his power to no one but himself. The painter Jacques-Louis David immortalised the scene in an immense canvas, now in the Louvre, in which he chose to show Joséphine's coronation. A year later to the day, the Emperor triumphed at Austerlitz."),
  ("Un empereur qui se couronne lui-même.", "An emperor who crowns himself."),
  quiz(("Qui posa la couronne sur la tête de Napoléon ?", "Who placed the crown on Napoleon's head?"),
       [("Le pape Pie VII", "Pope Pius VII"), ("Napoléon lui-même", "Napoleon himself"), ("L'archevêque de Paris", "The Archbishop of Paris"), ("Joséphine", "Joséphine")],
       1, ("Le pape bénit, mais l'empereur se couronna seul.", "The Pope blessed, but the Emperor crowned himself.")),
  [BRIT("Napoleon I", "biography/Napoleon-I"), S("Le Sacre de Napoléon", "Musée du Louvre", "https://www.louvre.fr")],
  tags=["xixe", "france", "empire"]),
],
"music": [
 card("mus-017", "music", ("Haydn, père de la symphonie", "Haydn, father of the symphony"),
  ("Pendant près de trente ans, Joseph Haydn (1732–1809) est maître de chapelle des princes Esterházy, loin de Vienne : « coupé du monde, je fus contraint de devenir original », dira-t-il. Il y fixe la forme de la symphonie et du quatuor à cordes. Dans la symphonie « Les Adieux » (1772), les musiciens quittent la scène un à un pour faire comprendre au prince qu'ils veulent rentrer chez eux. Ses voyages à Londres lui valent la gloire, et la mélodie de son hymne à l'empereur sert aujourd'hui d'hymne national à l'Allemagne.",
   "For nearly thirty years Joseph Haydn (1732–1809) was music director to the Esterházy princes, far from Vienna: “cut off from the world, I was forced to become original”, he would say. There he shaped the symphony and the string quartet. In the “Farewell” Symphony (1772), the musicians leave the stage one by one to let the prince know they want to go home. His journeys to London brought him fame, and the melody of his Emperor's Hymn is today Germany's national anthem."),
  ("Isolé chez un prince, il inventa le classicisme viennois.", "Isolated at a prince's court, he invented Viennese Classicism."),
  quiz(("Que font les musiciens à la fin de la symphonie « Les Adieux » ?", "What do the musicians do at the end of the “Farewell” Symphony?"),
       [("Ils chantent", "They sing"), ("Ils jouent de plus en plus fort", "They play louder and louder"), ("Ils s'arrêtent net", "They stop dead"), ("Ils quittent la scène un à un", "They leave the stage one by one")],
       3, ("Le prince comprit le message et accorda le congé demandé.", "The prince took the hint and granted the leave.")),
  [BRIT("Joseph Haydn", "biography/Joseph-Haydn"), S("Haydn et les Esterházy", "Esterházy", "https://esterhazy.at")],
  tags=["classique", "symphonie", "autriche"]),
],
"politics": [
 card("pol-017", "politics", ("La démocratie directe en Suisse", "Direct democracy in Switzerland"),
  ("En Suisse, les citoyens votent plusieurs fois par an sur des textes précis. Avec 100 000 signatures recueillies en dix-huit mois, ils peuvent proposer une modification de la Constitution par initiative populaire ; avec 50 000 signatures en cent jours, ils peuvent soumettre au peuple une loi votée par le Parlement. Le pays est gouverné par un Conseil fédéral collégial de sept membres, dont la présidence tourne chaque année. Ses partisans y voient une démocratie exemplaire ; ses critiques soulignent une participation souvent faible et des réformes lentes.",
   "In Switzerland, citizens vote several times a year on specific texts. With 100,000 signatures gathered within eighteen months, they can propose a change to the Constitution through a popular initiative; with 50,000 signatures within a hundred days, they can put a law passed by Parliament to a popular vote. The country is governed by a collegial Federal Council of seven members, whose presidency rotates every year. Its supporters see an exemplary democracy; its critics point to often low turnout and slow reforms."),
  ("Le peuple, législateur plusieurs fois par an.", "The people as lawmakers, several times a year."),
  quiz(("Combien de signatures faut-il pour une initiative populaire fédérale ?", "How many signatures does a federal popular initiative require?"),
       [("10 000", "10,000"), ("50 000", "50,000"), ("100 000", "100,000"), ("500 000", "500,000")],
       2, ("50 000 signatures suffisent pour un référendum contre une loi.", "50,000 signatures suffice for a referendum against a law.")),
  [S("Droits politiques", "Chancellerie fédérale suisse", "https://www.bk.admin.ch"), S("Initiatives populaires", "ch.ch", "https://www.ch.ch")],
  tags=["suisse", "institutions", "débat"]),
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
