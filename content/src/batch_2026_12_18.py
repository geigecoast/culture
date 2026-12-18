"""New cards, 18 Dec 2026. Appends to content/cards/*.json (skips ids that already exist)."""
import json
from common import *
BRIT = lambda title, path: S(title, "Encyclopaedia Britannica", f"https://www.britannica.com/{path}")

new = {
"art": [
 card("art-023", "art", ("Ingres, le culte de la ligne", "Ingres, the cult of line"),
  ("Élève de David, Jean-Auguste-Dominique Ingres (1780–1867) passe de longues années en Italie et dirige l'Académie de France à Rome de 1835 à 1841. Champion du dessin, il prolonge les corps pour la beauté de la ligne : on a reproché à sa Grande Odalisque (1814), au Louvre, d'avoir quelques vertèbres de trop. Défenseur de la tradition classique, il s'oppose à Delacroix, maître de la couleur. Violoniste à ses heures, il a laissé une expression : le « violon d'Ingres ».",
   "A pupil of David, Jean-Auguste-Dominique Ingres (1780–1867) spent many years in Italy and directed the French Academy in Rome from 1835 to 1841. A champion of drawing, he lengthened bodies for the beauty of the line: critics complained that his Grande Odalisque (1814), in the Louvre, had a few vertebrae too many. A defender of the classical tradition, he stood against Delacroix, the master of colour. A violinist in his spare time, he left the French language an expression: the “violon d'Ingres”."),
  ("La ligne avant tout, quitte à tordre l'anatomie.", "Line above all, even at the cost of anatomy."),
  quiz(("Que désigne l'expression « violon d'Ingres » ?", "What does the expression “violon d'Ingres” mean?"),
       [("Un passe-temps favori", "A favourite pastime"), ("Un chef-d'œuvre", "A masterpiece"), ("Une erreur de dessin", "A drawing mistake"), ("Un instrument rare", "A rare instrument")],
       0, ("Le peintre jouait du violon en amateur passionné.", "The painter was a keen amateur violinist.")),
  [BRIT("J.-A.-D. Ingres", "biography/Jean-Auguste-Dominique-Ingres"), S("La Grande Odalisque", "Musée du Louvre", "https://www.louvre.fr")],
  tags=["néoclassicisme", "xixe", "peinture"]),
],
"geopolitics": [
 card("geo-022", "geopolitics", ("Le Sahara occidental", "Western Sahara"),
  ("Ancienne colonie espagnole, le Sahara occidental est disputé depuis le départ de l'Espagne en 1975–1976. Le Maroc, qui en contrôle la plus grande partie, le considère comme ses provinces du Sud et propose depuis 2007 un plan d'autonomie. Le Front Polisario, soutenu par l'Algérie, a proclamé en 1976 une République arabe sahraouie démocratique et réclame un référendum d'autodétermination. Un cessez-le-feu conclu en 1991 sous l'égide de l'ONU a été rompu en 2020. La même année, les États-Unis ont reconnu la souveraineté marocaine, et la France a soutenu le plan d'autonomie en 2024.",
   "A former Spanish colony, Western Sahara has been disputed since Spain's departure in 1975–76. Morocco, which controls most of it, regards it as its Southern Provinces and has proposed an autonomy plan since 2007. The Polisario Front, backed by Algeria, proclaimed a Sahrawi Arab Democratic Republic in 1976 and calls for a referendum on self-determination. A ceasefire agreed in 1991 under UN auspices broke down in 2020. That same year the United States recognised Moroccan sovereignty, and France backed the autonomy plan in 2024."),
  ("Un référendum promis depuis 1991, jamais organisé.", "A referendum promised since 1991, never held."),
  quiz(("Quelle mission de l'ONU devait organiser le référendum au Sahara occidental ?", "Which UN mission was meant to organise the Western Sahara referendum?"),
       [("La FINUL", "UNIFIL"), ("La MONUSCO", "MONUSCO"), ("La MINURSO", "MINURSO"), ("L'UNFICYP", "UNFICYP")],
       2, ("La FINUL est au Liban, l'UNFICYP à Chypre.", "UNIFIL is in Lebanon, UNFICYP in Cyprus.")),
  [BRIT("Western Sahara", "place/Western-Sahara"), S("MINURSO", "Nations unies", "https://minurso.unmissions.org")],
  facts_as_of="2026-12-18", tags=["afrique", "maroc", "décolonisation"]),
],
"history": [
 card("his-023", "history", ("La Glorieuse Révolution (1688)", "The Glorious Revolution (1688)"),
  ("En 1688, la naissance d'un fils au roi catholique Jacques II fait craindre aux élites anglaises une dynastie catholique. Sept notables appellent le protestant Guillaume d'Orange, stathouder des Provinces-Unies et époux de Marie, fille du roi. Guillaume débarque à Torbay en novembre ; Jacques II s'enfuit en France. En 1689, le Parlement offre la couronne conjointement à Guillaume III et Marie II, avec un Bill of Rights qui interdit au roi de lever l'impôt ou une armée en temps de paix sans le Parlement. L'Angleterre devient une monarchie limitée.",
   "In 1688 the birth of a son to the Catholic King James II made England's elites fear a Catholic dynasty. Seven notables called on the Protestant William of Orange, stadtholder of the Dutch Republic and husband of the King's daughter Mary. William landed at Torbay in November; James II fled to France. In 1689 Parliament offered the crown jointly to William III and Mary II, together with a Bill of Rights forbidding the King to raise taxes, or an army in peacetime, without Parliament. England became a limited monarchy."),
  ("Le jour où le Parlement choisit son roi.", "The day Parliament chose its king."),
  quiz(("Qui débarque à Torbay en novembre 1688 ?", "Who landed at Torbay in November 1688?"),
       [("Jacques II", "James II"), ("Charles II", "Charles II"), ("Guillaume d'Orange", "William of Orange"), ("Oliver Cromwell", "Oliver Cromwell")],
       2, ("Gendre de Jacques II, il régna sous le nom de Guillaume III.", "James II's son-in-law, he reigned as William III.")),
  [BRIT("Glorious Revolution", "event/Glorious-Revolution"), S("The Bill of Rights 1689", "UK Parliament", "https://www.parliament.uk")],
  tags=["xviie", "angleterre", "monarchie"]),
],
"music": [
 card("mus-022", "music", ("Liszt, le virtuose", "Liszt, the virtuoso"),
  ("Né en 1811 dans le royaume de Hongrie, Franz Liszt est le plus grand pianiste de son siècle. Ses tournées européennes déchaînent une ferveur que le poète Heine baptise « Lisztomanie », et il est l'un des premiers à donner seul des concerts entiers : le récital de piano est né. Installé ensuite à Weimar, il invente le poème symphonique et écrit ses Rhapsodies hongroises. Entré dans les ordres mineurs, l'« abbé Liszt » meurt en 1886 à Bayreuth, où règne son gendre Wagner.",
   "Born in 1811 in the Kingdom of Hungary, Franz Liszt was the greatest pianist of his century. His European tours stirred a fervour the poet Heine called “Lisztomania”, and he was one of the first to give whole concerts alone: the piano recital was born. Later settled in Weimar, he invented the symphonic poem and wrote his Hungarian Rhapsodies. Having taken minor orders, “Abbé Liszt” died in 1886 in Bayreuth, the domain of his son-in-law Wagner."),
  ("La première idole des foules : un pianiste.", "The first idol of the crowds: a pianist."),
  quiz(("Quel genre musical Liszt a-t-il inventé ?", "Which musical genre did Liszt invent?"),
       [("La fugue", "The fugue"), ("La sonate", "The sonata"), ("L'opéra bouffe", "Opera buffa"), ("Le poème symphonique", "The symphonic poem")],
       3, ("Une œuvre orchestrale en un mouvement, inspirée d'un texte ou d'une image.", "A one-movement orchestral work inspired by a text or an image.")),
  [BRIT("Franz Liszt", "biography/Franz-Liszt"), S("Liszt", "Philharmonie de Paris", "https://philharmoniedeparis.fr")],
  tags=["romantisme", "piano", "hongrie"]),
],
"politics": [
 card("pol-023", "politics", ("Le vote obligatoire", "Compulsory voting"),
  ("Dans plusieurs pays, voter n'est pas seulement un droit mais une obligation légale. La Belgique l'a instauré dès 1893, l'Australie au niveau fédéral en 1924 ; l'abstention y est passible d'une amende, et la participation dépasse souvent 90 %. En France, seuls les grands électeurs qui élisent les sénateurs sont tenus de voter. Les partisans y voient une meilleure représentation de toute la population ; les adversaires défendent la liberté de ne pas voter et craignent des votes peu réfléchis.",
   "In a number of countries, voting is not only a right but a legal duty. Belgium introduced it as early as 1893, Australia at federal level in 1924; abstaining can bring a fine, and turnout often exceeds 90%. In France, only the electors who choose the senators are required to vote. Supporters see better representation of the whole population; opponents defend the freedom not to vote and fear ill-considered votes."),
  ("Un devoir civique, ou une liberté contrainte ?", "A civic duty, or a constrained freedom?"),
  quiz(("Quel pays a instauré le vote obligatoire dès 1893 ?", "Which country introduced compulsory voting as early as 1893?"),
       [("La Belgique", "Belgium"), ("L'Australie", "Australia"), ("La Suisse", "Switzerland"), ("Le Brésil", "Brazil")],
       0, ("L'Australie l'a adopté pour les élections fédérales en 1924.", "Australia adopted it for federal elections in 1924.")),
  [S("Compulsory voting", "International IDEA", "https://www.idea.int"), S("Voting is compulsory", "Australian Electoral Commission", "https://www.aec.gov.au")],
  tags=["élections", "comparaison", "débat"]),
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
