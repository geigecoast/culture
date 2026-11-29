"""New cards, 29 Nov 2026. Appends to content/cards/*.json (skips ids that already exist)."""
import json
from common import *
SEP = lambda slug, title: S(title, "Stanford Encyclopedia of Philosophy", f"https://plato.stanford.edu/entries/{slug}/")
BRIT = lambda title, path: S(title, "Encyclopaedia Britannica", f"https://www.britannica.com/{path}")
GALLICA = S("Éditions anciennes numérisées", "Gallica — BnF", "https://gallica.bnf.fr")

new = {
"art": [
 card("art-009", "art", ("Vermeer, La Jeune Fille à la perle", "Vermeer, Girl with a Pearl Earring"),
  ("Peinte vers 1665 par Johannes Vermeer à Delft, La Jeune Fille à la perle n'est pas un portrait mais une « tronie », une étude de visage et d'expression. Sur un fond sombre presque noir, la lumière accroche le turban bleu, le regard tourné vers nous et la grande perle. Le tableau est conservé au Mauritshuis, à La Haye.",
   "Painted around 1665 by Johannes Vermeer in Delft, Girl with a Pearl Earring is not a portrait but a “tronie”, a study of a face and an expression. Against a dark, almost black background, light catches the blue turban, the gaze turned towards us and the large pearl. The painting hangs in the Mauritshuis in The Hague."),
  ("Une « tronie » : un visage imaginaire, non un portrait commandé.", "A “tronie”: an imagined face, not a commissioned portrait."),
  quiz(("Dans quel musée voir La Jeune Fille à la perle ?", "Where can you see Girl with a Pearl Earring?"),
       [("Rijksmuseum, Amsterdam", "Rijksmuseum, Amsterdam"), ("Mauritshuis, La Haye", "Mauritshuis, The Hague"), ("Musée du Louvre", "Musée du Louvre"), ("National Gallery, Londres", "National Gallery, London")],
       1, ("Le Rijksmuseum possède d'autres Vermeer, dont La Laitière.", "The Rijksmuseum holds other Vermeers, including The Milkmaid.")),
  [S("Girl with a Pearl Earring", "Mauritshuis", "https://www.mauritshuis.nl"), BRIT("Johannes Vermeer", "biography/Johannes-Vermeer")],
  tags=["baroque", "pays-bas", "peinture"]),
 card("art-010", "art", ("Le Bernin, L'Extase de sainte Thérèse", "Bernini, The Ecstasy of Saint Teresa"),
  ("Dans la chapelle Cornaro de Santa Maria della Vittoria, à Rome, Gian Lorenzo Bernini sculpte entre 1647 et 1652 la vision mystique de Thérèse d'Avila. Le marbre semble fondre en étoffes et en nuées, éclairé par une fenêtre cachée et des rayons de bronze doré. Sur les côtés, les membres de la famille Cornaro regardent la scène comme depuis des loges de théâtre : c'est l'art total du baroque.",
   "In the Cornaro Chapel of Santa Maria della Vittoria in Rome, Gian Lorenzo Bernini carved between 1647 and 1652 the mystical vision of Teresa of Ávila. The marble seems to melt into drapery and clouds, lit by a hidden window and gilded bronze rays. On either side, members of the Cornaro family watch the scene as if from theatre boxes: this is the total art of the Baroque."),
  ("Sculpture, architecture et lumière réunies en un seul spectacle.", "Sculpture, architecture and light united in a single spectacle."),
  quiz(("Dans quelle ville se trouve L'Extase de sainte Thérèse ?", "In which city is The Ecstasy of Saint Teresa?"),
       [("Florence", "Florence"), ("Rome", "Rome"), ("Venise", "Venice"), ("Madrid", "Madrid")],
       1, ("Dans l'église Santa Maria della Vittoria.", "In the church of Santa Maria della Vittoria.")),
  [BRIT("Gian Lorenzo Bernini", "biography/Gian-Lorenzo-Bernini")], tags=["baroque", "sculpture", "rome"]),
],
"music": [
 card("mus-009", "music", ("Vivaldi, Les Quatre Saisons", "Vivaldi, The Four Seasons"),
  ("Publiées à Amsterdam en 1725 dans le recueil Il cimento dell'armonia e dell'inventione, op. 8, Les Quatre Saisons d'Antonio Vivaldi sont quatre concertos pour violon. Chacun est accompagné d'un sonnet qui décrit la scène : chants d'oiseaux, orage d'été, chasse d'automne, glace d'hiver. C'est l'un des premiers grands exemples de musique descriptive.",
   "Published in Amsterdam in 1725 in the collection Il cimento dell'armonia e dell'inventione, Op. 8, Antonio Vivaldi's Four Seasons are four violin concertos. Each comes with a sonnet describing the scene: birdsong, a summer storm, an autumn hunt, winter ice. It is one of the first great examples of descriptive music."),
  ("Quatre concertos, quatre sonnets : une musique qui raconte.", "Four concertos, four sonnets: music that tells a story."),
  quiz(("Quel instrument est le soliste des Quatre Saisons ?", "Which instrument is the soloist in The Four Seasons?"),
       [("La flûte", "The flute"), ("Le violon", "The violin"), ("Le clavecin", "The harpsichord"), ("Le hautbois", "The oboe")],
       1, ("Vivaldi, prêtre surnommé « le Prêtre roux », était lui-même violoniste virtuose.", "Vivaldi, a priest nicknamed “the Red Priest”, was himself a virtuoso violinist.")),
  [BRIT("The Four Seasons", "topic/The-Four-Seasons-by-Vivaldi")], tags=["baroque", "venise", "concerto"]),
 card("mus-010", "music", ("Le Requiem de Mozart", "Mozart's Requiem"),
  ("Commandé anonymement en 1791 par le comte Walsegg, qui voulait le faire passer pour sien, le Requiem en ré mineur est la dernière œuvre de Mozart. Le compositeur meurt le 5 décembre 1791 en laissant la partition inachevée. Sa veuve Constanze la fait terminer, principalement par son élève Franz Xaver Süssmayr. Les circonstances de sa commande ont nourri bien des légendes.",
   "Commissioned anonymously in 1791 by Count Walsegg, who meant to pass it off as his own, the Requiem in D minor is Mozart's last work. The composer died on 5 December 1791, leaving the score unfinished. His widow Constanze had it completed, mainly by his pupil Franz Xaver Süssmayr. The circumstances of the commission fed many legends."),
  ("Inachevé à la mort de Mozart, achevé par Süssmayr.", "Unfinished at Mozart's death, completed by Süssmayr."),
  quiz(("Qui a principalement achevé le Requiem ?", "Who mainly completed the Requiem?"),
       [("Antonio Salieri", "Antonio Salieri"), ("Franz Xaver Süssmayr", "Franz Xaver Süssmayr"), ("Joseph Haydn", "Joseph Haydn"), ("Ludwig van Beethoven", "Ludwig van Beethoven")],
       1, ("La rivalité meurtrière avec Salieri est une légende, popularisée par Pouchkine puis par le film Amadeus.", "The murderous rivalry with Salieri is a legend, popularised by Pushkin and later the film Amadeus.")),
  [BRIT("Requiem in D Minor, K 626", "topic/Requiem-in-D-Minor-K-626"), S("Mozarteum", "Internationale Stiftung Mozarteum", "https://mozarteum.at")],
  tags=["classique", "mozart", "vienne"]),
],
"history": [
 card("his-009", "history", ("Charlemagne, empereur (800)", "Charlemagne, emperor (800)"),
  ("Le jour de Noël de l'an 800, à Rome, le pape Léon III couronne Charlemagne empereur. Le roi des Francs règne alors sur une grande partie de l'Europe occidentale. Son couronnement restaure le titre impérial en Occident et scelle l'alliance entre la papauté et la monarchie franque. Autour de sa cour d'Aix-la-Chapelle se développe une « renaissance carolingienne » des lettres et des arts.",
   "On Christmas Day in the year 800, in Rome, Pope Leo III crowned Charlemagne emperor. The King of the Franks then ruled much of Western Europe. His coronation restored the imperial title in the West and sealed the alliance between the papacy and the Frankish monarchy. Around his court at Aachen a “Carolingian renaissance” of letters and the arts flourished."),
  ("25 décembre 800 : la renaissance de l'Empire en Occident.", "25 December 800: the rebirth of empire in the West."),
  quiz(("Quel pape couronne Charlemagne ?", "Which pope crowned Charlemagne?"),
       [("Grégoire le Grand", "Gregory the Great"), ("Léon III", "Leo III"), ("Urbain II", "Urban II"), ("Innocent III", "Innocent III")],
       1, ("Urbain II prêchera la première croisade en 1095.", "Urban II would preach the First Crusade in 1095.")),
  [BRIT("Charlemagne", "biography/Charlemagne")], kind="timeline",
  timeline=[("768", "Charles devient roi des Francs", "Charles becomes King of the Franks"),
            ("774", "Il devient roi des Lombards", "He becomes King of the Lombards"),
            ("25 décembre 800", "Couronnement impérial à Rome", "Imperial coronation in Rome"),
            ("814", "Mort à Aix-la-Chapelle", "Death at Aachen")],
  tags=["moyen âge", "empire", "francs"]),
 card("his-010", "history", ("La Magna Carta (1215)", "Magna Carta (1215)"),
  ("Le 15 juin 1215, à Runnymede, près de Londres, le roi Jean sans Terre, contraint par ses barons révoltés, appose son sceau sur la Grande Charte. Le texte limite l'arbitraire royal : nul homme libre ne peut être arrêté ou dépossédé sans un jugement légal. Annulée quelques semaines plus tard par le pape, elle est rééditée à plusieurs reprises et devient un symbole fondateur de l'État de droit.",
   "On 15 June 1215, at Runnymede near London, King John, forced by his rebel barons, set his seal to the Great Charter. The text limits royal arbitrariness: no free man may be arrested or dispossessed without lawful judgement. Annulled by the pope a few weeks later, it was reissued several times and became a founding symbol of the rule of law."),
  ("Même le roi est soumis à la loi.", "Even the king is subject to the law."),
  quiz(("Quel roi accepte la Magna Carta ?", "Which king agreed to Magna Carta?"),
       [("Richard Cœur de Lion", "Richard the Lionheart"), ("Jean sans Terre", "King John"), ("Henri II", "Henry II"), ("Édouard Ier", "Edward I")],
       1, ("Jean était le frère cadet de Richard Cœur de Lion.", "John was the younger brother of Richard the Lionheart.")),
  [S("Magna Carta", "The British Library", "https://www.bl.uk/magna-carta"), BRIT("Magna Carta", "topic/Magna-Carta")],
  tags=["moyen âge", "angleterre", "droit"]),
],
"politics": [
 card("pol-009", "politics", ("Le Conseil de l'Europe et la CEDH", "The Council of Europe and the ECHR"),
  ("Fondé en 1949, le Conseil de l'Europe, distinct de l'Union européenne, siège à Strasbourg. Ses États membres ont adopté en 1950, à Rome, la Convention européenne des droits de l'homme. Toute personne peut saisir la Cour européenne des droits de l'homme après avoir épuisé les recours nationaux. La Russie en a été exclue en 2022.",
   "Founded in 1949, the Council of Europe, distinct from the European Union, sits in Strasbourg. Its member states adopted the European Convention on Human Rights in Rome in 1950. Anyone can bring a case before the European Court of Human Rights after exhausting national remedies. Russia was expelled in 2022."),
  ("Le Conseil de l'Europe n'est pas une institution de l'UE.", "The Council of Europe is not an EU institution."),
  quiz(("Où siège la Cour européenne des droits de l'homme ?", "Where does the European Court of Human Rights sit?"),
       [("Bruxelles", "Brussels"), ("Luxembourg", "Luxembourg"), ("Strasbourg", "Strasbourg"), ("La Haye", "The Hague")],
       2, ("Luxembourg accueille la Cour de justice de l'Union européenne, une autre juridiction.", "Luxembourg hosts the Court of Justice of the European Union, a different court.")),
  [S("Conseil de l'Europe", "Conseil de l'Europe", "https://www.coe.int"), S("Cour européenne des droits de l'homme", "CEDH", "https://www.echr.coe.int")],
  tags=["europe", "droits de l'homme", "institutions"]),
],
"geopolitics": [
 card("geo-009", "geopolitics", ("Le détroit de Malacca", "The Strait of Malacca"),
  ("Long de près de 900 km entre la péninsule malaise et l'île indonésienne de Sumatra, le détroit de Malacca relie l'océan Indien à la mer de Chine méridionale. Singapour en contrôle le débouché sud. C'est l'une des routes maritimes les plus fréquentées du monde, par où passent une grande partie des importations énergétiques de la Chine, du Japon et de la Corée du Sud : on parle du « dilemme de Malacca » chinois.",
   "Nearly 900 km long between the Malay Peninsula and the Indonesian island of Sumatra, the Strait of Malacca links the Indian Ocean to the South China Sea. Singapore commands its southern exit. It is one of the busiest sea lanes in the world, carrying a large share of the energy imports of China, Japan and South Korea: hence China's “Malacca dilemma”."),
  ("Un goulet d'étranglement vital pour les économies d'Asie orientale.", "A vital chokepoint for East Asia's economies."),
  quiz(("Quelle cité-État commande le débouché sud du détroit ?", "Which city-state commands the strait's southern exit?"),
       [("Hong Kong", "Hong Kong"), ("Singapour", "Singapore"), ("Macao", "Macau"), ("Brunei", "Brunei")],
       1, ("Singapour est l'un des plus grands ports du monde.", "Singapore is one of the world's largest ports.")),
  [S("World Oil Transit Chokepoints", "U.S. Energy Information Administration", "https://www.eia.gov"), BRIT("Strait of Malacca", "place/Strait-of-Malacca")],
  facts_as_of="2025-01-01", tags=["asie", "détroits", "commerce"]),
],
"books": [
 dict(card("bk-013", "books", ("Saint-Simon, Mémoires", "Saint-Simon, Memoirs"),
  ("Duc et pair, Louis de Rouvroy, duc de Saint-Simon, a vécu à la cour de Louis XIV puis sous la Régence. Retiré, il rédige à partir de 1739 d'immenses Mémoires, publiés intégralement seulement au XIXe siècle. Portraits féroces, querelles de préséance, intrigues de Versailles : c'est le tableau le plus vivant, et le plus partial, de la haute société du Grand Siècle.",
   "A duke and peer, Louis de Rouvroy, Duke of Saint-Simon, lived at the court of Louis XIV and then under the Regency. In retirement he began writing, from 1739, vast Memoirs, published in full only in the 19th century. Ferocious portraits, quarrels over precedence, Versailles intrigue: it is the most vivid, and the most partisan, picture of high society in the Grand Siècle."),
  ("Versailles vu de l'intérieur, par un témoin aussi brillant que partial.", "Versailles seen from within, by a witness as brilliant as he is partisan."),
  quiz(("Sous quel roi Saint-Simon a-t-il vécu à la cour ?", "Under which king did Saint-Simon live at court?"),
       [("Henri IV", "Henry IV"), ("Louis XIII", "Louis XIII"), ("Louis XIV", "Louis XIV"), ("Louis XVI", "Louis XVI")],
       2, ("Ses Mémoires couvrent la fin du règne de Louis XIV et la Régence.", "His Memoirs cover the end of Louis XIV's reign and the Regency.")),
  [GALLICA, BRIT("Louis de Rouvroy, duke de Saint-Simon", "biography/Louis-de-Rouvroy-duc-de-Saint-Simon")],
  tags=["haute société", "versailles", "xviiie"]),
  book={"author": "Louis de Rouvroy, duc de Saint-Simon", "year": "rédigés à partir de 1739", "originalTitle": "Mémoires"}),
],
"philosophy": [
 dict(card("ph-010", "philosophy", ("Montaigne, Les Essais", "Montaigne, The Essays"),
  ("Retiré dans la tour de son château du Périgord, Michel de Montaigne publie ses Essais en 1580, puis les enrichit jusqu'à sa mort en 1592. Il y invente un genre : « essayer » son jugement sur tous les sujets, de l'amitié à la mort, en se prenant lui-même pour objet. Sa devise sceptique, « Que sais-je ? », invite à la modération et à la tolérance en pleines guerres de Religion.",
   "Retired to the tower of his château in Périgord, Michel de Montaigne published his Essays in 1580 and kept enriching them until his death in 1592. He invented a genre: “trying out” his judgement on every subject, from friendship to death, taking himself as the subject. His sceptical motto, “What do I know?”, invites moderation and tolerance in the midst of the Wars of Religion."),
  ("« Que sais-je ? » : le doute comme école de la tolérance.", "“What do I know?”: doubt as a school of tolerance."),
  quiz(("Quelle est la devise de Montaigne ?", "What is Montaigne's motto?"),
       [("« Je pense, donc je suis »", "“I think, therefore I am”"), ("« Que sais-je ? »", "“What do I know?”"), ("« Ose savoir ! »", "“Dare to know!”"), ("« Connais-toi toi-même »", "“Know thyself”")],
       1, ("Les autres sont de Descartes, Kant et de l'inscription du temple de Delphes.", "The others are Descartes', Kant's and the inscription at the temple of Delphi.")),
  [SEP("montaigne", "Michel de Montaigne"), GALLICA], tags=["renaissance", "france", "scepticisme"]),
  book={"author": "Michel de Montaigne", "year": "1580–1595", "originalTitle": "Essais",
        "quote": "Parce que c'était lui, parce que c'était moi.",
        "quoteTranslation": L("Parce que c'était lui, parce que c'était moi.", "Because it was he, because it was I."),
        "quoteSource": "livre I, chap. 28, « De l'amitié »"}),
 card("ph-011", "philosophy", ("Arendt et la banalité du mal", "Arendt and the banality of evil"),
  ("En 1961, la philosophe Hannah Arendt assiste à Jérusalem au procès d'Adolf Eichmann, organisateur de la déportation des Juifs d'Europe. Elle y voit non un monstre mais un fonctionnaire zélé, incapable de penser par lui-même. Son livre Eichmann à Jérusalem (1963) forge l'expression « banalité du mal », qui suscita une vive controverse et reste au cœur des débats sur la responsabilité individuelle.",
   "In 1961 the philosopher Hannah Arendt attended the trial in Jerusalem of Adolf Eichmann, organiser of the deportation of Europe's Jews. She saw not a monster but a zealous official, unable to think for himself. Her book Eichmann in Jerusalem (1963) coined the phrase “the banality of evil”, which sparked fierce controversy and remains central to debates on individual responsibility."),
  ("Le mal peut naître de l'absence de pensée.", "Evil can arise from the absence of thought."),
  quiz(("Où s'est tenu le procès d'Eichmann ?", "Where was Eichmann's trial held?"),
       [("Nuremberg", "Nuremberg"), ("Jérusalem", "Jerusalem"), ("La Haye", "The Hague"), ("Berlin", "Berlin")],
       1, ("Les procès de Nuremberg, eux, se sont tenus en 1945–1946.", "The Nuremberg trials were held in 1945–46.")),
  [SEP("arendt", "Hannah Arendt")], tags=["xxe", "totalitarisme", "responsabilité"]),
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
