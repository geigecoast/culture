"""New cards, 20 Dec 2026. Appends to content/cards/*.json (skips ids that already exist)."""
import json
from common import *
SEP = lambda slug, title: S(title, "Stanford Encyclopedia of Philosophy", f"https://plato.stanford.edu/entries/{slug}/")
BRIT = lambda title, path: S(title, "Encyclopaedia Britannica", f"https://www.britannica.com/{path}")
GALLICA = S("Éditions anciennes numérisées", "Gallica — BnF", "https://gallica.bnf.fr")

new = {
"books": [
 dict(card("bk-024", "books", ("Corneille, Cinna", "Corneille, Cinna"),
  ("Dans Cinna ou la Clémence d'Auguste, créée vers 1641, Pierre Corneille met en scène un complot contre l'empereur Auguste, ourdi par le jeune Cinna pour l'amour d'Émilie, qui veut venger son père. Découvrant la trahison, Auguste hésite entre la vengeance et le pardon, puis choisit la clémence et offre son amitié à celui qui voulait le tuer. La pièce, inspirée de Sénèque, fait du pardon le sommet de la puissance : le prince vraiment souverain est celui qui se gouverne lui-même.",
   "In Cinna, or the Clemency of Augustus, first staged around 1641, Pierre Corneille dramatises a plot against the Emperor Augustus, hatched by the young Cinna for love of Émilie, who seeks to avenge her father. Discovering the betrayal, Augustus wavers between revenge and forgiveness, then chooses clemency and offers his friendship to the man who wanted to kill him. Inspired by Seneca, the play makes forgiveness the height of power: the truly sovereign prince is the one who governs himself."),
  ("Pardonner, c'est régner deux fois.", "To forgive is to reign twice over."),
  quiz(("Que choisit finalement Auguste face aux conjurés ?", "What does Augustus finally choose when faced with the conspirators?"),
       [("La vengeance", "Revenge"), ("L'exil", "Exile"), ("La clémence", "Clemency"), ("L'abdication", "Abdication")],
       2, ("D'où le sous-titre de la pièce : la Clémence d'Auguste.", "Hence the play's subtitle: the Clemency of Augustus.")),
  [BRIT("Pierre Corneille", "biography/Pierre-Corneille"), GALLICA],
  tags=["xviie", "théâtre", "pouvoir"]),
  book={"author": "Pierre Corneille", "year": "vers 1641", "originalTitle": "Cinna ou la Clémence d'Auguste",
        "quote": "Je suis maître de moi comme de l'univers ;\nJe le suis, je veux l'être.",
        "quoteTranslation": L("Je suis maître de moi comme de l'univers ; je le suis, je veux l'être.", "I am master of myself as of the universe; I am, and wish to be."),
        "quoteSource": "acte V, scène 3"}),
],
"history": [
 card("his-024", "history", ("476, la fin de l'Empire romain d'Occident", "476, the end of the Western Roman Empire"),
  ("Depuis le début du Ve siècle, l'Empire romain d'Occident vacille : la cour s'est réfugiée à Ravenne, Rome a été pillée par les Wisigoths en 410 puis par les Vandales en 455. En 476, le chef germanique Odoacre, à la tête des troupes fédérées d'Italie, dépose le jeune empereur Romulus, surnommé Augustule, le « petit Auguste ». Il renvoie les insignes impériaux à Constantinople et gouverne l'Italie en roi. Les historiens débattent encore pour savoir si 476 marque une chute brutale ou une lente transformation.",
   "From the early 5th century the Western Roman Empire was tottering: the court had withdrawn to Ravenna, and Rome had been sacked by the Visigoths in 410 and by the Vandals in 455. In 476 the Germanic leader Odoacer, at the head of the federate troops in Italy, deposed the young Emperor Romulus, nicknamed Augustulus, “little Augustus”. He sent the imperial insignia back to Constantinople and ruled Italy as king. Historians still debate whether 476 marks a sudden fall or a slow transformation."),
  ("Un empereur enfant déposé, et l'Occident romain s'éteint.", "A boy emperor deposed, and the Roman West fades out."),
  quiz(("Qui dépose Romulus Augustule en 476 ?", "Who deposed Romulus Augustulus in 476?"),
       [("Alaric", "Alaric"), ("Attila", "Attila"), ("Genséric", "Genseric"), ("Odoacre", "Odoacer")],
       3, ("Alaric avait pillé Rome en 410 ; Attila était mort en 453.", "Alaric had sacked Rome in 410; Attila had died in 453.")),
  [BRIT("Romulus Augustulus", "biography/Romulus-Augustulus"), GALLICA],
  tags=["antiquité", "rome", "empire"]),
],
"music": [
 card("mus-024", "music", ("Farinelli et les castrats", "Farinelli and the castrati"),
  ("Aux XVIIe et XVIIIe siècles, surtout en Italie, des garçons doués étaient castrés avant la puberté pour conserver une voix aiguë qu'ils alliaient à la puissance de souffle d'un adulte. Le plus célèbre, Carlo Broschi, dit Farinelli (1705–1782), triomphe dans toute l'Europe avant de partir en 1737 pour Madrid. Selon la tradition, il chante chaque soir pendant des années les mêmes airs pour apaiser la mélancolie du roi Philippe V. La pratique, condamnée, disparaît au XIXe siècle ; le dernier castrat, Alessandro Moreschi, chanteur de la chapelle Sixtine, a laissé des enregistrements au début du XXe siècle.",
   "In the 17th and 18th centuries, above all in Italy, gifted boys were castrated before puberty to keep a high voice combined with an adult's breath power. The most famous, Carlo Broschi, known as Farinelli (1705–1782), triumphed across Europe before leaving for Madrid in 1737. By tradition, he sang the same arias every evening for years to soothe the melancholy of King Philip V. The practice, condemned, died out in the 19th century; the last castrato, Alessandro Moreschi, a singer in the Sistine Chapel, left recordings in the early 20th century."),
  ("Des voix d'ange, au prix d'une mutilation.", "Angelic voices, at the price of mutilation."),
  quiz(("Pour quel roi Farinelli chanta-t-il chaque soir ?", "For which king did Farinelli sing every evening?"),
       [("Louis XV", "Louis XV"), ("Philippe V d'Espagne", "Philip V of Spain"), ("George II", "George II"), ("Frédéric II de Prusse", "Frederick II of Prussia")],
       1, ("Il resta à la cour d'Espagne sous son successeur Ferdinand VI.", "He stayed at the Spanish court under his successor Ferdinand VI.")),
  [BRIT("Farinelli", "biography/Farinelli"), S("Les castrats", "Philharmonie de Paris", "https://philharmoniedeparis.fr")],
  tags=["baroque", "opéra", "voix"]),
],
"philosophy": [
 card("ph-024", "philosophy", ("Sartre, l'existence précède l'essence", "Sartre, existence precedes essence"),
  ("Le 29 octobre 1945, à Paris, Jean-Paul Sartre (1905–1980) donne une conférence publiée l'année suivante sous le titre L'existentialisme est un humanisme. Sa thèse : chez l'homme, « l'existence précède l'essence ». Il n'y a pas de nature humaine fixée d'avance ; l'homme existe d'abord, puis se définit par ses actes. Il est donc « condamné à être libre » et responsable de ce qu'il fait de lui-même. Auteur de L'Être et le Néant (1943), Sartre refusa le prix Nobel de littérature en 1964.",
   "On 29 October 1945, in Paris, Jean-Paul Sartre (1905–1980) gave a lecture published the following year as Existentialism Is a Humanism. His thesis: in human beings, “existence precedes essence”. There is no human nature fixed in advance; man first exists, then defines himself through his acts. He is therefore “condemned to be free” and responsible for what he makes of himself. The author of Being and Nothingness (1943), Sartre declined the Nobel Prize in Literature in 1964."),
  ("Nous ne sommes rien d'autre que ce que nous faisons de nous.", "We are nothing other than what we make of ourselves."),
  quiz(("Selon Sartre, chez l'homme, qu'est-ce qui précède l'essence ?", "According to Sartre, what precedes essence in human beings?"),
       [("La raison", "Reason"), ("L'existence", "Existence"), ("Dieu", "God"), ("La société", "Society")],
       1, ("L'homme se définit après coup, par ses choix.", "Man defines himself afterwards, through his choices.")),
  [SEP("sartre", "Jean-Paul Sartre")], tags=["xxe", "france", "liberté"]),
],
"politics": [
 card("pol-024", "politics", ("La Constitution de Weimar (1919)", "The Weimar Constitution (1919)"),
  ("Adoptée en août 1919 à Weimar, où siégeait l'Assemblée nationale, la Constitution de la première république allemande est l'une des plus démocratiques de son temps : suffrage universel, y compris pour les femmes, représentation proportionnelle intégrale et président élu par le peuple pour sept ans. Mais son article 48 permet au président de gouverner par décrets en cas de crise, ce qui se généralise à partir de 1930. Hitler devient chancelier en janvier 1933. Les historiens débattent de la part des institutions et de celle de la crise économique dans cet effondrement.",
   "Adopted in August 1919 in Weimar, where the National Assembly sat, the constitution of Germany's first republic was one of the most democratic of its time: universal suffrage, including for women, full proportional representation and a president elected by the people for seven years. But its Article 48 allowed the president to rule by decree in a crisis, which became the norm from 1930. Hitler became Chancellor in January 1933. Historians debate how much the collapse owed to the institutions and how much to the economic crisis."),
  ("Une constitution exemplaire, emportée en quatorze ans.", "An exemplary constitution, swept away in fourteen years."),
  quiz(("Quel article permettait au président de Weimar de gouverner par décrets ?", "Which article let the Weimar president rule by decree?"),
       [("L'article 16", "Article 16"), ("L'article 48", "Article 48"), ("L'article 67", "Article 67"), ("L'article 49", "Article 49")],
       1, ("L'article 16 est celui de la Constitution française de 1958.", "Article 16 belongs to the French Constitution of 1958.")),
  [S("Weimarer Republik", "Deutsches Historisches Museum", "https://www.dhm.de"), S("Deutscher Bundestag", "Deutscher Bundestag", "https://www.bundestag.de")],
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
