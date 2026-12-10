"""New cards, 10 Dec 2026. Appends to content/cards/*.json (skips ids that already exist)."""
import json
from common import *
SEP = lambda slug, title: S(title, "Stanford Encyclopedia of Philosophy", f"https://plato.stanford.edu/entries/{slug}/")
BRIT = lambda title, path: S(title, "Encyclopaedia Britannica", f"https://www.britannica.com/{path}")
GALLICA = S("Éditions anciennes numérisées", "Gallica — BnF", "https://gallica.bnf.fr")

new = {
"art": [
 card("art-017", "art", ("Rubens, peintre et diplomate", "Rubens, painter and diplomat"),
  ("Né en 1577 en Westphalie et installé à Anvers, Pierre Paul Rubens se forme en Italie avant de devenir peintre de cour des archiducs des Pays-Bas espagnols. Corps en mouvement, chairs lumineuses, compositions tourbillonnantes : il incarne le baroque flamand, à la tête d'un vaste atelier. Pour Marie de Médicis, il peint au palais du Luxembourg un cycle de vingt-quatre toiles sur sa vie, aujourd'hui au Louvre. Diplomate, il négocie la paix entre l'Espagne et l'Angleterre et est anobli par Charles Ier comme par Philippe IV.",
   "Born in 1577 in Westphalia and settled in Antwerp, Peter Paul Rubens trained in Italy before becoming court painter to the Archdukes of the Spanish Netherlands. Bodies in motion, luminous flesh, swirling compositions: he embodies the Flemish Baroque, at the head of a vast workshop. For Marie de' Medici he painted, in the Luxembourg Palace, a cycle of twenty-four canvases on her life, now in the Louvre. As a diplomat he negotiated peace between Spain and England and was knighted by both Charles I and Philip IV."),
  ("Le pinceau le plus fougueux de l'Europe, et l'un de ses meilleurs ambassadeurs.", "Europe's most fiery brush, and one of its best ambassadors."),
  quiz(("Pour quelle reine Rubens peignit-il un cycle de vingt-quatre toiles ?", "For which queen did Rubens paint a cycle of twenty-four canvases?"),
       [("Anne d'Autriche", "Anne of Austria"), ("Catherine de Médicis", "Catherine de' Medici"), ("Élisabeth Ire", "Elizabeth I"), ("Marie de Médicis", "Marie de' Medici")],
       3, ("Le cycle ornait le palais du Luxembourg, construit pour elle.", "The cycle adorned the Luxembourg Palace, built for her.")),
  [BRIT("Peter Paul Rubens", "biography/Peter-Paul-Rubens"), S("Rubenshuis", "Ville d'Anvers", "https://www.rubenshuis.be")],
  tags=["baroque", "flandre", "peinture"]),
],
"books": [
 dict(card("bk-017", "books", ("Plutarque, Vies parallèles", "Plutarch, Parallel Lives"),
  ("Grec de Chéronée et prêtre à Delphes, Plutarque (vers 46 – après 119) compose sous l'Empire romain des Vies parallèles qui mettent en regard un Grec et un Romain illustres : Alexandre et César, Démosthène et Cicéron. Il s'attache moins aux batailles qu'aux caractères, aux vertus et aux vices des hommes de pouvoir. Traduites en français par Jacques Amyot en 1559, admirées par Montaigne, elles inspirent, par la traduction anglaise de North, les tragédies romaines de Shakespeare.",
   "A Greek from Chaeronea and a priest at Delphi, Plutarch (c. 46 – after 119) wrote, under the Roman Empire, Parallel Lives that set an illustrious Greek beside a Roman: Alexander and Caesar, Demosthenes and Cicero. He cared less for battles than for character, for the virtues and vices of powerful men. Translated into French by Jacques Amyot in 1559 and admired by Montaigne, they inspired, through North's English translation, Shakespeare's Roman tragedies."),
  ("Le grand miroir des hommes de pouvoir de l'Antiquité.", "The great mirror of the powerful men of Antiquity."),
  quiz(("Qui traduisit les Vies parallèles en français en 1559 ?", "Who translated the Parallel Lives into French in 1559?"),
       [("Jacques Amyot", "Jacques Amyot"), ("Montaigne", "Montaigne"), ("Rabelais", "Rabelais"), ("Joachim du Bellay", "Joachim du Bellay")],
       0, ("Montaigne admirait cette traduction et en fit son livre de chevet.", "Montaigne admired this translation and kept it at his bedside.")),
  [BRIT("Plutarch", "biography/Plutarch"), GALLICA],
  tags=["antiquité", "pouvoir", "biographie"]),
  book={"author": "Plutarque", "year": "vers 100", "originalTitle": "Βίοι Παράλληλοι"}),
],
"geopolitics": [
 card("geo-017", "geopolitics", ("Chypre, l'île divisée", "Cyprus, the divided island"),
  ("Indépendante du Royaume-Uni depuis 1960, Chypre est divisée depuis 1974 : après un coup d'État soutenu par la junte d'Athènes, qui visait l'union avec la Grèce, la Turquie intervient et occupe le nord de l'île. Ankara y voit une opération de protection des Chypriotes turcs ; la République de Chypre et la plupart des États, une occupation. La « République turque de Chypre du Nord », proclamée en 1983, n'est reconnue que par la Turquie, et une zone tampon de l'ONU sépare les deux parties. En 2004, le plan Annan de réunification est approuvé par les Chypriotes turcs mais rejeté par les Chypriotes grecs ; l'île entre dans l'Union européenne la même année.",
   "Independent from the United Kingdom since 1960, Cyprus has been divided since 1974: after a coup backed by the junta in Athens, which sought union with Greece, Turkey intervened and occupied the north of the island. Ankara sees it as an operation to protect the Turkish Cypriots; the Republic of Cyprus and most states, as an occupation. The “Turkish Republic of Northern Cyprus”, proclaimed in 1983, is recognised only by Turkey, and a UN buffer zone separates the two sides. In 2004 the Annan reunification plan was approved by Turkish Cypriots but rejected by Greek Cypriots; the island joined the European Union that same year."),
  ("La dernière capitale divisée d'Europe : Nicosie.", "Europe's last divided capital: Nicosia."),
  quiz(("En 2004, quelle communauté rejeta le plan Annan par référendum ?", "In 2004, which community rejected the Annan Plan by referendum?"),
       [("Les Chypriotes turcs", "The Turkish Cypriots"), ("Les Chypriotes grecs", "The Greek Cypriots"), ("Les deux communautés", "Both communities"), ("Aucune : il n'y eut pas de vote", "Neither: there was no vote")],
       1, ("Les Chypriotes turcs l'avaient approuvé.", "The Turkish Cypriots had approved it.")),
  [BRIT("Cyprus", "place/Cyprus"), S("UNFICYP", "Nations unies", "https://unficyp.unmissions.org")],
  facts_as_of="2026-12-10", tags=["méditerranée", "turquie", "europe"]),
],
"history": [
 card("his-017", "history", ("Azincourt (1415)", "Agincourt (1415)"),
  ("Le 25 octobre 1415, en Artois, l'armée épuisée d'Henri V d'Angleterre affronte une armée française bien plus nombreuse. Sur un champ labouré détrempé, les chevaliers français, lourdement armés, s'enlisent sous les flèches des archers anglais ; la fleur de la noblesse française est tuée ou capturée. Le poète Charles d'Orléans, fait prisonnier, passera vingt-cinq ans en Angleterre. Cinq ans plus tard, le traité de Troyes fait d'Henri V l'héritier du trône de France ; Shakespeare immortalisera la bataille dans Henri V.",
   "On 25 October 1415, in Artois, the exhausted army of Henry V of England faced a far larger French army. On a sodden ploughed field the heavily armoured French knights floundered under the arrows of the English archers; the flower of the French nobility was killed or captured. The poet Charles d'Orléans, taken prisoner, would spend twenty-five years in England. Five years later the Treaty of Troyes made Henry V heir to the throne of France; Shakespeare immortalised the battle in Henry V."),
  ("La boue et l'arc long contre la chevalerie.", "Mud and the longbow against chivalry."),
  quiz(("Quel roi d'Angleterre l'emporte à Azincourt ?", "Which English king won at Agincourt?"),
       [("Édouard III", "Edward III"), ("Richard II", "Richard II"), ("Henri V", "Henry V"), ("Henri VIII", "Henry VIII")],
       2, ("Édouard III avait, lui, vaincu à Crécy en 1346.", "Edward III had won at Crécy in 1346.")),
  [BRIT("Battle of Agincourt", "event/Battle-of-Agincourt"), GALLICA],
  tags=["moyen âge", "guerre de cent ans", "angleterre"]),
],
"philosophy": [
 card("ph-017", "philosophy", ("Saint Augustin, des Confessions à la Cité de Dieu", "Saint Augustine, from the Confessions to the City of God"),
  ("Né en 354 à Thagaste, en Afrique romaine, Augustin est professeur de rhétorique quand il se convertit au christianisme à Milan, en 386, sous l'influence de l'évêque Ambroise. Devenu évêque d'Hippone, il raconte dans ses Confessions son itinéraire intérieur : c'est la première grande autobiographie de l'Occident. Après le sac de Rome par Alaric en 410, il écrit La Cité de Dieu, qui distingue la cité terrestre, fondée sur l'amour de soi, et la cité céleste, fondée sur l'amour de Dieu. Il meurt en 430 pendant le siège d'Hippone par les Vandales.",
   "Born in 354 at Thagaste in Roman Africa, Augustine was a teacher of rhetoric when he converted to Christianity in Milan in 386, under the influence of Bishop Ambrose. Having become Bishop of Hippo, he told his inner journey in the Confessions: the first great autobiography of the West. After Alaric's sack of Rome in 410 he wrote The City of God, which distinguishes the earthly city, founded on love of self, from the heavenly city, founded on love of God. He died in 430 during the Vandal siege of Hippo."),
  ("Deux amours ont fait deux cités.", "Two loves have made two cities."),
  quiz(("Quel événement pousse Augustin à écrire La Cité de Dieu ?", "What event prompted Augustine to write The City of God?"),
       [("La conversion de Constantin", "Constantine's conversion"), ("Le sac de Rome par Alaric en 410", "Alaric's sack of Rome in 410"), ("Le concile de Nicée", "The Council of Nicaea"), ("La chute de Constantinople", "The fall of Constantinople")],
       1, ("Les païens accusaient le christianisme d'avoir affaibli Rome.", "Pagans blamed Christianity for weakening Rome.")),
  [SEP("augustine", "Saint Augustine")], tags=["antiquité", "afrique romaine", "foi"]),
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
