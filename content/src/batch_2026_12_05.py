"""New cards, 5 Dec 2026. Appends to content/cards/*.json (skips ids that already exist)."""
import json
from common import *
SEP = lambda slug, title: S(title, "Stanford Encyclopedia of Philosophy", f"https://plato.stanford.edu/entries/{slug}/")
BRIT = lambda title, path: S(title, "Encyclopaedia Britannica", f"https://www.britannica.com/{path}")
GALLICA = S("Éditions anciennes numérisées", "Gallica — BnF", "https://gallica.bnf.fr")

new = {
"books": [
 dict(card("bk-014", "books", ("Thomas More, L'Utopie", "Thomas More, Utopia"),
  ("Publiée en latin à Louvain en 1516, avec l'appui d'Érasme, L'Utopie de Thomas More décrit une île imaginaire sans propriété privée, où les magistrats sont élus et les religions tolérées. Le premier livre est une critique acerbe de l'Angleterre de son temps, où « les moutons dévorent les hommes » chassés des terres encloses. More devient chancelier d'Henri VIII, puis est décapité en 1535 pour avoir refusé de reconnaître le roi comme chef de l'Église d'Angleterre. Le titre, forgé sur le grec, signifie « le lieu de nulle part ».",
   "Published in Latin at Louvain in 1516, with Erasmus's support, Thomas More's Utopia describes an imaginary island without private property, where magistrates are elected and religions tolerated. The first book is a biting critique of the England of his day, where “sheep devour men” driven off enclosed land. More became Henry VIII's Lord Chancellor, then was beheaded in 1535 for refusing to recognise the king as head of the Church of England. The title, coined from Greek, means “no place”."),
  ("La cité idéale, pour mieux juger la cité réelle.", "The ideal commonwealth, the better to judge the real one."),
  quiz(("Que signifie « utopie », forgé sur le grec ?", "What does “utopia”, coined from Greek, mean?"),
       [("Le bon gouvernement", "Good government"), ("Le lieu de nulle part", "No place"), ("L'île lointaine", "The distant island"), ("La cité des sages", "The city of sages")],
       1, ("Du grec ou (non) et topos (lieu).", "From the Greek ou (not) and topos (place).")),
  [BRIT("Sir Thomas More", "biography/Thomas-More-English-humanist-and-statesman"), GALLICA],
  tags=["pouvoir", "renaissance", "angleterre"]),
  book={"author": "Thomas More", "year": "1516", "originalTitle": "Utopia"}),
],
"geopolitics": [
 card("geo-013", "geopolitics", ("Le traité sur l'Antarctique", "The Antarctic Treaty"),
  ("Signé à Washington le 1er décembre 1959 par douze États et entré en vigueur en 1961, le traité sur l'Antarctique réserve le continent blanc à des fins pacifiques : toute activité militaire y est interdite et la recherche scientifique y est libre. Il gèle les revendications territoriales de sept États, dont la France pour la Terre Adélie, sans les reconnaître ni les annuler. Le protocole de Madrid (1991) y interdit en outre toute exploitation des ressources minérales autre que scientifique.",
   "Signed in Washington on 1 December 1959 by twelve states and in force since 1961, the Antarctic Treaty reserves the white continent for peaceful purposes: all military activity is banned and scientific research is free. It freezes the territorial claims of seven states, including France for Adélie Land, without recognising or cancelling them. The Madrid Protocol (1991) also bans any mineral resource activity there other than scientific research."),
  ("Un continent entier gelé par le droit, et pas seulement par la glace.", "A whole continent frozen by law, not just by ice."),
  quiz(("Quel territoire antarctique la France revendique-t-elle ?", "Which Antarctic territory does France claim?"),
       [("La Terre de la Reine-Maud", "Queen Maud Land"), ("La Terre Victoria", "Victoria Land"), ("La Terre Adélie", "Adélie Land"), ("La Terre de Feu", "Tierra del Fuego")],
       2, ("La Terre de la Reine-Maud est revendiquée par la Norvège.", "Queen Maud Land is claimed by Norway.")),
  [S("The Antarctic Treaty", "Secretariat of the Antarctic Treaty", "https://www.ats.aq"), BRIT("Antarctica", "place/Antarctica")],
  facts_as_of="2026-12-05", tags=["pôles", "droit international", "science"]),
],
"music": [
 card("mus-013", "music", ("Rameau et la querelle des Bouffons", "Rameau and the Querelle des Bouffons"),
  ("Né à Dijon en 1683, Jean-Philippe Rameau est d'abord un théoricien : son Traité de l'harmonie (1722) fonde l'harmonie tonale sur des principes rationnels. Il n'aborde l'opéra qu'à cinquante ans, avec Hippolyte et Aricie (1733), puis Les Indes galantes (1735), et devient le maître de la tragédie lyrique après Lully. En 1752, une troupe italienne joue à Paris La serva padrona de Pergolèse : c'est la querelle des Bouffons, où Rousseau, dans sa Lettre sur la musique française (1753), exalte la mélodie italienne contre le style français dont Rameau est le champion.",
   "Born in Dijon in 1683, Jean-Philippe Rameau was first a theorist: his Treatise on Harmony (1722) grounded tonal harmony in rational principles. He turned to opera only at fifty, with Hippolyte et Aricie (1733), then Les Indes galantes (1735), and became the master of the tragédie lyrique after Lully. In 1752 an Italian troupe performed Pergolesi's La serva padrona in Paris: so began the Querelle des Bouffons, in which Rousseau, in his Letter on French Music (1753), extolled Italian melody against the French style that Rameau championed."),
  ("Un savant devenu, à cinquante ans, le roi de l'opéra français.", "A scholar who, at fifty, became the king of French opera."),
  quiz(("Qui publia la Lettre sur la musique française en 1753 ?", "Who published the Letter on French Music in 1753?"),
       [("Voltaire", "Voltaire"), ("Rousseau", "Rousseau"), ("Montesquieu", "Montesquieu"), ("Rameau lui-même", "Rameau himself")],
       1, ("Rousseau, aussi compositeur, y défend la mélodie italienne.", "Rousseau, also a composer, defends Italian melody in it.")),
  [BRIT("Jean-Philippe Rameau", "biography/Jean-Philippe-Rameau"), S("Centre de musique baroque de Versailles", "CMBV", "https://cmbv.fr")],
  tags=["baroque", "opéra", "lumières"]),
],
"philosophy": [
 card("ph-013", "philosophy", ("Leibniz, le meilleur des mondes possibles", "Leibniz, the best of all possible worlds"),
  ("Philosophe et mathématicien allemand, Gottfried Wilhelm Leibniz (1646–1716) invente le calcul infinitésimal indépendamment de Newton, ce qui provoque une âpre querelle de priorité. Dans ses Essais de théodicée (1710), écrits en français, il soutient que Dieu, parfaitement bon et sage, a choisi parmi tous les mondes possibles le meilleur : le mal y a sa place parce qu'il contribue à la perfection de l'ensemble. Voltaire raillera cet optimisme dans Candide (1759), à travers le précepteur Pangloss.",
   "German philosopher and mathematician Gottfried Wilhelm Leibniz (1646–1716) invented the calculus independently of Newton, which sparked a bitter priority dispute. In his Essays of Theodicy (1710), written in French, he argued that God, perfectly good and wise, chose the best among all possible worlds: evil has its place there because it contributes to the perfection of the whole. Voltaire mocked this optimism in Candide (1759) through the tutor Pangloss."),
  ("Le mal, une ombre nécessaire au tableau.", "Evil, a shadow the picture needs."),
  quiz(("Quel personnage de Candide caricature Leibniz ?", "Which character in Candide caricatures Leibniz?"),
       [("Cunégonde", "Cunégonde"), ("Martin", "Martin"), ("Cacambo", "Cacambo"), ("Pangloss", "Pangloss")],
       3, ("Pangloss répète que « tout est au mieux ».", "Pangloss keeps repeating that “all is for the best”.")),
  [SEP("leibniz", "Gottfried Wilhelm Leibniz")], tags=["xviie", "allemagne", "optimisme"]),
],
"politics": [
 card("pol-013", "politics", ("La cohabitation", "Cohabitation"),
  ("Sous la Ve République, on parle de cohabitation quand le président et la majorité de l'Assemblée nationale appartiennent à des camps opposés : le président doit alors nommer un Premier ministre issu de cette majorité, et le gouvernement conduit la politique de la nation. Il y en eut trois : Mitterrand et Chirac (1986–1988), Mitterrand et Balladur (1993–1995), Chirac et Jospin (1997–2002). Pour les uns, elle montre la souplesse des institutions ; pour d'autres, elle brouille les responsabilités. Le quinquennat, adopté par référendum en 2000, et l'élection des députés dans la foulée de la présidentielle l'ont rendue plus improbable.",
   "Under the Fifth Republic, cohabitation occurs when the President and the majority in the National Assembly belong to opposing camps: the President must then appoint a Prime Minister from that majority, and the government directs national policy. There have been three: Mitterrand and Chirac (1986–88), Mitterrand and Balladur (1993–95), Chirac and Jospin (1997–2002). For some it shows the flexibility of the institutions; for others it blurs accountability. The five-year presidential term, adopted by referendum in 2000, and the election of deputies right after the presidential election have made it less likely."),
  ("Un président, une majorité adverse : la Ve République à deux têtes.", "One president, a hostile majority: the Fifth Republic with two heads."),
  quiz(("Qui était Premier ministre pendant la cohabitation de 1997 à 2002 ?", "Who was Prime Minister during the 1997–2002 cohabitation?"),
       [("Édouard Balladur", "Édouard Balladur"), ("Alain Juppé", "Alain Juppé"), ("Lionel Jospin", "Lionel Jospin"), ("Michel Rocard", "Michel Rocard")],
       2, ("Balladur fut le Premier ministre de la cohabitation de 1993–1995.", "Balladur was Prime Minister in the 1993–95 cohabitation.")),
  [S("Constitution du 4 octobre 1958", "Conseil constitutionnel", "https://www.conseil-constitutionnel.fr"), S("Vie publique", "Direction de l'information légale et administrative", "https://www.vie-publique.fr")],
  tags=["france", "institutions", "débat"]),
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
