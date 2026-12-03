"""New cards, 3 Dec 2026. Appends to content/cards/*.json (skips ids that already exist)."""
import json
from common import *
BRIT = lambda title, path: S(title, "Encyclopaedia Britannica", f"https://www.britannica.com/{path}")

new = {
"art": [
 card("art-012", "art", ("Rembrandt, La Ronde de nuit", "Rembrandt, The Night Watch"),
  ("Achevée en 1642, La Ronde de nuit représente la compagnie de la milice d'Amsterdam du capitaine Frans Banninck Cocq. Là où les portraits de groupe alignaient sagement leurs modèles, Rembrandt saisit la troupe en mouvement, au moment où elle se met en marche, dans un jeu puissant d'ombre et de lumière. Le titre est venu plus tard : le vernis assombri faisait croire à une scène nocturne. Le tableau est l'orgueil du Rijksmuseum d'Amsterdam.",
   "Completed in 1642, The Night Watch depicts the Amsterdam militia company of Captain Frans Banninck Cocq. Where group portraits used to line up their sitters neatly, Rembrandt catches the company in motion, just as it sets off, in a powerful play of shadow and light. The title came later: darkened varnish made it look like a night scene. The painting is the pride of the Rijksmuseum in Amsterdam."),
  ("Un portrait de groupe devenu scène d'action.", "A group portrait turned into a scene of action."),
  quiz(("D'où vient le titre de « Ronde de nuit » ?", "Where does the title “The Night Watch” come from?"),
       [("Rembrandt l'a peint de nuit", "Rembrandt painted it at night"), ("Le vernis assombri faisait croire à une scène nocturne", "Darkened varnish made it look like a night scene"), ("La milice ne patrouillait que la nuit", "The militia patrolled only at night"), ("Le commanditaire l'a exigé", "The patron demanded it")],
       1, ("La scène se déroule en réalité de jour.", "The scene actually takes place in daylight.")),
  [S("The Night Watch", "Rijksmuseum", "https://www.rijksmuseum.nl"), BRIT("Rembrandt van Rijn", "biography/Rembrandt-van-Rijn")],
  tags=["baroque", "pays-bas", "peinture"]),
],
"geopolitics": [
 card("geo-011", "geopolitics", ("Les détroits turcs et la convention de Montreux", "The Turkish Straits and the Montreux Convention"),
  ("Le Bosphore et les Dardanelles, reliés par la mer de Marmara, sont le seul passage entre la mer Noire et la Méditerranée, et tous deux sont sous souveraineté turque. Signée en 1936, la convention de Montreux y garantit en temps de paix la libre circulation des navires marchands, mais limite le passage des navires de guerre des États non riverains de la mer Noire. En 2022, après l'invasion de l'Ukraine par la Russie, la Turquie l'a appliquée pour fermer les détroits aux navires de guerre des belligérants, sauf à ceux qui regagnent leur port d'attache.",
   "The Bosporus and the Dardanelles, linked by the Sea of Marmara, are the only passage between the Black Sea and the Mediterranean, and both lie under Turkish sovereignty. Signed in 1936, the Montreux Convention guarantees merchant ships free passage in peacetime, but restricts the passage of warships belonging to states that do not border the Black Sea. In 2022, after Russia's invasion of Ukraine, Turkey applied it to close the straits to the belligerents' warships, except those returning to their home ports."),
  ("Ankara tient la clé de la mer Noire.", "Ankara holds the key to the Black Sea."),
  quiz(("Quelle mer les détroits turcs relient-ils à la Méditerranée ?", "Which sea do the Turkish Straits link to the Mediterranean?"),
       [("La mer Caspienne", "The Caspian Sea"), ("La mer Noire", "The Black Sea"), ("La mer Rouge", "The Red Sea"), ("La mer Adriatique", "The Adriatic Sea")],
       1, ("La Caspienne est une mer fermée, sans accès à l'océan.", "The Caspian is landlocked, with no outlet to the ocean.")),
  [BRIT("Bosporus", "place/Bosporus"), BRIT("Dardanelles", "place/Dardanelles")],
  facts_as_of="2026-12-03", tags=["détroits", "mer noire", "turquie"]),
],
"history": [
 card("his-012", "history", ("La Fronde (1648–1653)", "The Fronde (1648–1653)"),
  ("Pendant la minorité de Louis XIV, sous la régence d'Anne d'Autriche et le ministère du cardinal Mazarin, la France se soulève : d'abord le parlement de Paris, hostile aux nouveaux impôts, puis les grands seigneurs, Condé en tête. Dans la nuit du 5 au 6 janvier 1649, la famille royale doit fuir Paris pour Saint-Germain-en-Laye. Le mot vient de la fronde, ce lance-pierres des gamins de Paris ; le jeune roi n'oubliera jamais l'humiliation, et sa méfiance envers Paris et la noblesse éclaire l'absolutisme et Versailles.",
   "During Louis XIV's minority, under the regency of Anne of Austria and the ministry of Cardinal Mazarin, France rose up: first the Parlement of Paris, hostile to new taxes, then the great nobles, led by Condé. On the night of 5–6 January 1649 the royal family had to flee Paris for Saint-Germain-en-Laye. The word comes from the fronde, the sling of Parisian street boys; the young king never forgot the humiliation, and his distrust of Paris and the nobility helps explain absolutism and Versailles."),
  ("La révolte qui a fait de Louis XIV un roi absolu.", "The revolt that made Louis XIV an absolute king."),
  quiz(("Quel ministre la Fronde visait-elle ?", "Which minister was the Fronde aimed at?"),
       [("Richelieu", "Richelieu"), ("Mazarin", "Mazarin"), ("Colbert", "Colbert"), ("Fouquet", "Fouquet")],
       1, ("Richelieu était mort en 1642, six ans avant la Fronde.", "Richelieu had died in 1642, six years before the Fronde.")),
  [BRIT("Jules Mazarin", "biography/Jules-Cardinal-Mazarin"), S("Éditions anciennes numérisées", "Gallica — BnF", "https://gallica.bnf.fr")],
  tags=["grand siècle", "france", "révolte"]),
],
"music": [
 card("mus-012", "music", ("Haendel, Le Messie", "Handel, Messiah"),
  ("Né à Halle en 1685 et installé à Londres, Georg Friedrich Haendel compose Le Messie en 1741, en un peu plus de trois semaines, sur un livret tiré de la Bible par Charles Jennens. L'oratorio est créé à Dublin le 13 avril 1742, au profit d'œuvres de charité. Son chœur « Alléluia » est devenu si célèbre que, selon une tradition à l'origine incertaine, le public se lève pour l'écouter.",
   "Born in Halle in 1685 and settled in London, George Frideric Handel composed Messiah in 1741, in just over three weeks, to a libretto drawn from the Bible by Charles Jennens. The oratorio was first performed in Dublin on 13 April 1742, in aid of charities. Its “Hallelujah” chorus became so famous that, by a tradition of uncertain origin, audiences stand to hear it."),
  ("Un oratorio écrit en trois semaines, chanté depuis près de trois siècles.", "An oratorio written in three weeks, sung for nearly three centuries."),
  quiz(("Dans quelle ville Le Messie fut-il créé ?", "In which city was Messiah first performed?"),
       [("Londres", "London"), ("Dublin", "Dublin"), ("Hambourg", "Hamburg"), ("Halle", "Halle")],
       1, ("Haendel vivait à Londres, mais la création eut lieu à Dublin.", "Handel lived in London, but the premiere took place in Dublin.")),
  [BRIT("George Frideric Handel", "biography/George-Frideric-Handel"), S("Handel & Hendrix in London", "Handel House Trust", "https://handelhendrix.org")],
  tags=["baroque", "oratorio", "londres"]),
],
"politics": [
 card("pol-011", "politics", ("Le Sénat", "The French Senate"),
  ("Siégeant au palais du Luxembourg, le Sénat compte 348 sénateurs élus pour six ans au suffrage indirect, par des élus locaux pour l'essentiel ; il se renouvelle par moitié tous les trois ans et représente les collectivités territoriales. Il vote la loi avec l'Assemblée nationale, mais en cas de désaccord persistant le gouvernement peut donner le dernier mot aux députés. Ses défenseurs y voient une chambre de réflexion et la voix des territoires ; ses critiques, une surreprésentation du monde rural. En 1969, le général de Gaulle, qui voulait le réformer, perdit son référendum et démissionna.",
   "Sitting in the Luxembourg Palace, the Senate has 348 senators elected for six years by indirect suffrage, mostly by local elected officials; half of it is renewed every three years and it represents local government. It passes laws together with the National Assembly, but if disagreement persists the government can give the deputies the last word. Its defenders see it as a chamber of reflection and the voice of the regions; its critics, as over-representing rural France. In 1969 General de Gaulle, who wanted to reform it, lost his referendum and resigned."),
  ("La chambre des territoires, et de la seconde lecture.", "The chamber of the regions, and of second thoughts."),
  quiz(("Qui assure l'intérim en cas de vacance de la présidence de la République ?", "Who acts as head of state if the French presidency falls vacant?"),
       [("Le Premier ministre", "The Prime Minister"), ("Le président de l'Assemblée nationale", "The President of the National Assembly"), ("Le président du Sénat", "The President of the Senate"), ("Le président du Conseil constitutionnel", "The President of the Constitutional Council")],
       2, ("C'est l'article 7 de la Constitution ; Alain Poher l'exerça en 1969 et en 1974.", "So says Article 7 of the Constitution; Alain Poher did so in 1969 and 1974.")),
  [S("Le rôle du Sénat", "Sénat", "https://www.senat.fr"), S("Constitution du 4 octobre 1958", "Conseil constitutionnel", "https://www.conseil-constitutionnel.fr")],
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
