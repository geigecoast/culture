"""New cards, 4 Dec 2026. Appends to content/cards/*.json (skips ids that already exist)."""
import json
from common import *
SEP = lambda slug, title: S(title, "Stanford Encyclopedia of Philosophy", f"https://plato.stanford.edu/entries/{slug}/")
BRIT = lambda title, path: S(title, "Encyclopaedia Britannica", f"https://www.britannica.com/{path}")

new = {
"art": [
 card("art-013", "art", ("Claude Lorrain, le paysage idéal", "Claude Lorrain and the ideal landscape"),
  ("Né en Lorraine vers 1600, Claude Gellée, dit le Lorrain, fait presque toute sa carrière à Rome, où il meurt en 1682. Ports baignés de soleil levant ou couchant, campagnes romaines peuplées de figures antiques ou bibliques : il invente le paysage idéal, où la lumière devient le véritable sujet. Pour déjouer les faussaires, il consigne ses tableaux en dessins dans le Liber Veritatis, aujourd'hui au British Museum ; Turner exigera que deux de ses propres toiles soient accrochées à côté de deux Claude à la National Gallery.",
   "Born in Lorraine around 1600, Claude Gellée, known as Claude Lorrain, spent almost his whole career in Rome, where he died in 1682. Harbours bathed in rising or setting sun, Roman countryside peopled with ancient or biblical figures: he invented the ideal landscape, in which light becomes the true subject. To foil forgers, he recorded his paintings in drawings in the Liber Veritatis, now in the British Museum; Turner would insist that two of his own canvases hang beside two Claudes in the National Gallery."),
  ("Chez le Lorrain, le sujet véritable, c'est la lumière.", "In Claude, the true subject is light."),
  quiz(("À quoi servait le Liber Veritatis ?", "What was the Liber Veritatis for?"),
       [("C'était un traité de perspective", "It was a treatise on perspective"), ("C'était son journal intime", "It was his private diary"), ("À garder trace de ses tableaux contre les faussaires", "To keep a record of his paintings against forgers"), ("C'était le catalogue d'une vente", "It was a sale catalogue")],
       2, ("Ce « livre de vérité » réunit près de deux cents dessins.", "This “book of truth” gathers some two hundred drawings.")),
  [BRIT("Claude Lorrain", "biography/Claude-Lorrain"), S("Liber Veritatis", "British Museum", "https://www.britishmuseum.org")],
  tags=["grand siècle", "paysage", "rome"]),
],
"geopolitics": [
 card("geo-012", "geopolitics", ("Le détroit de Gibraltar", "The Strait of Gibraltar"),
  ("Large d'environ 14 km en son point le plus étroit, le détroit de Gibraltar sépare l'Espagne du Maroc et constitue la seule ouverture de la Méditerranée sur l'Atlantique. Sur la rive nord, le rocher de Gibraltar est britannique depuis sa prise en 1704 et sa cession par l'Espagne au traité d'Utrecht (1713) ; Madrid en revendique la souveraineté, tandis que ses habitants ont voté massivement pour rester britanniques aux référendums de 1967 et 2002. Sur la rive sud, Ceuta, ville espagnole, est revendiquée par le Maroc.",
   "About 14 km wide at its narrowest, the Strait of Gibraltar separates Spain from Morocco and is the Mediterranean's only opening onto the Atlantic. On the northern shore, the Rock of Gibraltar has been British since its capture in 1704 and its cession by Spain under the Treaty of Utrecht (1713); Madrid claims sovereignty over it, while its inhabitants voted overwhelmingly to remain British in the referendums of 1967 and 2002. On the southern shore, Ceuta, a Spanish city, is claimed by Morocco."),
  ("Deux continents, deux revendications, un seul passage.", "Two continents, two claims, a single passage."),
  quiz(("Par quel traité l'Espagne a-t-elle cédé Gibraltar à la Grande-Bretagne ?", "Under which treaty did Spain cede Gibraltar to Great Britain?"),
       [("Les traités de Westphalie", "The Peace of Westphalia"), ("Le traité des Pyrénées", "The Treaty of the Pyrenees"), ("Le congrès de Vienne", "The Congress of Vienna"), ("Le traité d'Utrecht", "The Treaty of Utrecht")],
       3, ("Signé en 1713, il met fin à la guerre de Succession d'Espagne.", "Signed in 1713, it ended the War of the Spanish Succession.")),
  [BRIT("Strait of Gibraltar", "place/Strait-of-Gibraltar"), BRIT("Gibraltar", "place/Gibraltar")],
  facts_as_of="2026-12-04", tags=["détroits", "méditerranée", "souveraineté"]),
],
"history": [
 card("his-013", "history", ("La bataille de Lépante (1571)", "The Battle of Lepanto (1571)"),
  ("Le 7 octobre 1571, dans le golfe de Patras, au large de la Grèce, la flotte de la Sainte Ligue, réunie par le pape Pie V avec l'Espagne et Venise, écrase la flotte ottomane. Elle est commandée par don Juan d'Autriche, demi-frère du roi Philippe II. Ce fut l'une des dernières grandes batailles de galères ; le jeune Cervantès y combattit et y perdit l'usage de la main gauche. Victoire immense dans les esprits, Lépante n'empêcha pourtant pas Venise de céder Chypre aux Ottomans deux ans plus tard.",
   "On 7 October 1571, in the Gulf of Patras off Greece, the fleet of the Holy League, brought together by Pope Pius V with Spain and Venice, crushed the Ottoman fleet. It was commanded by Don John of Austria, half-brother of King Philip II. It was one of the last great galley battles; the young Cervantes fought there and lost the use of his left hand. A huge victory in people's minds, Lepanto nonetheless did not stop Venice from ceding Cyprus to the Ottomans two years later."),
  ("Une victoire éclatante, aux effets plus symboliques que durables.", "A dazzling victory, more symbolic than lasting in its effects."),
  quiz(("Quel écrivain a combattu à Lépante ?", "Which writer fought at Lepanto?"),
       [("Cervantès", "Cervantes"), ("Shakespeare", "Shakespeare"), ("Montaigne", "Montaigne"), ("Rabelais", "Rabelais")],
       0, ("Il y perdit l'usage de la main gauche.", "He lost the use of his left hand there.")),
  [BRIT("Battle of Lepanto", "event/Battle-of-Lepanto-1571")],
  tags=["xvie", "méditerranée", "empire ottoman"]),
],
"philosophy": [
 card("ph-012", "philosophy", ("Épicure et le plaisir", "Epicurus and pleasure"),
  ("Né à Samos en 341 av. J.-C., Épicure fonde à Athènes une école installée dans un jardin, d'où son nom : le Jardin. Loin de l'image de débauche qu'on lui prête, il définit le plaisir comme l'absence de douleur du corps et de trouble de l'âme, l'ataraxie, que l'on atteint en se contentant des désirs naturels et nécessaires. Dans la Lettre à Ménécée, il enseigne que « la mort n'est rien pour nous », puisque là où elle est, nous ne sommes plus ; à Rome, Lucrèce chantera sa doctrine dans De la nature.",
   "Born on Samos in 341 BC, Epicurus founded a school in Athens set in a garden, hence its name: the Garden. Far from the image of debauchery attached to him, he defined pleasure as the absence of pain in the body and of disturbance in the soul, ataraxia, reached by contenting oneself with natural and necessary desires. In the Letter to Menoeceus he taught that “death is nothing to us”, since where death is, we are not; in Rome, Lucretius would sing his doctrine in On the Nature of Things."),
  ("Le vrai plaisir est sobre : la paix du corps et de l'âme.", "True pleasure is sober: peace of body and soul."),
  quiz(("Comment s'appelait l'école d'Épicure ?", "What was Epicurus's school called?"),
       [("L'Académie", "The Academy"), ("Le Lycée", "The Lyceum"), ("Le Portique", "The Stoa"), ("Le Jardin", "The Garden")],
       3, ("L'Académie est celle de Platon, le Lycée d'Aristote, le Portique des stoïciens.", "The Academy was Plato's, the Lyceum Aristotle's, the Stoa the Stoics'.")),
  [SEP("epicurus", "Epicurus")], tags=["antiquité", "grèce", "bonheur"]),
],
"politics": [
 card("pol-012", "politics", ("Le 49.3", "Article 49.3"),
  ("L'article 49, alinéa 3, de la Constitution de 1958 permet au Premier ministre d'engager la responsabilité du gouvernement sur un texte devant l'Assemblée nationale : le texte est alors considéré comme adopté sans vote, sauf si une motion de censure est votée par la majorité des députés, ce qui renverse le gouvernement. Depuis la révision constitutionnelle de 2008, son usage est limité aux lois de finances et de financement de la sécurité sociale, plus un autre texte par session. Ses défenseurs y voient un outil de stabilité hérité de l'instabilité de la IVe République ; ses critiques, un moyen de contourner le débat parlementaire.",
   "Article 49, paragraph 3, of the 1958 Constitution allows the Prime Minister to stake the government's responsibility on a bill before the National Assembly: the bill is then deemed adopted without a vote, unless a motion of censure is passed by a majority of deputies, which brings down the government. Since the 2008 constitutional revision, its use has been limited to budget and social security financing bills, plus one other bill per session. Its defenders see it as a tool of stability, born of the Fourth Republic's instability; its critics, as a way of bypassing parliamentary debate."),
  ("Adopter sans vote, au risque d'être renversé.", "Passing a law without a vote, at the risk of being brought down."),
  quiz(("Que doivent faire les députés pour rejeter un texte engagé par le 49.3 ?", "What must deputies do to reject a bill pushed through with 49.3?"),
       [("Voter contre le texte", "Vote against the bill"), ("Adopter une motion de censure", "Pass a motion of censure"), ("Saisir le Sénat", "Refer it to the Senate"), ("Demander un référendum", "Call for a referendum")],
       1, ("La censure adoptée, le gouvernement doit démissionner.", "If censure passes, the government must resign.")),
  [S("Constitution du 4 octobre 1958", "Conseil constitutionnel", "https://www.conseil-constitutionnel.fr"), S("L'Assemblée nationale et le contrôle du gouvernement", "Assemblée nationale", "https://www.assemblee-nationale.fr")],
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
