"""New cards, 28 Dec 2026. Appends to content/cards/*.json (skips ids that already exist)."""
import json
from common import *
SEP = lambda slug, title: S(title, "Stanford Encyclopedia of Philosophy", f"https://plato.stanford.edu/entries/{slug}/")
BRIT = lambda title, path: S(title, "Encyclopaedia Britannica", f"https://www.britannica.com/{path}")
GALLICA = S("Éditions anciennes numérisées", "Gallica — BnF", "https://gallica.bnf.fr")

new = {
"art": [
 card("art-030", "art", ("Bruegel l'Ancien, Les Chasseurs dans la neige", "Bruegel the Elder, Hunters in the Snow"),
  ("Pieter Bruegel l'Ancien (vers 1525–1569) travaille d'abord à Anvers comme dessinateur pour l'éditeur d'estampes Hieronymus Cock, avant de s'établir à Bruxelles. Fêtes villageoises, proverbes, Tour de Babel : il peint le monde paysan avec une humanité et une ironie qui lui valent le surnom de « Bruegel le Paysan ». En 1565, il réalise une série de tableaux sur les saisons, dont Les Chasseurs dans la neige : des chasseurs fatigués rentrent au village, tandis qu'en contrebas les habitants patinent sur les étangs gelés. Le tableau est au Kunsthistorisches Museum de Vienne.",
   "Pieter Bruegel the Elder (c. 1525–1569) worked first in Antwerp as a draughtsman for the print publisher Hieronymus Cock, before settling in Brussels. Village feasts, proverbs, the Tower of Babel: he painted the peasant world with a humanity and irony that earned him the nickname “Peasant Bruegel”. In 1565 he made a series of paintings on the seasons, including Hunters in the Snow: weary hunters return to the village while, below, the inhabitants skate on frozen ponds. The painting is in the Kunsthistorisches Museum in Vienna."),
  ("L'hiver flamand, vu d'en haut, avec tendresse.", "The Flemish winter, seen from above, with tenderness."),
  quiz(("Où peut-on voir Les Chasseurs dans la neige ?", "Where can you see Hunters in the Snow?"),
       [("Au Kunsthistorisches Museum de Vienne", "In the Kunsthistorisches Museum, Vienna"), ("Au Rijksmuseum d'Amsterdam", "In the Rijksmuseum, Amsterdam"), ("Au Louvre", "In the Louvre"), ("À la National Gallery de Londres", "In the National Gallery, London")],
       0, ("Vienne conserve le plus grand ensemble de tableaux de Bruegel.", "Vienna holds the largest group of Bruegel's paintings.")),
  [S("Jäger im Schnee", "Kunsthistorisches Museum Wien", "https://www.khm.at"), BRIT("Pieter Bruegel, the Elder", "biography/Pieter-Bruegel-the-Elder")],
  tags=["renaissance", "flandre", "peinture"]),
],
"geopolitics": [
 card("geo-030", "geopolitics", ("Les Kurdes, un peuple sans État", "The Kurds, a people without a state"),
  ("Les Kurdes, qui comptent parmi les plus grands peuples sans État du monde, vivent pour l'essentiel entre la Turquie, l'Iran, l'Irak et la Syrie. Le traité de Sèvres (1920) avait envisagé une autonomie kurde, voire un État, mais le traité de Lausanne (1923) l'enterra. En Irak, le Kurdistan forme depuis 2005 une région autonome reconnue par la Constitution ; son référendum d'indépendance de 2017, massivement favorable au oui, fut rejeté par Bagdad. En Syrie, les Kurdes ont administré de vastes territoires pendant la guerre civile, tandis qu'en Turquie le conflit avec le PKK, considéré comme terroriste par Ankara, l'UE et les États-Unis, a fait des dizaines de milliers de morts depuis 1984.",
   "The Kurds, among the largest stateless peoples in the world, live mostly across Turkey, Iran, Iraq and Syria. The Treaty of Sèvres (1920) had envisaged Kurdish autonomy, even a state, but the Treaty of Lausanne (1923) buried it. In Iraq, Kurdistan has since 2005 been an autonomous region recognised by the Constitution; its 2017 independence referendum, overwhelmingly in favour, was rejected by Baghdad. In Syria the Kurds administered vast territories during the civil war, while in Turkey the conflict with the PKK, deemed terrorist by Ankara, the EU and the United States, has cost tens of thousands of lives since 1984."),
  ("Un peuple réparti sur quatre États, sans le sien.", "A people spread across four states, without one of its own."),
  quiz(("Quel traité de 1920 avait envisagé une autonomie kurde ?", "Which 1920 treaty had envisaged Kurdish autonomy?"),
       [("Le traité de Versailles", "The Treaty of Versailles"), ("Le traité de Sèvres", "The Treaty of Sèvres"), ("Le traité de Lausanne", "The Treaty of Lausanne"), ("Le traité de Trianon", "The Treaty of Trianon")],
       1, ("Le traité de Lausanne, en 1923, l'a remplacé.", "The Treaty of Lausanne, in 1923, replaced it.")),
  [BRIT("Kurd", "topic/Kurd"), BRIT("Kurdistan", "place/Kurdistan")],
  facts_as_of="2026-12-28", tags=["moyen-orient", "peuples", "frontières"]),
],
"history": [
 card("his-030", "history", ("Jeanne d'Arc", "Joan of Arc"),
  ("Née vers 1412 à Domrémy, Jeanne d'Arc affirme entendre des voix qui lui ordonnent de délivrer la France des Anglais. En 1429, elle convainc le dauphin Charles à Chinon, fait lever le siège d'Orléans en mai, puis le conduit à Reims, où il est sacré le 17 juillet. Capturée à Compiègne en 1430 par les Bourguignons, livrée aux Anglais, elle est jugée à Rouen par un tribunal d'Église présidé par l'évêque Pierre Cauchon et brûlée vive le 30 mai 1431. Réhabilitée par un second procès en 1456, elle est canonisée en 1920.",
   "Born around 1412 at Domrémy, Joan of Arc said she heard voices commanding her to free France from the English. In 1429 she won over the Dauphin Charles at Chinon, raised the siege of Orléans in May, then led him to Reims, where he was crowned on 17 July. Captured at Compiègne in 1430 by the Burgundians and handed to the English, she was tried at Rouen by a Church court presided over by Bishop Pierre Cauchon and burned alive on 30 May 1431. Rehabilitated by a second trial in 1456, she was canonised in 1920."),
  ("Une paysanne de dix-sept ans qui fit sacrer un roi.", "A seventeen-year-old peasant girl who had a king crowned."),
  quiz(("Dans quelle ville Charles VII est-il sacré en 1429 ?", "In which city was Charles VII crowned in 1429?"),
       [("Paris", "Paris"), ("Orléans", "Orléans"), ("Reims", "Reims"), ("Chinon", "Chinon")],
       2, ("Les rois de France étaient traditionnellement sacrés à Reims.", "French kings were traditionally crowned at Reims.")),
  [BRIT("Saint Joan of Arc", "biography/Saint-Joan-of-Arc"), GALLICA],
  tags=["moyen âge", "guerre de cent ans", "france"]),
],
"philosophy": [
 card("ph-030", "philosophy", ("Camus, Le Mythe de Sisyphe", "Camus, The Myth of Sisyphus"),
  ("« Il n'y a qu'un problème philosophique vraiment sérieux : c'est le suicide. » Ainsi s'ouvre Le Mythe de Sisyphe, publié en 1942 par Albert Camus, l'année de L'Étranger. L'absurde naît de la confrontation entre notre soif de sens et le silence du monde. Faut-il pour autant renoncer ? Non : il faut vivre en lucidité et en révolte. Comme Sisyphe, condamné à rouler éternellement son rocher, l'homme peut trouver sa grandeur dans l'effort même : « Il faut imaginer Sisyphe heureux. » Camus, qui refusait l'étiquette d'existentialiste, reçut le prix Nobel de littérature en 1957.",
   "“There is but one truly serious philosophical problem, and that is suicide.” So opens The Myth of Sisyphus, published in 1942 by Albert Camus, the year of The Stranger. The absurd arises from the clash between our thirst for meaning and the silence of the world. Must we then give up? No: we must live in lucidity and revolt. Like Sisyphus, condemned to roll his rock for ever, man can find his greatness in the effort itself: “One must imagine Sisyphus happy.” Camus, who rejected the label of existentialist, received the Nobel Prize in Literature in 1957."),
  ("L'absurde n'est pas une fin : c'est un point de départ.", "The absurd is not an end: it is a starting point."),
  quiz(("Par quelle phrase s'achève Le Mythe de Sisyphe ?", "With what sentence does The Myth of Sisyphus end?"),
       [("« L'enfer, c'est les autres »", "“Hell is other people”"), ("« Il faut imaginer Sisyphe heureux »", "“One must imagine Sisyphus happy”"), ("« Je me révolte, donc nous sommes »", "“I rebel, therefore we exist”"), ("« Aujourd'hui, maman est morte »", "“Mother died today”")],
       1, ("« Aujourd'hui, maman est morte » ouvre L'Étranger.", "“Mother died today” opens The Stranger.")),
  [SEP("camus", "Albert Camus"), BRIT("Albert Camus", "biography/Albert-Camus")], tags=["xxe", "france", "absurde"]),
],
"politics": [
 card("pol-029", "politics", ("Le bicamérisme parfait italien", "Italy's perfect bicameralism"),
  ("En Italie, la Chambre des députés et le Sénat ont exactement les mêmes pouvoirs : une loi doit être adoptée dans les mêmes termes par les deux, et le gouvernement doit avoir la confiance de chacune. C'est le « bicamérisme parfait ». Le Sénat compte aussi des sénateurs à vie, dont les anciens présidents de la République. En 2016, un référendum visant à réduire les pouvoirs du Sénat fut rejeté, et le président du Conseil Matteo Renzi démissionna ; en 2020, un autre référendum réduisit le nombre de parlementaires à 400 députés et 200 sénateurs élus. Garantie d'équilibre pour les uns, source de lenteurs pour les autres.",
   "In Italy, the Chamber of Deputies and the Senate have exactly the same powers: a law must be passed in identical terms by both, and the government must hold the confidence of each. This is “perfect bicameralism”. The Senate also has senators for life, including former Presidents of the Republic. In 2016 a referendum aimed at reducing the Senate's powers was rejected, and Prime Minister Matteo Renzi resigned; in 2020 another referendum cut the number of parliamentarians to 400 deputies and 200 elected senators. A guarantee of balance for some, a source of delay for others."),
  ("Deux chambres égales, et beaucoup de navettes.", "Two equal chambers, and a great deal of shuttling."),
  quiz(("Combien de députés compte la Chambre italienne depuis la réforme de 2020 ?", "How many deputies has the Italian Chamber had since the 2020 reform?"),
       [("200", "200"), ("400", "400"), ("630", "630"), ("945", "945")],
       1, ("Ils étaient 630 auparavant.", "There used to be 630.")),
  [S("Camera dei deputati", "Camera dei deputati", "https://www.camera.it"), S("Senato della Repubblica", "Senato della Repubblica", "https://www.senato.it")],
  tags=["italie", "institutions", "débat"]),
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
