"""New cards, 23 Dec 2026. Appends to content/cards/*.json (skips ids that already exist)."""
import json
from common import *
BRIT = lambda title, path: S(title, "Encyclopaedia Britannica", f"https://www.britannica.com/{path}")
GALLICA = S("Éditions anciennes numérisées", "Gallica — BnF", "https://gallica.bnf.fr")

new = {
"art": [
 card("art-026", "art", ("Botticelli, La Naissance de Vénus", "Botticelli, The Birth of Venus"),
  ("Élève de Filippo Lippi, Sandro Botticelli (vers 1445–1510) est le peintre de la Florence des Médicis. Vers 1485, il peint La Naissance de Vénus : la déesse, née de l'écume, arrive sur une conque, poussée par les vents vers une Heure qui lui tend un manteau. Avec Le Printemps, ce tableau d'inspiration antique et néoplatonicienne est conservé aux Offices. Botticelli travaille aussi aux fresques des murs de la chapelle Sixtine. Oublié après sa mort, il est redécouvert au XIXe siècle.",
   "A pupil of Filippo Lippi, Sandro Botticelli (c. 1445–1510) was the painter of Medici Florence. Around 1485 he painted The Birth of Venus: the goddess, born of the sea foam, arrives on a shell, blown by the winds towards one of the Hours, who holds out a cloak to her. Together with Primavera, this painting of classical and Neoplatonic inspiration is kept in the Uffizi. Botticelli also worked on the wall frescoes of the Sistine Chapel. Forgotten after his death, he was rediscovered in the 19th century."),
  ("La beauté antique renaît à Florence.", "Ancient beauty is reborn in Florence."),
  quiz(("Où peut-on voir La Naissance de Vénus ?", "Where can you see The Birth of Venus?"),
       [("Au Louvre", "In the Louvre"), ("Aux Offices, à Florence", "In the Uffizi, Florence"), ("Au Vatican", "In the Vatican"), ("Au Prado", "In the Prado")],
       1, ("Le Printemps y est exposé non loin.", "Primavera hangs close by.")),
  [S("La Nascita di Venere", "Gallerie degli Uffizi", "https://www.uffizi.it"), BRIT("Sandro Botticelli", "biography/Sandro-Botticelli")],
  tags=["renaissance", "florence", "peinture"]),
],
"books": [
 dict(card("bk-026", "books", ("La Fontaine, Fables", "La Fontaine, Fables"),
  ("Protégé du surintendant Fouquet, qu'il défend après sa chute, Jean de La Fontaine (1621–1695) publie en 1668 un premier recueil de Fables dédié au Dauphin, fils de Louis XIV. Reprenant Ésope et Phèdre, il fait parler loups, lions, renards et agneaux pour peindre la cour, les puissants et leurs flatteurs. Sous la grâce des vers perce une leçon souvent amère sur le pouvoir : la force l'emporte, la flatterie paie, la prudence sauve. Élu à l'Académie française en 1684, il reste l'un des auteurs les plus appris par cœur.",
   "A protégé of the superintendent Fouquet, whom he defended after his fall, Jean de La Fontaine (1621–1695) published in 1668 a first collection of Fables dedicated to the Dauphin, Louis XIV's son. Drawing on Aesop and Phaedrus, he made wolves, lions, foxes and lambs speak to portray the court, the powerful and their flatterers. Beneath the grace of the verse lies an often bitter lesson about power: might wins, flattery pays, prudence saves. Elected to the Académie française in 1684, he remains one of the most memorised of authors."),
  ("Sous les animaux, la cour de Louis XIV.", "Behind the animals, the court of Louis XIV."),
  quiz(("Quelle morale ouvre la fable Le Loup et l'Agneau ?", "Which moral opens the fable The Wolf and the Lamb?"),
       [("« Rien ne sert de courir ; il faut partir à point »", "“Slow and steady wins the race”"), ("« La raison du plus fort est toujours la meilleure »", "“The reason of the strongest is always the best”"), ("« On a souvent besoin d'un plus petit que soi »", "“We often need someone smaller than ourselves”"), ("« Tout flatteur vit aux dépens de celui qui l'écoute »", "“Every flatterer lives at the expense of the one who listens”")],
       1, ("Les autres morales viennent d'autres fables : Le Lièvre et la Tortue, Le Lion et le Rat, Le Corbeau et le Renard.", "The other morals come from other fables: The Hare and the Tortoise, The Lion and the Rat, The Crow and the Fox.")),
  [BRIT("Jean de La Fontaine", "biography/Jean-de-La-Fontaine"), GALLICA],
  tags=["grand siècle", "pouvoir", "fables"]),
  book={"author": "Jean de La Fontaine", "year": "1668–1694", "originalTitle": "Fables",
        "quote": "La raison du plus fort est toujours la meilleure :\nNous l'allons montrer tout à l'heure.",
        "quoteTranslation": L("La raison du plus fort est toujours la meilleure : nous allons le montrer à l'instant.", "The reason of the strongest is always the best: we shall show it right away."),
        "quoteSource": "« Le Loup et l'Agneau », livre I, fable 10"}),
],
"geopolitics": [
 card("geo-026", "geopolitics", ("La zone démilitarisée de Corée", "The Korean Demilitarised Zone"),
  ("Divisée en 1945 le long du 38e parallèle, la Corée connaît de 1950 à 1953 une guerre qui s'achève le 27 juillet 1953 par un armistice, et non par un traité de paix : les deux Corées restent techniquement en guerre. Une zone démilitarisée, large d'environ quatre kilomètres et longue de près de deux cent cinquante, sépare depuis le Nord et le Sud. Au village de Panmunjom, les deux camps se font face dans la zone de sécurité commune. C'est l'une des frontières les plus militarisées du monde.",
   "Divided in 1945 along the 38th parallel, Korea went through a war from 1950 to 1953 that ended on 27 July 1953 with an armistice, not a peace treaty: the two Koreas technically remain at war. A demilitarised zone, about four kilometres wide and nearly two hundred and fifty long, has separated North and South ever since. At the village of Panmunjom the two sides face each other in the Joint Security Area. It is one of the most heavily militarised borders in the world."),
  ("Une guerre suspendue depuis 1953, jamais terminée.", "A war suspended since 1953, never ended."),
  quiz(("Par quel texte la guerre de Corée s'est-elle arrêtée en 1953 ?", "With what document did the Korean War stop in 1953?"),
       [("Un traité de paix", "A peace treaty"), ("Un armistice", "An armistice"), ("Une capitulation", "A surrender"), ("Une résolution de l'ONU", "A UN resolution")],
       1, ("Aucun traité de paix n'a été signé depuis.", "No peace treaty has been signed since.")),
  [BRIT("Demilitarized Zone", "place/Demilitarized-Zone-Korean-peninsula"), BRIT("Korean War", "event/Korean-War")],
  facts_as_of="2026-12-23", tags=["asie", "corée", "frontières"]),
],
"history": [
 card("his-026", "history", ("La prise de Jérusalem (1099)", "The capture of Jerusalem (1099)"),
  ("En novembre 1095, au concile de Clermont, le pape Urbain II appelle les chrétiens d'Occident à secourir l'Orient et à délivrer Jérusalem. Des milliers de chevaliers et de pèlerins se mettent en route ; après la prise d'Antioche, les croisés atteignent la Ville sainte et s'en emparent le 15 juillet 1099, au prix d'un massacre de ses habitants. Godefroy de Bouillon prend le titre d'avoué du Saint-Sépulcre, et un royaume latin de Jérusalem est fondé. Saladin reprend la ville en 1187.",
   "In November 1095, at the Council of Clermont, Pope Urban II called on the Christians of the West to help the East and free Jerusalem. Thousands of knights and pilgrims set out; after taking Antioch, the crusaders reached the Holy City and seized it on 15 July 1099, at the cost of a massacre of its inhabitants. Godfrey of Bouillon took the title of Advocate of the Holy Sepulchre, and a Latin Kingdom of Jerusalem was founded. Saladin retook the city in 1187."),
  ("La première croisade, entre ferveur et massacre.", "The First Crusade, between fervour and massacre."),
  quiz(("Quel pape appelle à la croisade en 1095 ?", "Which pope called for the crusade in 1095?"),
       [("Grégoire VII", "Gregory VII"), ("Innocent III", "Innocent III"), ("Urbain II", "Urban II"), ("Boniface VIII", "Boniface VIII")],
       2, ("Il le fait au concile de Clermont, en Auvergne.", "He did so at the Council of Clermont, in Auvergne.")),
  [BRIT("Crusades", "event/Crusades"), GALLICA],
  tags=["moyen âge", "croisades", "orient"]),
],
"politics": [
 card("pol-026", "politics", ("Le filibuster au Sénat américain", "The filibuster in the US Senate"),
  ("Au Sénat des États-Unis, le débat n'est pas limité dans le temps : une minorité peut donc bloquer un texte en prolongeant indéfiniment la discussion, c'est le filibuster. Pour y mettre fin, il faut voter la clôture, qui exige depuis 1975 trois cinquièmes des sénateurs, soit soixante voix. En 1957, Strom Thurmond parla plus de vingt-quatre heures d'affilée contre une loi sur les droits civiques. Depuis 2013 et 2017, les nominations, Cour suprême comprise, n'y sont plus soumises. Ses défenseurs y voient une protection de la minorité ; ses critiques, une paralysie organisée.",
   "In the US Senate, debate has no time limit: a minority can therefore block a bill by prolonging discussion indefinitely, which is the filibuster. To end it, the Senate must vote cloture, which since 1975 requires three fifths of senators, that is sixty votes. In 1957 Strom Thurmond spoke for more than twenty-four hours straight against a civil rights bill. Since 2013 and 2017, nominations, the Supreme Court included, are no longer subject to it. Its defenders see it as protecting the minority; its critics, as organised paralysis."),
  ("Parler sans fin pour empêcher le vote.", "Talking without end to prevent the vote."),
  quiz(("Combien de voix faut-il pour mettre fin à un filibuster ?", "How many votes are needed to end a filibuster?"),
       [("51", "51"), ("60", "60"), ("67", "67"), ("75", "75")],
       1, ("Soit les trois cinquièmes des cent sénateurs.", "That is three fifths of the hundred senators.")),
  [S("Filibuster and Cloture", "United States Senate", "https://www.senate.gov"), BRIT("Filibuster", "topic/filibuster-politics")],
  tags=["états-unis", "institutions", "débat"]),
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
