"""New cards, 15 Dec 2026. Appends to content/cards/*.json (skips ids that already exist)."""
import json
from common import *
SEP = lambda slug, title: S(title, "Stanford Encyclopedia of Philosophy", f"https://plato.stanford.edu/entries/{slug}/")
BRIT = lambda title, path: S(title, "Encyclopaedia Britannica", f"https://www.britannica.com/{path}")

new = {
"art": [
 card("art-021", "art", ("Holbein, Les Ambassadeurs", "Holbein, The Ambassadors"),
  ("Peint à Londres en 1533 par Hans Holbein le Jeune, futur peintre d'Henri VIII, Les Ambassadeurs représente deux Français, l'ambassadeur Jean de Dinteville et l'évêque Georges de Selve. Entre eux, une étagère chargée de globes, d'instruments scientifiques et d'un luth à la corde brisée dit tout le savoir et la discorde de l'époque. Au premier plan flotte une forme étrange : regardée de biais, elle se révèle être un crâne, rappel que la mort guette les puissants. Le tableau est à la National Gallery de Londres.",
   "Painted in London in 1533 by Hans Holbein the Younger, later painter to Henry VIII, The Ambassadors portrays two Frenchmen, the ambassador Jean de Dinteville and the bishop Georges de Selve. Between them, shelves laden with globes, scientific instruments and a lute with a broken string speak of all the learning and discord of the age. In the foreground floats a strange shape: viewed from the side, it turns out to be a skull, a reminder that death stalks the powerful. The painting is in the National Gallery, London."),
  ("Sous la splendeur des puissants, un crâne en biais.", "Beneath the splendour of the powerful, a skull seen askew."),
  quiz(("Quelle forme n'apparaît clairement qu'en regardant le tableau de biais ?", "Which shape only appears clearly when the painting is viewed from the side?"),
       [("Un crâne", "A skull"), ("Une couronne", "A crown"), ("Un sablier", "An hourglass"), ("Une colombe", "A dove")],
       0, ("Ce procédé de perspective déformée s'appelle l'anamorphose.", "This distorted-perspective device is called anamorphosis.")),
  [S("The Ambassadors", "The National Gallery, London", "https://www.nationalgallery.org.uk"), BRIT("Hans Holbein the Younger", "biography/Hans-Holbein-the-Younger")],
  tags=["renaissance", "angleterre", "vanité"]),
],
"geopolitics": [
 card("geo-020", "geopolitics", ("Le détroit de Béring", "The Bering Strait"),
  ("Large d'environ 80 kilomètres, le détroit de Béring sépare l'Asie de l'Amérique, la Russie des États-Unis. En son milieu, les deux îles Diomède, l'une russe, l'autre américaine, ne sont distantes que de quelques kilomètres, mais la ligne de changement de date passe entre elles. Le détroit porte le nom du navigateur danois Vitus Béring, au service du tsar. La Russie a vendu l'Alaska aux États-Unis en 1867 pour 7,2 millions de dollars ; avec la fonte des glaces, ce passage vers l'Arctique gagne en importance stratégique.",
   "About 80 kilometres wide, the Bering Strait separates Asia from America, Russia from the United States. In its middle, the two Diomede Islands, one Russian, the other American, are only a few kilometres apart, yet the International Date Line runs between them. The strait is named after the Danish navigator Vitus Bering, in the Tsar's service. Russia sold Alaska to the United States in 1867 for 7.2 million dollars; as the ice melts, this gateway to the Arctic grows in strategic importance."),
  ("Quelques kilomètres entre deux puissances, et un jour d'écart.", "A few kilometres between two powers, and a day apart."),
  quiz(("Pour combien la Russie vendit-elle l'Alaska en 1867 ?", "For how much did Russia sell Alaska in 1867?"),
       [("720 000 dollars", "720,000 dollars"), ("7,2 millions de dollars", "7.2 million dollars"), ("15 millions de dollars", "15 million dollars"), ("72 millions de dollars", "72 million dollars")],
       1, ("Les 15 millions sont le prix de la Louisiane, achetée à la France en 1803.", "The 15 million was the price of Louisiana, bought from France in 1803.")),
  [BRIT("Bering Strait", "place/Bering-Strait"), BRIT("Alaska Purchase", "event/Alaska-Purchase")],
  facts_as_of="2026-12-15", tags=["arctique", "russie", "états-unis"]),
],
"history": [
 card("his-021", "history", ("La peste noire (1347–1352)", "The Black Death (1347–1352)"),
  ("Venue des rivages de la mer Noire, la peste débarque en Sicile en 1347 avec des navires génois, puis gagne toute l'Europe en quelques années. Transmise notamment par les puces des rats, elle tue sans doute entre le tiers et la moitié de la population européenne. Processions de flagellants, persécutions de Juifs accusés d'empoisonner les puits, terres abandonnées et salaires en hausse : la société en sort bouleversée. À Florence, Boccace place les récits de son Décaméron dans ce décor d'épidémie.",
   "Coming from the shores of the Black Sea, the plague landed in Sicily in 1347 aboard Genoese ships, then spread across Europe within a few years. Carried notably by rat fleas, it killed probably between a third and a half of Europe's population. Processions of flagellants, persecution of Jews accused of poisoning wells, abandoned land and rising wages: society emerged transformed. In Florence, Boccaccio set the tales of his Decameron against this backdrop of epidemic."),
  ("La plus grande catastrophe démographique de l'histoire européenne.", "The greatest demographic catastrophe in European history."),
  quiz(("Quel recueil de nouvelles a pour cadre la peste de Florence ?", "Which collection of tales is framed by the plague in Florence?"),
       [("Les Contes de Canterbury", "The Canterbury Tales"), ("L'Heptaméron", "The Heptameron"), ("La Divine Comédie", "The Divine Comedy"), ("Le Décaméron", "The Decameron")],
       3, ("Dix jeunes gens fuient la ville et se racontent cent histoires.", "Ten young people flee the city and tell each other a hundred stories.")),
  [BRIT("Black Death", "event/Black-Death")],
  tags=["moyen âge", "épidémie", "europe"]),
],
"philosophy": [
 card("ph-020", "philosophy", ("Kierkegaard, l'angoisse et la foi", "Kierkegaard, anxiety and faith"),
  ("Le Danois Søren Kierkegaard (1813–1855) publie sous divers pseudonymes des livres où il s'insurge contre les grands systèmes, celui de Hegel en tête : ce qui compte, c'est l'individu qui doit choisir sa vie. Il distingue trois stades d'existence, esthétique, éthique et religieux. Dans Crainte et tremblement (1843), il médite sur Abraham prêt à sacrifier Isaac ; dans Le Concept d'angoisse (1844), il voit dans l'angoisse « le vertige de la liberté ». On le tient pour le père de l'existentialisme.",
   "The Dane Søren Kierkegaard (1813–1855) published, under various pseudonyms, books in which he rebelled against grand systems, Hegel's above all: what matters is the individual who must choose his life. He distinguished three stages of existence, the aesthetic, the ethical and the religious. In Fear and Trembling (1843) he meditated on Abraham ready to sacrifice Isaac; in The Concept of Anxiety (1844) he saw anxiety as “the dizziness of freedom”. He is regarded as the father of existentialism."),
  ("L'angoisse, vertige de celui qui doit choisir.", "Anxiety, the dizziness of the one who must choose."),
  quiz(("Quel personnage biblique est au cœur de Crainte et tremblement ?", "Which biblical figure is at the heart of Fear and Trembling?"),
       [("Job", "Job"), ("Moïse", "Moses"), ("Abraham", "Abraham"), ("David", "David")],
       2, ("Kierkegaard s'interroge sur la foi qui pousse Abraham à obéir.", "Kierkegaard ponders the faith that drives Abraham to obey.")),
  [SEP("kierkegaard", "Søren Kierkegaard")], tags=["xixe", "danemark", "existence"]),
],
"politics": [
 card("pol-020", "politics", ("L'article 16 et les pouvoirs exceptionnels", "Article 16 and emergency powers"),
  ("L'article 16 de la Constitution de 1958 permet au président de la République de prendre « les mesures exigées par ces circonstances » lorsque les institutions, l'indépendance de la nation ou l'intégrité du territoire sont menacées d'une manière grave et immédiate et que les pouvoirs publics ne fonctionnent plus normalement. Le Parlement se réunit alors de plein droit et l'Assemblée ne peut être dissoute. Il n'a servi qu'une fois, en 1961, au général de Gaulle après le putsch des généraux d'Alger. Pour les uns, c'est un ultime rempart ; pour d'autres, une dangereuse concentration du pouvoir. Depuis 2008, le Conseil constitutionnel peut contrôler son usage au bout de trente jours.",
   "Article 16 of the 1958 Constitution allows the President of the Republic to take “the measures required by these circumstances” when the institutions, the independence of the nation or the integrity of its territory are under serious and immediate threat and the public authorities no longer function normally. Parliament then sits as of right and the Assembly cannot be dissolved. It has been used only once, in 1961, by General de Gaulle after the generals' putsch in Algiers. For some it is a last bulwark; for others, a dangerous concentration of power. Since 2008 the Constitutional Council may review its use after thirty days."),
  ("Une arme constitutionnelle utilisée une seule fois.", "A constitutional weapon used only once."),
  quiz(("Quand l'article 16 a-t-il été appliqué ?", "When was Article 16 applied?"),
       [("En 1958", "In 1958"), ("En 1961", "In 1961"), ("En 1968", "In 1968"), ("En 2005", "In 2005")],
       1, ("En 2005, face aux émeutes, c'est l'état d'urgence qui fut déclaré, non l'article 16.", "In 2005, facing riots, a state of emergency was declared, not Article 16.")),
  [S("Constitution du 4 octobre 1958", "Conseil constitutionnel", "https://www.conseil-constitutionnel.fr"), S("Vie publique", "Direction de l'information légale et administrative", "https://www.vie-publique.fr")],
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
