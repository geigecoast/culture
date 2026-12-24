"""New cards, 24 Dec 2026. Appends to content/cards/*.json (skips ids that already exist)."""
import json
from common import *
SEP = lambda slug, title: S(title, "Stanford Encyclopedia of Philosophy", f"https://plato.stanford.edu/entries/{slug}/")
BRIT = lambda title, path: S(title, "Encyclopaedia Britannica", f"https://www.britannica.com/{path}")
GALLICA = S("Éditions anciennes numérisées", "Gallica — BnF", "https://gallica.bnf.fr")

new = {
"art": [
 card("art-027", "art", ("Bosch, Le Jardin des délices", "Bosch, The Garden of Earthly Delights"),
  ("Peintre de Bois-le-Duc, aux Pays-Bas, Jérôme Bosch (vers 1450–1516) peuple ses tableaux de créatures étranges, d'hybrides et de supplices. Son triptyque Le Jardin des délices, peint vers 1490–1510, montre à gauche le paradis terrestre, au centre une humanité nue livrée aux plaisirs, à droite un enfer musical et cauchemardesque. Fermé, il présente en grisaille la création du monde. Collectionné par Philippe II d'Espagne, il est aujourd'hui au Prado, et son sens exact reste discuté.",
   "A painter from 's-Hertogenbosch in the Netherlands, Hieronymus Bosch (c. 1450–1516) filled his pictures with strange creatures, hybrids and torments. His triptych The Garden of Earthly Delights, painted around 1490–1510, shows on the left the earthly paradise, in the centre a naked humanity given over to pleasures, and on the right a musical, nightmarish hell. Closed, it shows the creation of the world in grisaille. Collected by Philip II of Spain, it is now in the Prado, and its exact meaning is still debated."),
  ("Paradis, plaisirs et enfer, en trois panneaux.", "Paradise, pleasures and hell, in three panels."),
  quiz(("Que représente le volet droit du Jardin des délices ?", "What does the right wing of The Garden of Earthly Delights show?"),
       [("Le paradis terrestre", "The earthly paradise"), ("La création du monde", "The creation of the world"), ("L'enfer", "Hell"), ("Le Jugement dernier", "The Last Judgment")],
       2, ("Le paradis est à gauche ; la création du monde, sur les volets fermés.", "Paradise is on the left; the creation of the world, on the closed wings.")),
  [S("El jardín de las delicias", "Museo Nacional del Prado", "https://www.museodelprado.es"), BRIT("Hieronymus Bosch", "biography/Hieronymus-Bosch")],
  tags=["renaissance", "pays-bas", "peinture"]),
],
"geopolitics": [
 card("geo-027", "geopolitics", ("Le Haut-Karabagh", "Nagorno-Karabakh"),
  ("Enclave peuplée surtout d'Arméniens au sein de l'Azerbaïdjan soviétique, le Haut-Karabagh fait sécession à la fin de l'URSS ; au terme d'une guerre achevée en 1994, les forces arméniennes le contrôlent avec plusieurs districts voisins. En 2020, une guerre de quarante-quatre jours permet à l'Azerbaïdjan de reprendre une grande partie de ces territoires. En septembre 2023, une offensive éclair entraîne la reddition des autorités locales et le départ vers l'Arménie de la quasi-totalité de la population arménienne. Bakou y voit le rétablissement de son intégrité territoriale ; Erevan et de nombreuses voix, un exode forcé.",
   "An enclave populated mostly by Armenians within Soviet Azerbaijan, Nagorno-Karabakh broke away at the end of the USSR; after a war that ended in 1994, Armenian forces controlled it along with several neighbouring districts. In 2020 a forty-four-day war allowed Azerbaijan to retake much of this territory. In September 2023 a lightning offensive led to the surrender of the local authorities and the departure for Armenia of almost the entire Armenian population. Baku sees it as the restoration of its territorial integrity; Yerevan and many others, as a forced exodus."),
  ("Trente ans de conflit, refermés en une offensive.", "Thirty years of conflict, closed in one offensive."),
  quiz(("Combien de jours dura la guerre de 2020 au Haut-Karabagh ?", "How many days did the 2020 Nagorno-Karabakh war last?"),
       [("Six", "Six"), ("Quarante-quatre", "Forty-four"), ("Cent", "One hundred"), ("Trois cent soixante-cinq", "Three hundred and sixty-five")],
       1, ("Elle se termina par un cessez-le-feu négocié par la Russie.", "It ended with a ceasefire brokered by Russia.")),
  [BRIT("Nagorno-Karabakh", "place/Nagorno-Karabakh")],
  facts_as_of="2026-12-24", tags=["caucase", "arménie", "azerbaïdjan"]),
],
"history": [
 card("his-027", "history", ("Bouvines (1214)", "Bouvines (1214)"),
  ("Le dimanche 27 juillet 1214, près de Lille, le roi de France Philippe Auguste affronte une coalition réunissant l'empereur Otton IV, le comte de Flandre et le comte de Boulogne, soutenus par le roi d'Angleterre Jean sans Terre. La victoire française est complète : les deux comtes sont faits prisonniers, l'empereur s'enfuit. Otton perd bientôt sa couronne, Jean sans Terre affaibli doit concéder la Grande Charte l'année suivante, et la monarchie capétienne sort grandie. L'historien Georges Duby en a fait le sujet d'un livre célèbre, Le Dimanche de Bouvines.",
   "On Sunday 27 July 1214, near Lille, King Philip Augustus of France faced a coalition of Emperor Otto IV, the Count of Flanders and the Count of Boulogne, backed by King John of England. The French victory was complete: both counts were taken prisoner and the Emperor fled. Otto soon lost his crown, a weakened John had to grant Magna Carta the following year, and the Capetian monarchy emerged stronger. The historian Georges Duby made it the subject of a famous book, The Legend of Bouvines."),
  ("Une bataille d'un dimanche qui fit la France capétienne.", "A Sunday battle that made Capetian France."),
  quiz(("Quel roi de France remporte la bataille de Bouvines ?", "Which French king won the Battle of Bouvines?"),
       [("Louis IX", "Louis IX"), ("Philippe Auguste", "Philip Augustus"), ("Philippe le Bel", "Philip the Fair"), ("Louis VI", "Louis VI")],
       1, ("Il s'agit de Philippe II, dit Philippe Auguste.", "This is Philip II, known as Philip Augustus.")),
  [BRIT("Battle of Bouvines", "event/Battle-of-Bouvines"), GALLICA],
  tags=["moyen âge", "france", "capétiens"]),
],
"music": [
 card("mus-027", "music", ("Charpentier, le Te Deum et la messe de minuit", "Charpentier, the Te Deum and the Midnight Mass"),
  ("Formé à Rome auprès de Carissimi, Marc-Antoine Charpentier (1643–1704) compose pour Molière la musique du Malade imaginaire, pour la duchesse de Guise et pour les Jésuites, avant de devenir maître de musique de la Sainte-Chapelle. Écarté de l'opéra par le monopole de Lully, il excelle dans la musique sacrée. Sa Messe de minuit pour Noël reprend des airs de noëls populaires, et le prélude de son Te Deum, éclatant de trompettes, sert depuis 1954 d'indicatif à l'Eurovision.",
   "Trained in Rome under Carissimi, Marc-Antoine Charpentier (1643–1704) wrote the music for Molière's The Imaginary Invalid, and worked for the Duchess of Guise and for the Jesuits, before becoming music master of the Sainte-Chapelle. Kept out of opera by Lully's monopoly, he excelled in sacred music. His Midnight Mass for Christmas draws on popular carol tunes, and the trumpet-bright prelude to his Te Deum has served since 1954 as the Eurovision theme."),
  ("Le baroque français que tout le monde connaît sans le savoir.", "The French Baroque everyone knows without knowing it."),
  quiz(("Quelle institution a fait du prélude de son Te Deum son indicatif ?", "Which organisation made the prelude to his Te Deum its signature tune?"),
       [("L'Eurovision", "Eurovision"), ("L'Opéra de Paris", "The Paris Opéra"), ("Les Jeux olympiques", "The Olympic Games"), ("L'ONU", "The UN")],
       0, ("L'Union européenne de radio-télévision l'utilise depuis 1954.", "The European Broadcasting Union has used it since 1954.")),
  [BRIT("Marc-Antoine Charpentier", "biography/Marc-Antoine-Charpentier"), S("Centre de musique baroque de Versailles", "CMBV", "https://cmbv.fr")],
  tags=["baroque", "noël", "musique sacrée"]),
],
"philosophy": [
 card("ph-027", "philosophy", ("Boèce, la Consolation de philosophie", "Boethius, The Consolation of Philosophy"),
  ("Aristocrate romain, consul en 510 et haut dignitaire du roi ostrogoth Théodoric, Boèce (vers 480–524) est accusé de trahison, emprisonné à Pavie et exécuté. En prison, il écrit la Consolation de philosophie, mêlant prose et vers : Dame Philosophie lui apparaît et lui montre que la Fortune tourne sa roue au hasard, et que le vrai bonheur ne dépend pas d'elle. Traducteur de la logique d'Aristote en latin, il fut l'un des maîtres du Moyen Âge ; son livre fut traduit en anglais par Chaucer et, plus tard, par la reine Élisabeth Ire.",
   "A Roman aristocrat, consul in 510 and a high official of the Ostrogothic king Theodoric, Boethius (c. 480–524) was accused of treason, imprisoned at Pavia and executed. In prison he wrote The Consolation of Philosophy, mixing prose and verse: Lady Philosophy appears to him and shows him that Fortune turns her wheel at random, and that true happiness does not depend on her. A translator of Aristotle's logic into Latin, he was one of the masters of the Middle Ages; his book was translated into English by Chaucer and, later, by Queen Elizabeth I."),
  ("La Fortune tourne ; le sage ne tourne pas avec elle.", "Fortune turns; the wise man does not turn with her."),
  quiz(("Qui vient consoler Boèce dans sa prison ?", "Who comes to console Boethius in his prison?"),
       [("Dame Philosophie", "Lady Philosophy"), ("La Fortune", "Fortune"), ("Socrate", "Socrates"), ("Un ange", "An angel")],
       0, ("La Fortune, elle, est celle dont il se plaint.", "Fortune, for her part, is the one he complains of.")),
  [SEP("boethius", "Anicius Manlius Severinus Boethius")], tags=["antiquité tardive", "rome", "consolation"]),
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
