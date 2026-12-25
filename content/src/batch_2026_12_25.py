"""New cards, 25 Dec 2026. Appends to content/cards/*.json (skips ids that already exist)."""
import json
from common import *
SEP = lambda slug, title: S(title, "Stanford Encyclopedia of Philosophy", f"https://plato.stanford.edu/entries/{slug}/")
BRIT = lambda title, path: S(title, "Encyclopaedia Britannica", f"https://www.britannica.com/{path}")
GALLICA = S("Éditions anciennes numérisées", "Gallica — BnF", "https://gallica.bnf.fr")

new = {
"art": [
 card("art-028", "art", ("Georges de La Tour, la lumière d'une bougie", "Georges de La Tour, the light of a candle"),
  ("Né en 1593 en Lorraine, Georges de La Tour peint des scènes nocturnes éclairées par une seule flamme : une chandelle, une veilleuse, une torche. Dans Le Nouveau-né, conservé à Rennes, deux femmes veillent un enfant emmailloté dans une lumière recueillie ; La Madeleine à la veilleuse, au Louvre, médite devant un crâne. Il sait aussi peindre le jour et la ruse, comme dans Le Tricheur à l'as de carreau. Oublié pendant près de trois siècles, il fut redécouvert au XXe siècle par l'historien d'art allemand Hermann Voss.",
   "Born in 1593 in Lorraine, Georges de La Tour painted night scenes lit by a single flame: a candle, a night-light, a torch. In The Newborn, kept in Rennes, two women watch over a swaddled child in hushed light; the Magdalene with the Night-Light, in the Louvre, meditates before a skull. He could also paint daylight and cunning, as in The Cheat with the Ace of Diamonds. Forgotten for nearly three centuries, he was rediscovered in the 20th century by the German art historian Hermann Voss."),
  ("Une flamme, un visage, et le silence.", "A flame, a face, and silence."),
  quiz(("Qui a redécouvert Georges de La Tour au XXe siècle ?", "Who rediscovered Georges de La Tour in the 20th century?"),
       [("L'historien d'art Hermann Voss", "The art historian Hermann Voss"), ("Le peintre Picasso", "The painter Picasso"), ("Le critique Diderot", "The critic Diderot"), ("Le poète Baudelaire", "The poet Baudelaire")],
       0, ("Diderot et Baudelaire vécurent bien avant cette redécouverte.", "Diderot and Baudelaire lived well before this rediscovery.")),
  [BRIT("Georges de La Tour", "biography/Georges-de-La-Tour"), S("Le Nouveau-né", "Musée des Beaux-Arts de Rennes", "https://mba.rennes.fr")],
  tags=["baroque", "lorraine", "peinture"]),
],
"books": [
 dict(card("bk-027", "books", ("Fénelon, Les Aventures de Télémaque", "Fénelon, The Adventures of Telemachus"),
  ("Précepteur du duc de Bourgogne, petit-fils de Louis XIV, l'archevêque de Cambrai François de Fénelon (1651–1715) écrit pour son élève Les Aventures de Télémaque, parues en 1699. Le fils d'Ulysse y parcourt la Méditerranée sous la conduite de Mentor, qui n'est autre que la déesse Minerve. Au fil des étapes, le roman enseigne au futur roi la paix, la frugalité et la modération, et condamne la guerre, le luxe et le pouvoir sans frein : on y lut une critique de Louis XIV. Fénelon, déjà en disgrâce, n'en fut que plus éloigné de la cour, mais le livre devint l'un des plus lus du XVIIIe siècle.",
   "Tutor to the Duke of Burgundy, Louis XIV's grandson, the Archbishop of Cambrai François de Fénelon (1651–1715) wrote for his pupil The Adventures of Telemachus, published in 1699. Ulysses' son travels the Mediterranean guided by Mentor, who is none other than the goddess Minerva. Stage by stage, the novel teaches the future king peace, frugality and moderation, and condemns war, luxury and unchecked power: readers saw in it a critique of Louis XIV. Fénelon, already in disgrace, was kept all the further from court, but the book became one of the most widely read of the 18th century."),
  ("Un miroir des princes qui déplut au Roi-Soleil.", "A mirror for princes that displeased the Sun King."),
  quiz(("Qui se cache sous les traits de Mentor ?", "Who is hidden behind Mentor's features?"),
       [("Ulysse", "Ulysses"), ("Minerve", "Minerva"), ("Calypso", "Calypso"), ("Neptune", "Neptune")],
       1, ("Le mot « mentor » vient de ce personnage.", "The word “mentor” comes from this character.")),
  [BRIT("François de Salignac de La Mothe-Fénelon", "biography/Francois-de-Salignac-de-La-Mothe-Fenelon"), GALLICA],
  tags=["grand siècle", "pouvoir", "éducation"]),
  book={"author": "Fénelon", "year": "1699", "originalTitle": "Les Aventures de Télémaque"}),
],
"geopolitics": [
 card("geo-028", "geopolitics", ("Le Groenland", "Greenland"),
  ("Plus grande île du monde, peuplée d'environ 56 000 habitants, en majorité inuits, le Groenland fait partie du royaume de Danemark. D'abord colonie, il obtient l'autonomie en 1979, puis une loi de 2009 étend son autogouvernement et reconnaît au peuple groenlandais le droit de choisir l'indépendance. Il a quitté la Communauté européenne en 1985. Les États-Unis y disposent d'une base militaire, Pituffik ; en 2019, puis à nouveau en 2025, le président Donald Trump a dit vouloir acquérir l'île, ce que Copenhague et Nuuk ont rejeté. La fonte des glaces et les ressources minières renforcent son importance stratégique.",
   "The world's largest island, home to about 56,000 people, mostly Inuit, Greenland is part of the Kingdom of Denmark. First a colony, it gained home rule in 1979, and a 2009 law extended its self-government and recognised the Greenlandic people's right to choose independence. It left the European Community in 1985. The United States has a military base there, Pituffik; in 2019, and again in 2025, President Donald Trump said he wanted to acquire the island, which Copenhagen and Nuuk rejected. Melting ice and mineral resources add to its strategic importance."),
  ("Une île immense, convoitée, et maîtresse de son avenir.", "A vast, coveted island, master of its own future."),
  quiz(("Quand le Groenland a-t-il quitté la Communauté européenne ?", "When did Greenland leave the European Community?"),
       [("En 1973", "In 1973"), ("En 1985", "In 1985"), ("En 2009", "In 2009"), ("Jamais", "Never")],
       1, ("Il y était entré en 1973 avec le Danemark.", "It had joined in 1973 together with Denmark.")),
  [BRIT("Greenland", "place/Greenland"), S("Naalakkersuisut", "Government of Greenland", "https://naalakkersuisut.gl")],
  facts_as_of="2026-12-25", tags=["arctique", "danemark", "états-unis"]),
],
"philosophy": [
 card("ph-028", "philosophy", ("Condorcet et le progrès", "Condorcet and progress"),
  ("Mathématicien, secrétaire perpétuel de l'Académie des sciences et député girondin, Nicolas de Condorcet (1743–1794) a montré qu'un vote à la majorité entre trois options peut produire des préférences collectives incohérentes : c'est le « paradoxe de Condorcet ». Proscrit sous la Terreur, caché à Paris, il rédige l'Esquisse d'un tableau historique des progrès de l'esprit humain, où il annonce la perfectibilité indéfinie de l'humanité par l'instruction, l'égalité et la science. Arrêté en mars 1794, il meurt en prison ; l'Esquisse paraît l'année suivante.",
   "A mathematician, permanent secretary of the Academy of Sciences and a Girondin deputy, Nicolas de Condorcet (1743–1794) showed that majority voting among three options can produce inconsistent collective preferences: the “Condorcet paradox”. Outlawed during the Terror and hiding in Paris, he wrote the Sketch for a Historical Picture of the Progress of the Human Mind, foretelling humanity's indefinite perfectibility through education, equality and science. Arrested in March 1794, he died in prison; the Sketch appeared the following year."),
  ("Croire au progrès, caché sous la Terreur.", "Believing in progress while hiding from the Terror."),
  quiz(("Dans quelles conditions Condorcet écrit-il l'Esquisse ?", "In what circumstances did Condorcet write the Sketch?"),
       [("Caché pour échapper à la Terreur", "In hiding from the Terror"), ("En exil à Londres", "In exile in London"), ("À l'Académie, en pleine gloire", "At the Academy, at the height of his fame"), ("En ambassade à Vienne", "On an embassy to Vienna")],
       0, ("Il fut arrêté peu après l'avoir achevée.", "He was arrested shortly after finishing it.")),
  [SEP("condorcet", "Nicolas de Condorcet"), GALLICA], tags=["lumières", "france", "progrès"]),
],
"politics": [
 card("pol-027", "politics", ("La Cour constitutionnelle de Karlsruhe", "Germany's Constitutional Court in Karlsruhe"),
  ("Créée en 1951 et installée à Karlsruhe, la Cour constitutionnelle fédérale allemande veille au respect de la Loi fondamentale. Ses seize juges, répartis en deux sénats, sont élus pour moitié par le Bundestag et pour moitié par le Bundesrat, à la majorité des deux tiers, pour un mandat unique de douze ans. Tout citoyen peut la saisir d'un recours constitutionnel s'il s'estime lésé dans ses droits fondamentaux, une fois les autres voies épuisées. Respectée comme gardienne de la démocratie, elle est parfois critiquée pour peser sur des choix politiques.",
   "Created in 1951 and based in Karlsruhe, Germany's Federal Constitutional Court ensures respect for the Basic Law. Its sixteen judges, divided into two senates, are elected half by the Bundestag and half by the Bundesrat, by a two-thirds majority, for a single twelve-year term. Any citizen may bring a constitutional complaint before it if they believe their fundamental rights have been violated, once other remedies are exhausted. Respected as a guardian of democracy, it is sometimes criticised for weighing on political choices."),
  ("Seize juges, gardiens de la Loi fondamentale.", "Sixteen judges, guardians of the Basic Law."),
  quiz(("Dans quelle ville siège la Cour constitutionnelle fédérale allemande ?", "In which city does Germany's Federal Constitutional Court sit?"),
       [("Berlin", "Berlin"), ("Bonn", "Bonn"), ("Karlsruhe", "Karlsruhe"), ("Francfort", "Frankfurt")],
       2, ("Le Bundestag, lui, siège à Berlin.", "The Bundestag, for its part, sits in Berlin.")),
  [S("Bundesverfassungsgericht", "Bundesverfassungsgericht", "https://www.bundesverfassungsgericht.de"), S("Deutscher Bundestag", "Deutscher Bundestag", "https://www.bundestag.de")],
  tags=["allemagne", "droit", "institutions"]),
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
