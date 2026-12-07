"""New cards, 7 Dec 2026. Appends to content/cards/*.json (skips ids that already exist)."""
import json
from common import *
SEP = lambda slug, title: S(title, "Stanford Encyclopedia of Philosophy", f"https://plato.stanford.edu/entries/{slug}/")
BRIT = lambda title, path: S(title, "Encyclopaedia Britannica", f"https://www.britannica.com/{path}")
GALLICA = S("Éditions anciennes numérisées", "Gallica — BnF", "https://gallica.bnf.fr")

new = {
"art": [
 card("art-015", "art", ("Le Greco, de la Crète à Tolède", "El Greco, from Crete to Toledo"),
  ("Né en Crète en 1541, Domínikos Theotokópoulos se forme d'abord comme peintre d'icônes, puis à Venise et à Rome, avant de s'installer en 1577 à Tolède, où il vivra jusqu'à sa mort en 1614 ; les Espagnols l'appellent simplement « le Grec ». Figures étirées, couleurs froides et lumières surnaturelles : sa peinture religieuse semble tendue vers le ciel. Son chef-d'œuvre, L'Enterrement du comte d'Orgaz, se trouve toujours dans l'église Santo Tomé de Tolède. Longtemps jugé bizarre, il fut redécouvert à la fin du XIXe siècle et admiré par les modernes.",
   "Born in Crete in 1541, Doménikos Theotokópoulos trained first as an icon painter, then in Venice and Rome, before settling in Toledo in 1577, where he lived until his death in 1614; the Spanish simply called him “the Greek”. Elongated figures, cool colours and unearthly light: his religious painting seems to strain towards heaven. His masterpiece, The Burial of the Count of Orgaz, still hangs in the church of Santo Tomé in Toledo. Long judged strange, he was rediscovered at the end of the 19th century and admired by the moderns."),
  ("Un Grec de Venise devenu le plus espagnol des peintres.", "A Greek from Venice who became the most Spanish of painters."),
  quiz(("Dans quelle ville le Greco s'installe-t-il en 1577 ?", "In which city did El Greco settle in 1577?"),
       [("Madrid", "Madrid"), ("Séville", "Seville"), ("Tolède", "Toledo"), ("Valence", "Valencia")],
       2, ("Il y peint L'Enterrement du comte d'Orgaz.", "There he painted The Burial of the Count of Orgaz.")),
  [BRIT("El Greco", "biography/El-Greco"), S("The Assumption of the Virgin", "Art Institute of Chicago", "https://www.artic.edu/artworks/87479")],
  tags=["renaissance", "espagne", "peinture"]),
],
"books": [
 dict(card("bk-015", "books", ("La Bruyère, Les Caractères", "La Bruyère, The Characters"),
  ("En 1688, Jean de La Bruyère publie, à la suite de sa traduction des Caractères du Grec Théophraste, ses propres Caractères ou les Mœurs de ce siècle. Précepteur d'un petit-fils du Grand Condé, il observe de près la cour et la ville et en tire des portraits aux noms antiques, comme Giton le riche ou Phédon le pauvre, et des maximes acérées sur les grands, l'argent et la mode. Le livre, enrichi d'édition en édition, lui vaut un immense succès et son élection à l'Académie française en 1693.",
   "In 1688 Jean de La Bruyère published, after his translation of the Greek Theophrastus's Characters, his own Characters, or the Manners of This Age. Tutor to a grandson of the Great Condé, he watched court and town at close quarters and drew from them portraits with ancient names, such as Giton the rich man and Phédon the poor one, and sharp maxims on the great, money and fashion. Enlarged from edition to edition, the book brought him immense success and election to the Académie française in 1693."),
  ("La comédie sociale du Grand Siècle, croquée sur le vif.", "The social comedy of the Grand Siècle, sketched from life."),
  quiz(("Quel auteur grec La Bruyère a-t-il traduit en tête de ses Caractères ?", "Which Greek author did La Bruyère translate at the head of his Characters?"),
       [("Plutarque", "Plutarch"), ("Théophraste", "Theophrastus"), ("Aristote", "Aristotle"), ("Lucien", "Lucian")],
       1, ("Théophraste était le disciple et successeur d'Aristote.", "Theophrastus was Aristotle's pupil and successor.")),
  [BRIT("Jean de La Bruyère", "biography/Jean-de-La-Bruyere"), GALLICA],
  tags=["moralistes", "xviie", "haute société"]),
  book={"author": "Jean de La Bruyère", "year": "1688", "originalTitle": "Les Caractères ou les Mœurs de ce siècle"}),
],
"geopolitics": [
 card("geo-015", "geopolitics", ("Le détroit de Bab-el-Mandeb", "The Bab-el-Mandeb Strait"),
  ("Large d'une trentaine de kilomètres entre le Yémen et la corne de l'Afrique, le détroit de Bab-el-Mandeb, la « porte des Lamentations », relie la mer Rouge au golfe d'Aden. Avec le canal de Suez, il forme la route maritime la plus courte entre l'Asie et l'Europe. Sur sa rive africaine, Djibouti accueille des bases militaires de plusieurs puissances, dont la France, les États-Unis et, depuis 2017, la Chine. Depuis la fin de 2023, les attaques des rebelles houthis du Yémen contre des navires marchands ont poussé de nombreux armateurs à contourner l'Afrique par le cap de Bonne-Espérance.",
   "Some thirty kilometres wide between Yemen and the Horn of Africa, the Bab-el-Mandeb Strait, the “Gate of Lamentation”, links the Red Sea to the Gulf of Aden. Together with the Suez Canal, it forms the shortest sea route between Asia and Europe. On its African shore, Djibouti hosts military bases of several powers, including France, the United States and, since 2017, China. Since late 2023, attacks by Yemen's Houthi rebels on merchant ships have led many shipowners to sail round Africa via the Cape of Good Hope."),
  ("Le verrou sud de la route de Suez.", "The southern lock on the Suez route."),
  quiz(("Quelles mers le détroit de Bab-el-Mandeb relie-t-il ?", "Which waters does the Bab-el-Mandeb Strait connect?"),
       [("La mer Rouge et le golfe d'Aden", "The Red Sea and the Gulf of Aden"), ("Le golfe Persique et la mer d'Oman", "The Persian Gulf and the Gulf of Oman"), ("La Méditerranée et la mer Rouge", "The Mediterranean and the Red Sea"), ("La mer d'Arabie et l'océan Indien", "The Arabian Sea and the Indian Ocean")],
       0, ("Le golfe Persique s'ouvre, lui, par le détroit d'Ormuz.", "The Persian Gulf opens instead through the Strait of Hormuz.")),
  [BRIT("Bab el-Mandeb", "place/Bab-el-Mandeb"), S("World Oil Transit Chokepoints", "U.S. Energy Information Administration", "https://www.eia.gov")],
  facts_as_of="2026-12-07", tags=["détroits", "mer rouge", "commerce"]),
],
"philosophy": [
 card("ph-014", "philosophy", ("Hume et le problème de l'induction", "Hume and the problem of induction"),
  ("Le philosophe écossais David Hume (1711–1776) observe que nous ne voyons jamais la cause produire l'effet : nous constatons seulement que deux événements se suivent régulièrement. Rien ne garantit donc, en raison, que le soleil se lèvera demain ; c'est l'habitude qui nous le fait attendre. Ce scepticisme, exposé dans le Traité de la nature humaine (1739–1740) puis l'Enquête sur l'entendement humain (1748), ébranla la philosophie : Kant écrira que Hume l'a tiré de son « sommeil dogmatique ».",
   "The Scottish philosopher David Hume (1711–1776) observed that we never see a cause produce its effect: we only notice that two events regularly follow one another. Nothing in reason, then, guarantees that the sun will rise tomorrow; it is habit that makes us expect it. This scepticism, set out in the Treatise of Human Nature (1739–40) and then the Enquiry concerning Human Understanding (1748), shook philosophy: Kant would write that Hume woke him from his “dogmatic slumber”."),
  ("Nous croyons à la causalité par habitude, non par raison.", "We believe in causation out of habit, not reason."),
  quiz(("Selon Kant, de quoi Hume l'a-t-il tiré ?", "According to Kant, what did Hume wake him from?"),
       [("De son erreur cartésienne", "His Cartesian error"), ("De son pessimisme", "His pessimism"), ("De sa foi religieuse", "His religious faith"), ("De son « sommeil dogmatique »", "His “dogmatic slumber”")],
       3, ("Kant l'écrit dans les Prolégomènes (1783).", "Kant says so in the Prolegomena (1783).")),
  [SEP("hume", "David Hume")], tags=["lumières", "écosse", "scepticisme"]),
],
"politics": [
 card("pol-015", "politics", ("La défiance constructive en Allemagne", "Germany's constructive vote of no confidence"),
  ("Instruits par l'instabilité de la république de Weimar, les auteurs de la Loi fondamentale de 1949 ont prévu, à l'article 67, que le Bundestag ne peut renverser le chancelier qu'en élisant à la majorité de ses membres un successeur. Une opposition ne peut donc pas seulement s'unir pour défaire : elle doit s'accorder pour gouverner. La procédure n'a réussi qu'une fois, en 1982, quand Helmut Kohl remplaça Helmut Schmidt. Ses partisans y voient un gage de stabilité ; ses critiques notent qu'elle peut maintenir au pouvoir un gouvernement affaibli.",
   "Taught by the instability of the Weimar Republic, the authors of the 1949 Basic Law provided, in Article 67, that the Bundestag can bring down the Chancellor only by electing a successor by a majority of its members. An opposition therefore cannot merely unite to defeat: it must agree to govern. The procedure has succeeded only once, in 1982, when Helmut Kohl replaced Helmut Schmidt. Its supporters see it as a guarantee of stability; its critics note that it can keep a weakened government in office."),
  ("Pour renverser, il faut d'abord savoir qui gouvernera.", "To topple a government, you must first agree on who will govern."),
  quiz(("Qui devint chancelier en 1982 grâce à une motion de défiance constructive ?", "Who became Chancellor in 1982 through a constructive vote of no confidence?"),
       [("Willy Brandt", "Willy Brandt"), ("Konrad Adenauer", "Konrad Adenauer"), ("Helmut Kohl", "Helmut Kohl"), ("Gerhard Schröder", "Gerhard Schröder")],
       2, ("Il remplaça Helmut Schmidt et resta chancelier jusqu'en 1998.", "He replaced Helmut Schmidt and remained Chancellor until 1998.")),
  [S("Grundgesetz für die Bundesrepublik Deutschland", "Deutscher Bundestag", "https://www.bundestag.de"), BRIT("Helmut Kohl", "biography/Helmut-Kohl")],
  tags=["allemagne", "institutions", "débat"]),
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
