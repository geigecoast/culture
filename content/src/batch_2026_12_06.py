"""New cards, 6 Dec 2026. Appends to content/cards/*.json (skips ids that already exist)."""
import json
from common import *
BRIT = lambda title, path: S(title, "Encyclopaedia Britannica", f"https://www.britannica.com/{path}")
GALLICA = S("Éditions anciennes numérisées", "Gallica — BnF", "https://gallica.bnf.fr")

new = {
"art": [
 card("art-014", "art", ("Watteau et la fête galante", "Watteau and the fête galante"),
  ("Né à Valenciennes en 1684, Antoine Watteau peint des couples élégants qui conversent, jouent de la musique ou rêvent dans des parcs ombragés, entre théâtre et songe. En 1717, il présente à l'Académie royale Le Pèlerinage à l'île de Cythère ; faute de catégorie existante, l'Académie le reçoit comme peintre de « fêtes galantes », un genre créé pour lui. Mort de la tuberculose en 1721, à trente-six ans, il laisse un art délicat et mélancolique qui ouvre le XVIIIe siècle.",
   "Born in Valenciennes in 1684, Antoine Watteau painted elegant couples conversing, making music or dreaming in shady parks, somewhere between theatre and reverie. In 1717 he presented The Embarkation for Cythera to the Royal Academy; lacking an existing category, the Academy received him as a painter of “fêtes galantes”, a genre created for him. Dead of tuberculosis in 1721, at thirty-six, he left a delicate, melancholy art that opens the 18th century."),
  ("Un genre inventé pour un seul peintre.", "A genre invented for a single painter."),
  quiz(("Pour quel tableau l'Académie créa-t-elle la catégorie de « fête galante » ?", "For which painting did the Academy create the category of “fête galante”?"),
       [("L'Enseigne de Gersaint", "Gersaint's Shopsign"), ("Pierrot", "Pierrot"), ("Le Pèlerinage à l'île de Cythère", "The Embarkation for Cythera"), ("Les Bergers d'Arcadie", "The Arcadian Shepherds")],
       2, ("Les Bergers d'Arcadie sont de Poussin, un siècle plus tôt.", "The Arcadian Shepherds is by Poussin, a century earlier.")),
  [BRIT("Antoine Watteau", "biography/Antoine-Watteau"), S("Le Pèlerinage à l'île de Cythère", "Musée du Louvre", "https://www.louvre.fr")],
  tags=["xviiie", "peinture", "rococo"]),
],
"geopolitics": [
 card("geo-014", "geopolitics", ("Kaliningrad, l'enclave russe", "Kaliningrad, Russia's exclave"),
  ("Ancienne Königsberg, capitale de la Prusse-Orientale et ville de Kant, Kaliningrad est annexée par l'URSS en 1945 et rebaptisée en 1946. Depuis la dissolution de l'Union soviétique, ce territoire russe sur la Baltique est séparé du reste de la Russie, enclavé entre la Pologne et la Lituanie, membres de l'OTAN et de l'Union européenne depuis 2004. Moscou y voit un avant-poste militaire, où stationne la flotte de la Baltique ; ses voisins, une menace à leurs portes, et le transit entre l'enclave et la Russie reste un sujet de tensions.",
   "Formerly Königsberg, capital of East Prussia and Kant's city, Kaliningrad was annexed by the USSR in 1945 and renamed in 1946. Since the dissolution of the Soviet Union, this Russian territory on the Baltic has been cut off from the rest of Russia, wedged between Poland and Lithuania, members of NATO and the European Union since 2004. Moscow sees it as a military outpost, home to the Baltic Fleet; its neighbours, as a threat on their doorstep, and transit between the exclave and Russia remains a source of tension."),
  ("Un morceau de Russie au cœur de l'Union européenne.", "A piece of Russia in the heart of the European Union."),
  quiz(("Entre quels pays l'enclave de Kaliningrad est-elle située ?", "Between which countries does the Kaliningrad exclave lie?"),
       [("La Lettonie et l'Estonie", "Latvia and Estonia"), ("La Pologne et la Lituanie", "Poland and Lithuania"), ("La Biélorussie et l'Ukraine", "Belarus and Ukraine"), ("La Finlande et l'Estonie", "Finland and Estonia")],
       1, ("Elle s'ouvre au nord-ouest sur la mer Baltique.", "To the north-west it opens onto the Baltic Sea.")),
  [BRIT("Kaliningrad", "place/Kaliningrad-Russia")],
  facts_as_of="2026-12-06", tags=["russie", "baltique", "otan"]),
],
"history": [
 card("his-014", "history", ("Le Camp du Drap d'or (1520)", "The Field of the Cloth of Gold (1520)"),
  ("En juin 1520, près de Calais, alors possession anglaise, François Ier et Henri VIII se rencontrent pendant près de trois semaines. Tentes tendues d'étoffes d'or, palais éphémères, tournois et banquets : chaque roi cherche à éblouir l'autre, au point que la rencontre donne son nom à ce faste. Le résultat politique est mince : peu après, Henri VIII se rapproche de l'empereur Charles Quint, le grand rival de François Ier.",
   "In June 1520, near Calais, then an English possession, Francis I and Henry VIII met for nearly three weeks. Tents hung with cloth of gold, temporary palaces, tournaments and banquets: each king sought to dazzle the other, so much that the meeting took its name from the display. The political result was slight: soon afterwards Henry VIII drew closer to Emperor Charles V, Francis I's great rival."),
  ("Le sommet le plus fastueux de la Renaissance, et l'un des plus vains.", "The most lavish summit of the Renaissance, and one of the most futile."),
  quiz(("Près de quelle ville se tint le Camp du Drap d'or ?", "Near which town was the Field of the Cloth of Gold held?"),
       [("Boulogne", "Boulogne"), ("Reims", "Reims"), ("Rouen", "Rouen"), ("Calais", "Calais")],
       3, ("Calais resta anglaise jusqu'en 1558.", "Calais remained English until 1558.")),
  [BRIT("Field of Cloth of Gold", "event/Field-of-Cloth-of-Gold"), GALLICA],
  tags=["renaissance", "diplomatie", "angleterre"]),
],
"music": [
 card("mus-014", "music", ("Bach, la Passion selon saint Matthieu", "Bach, the St Matthew Passion"),
  ("Créée à Leipzig pour le Vendredi saint, probablement en 1727, la Passion selon saint Matthieu de Jean-Sébastien Bach met en musique le récit de l'Évangile, entrecoupé d'airs méditatifs et de chorals, sur des textes de Picander. Écrite pour deux chœurs et deux orchestres, elle est l'une des œuvres les plus vastes de Bach. Oubliée après sa mort, elle est ressuscitée à Berlin en 1829 par Felix Mendelssohn, âgé de vingt ans : ce concert lance la redécouverte de Bach.",
   "First performed in Leipzig on Good Friday, probably in 1727, Johann Sebastian Bach's St Matthew Passion sets the Gospel narrative to music, interspersed with meditative arias and chorales, to texts by Picander. Written for two choirs and two orchestras, it is one of Bach's largest works. Forgotten after his death, it was revived in Berlin in 1829 by the twenty-year-old Felix Mendelssohn: that concert launched the rediscovery of Bach."),
  ("Le chef-d'œuvre oublié qui a ressuscité Bach.", "The forgotten masterpiece that brought Bach back to life."),
  quiz(("Qui fit redécouvrir la Passion selon saint Matthieu en 1829 ?", "Who revived the St Matthew Passion in 1829?"),
       [("Felix Mendelssohn", "Felix Mendelssohn"), ("Robert Schumann", "Robert Schumann"), ("Johannes Brahms", "Johannes Brahms"), ("Franz Liszt", "Franz Liszt")],
       0, ("Mendelssohn la dirigea à Berlin, à vingt ans.", "Mendelssohn conducted it in Berlin, aged twenty.")),
  [BRIT("Johann Sebastian Bach", "biography/Johann-Sebastian-Bach"), S("Bach-Archiv Leipzig", "Bach-Archiv Leipzig", "https://www.bach-leipzig.de")],
  tags=["baroque", "bach", "leipzig"]),
],
"politics": [
 card("pol-014", "politics", ("La Cour suprême des États-Unis", "The US Supreme Court"),
  ("Composée de neuf juges depuis 1869, la Cour suprême des États-Unis est la plus haute juridiction du pays. Ses membres sont nommés à vie par le président, avec l'accord du Sénat. Depuis l'arrêt Marbury v. Madison (1803), elle peut écarter une loi contraire à la Constitution, ce qui lui donne un rôle décisif sur les grandes questions de société. Les « originalistes » veulent lire la Constitution selon son sens d'origine, leurs adversaires comme un texte vivant ; et chaque nomination devient un enjeu politique majeur.",
   "Made up of nine justices since 1869, the Supreme Court of the United States is the country's highest court. Its members are appointed for life by the President, with the consent of the Senate. Since Marbury v. Madison (1803), it can strike down a law that conflicts with the Constitution, which gives it a decisive role on the great social questions. “Originalists” want to read the Constitution according to its original meaning, their opponents as a living document; and every appointment becomes a major political battle."),
  ("Neuf juges à vie, gardiens et interprètes de la Constitution.", "Nine justices for life, guardians and interpreters of the Constitution."),
  quiz(("Quel arrêt fonde le contrôle de constitutionnalité aux États-Unis ?", "Which decision established judicial review in the United States?"),
       [("Brown v. Board of Education", "Brown v. Board of Education"), ("Miranda v. Arizona", "Miranda v. Arizona"), ("Marbury v. Madison", "Marbury v. Madison"), ("Roe v. Wade", "Roe v. Wade")],
       2, ("Il fut rendu en 1803 sous la présidence du juge John Marshall.", "It was handed down in 1803 under Chief Justice John Marshall.")),
  [S("About the Court", "Supreme Court of the United States", "https://www.supremecourt.gov"), BRIT("Supreme Court of the United States", "topic/Supreme-Court-of-the-United-States")],
  tags=["états-unis", "droit", "débat"]),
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
