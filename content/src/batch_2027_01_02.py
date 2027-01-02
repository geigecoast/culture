"""New cards, 2 Jan 2027. Appends to content/cards/*.json (skips ids that already exist)."""
import json
from common import *
SEP = lambda slug, title: S(title, "Stanford Encyclopedia of Philosophy", f"https://plato.stanford.edu/entries/{slug}/")
BRIT = lambda title, path: S(title, "Encyclopaedia Britannica", f"https://www.britannica.com/{path}")

new = {
"music": [
 card("mus-033", "music", ("Puccini, La Bohème", "Puccini, La Bohème"),
  ("Issu d'une lignée de musiciens d'église de Lucques, Giacomo Puccini (1858–1924) triomphe en 1893 avec Manon Lescaut. La Bohème, créée au Teatro Regio de Turin le 1er février 1896 sous la direction d'Arturo Toscanini, s'inspire des Scènes de la vie de bohème d'Henri Murger : dans le Quartier latin, le poète Rodolfo aime la brodeuse Mimì, qui meurt de la tuberculose au dernier acte. Suivent Tosca (1900) et Madama Butterfly (1904). Puccini meurt en 1924 sans avoir achevé Turandot ; à la création, en 1926, Toscanini pose sa baguette là où le compositeur s'était arrêté.",
   "From a line of church musicians in Lucca, Giacomo Puccini (1858–1924) triumphed in 1893 with Manon Lescaut. La Bohème, premiered at the Teatro Regio in Turin on 1 February 1896 under Arturo Toscanini, draws on Henri Murger's Scenes of Bohemian Life: in the Latin Quarter, the poet Rodolfo loves the embroiderer Mimì, who dies of tuberculosis in the last act. Tosca (1900) and Madama Butterfly (1904) followed. Puccini died in 1924 without finishing Turandot; at its premiere, in 1926, Toscanini laid down his baton where the composer had stopped."),
  ("La jeunesse pauvre de Paris, en grand opéra italien.", "The poor youth of Paris, as grand Italian opera."),
  quiz(("De quoi meurt Mimì à la fin de La Bohème ?", "What does Mimì die of at the end of La Bohème?"),
       [("D'un coup de poignard", "A dagger blow"), ("De la tuberculose", "Tuberculosis"), ("Du poison", "Poison"), ("D'une chute", "A fall")],
       1, ("Dans Tosca, c'est l'héroïne qui se jette du haut du château Saint-Ange.", "In Tosca it is the heroine who throws herself from the Castel Sant'Angelo.")),
  [BRIT("Giacomo Puccini", "biography/Giacomo-Puccini"), S("Teatro Regio Torino", "Teatro Regio Torino", "https://www.teatroregio.torino.it")],
  tags=["opéra", "italie", "romantisme"]),
],
"politics": [
 card("pol-033", "politics", ("Le veto du président américain", "The American presidential veto"),
  ("Aux États-Unis, une loi votée par le Congrès est transmise au président, qui a dix jours, dimanches exceptés, pour la signer ou la renvoyer avec ses objections : c'est le veto, prévu par l'article I de la Constitution. Le Congrès peut passer outre, mais seulement à la majorité des deux tiers dans chacune des deux chambres, ce qui arrive rarement. Si le Congrès ajourne ses travaux pendant ce délai et que le président ne signe pas, la loi meurt : c'est le « veto de poche ». En 1998, la Cour suprême a jugé contraire à la Constitution le veto partiel, qui permettait de rayer certaines dépenses d'une loi.",
   "In the United States, a bill passed by Congress goes to the President, who has ten days, Sundays excepted, to sign it or return it with objections: this is the veto, provided for by Article I of the Constitution. Congress can override it, but only by a two-thirds majority in each of the two chambers, which rarely happens. If Congress adjourns during that period and the President does not sign, the bill dies: this is the “pocket veto”. In 1998 the Supreme Court struck down the line-item veto, which allowed certain spending items in a bill to be struck out."),
  ("Dire non au Congrès, à moins que les deux tiers ne disent oui.", "Saying no to Congress, unless two thirds say yes."),
  quiz(("Quelle majorité faut-il au Congrès pour passer outre un veto ?", "What majority does Congress need to override a veto?"),
       [("La majorité simple", "A simple majority"), ("Les trois cinquièmes", "Three fifths"), ("Les deux tiers dans chaque chambre", "Two thirds in each chamber"), ("L'unanimité", "Unanimity")],
       2, ("Trois cinquièmes, c'est la majorité qu'il faut au Sénat pour mettre fin à un filibuster.", "Three fifths is the majority the Senate needs to end a filibuster.")),
  [S("The Constitution of the United States, Article I, Section 7", "U.S. National Archives", "https://www.archives.gov/founding-docs/constitution-transcript"), S("Vetoes", "United States Senate", "https://www.senate.gov")],
  tags=["états-unis", "institutions", "président"]),
],
"books": [
 dict(card("bk-033", "books", ("Marc Aurèle, Pensées pour moi-même", "Marcus Aurelius, Meditations"),
  ("Empereur de 161 à 180, Marc Aurèle passe une grande partie de son règne à combattre sur le Danube. Pendant ces campagnes, il tient en grec un carnet qu'il n'a jamais destiné à la publication : douze livres de réflexions adressées à lui-même, d'où leur titre. Nourri du stoïcisme d'Épictète, il s'y exhorte à accepter ce qui ne dépend pas de lui, à faire son devoir sans attendre de gratitude et à se souvenir que tout passe, l'empire compris. Le livre I est une longue liste de remerciements à ceux qui l'ont formé. À sa mort, son fils Commode lui succède.",
   "Emperor from 161 to 180, Marcus Aurelius spent much of his reign fighting on the Danube. During these campaigns he kept a notebook in Greek that he never meant for publication: twelve books of reflections addressed to himself, hence their title. Steeped in the Stoicism of Epictetus, he urges himself to accept what does not depend on him, to do his duty without expecting gratitude, and to remember that everything passes, the empire included. Book I is a long list of thanks to those who shaped him. On his death his son Commodus succeeded him."),
  ("Le journal intime d'un empereur qui voulait rester un homme.", "The private journal of an emperor who wanted to remain a man."),
  quiz(("En quelle langue Marc Aurèle écrit-il ses Pensées ?", "In what language did Marcus Aurelius write his Meditations?"),
       [("En latin", "Latin"), ("En grec", "Greek"), ("En araméen", "Aramaic"), ("En étrusque", "Etruscan")],
       1, ("Le grec était la langue de la philosophie, même pour un empereur romain.", "Greek was the language of philosophy, even for a Roman emperor.")),
  [SEP("marcus-aurelius", "Marcus Aurelius"), BRIT("Marcus Aurelius", "biography/Marcus-Aurelius-Roman-emperor")],
  tags=["antiquité", "pouvoir", "stoïcisme"]),
  book={"author": "Marc Aurèle", "year": "vers 170–180", "originalTitle": "Τὰ εἰς ἑαυτόν (Ta eis heauton)"}),
],
"philosophy": [
 card("ph-033", "philosophy", ("Wittgenstein, le Tractatus", "Wittgenstein, the Tractatus"),
  ("Né à Vienne en 1889 dans l'une des familles les plus riches d'Europe, Ludwig Wittgenstein étudie l'ingénierie avant de rejoindre Bertrand Russell à Cambridge. Il rédige en grande partie pendant la Première Guerre mondiale, où il sert dans l'armée autrichienne, le Tractatus logico-philosophicus, publié en 1921. Le langage y est conçu comme une image des faits ; ce qui ne peut se dire, l'éthique ou le sens de la vie, doit être tu. Croyant avoir résolu les problèmes de la philosophie, il distribue sa fortune et devient instituteur dans des villages autrichiens. Revenu à Cambridge en 1929, il remet en cause ses propres thèses dans les Recherches philosophiques, publiées après sa mort en 1951.",
   "Born in Vienna in 1889 into one of the richest families in Europe, Ludwig Wittgenstein studied engineering before joining Bertrand Russell in Cambridge. He wrote much of the Tractatus Logico-Philosophicus, published in 1921, during the First World War, in which he served in the Austrian army. Language is conceived there as a picture of facts; what cannot be said, ethics or the meaning of life, must be passed over in silence. Believing he had solved the problems of philosophy, he gave away his fortune and became a schoolteacher in Austrian villages. Back in Cambridge in 1929, he called his own theses into question in the Philosophical Investigations, published after his death in 1951."),
  ("Certaines choses ne se disent pas : elles se montrent.", "Some things cannot be said: they show themselves."),
  quiz(("Par quelle proposition s'achève le Tractatus ?", "With what proposition does the Tractatus end?"),
       [("« Je pense, donc je suis »", "“I think, therefore I am”"), ("« Ce dont on ne peut parler, il faut le taire »", "“Whereof one cannot speak, thereof one must be silent”"), ("« Dieu est mort »", "“God is dead”"), ("« L'existence précède l'essence »", "“Existence precedes essence”")],
       1, ("C'est la septième et dernière proposition du livre.", "It is the seventh and last proposition of the book.")),
  [SEP("wittgenstein", "Ludwig Wittgenstein"), BRIT("Ludwig Wittgenstein", "biography/Ludwig-Wittgenstein")],
  tags=["xxe", "langage", "logique"]),
],
"history": [
 card("his-034", "history", ("Marathon (490 av. J.-C.)", "Marathon (490 BC)"),
  ("En 490 av. J.-C., le roi perse Darius Ier envoie une flotte punir Athènes, qui avait soutenu la révolte des cités grecques d'Ionie. Les Perses débarquent dans la baie de Marathon. Les Athéniens, aidés des Platéens et menés notamment par le stratège Miltiade, les attaquent et l'emportent ; selon Hérodote, 6 400 Perses périssent contre 192 Athéniens. Avant la bataille, le coureur Philippidès avait couru jusqu'à Sparte demander de l'aide. La course de Marathon à Athènes pour annoncer la victoire est une légende plus tardive, qui inspira l'épreuve olympique du marathon en 1896.",
   "In 490 BC the Persian king Darius I sent a fleet to punish Athens, which had supported the revolt of the Greek cities of Ionia. The Persians landed in the bay of Marathon. The Athenians, helped by the Plataeans and led notably by the general Miltiades, attacked and won; according to Herodotus, 6,400 Persians died against 192 Athenians. Before the battle, the runner Philippides had run to Sparta to ask for help. The run from Marathon to Athens to announce the victory is a later legend, which inspired the Olympic marathon in 1896."),
  ("La victoire qui donna confiance à Athènes, et son nom à une course.", "The victory that gave Athens confidence, and its name to a race."),
  quiz(("Quel roi perse envoie l'expédition de 490 av. J.-C. ?", "Which Persian king sent the expedition of 490 BC?"),
       [("Cyrus le Grand", "Cyrus the Great"), ("Darius Ier", "Darius I"), ("Xerxès Ier", "Xerxes I"), ("Artaxerxès", "Artaxerxes")],
       1, ("Son fils Xerxès envahira la Grèce dix ans plus tard, en 480.", "His son Xerxes would invade Greece ten years later, in 480.")),
  [BRIT("Battle of Marathon", "event/Battle-of-Marathon"), S("Histoires d'Hérodote, livre VI", "Perseus Digital Library", "https://www.perseus.tufts.edu")],
  tags=["antiquité", "grèce", "guerres médiques"]),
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
