"""New cards, 13 Dec 2026. Appends to content/cards/*.json (skips ids that already exist)."""
import json
from common import *
BRIT = lambda title, path: S(title, "Encyclopaedia Britannica", f"https://www.britannica.com/{path}")
GALLICA = S("Éditions anciennes numérisées", "Gallica — BnF", "https://gallica.bnf.fr")

new = {
"art": [
 card("art-019", "art", ("Michel-Ange et la chapelle Sixtine", "Michelangelo and the Sistine Chapel"),
  ("Construite sous le pape Sixte IV, dont elle porte le nom, la chapelle Sixtine reçoit de 1508 à 1512 le décor de sa voûte, commandé à Michel-Ange par Jules II. Le sculpteur, qui se disait peu peintre, y déploie neuf scènes de la Genèse, dont la Création d'Adam, entourées de prophètes, de sibylles et de nus athlétiques. Plus de vingt ans après, de 1536 à 1541, il peint pour Paul III le Jugement dernier sur le mur de l'autel. C'est dans cette chapelle que se réunissent les cardinaux pour élire le pape.",
   "Built under Pope Sixtus IV, after whom it is named, the Sistine Chapel received the decoration of its vault from 1508 to 1512, commissioned from Michelangelo by Julius II. The sculptor, who claimed to be no painter, spread across it nine scenes from Genesis, including the Creation of Adam, framed by prophets, sibyls and athletic nudes. More than twenty years later, from 1536 to 1541, he painted the Last Judgment on the altar wall for Paul III. It is in this chapel that the cardinals gather to elect the pope."),
  ("Un sculpteur qui peignit le plafond le plus célèbre du monde.", "A sculptor who painted the world's most famous ceiling."),
  quiz(("Pour quel pape Michel-Ange peignit-il la voûte de la Sixtine ?", "For which pope did Michelangelo paint the Sistine ceiling?"),
       [("Sixte IV", "Sixtus IV"), ("Jules II", "Julius II"), ("Paul III", "Paul III"), ("Léon X", "Leo X")],
       1, ("Sixte IV a donné son nom à la chapelle ; Paul III commanda le Jugement dernier.", "Sixtus IV gave the chapel its name; Paul III commissioned the Last Judgment.")),
  [BRIT("Sistine Chapel", "topic/Sistine-Chapel"), S("Cappella Sistina", "Musei Vaticani", "https://www.museivaticani.va")],
  tags=["renaissance", "rome", "fresque"]),
],
"books": [
 dict(card("bk-019", "books", ("Suétone, Vies des douze Césars", "Suetonius, The Twelve Caesars"),
  ("Secrétaire de l'empereur Hadrien, qui avait accès aux archives impériales, Suétone écrit vers 121 les Vies des douze Césars, de Jules César à Domitien. Loin de l'histoire solennelle, il rassemble anecdotes, présages, manies et vices : la cruauté de Caligula, les excès de Néron, l'avarice de Vespasien. Ces portraits sans fard ont fixé pour des siècles l'image des empereurs romains et servi de modèle à la biographie des puissants.",
   "Secretary to the Emperor Hadrian, with access to the imperial archives, Suetonius wrote around 121 the Lives of the Twelve Caesars, from Julius Caesar to Domitian. Far from solemn history, he gathered anecdotes, omens, habits and vices: Caligula's cruelty, Nero's excesses, Vespasian's thrift. These unvarnished portraits fixed the image of the Roman emperors for centuries and became a model for biographies of the powerful."),
  ("Le pouvoir absolu vu par le trou de la serrure.", "Absolute power seen through the keyhole."),
  quiz(("Par quel personnage s'ouvrent les Vies des douze Césars ?", "Which figure opens The Twelve Caesars?"),
       [("Auguste", "Augustus"), ("Tibère", "Tiberius"), ("Jules César", "Julius Caesar"), ("Néron", "Nero")],
       2, ("César n'était pas empereur, mais Suétone ouvre la série avec lui.", "Caesar was not an emperor, but Suetonius begins the series with him.")),
  [BRIT("Suetonius", "biography/Suetonius"), GALLICA],
  tags=["antiquité", "rome", "pouvoir"]),
  book={"author": "Suétone", "year": "vers 121", "originalTitle": "De vita Caesarum"}),
],
"geopolitics": [
 card("geo-019", "geopolitics", ("La Transnistrie", "Transnistria"),
  ("Étroite bande de terre sur la rive gauche du Dniestr, la Transnistrie a fait sécession de la Moldavie en 1990, à la fin de l'URSS. Après une brève guerre en 1992, un cessez-le-feu laisse sur place des troupes russes, toujours présentes. Aucun État membre de l'ONU ne reconnaît cette république autoproclamée, pas même la Russie, qui la soutient pourtant. Chișinău y voit une partie occupée de son territoire ; Tiraspol, la capitale séparatiste, revendique son indépendance. Depuis que la Moldavie est devenue candidate à l'Union européenne en 2022, la question pèse sur son avenir.",
   "A narrow strip of land on the left bank of the Dniester, Transnistria broke away from Moldova in 1990, at the end of the USSR. After a short war in 1992, a ceasefire left Russian troops in place, and they are still there. No UN member state recognises this self-proclaimed republic, not even Russia, which nonetheless supports it. Chișinău sees it as an occupied part of its territory; Tiraspol, the separatist capital, claims independence. Since Moldova became a candidate for the European Union in 2022, the question has weighed on its future."),
  ("Un conflit gelé aux portes de l'Union européenne.", "A frozen conflict on the doorstep of the European Union."),
  quiz(("Quel fleuve sépare la Transnistrie du reste de la Moldavie ?", "Which river separates Transnistria from the rest of Moldova?"),
       [("Le Prout", "The Prut"), ("Le Dniestr", "The Dniester"), ("Le Danube", "The Danube"), ("Le Dniepr", "The Dnieper")],
       1, ("Le Prout marque, lui, la frontière avec la Roumanie.", "The Prut, for its part, marks the border with Romania.")),
  [BRIT("Transnistria", "place/Transnistria")],
  facts_as_of="2026-12-13", tags=["europe de l'est", "russie", "conflit gelé"]),
],
"music": [
 card("mus-019", "music", ("Verdi et le Risorgimento", "Verdi and the Risorgimento"),
  ("Né en 1813 dans un village près de Busseto, Giuseppe Verdi triomphe à la Scala de Milan en 1842 avec Nabucco, dont le chœur des esclaves hébreux, « Va, pensiero », deviendra un chant de la nostalgie italienne. Pendant la lutte pour l'unité, les murs se couvrent de « Viva VERDI », qui se lit aussi « Vive Victor-Emmanuel, roi d'Italie ». Député au premier Parlement italien en 1861, puis sénateur, il signe Rigoletto, La traviata, Aida, et jusqu'à Falstaff, à près de quatre-vingts ans.",
   "Born in 1813 in a village near Busseto, Giuseppe Verdi triumphed at La Scala in Milan in 1842 with Nabucco, whose chorus of Hebrew slaves, “Va, pensiero”, would become a song of Italian longing. During the struggle for unity, walls were covered with “Viva VERDI”, which also read “Long live Victor Emmanuel, King of Italy”. A deputy in the first Italian Parliament in 1861, then a senator, he wrote Rigoletto, La traviata, Aida, and even Falstaff, at nearly eighty."),
  ("Un compositeur devenu le chant d'une nation.", "A composer who became the song of a nation."),
  quiz(("Que signifiait aussi le slogan « Viva VERDI » ?", "What else did the slogan “Viva VERDI” mean?"),
       [("Vive la victoire de l'Italie", "Long live Italy's victory"), ("Vive Victor-Emmanuel, roi d'Italie", "Long live Victor Emmanuel, King of Italy"), ("Vive Venise libre", "Long live free Venice"), ("Vive la république", "Long live the republic")],
       1, ("VERDI : Vittorio Emanuele Re D'Italia.", "VERDI: Vittorio Emanuele Re D'Italia.")),
  [BRIT("Giuseppe Verdi", "biography/Giuseppe-Verdi"), S("Teatro alla Scala", "Teatro alla Scala", "https://www.teatroallascala.org")],
  tags=["romantisme", "opéra", "italie"]),
],
"philosophy": [
 card("ph-019", "philosophy", ("Voltaire et l'affaire Calas", "Voltaire and the Calas affair"),
  ("En 1762, à Toulouse, le négociant protestant Jean Calas est roué vif, accusé sans preuve d'avoir tué son fils pour l'empêcher de se convertir au catholicisme. Voltaire (1694–1778) s'empare de l'affaire, mobilise l'opinion et publie en 1763 son Traité sur la tolérance contre le fanatisme religieux ; Calas est réhabilité en 1765. Le philosophe signe ses lettres « Écrasez l'infâme ». La célèbre formule « Je ne suis pas d'accord avec ce que vous dites… » n'est pourtant pas de lui : elle fut écrite en 1906 par sa biographe Evelyn Beatrice Hall.",
   "In 1762, in Toulouse, the Protestant merchant Jean Calas was broken on the wheel, accused without proof of killing his son to stop him converting to Catholicism. Voltaire (1694–1778) took up the case, roused public opinion and in 1763 published his Treatise on Tolerance against religious fanaticism; Calas was rehabilitated in 1765. The philosopher signed his letters “Crush the infamous thing”. The famous line “I disapprove of what you say…” is not his, however: it was written in 1906 by his biographer Evelyn Beatrice Hall."),
  ("Le philosophe qui fit de la tolérance une cause publique.", "The philosopher who made tolerance a public cause."),
  quiz(("Quelle affaire inspira le Traité sur la tolérance (1763) ?", "Which affair inspired the Treatise on Tolerance (1763)?"),
       [("L'affaire des Poisons", "The Affair of the Poisons"), ("L'affaire du Collier", "The Affair of the Necklace"), ("L'affaire Dreyfus", "The Dreyfus affair"), ("L'affaire Calas", "The Calas affair")],
       3, ("L'affaire Dreyfus éclata plus d'un siècle plus tard, en 1894.", "The Dreyfus affair broke out more than a century later, in 1894.")),
  [BRIT("Voltaire", "biography/Voltaire"), GALLICA],
  tags=["lumières", "france", "tolérance"]),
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
