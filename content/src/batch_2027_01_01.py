"""New cards, 1 Jan 2027. Appends to content/cards/*.json (skips ids that already exist)."""
import json
from common import *
BRIT = lambda title, path: S(title, "Encyclopaedia Britannica", f"https://www.britannica.com/{path}")
GALLICA = S("Éditions anciennes numérisées", "Gallica — BnF", "https://gallica.bnf.fr")

new = {
"music": [
 card("mus-032", "music", ("Dvořák, la Symphonie du Nouveau Monde", "Dvořák, the New World Symphony"),
  ("Né en Bohême en 1841, Antonín Dvořák est soutenu à ses débuts par Brahms, qui le recommande à son éditeur. En 1892, il part diriger le Conservatoire national de musique à New York. C'est là qu'il compose sa Neuvième Symphonie, « Du Nouveau Monde », créée au Carnegie Hall le 16 décembre 1893 par l'Orchestre philharmonique de New York. Dvořák disait s'être nourri des spirituals afro-américains, que lui chantait notamment son élève Harry Burleigh, et des musiques amérindiennes. La mélodie du Largo, confiée au cor anglais, deviendra même une chanson, « Goin' Home ».",
   "Born in Bohemia in 1841, Antonín Dvořák was supported early on by Brahms, who recommended him to his publisher. In 1892 he left to head the National Conservatory of Music in New York. There he composed his Ninth Symphony, “From the New World”, premiered at Carnegie Hall on 16 December 1893 by the New York Philharmonic. Dvořák said he had drawn on African American spirituals, sung to him in particular by his student Harry Burleigh, and on Native American music. The Largo's melody, given to the cor anglais, even became a song, “Goin' Home”."),
  ("Un Tchèque à New York écoute l'Amérique.", "A Czech in New York listens to America."),
  quiz(("Où la Symphonie du Nouveau Monde est-elle créée ?", "Where was the New World Symphony premiered?"),
       [("À Prague", "In Prague"), ("À Vienne", "In Vienna"), ("Au Carnegie Hall de New York", "At Carnegie Hall, New York"), ("À Boston", "In Boston")],
       2, ("Dvořák dirigeait alors le Conservatoire national de musique de New York.", "Dvořák was then heading the National Conservatory of Music in New York.")),
  [BRIT("Antonín Dvořák", "biography/Antonin-Dvorak"), S("Carnegie Hall history", "Carnegie Hall", "https://www.carnegiehall.org")],
  tags=["romantisme", "symphonie", "amérique"]),
],
"books": [
 dict(card("bk-032", "books", ("Thomas Paine, Le Sens commun", "Thomas Paine, Common Sense"),
  ("Le 10 janvier 1776 paraît à Philadelphie, sans nom d'auteur, une brochure qui enflamme les colonies américaines : Common Sense. Son auteur, Thomas Paine (1737–1809), est un Anglais arrivé en Amérique à la fin de 1774 avec une lettre de recommandation de Benjamin Franklin. Dans une langue simple, il attaque la monarchie héréditaire et appelle à rompre avec l'Angleterre ; six mois plus tard, l'indépendance est déclarée. Paine défend ensuite la Révolution française dans Les Droits de l'homme (1791), est élu à la Convention sans parler français, puis emprisonné sous la Terreur.",
   "On 10 January 1776 a pamphlet appeared in Philadelphia, without an author's name, that set the American colonies ablaze: Common Sense. Its author, Thomas Paine (1737–1809), was an Englishman who had arrived in America at the end of 1774 with a letter of recommendation from Benjamin Franklin. In plain language he attacked hereditary monarchy and called for a break with England; six months later independence was declared. Paine went on to defend the French Revolution in Rights of Man (1791), was elected to the Convention without speaking French, then imprisoned under the Terror."),
  ("Une brochure écrite pour tous, qui fit basculer un continent.", "A pamphlet written for everyone that tipped a continent."),
  quiz(("Contre quoi Paine écrit-il Le Sens commun ?", "What did Paine write Common Sense against?"),
       [("La monarchie héréditaire et la domination anglaise", "Hereditary monarchy and English rule"), ("L'esclavage", "Slavery"), ("La Révolution française", "The French Revolution"), ("Le pouvoir de l'Église", "The power of the Church")],
       0, ("Les Droits de l'homme, en 1791, défendront au contraire la Révolution française.", "Rights of Man, in 1791, would on the contrary defend the French Revolution.")),
  [BRIT("Thomas Paine", "biography/Thomas-Paine"), BRIT("Common Sense", "topic/Common-Sense")],
  tags=["lumières", "pouvoir", "amérique"]),
  book={"author": "Thomas Paine", "year": "1776", "originalTitle": "Common Sense",
        "quote": "Society in every state is a blessing, but government even in its best state is but a necessary evil.",
        "quoteTranslation": L("La société, en tout état, est un bienfait ; mais le gouvernement, même dans son meilleur état, n'est qu'un mal nécessaire.", "Society in every state is a blessing, but government even in its best state is but a necessary evil."),
        "quoteSource": "Chapitre I"}),
],
"art": [
 card("art-033", "art", ("Caillebotte, Rue de Paris, temps de pluie", "Caillebotte, Paris Street; Rainy Day"),
  ("Fils d'une riche famille parisienne, Gustave Caillebotte (1848–1894) est à la fois peintre et mécène : il achète les toiles de ses amis impressionnistes et finance leurs expositions. En 1877, il présente à la troisième exposition impressionniste Rue de Paris, temps de pluie, un grand tableau montrant des passants sous leurs parapluies, près de la gare Saint-Lazare, dans le Paris neuf du baron Haussmann. Cadrage photographique, perspective vertigineuse, pavés luisants : la ville moderne devient un sujet. À sa mort, il lègue sa collection à l'État, qui n'en accepte qu'une partie ; le tableau, lui, est à l'Art Institute de Chicago.",
   "The son of a wealthy Parisian family, Gustave Caillebotte (1848–1894) was both painter and patron: he bought his Impressionist friends' canvases and funded their exhibitions. In 1877 he showed Paris Street; Rainy Day at the third Impressionist exhibition, a large painting of passers-by under their umbrellas near the Gare Saint-Lazare, in Baron Haussmann's new Paris. Photographic framing, vertiginous perspective, gleaming cobbles: the modern city becomes a subject. On his death he bequeathed his collection to the State, which accepted only part of it; the painting itself is in the Art Institute of Chicago."),
  ("Le Paris d'Haussmann, sous la pluie, comme une photographie.", "Haussmann's Paris, in the rain, like a photograph."),
  quiz(("Près de quelle gare se situe la scène ?", "Near which station is the scene set?"),
       [("La gare du Nord", "Gare du Nord"), ("La gare de Lyon", "Gare de Lyon"), ("La gare Saint-Lazare", "Gare Saint-Lazare"), ("La gare d'Austerlitz", "Gare d'Austerlitz")],
       2, ("Monet peignit lui aussi la gare Saint-Lazare en 1877.", "Monet also painted the Gare Saint-Lazare in 1877.")),
  [S("Paris Street; Rainy Day", "Art Institute of Chicago", "https://www.artic.edu/artworks/20684"), BRIT("Gustave Caillebotte", "biography/Gustave-Caillebotte")],
  tags=["impressionnisme", "paris", "xixe"]),
],
"history": [
 card("his-033", "history", ("Le traité de Verdun (843)", "The Treaty of Verdun (843)"),
  ("À la mort de Louis le Pieux, fils de Charlemagne, ses trois fils se disputent l'Empire. En 842, Louis le Germanique et Charles le Chauve s'allient contre leur aîné Lothaire par les serments de Strasbourg, prononcés en langue romane et en langue tudesque : c'est l'un des plus anciens textes en ancêtre du français. En août 843, le traité de Verdun partage l'Empire en trois : la Francie occidentale pour Charles, la Francie orientale pour Louis et, entre les deux, de la mer du Nord à l'Italie, un royaume médian pour Lothaire, qui garde le titre impérial. On y voit souvent l'esquisse de la France et de l'Allemagne.",
   "On the death of Louis the Pious, son of Charlemagne, his three sons fought over the Empire. In 842 Louis the German and Charles the Bald allied against their elder brother Lothair through the Oaths of Strasbourg, sworn in the Romance and Germanic tongues: one of the oldest texts in an ancestor of French. In August 843 the Treaty of Verdun divided the Empire in three: West Francia for Charles, East Francia for Louis and, between them, from the North Sea to Italy, a middle kingdom for Lothair, who kept the imperial title. It is often seen as the outline of France and Germany."),
  ("Un partage de famille qui dessina l'Europe.", "A family inheritance that drew the map of Europe."),
  quiz(("Qui reçoit le royaume médian et le titre impérial ?", "Who received the middle kingdom and the imperial title?"),
       [("Charles le Chauve", "Charles the Bald"), ("Louis le Germanique", "Louis the German"), ("Lothaire", "Lothair"), ("Louis le Pieux", "Louis the Pious")],
       2, ("Le nom de la Lorraine vient de celui de son fils, Lothaire II.", "The name Lorraine comes from that of his son, Lothair II.")),
  [BRIT("Treaty of Verdun", "event/Treaty-of-Verdun"), GALLICA],
  tags=["moyen âge", "carolingiens", "europe"]),
],
"geopolitics": [
 card("geo-033", "geopolitics", ("Les îles Åland, autonomes et démilitarisées", "The Åland Islands, autonomous and demilitarised"),
  ("Entre la Suède et la Finlande, les îles Åland forment un archipel de plusieurs milliers d'îles, dont les habitants parlent suédois. Suédoises jusqu'en 1809, elles passent alors à la Russie avec la Finlande, puis sont démilitarisées en 1856, après la guerre de Crimée. Quand la Finlande devient indépendante en 1917, les Ålandais demandent leur rattachement à la Suède ; en 1921, la Société des Nations tranche en faveur de la souveraineté finlandaise, avec des garanties pour la langue et la culture suédoises. Les îles ont aujourd'hui leur parlement, leur drapeau et un statut particulier dans l'Union européenne.",
   "Between Sweden and Finland, the Åland Islands form an archipelago of several thousand islands whose inhabitants speak Swedish. Swedish until 1809, they then passed to Russia with Finland, and were demilitarised in 1856, after the Crimean War. When Finland became independent in 1917, the Ålanders asked to join Sweden; in 1921 the League of Nations ruled in favour of Finnish sovereignty, with guarantees for the Swedish language and culture. The islands today have their own parliament, their own flag and a special status within the European Union."),
  ("Un conflit territorial réglé par le droit, il y a un siècle.", "A territorial dispute settled by law, a century ago."),
  quiz(("Quelle institution attribue les Åland à la Finlande en 1921 ?", "Which institution awarded Åland to Finland in 1921?"),
       [("L'ONU", "The UN"), ("La Société des Nations", "The League of Nations"), ("Le Conseil nordique", "The Nordic Council"), ("La Cour de justice de l'UE", "The EU Court of Justice")],
       1, ("L'ONU n'existe que depuis 1945.", "The UN has only existed since 1945.")),
  [BRIT("Åland", "place/Aland"), S("Åland in brief", "Government of Åland", "https://www.regeringen.ax")],
  facts_as_of="2027-01-01", tags=["baltique", "autonomie", "minorités"]),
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
