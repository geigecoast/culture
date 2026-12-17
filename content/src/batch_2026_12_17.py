"""New cards, 17 Dec 2026. Appends to content/cards/*.json (skips ids that already exist)."""
import json
from common import *
SEP = lambda slug, title: S(title, "Stanford Encyclopedia of Philosophy", f"https://plato.stanford.edu/entries/{slug}/")
BRIT = lambda title, path: S(title, "Encyclopaedia Britannica", f"https://www.britannica.com/{path}")
GALLICA = S("Éditions anciennes numérisées", "Gallica — BnF", "https://gallica.bnf.fr")

new = {
"art": [
 card("art-022", "art", ("Fragonard, L'Escarpolette", "Fragonard, The Swing"),
  ("Né à Grasse en 1732, élève de Boucher et prix de Rome, Jean-Honoré Fragonard est le peintre de la grâce et du plaisir à la fin du règne de Louis XV. Vers 1767, il peint Les Hasards heureux de l'escarpolette : dans un jardin luxuriant, une jeune femme en robe rose s'envole sur une balançoire et lance son soulier, sous le regard d'un amant caché dans les fleurs. Selon un témoignage d'époque, c'est un courtisan qui avait commandé la scène. Le tableau est à la Wallace Collection de Londres.",
   "Born in Grasse in 1732, a pupil of Boucher and winner of the Prix de Rome, Jean-Honoré Fragonard was the painter of grace and pleasure at the end of Louis XV's reign. Around 1767 he painted The Swing: in a lush garden, a young woman in a pink dress flies up on a swing and kicks off her slipper, watched by a lover hidden among the flowers. According to a contemporary account, a courtier had commissioned the scene. The painting is in the Wallace Collection, London."),
  ("Le rococo à son sommet : légèreté, jeu et désir.", "Rococo at its height: lightness, play and desire."),
  quiz(("Où peut-on voir Les Hasards heureux de l'escarpolette ?", "Where can you see The Swing?"),
       [("Au Louvre", "In the Louvre"), ("À la Wallace Collection, Londres", "In the Wallace Collection, London"), ("Au Prado", "In the Prado"), ("À l'Ermitage", "In the Hermitage")],
       1, ("Le tableau fut acquis au XIXe siècle par un collectionneur anglais.", "The painting was acquired in the 19th century by an English collector.")),
  [S("The Swing", "The Wallace Collection", "https://www.wallacecollection.org"), BRIT("Jean-Honoré Fragonard", "biography/Jean-Honore-Fragonard")],
  tags=["rococo", "xviiie", "peinture"]),
],
"books": [
 dict(card("bk-022", "books", ("Tacite, Annales", "Tacitus, Annals"),
  ("Sénateur, préteur sous Domitien puis consul en 97, Tacite (vers 56 – vers 120) écrit dans les Annales l'histoire de Rome depuis la mort d'Auguste jusqu'au règne de Néron ; une partie du texte est perdue. Il promet d'écrire « sans colère ni parti pris », mais ses phrases brèves et sombres dressent un réquisitoire contre le pouvoir impérial : l'hypocrisie de Tibère, les crimes de Néron, la servilité du Sénat. Ce grand peintre de la tyrannie a nourri, des siècles plus tard, Racine, Montesquieu et tous les penseurs de la liberté politique.",
   "A senator, praetor under Domitian and consul in 97, Tacitus (c. 56 – c. 120) wrote in the Annals the history of Rome from the death of Augustus to the reign of Nero; part of the text is lost. He promises to write “without anger or partiality”, but his terse, dark sentences amount to an indictment of imperial power: Tiberius's hypocrisy, Nero's crimes, the Senate's servility. This great painter of tyranny nourished, centuries later, Racine, Montesquieu and every thinker of political liberty."),
  ("Le plus grand historien de la tyrannie romaine.", "The greatest historian of Roman tyranny."),
  quiz(("Par quel événement s'ouvrent les Annales ?", "With what event do the Annals begin?"),
       [("La mort d'Auguste", "The death of Augustus"), ("L'assassinat de César", "Caesar's assassination"), ("L'incendie de Rome", "The fire of Rome"), ("La fondation de Rome", "The founding of Rome")],
       0, ("Le récit commence en 14 apr. J.-C., à l'avènement de Tibère.", "The narrative begins in AD 14, with Tiberius's accession.")),
  [BRIT("Tacitus", "biography/Tacitus-Roman-historian"), GALLICA],
  tags=["antiquité", "rome", "pouvoir"]),
  book={"author": "Tacite", "year": "vers 115–120", "originalTitle": "Annales (Ab excessu divi Augusti)",
        "quote": "Sine ira et studio.",
        "quoteTranslation": L("Sans colère ni parti pris.", "Without anger or partiality."),
        "quoteSource": "Annales, livre I, 1"}),
],
"history": [
 card("his-022", "history", ("La Saint-Barthélemy (1572)", "The St Bartholomew's Day Massacre (1572)"),
  ("Le 18 août 1572, le protestant Henri de Navarre épouse Marguerite de Valois, sœur du roi Charles IX : ce mariage devait sceller la réconciliation entre catholiques et protestants. Quatre jours plus tard, l'amiral de Coligny, chef protestant, est blessé par un tireur. Dans la nuit du 24 août, jour de la Saint-Barthélemy, les chefs protestants sont assassinés, puis la tuerie gagne tout Paris et, pendant des semaines, les provinces : plusieurs milliers de morts. La part de responsabilité de Catherine de Médicis et du roi reste débattue par les historiens.",
   "On 18 August 1572 the Protestant Henry of Navarre married Margaret of Valois, sister of King Charles IX: the marriage was meant to seal reconciliation between Catholics and Protestants. Four days later Admiral de Coligny, the Protestant leader, was wounded by a gunman. On the night of 24 August, St Bartholomew's Day, the Protestant leaders were murdered, then the killing spread through Paris and, for weeks, to the provinces: several thousand dead. The share of responsibility of Catherine de' Medici and the King is still debated by historians."),
  ("Des noces de réconciliation devenues un massacre.", "A wedding of reconciliation that turned into a massacre."),
  quiz(("Quel mariage précède de quelques jours la Saint-Barthélemy ?", "Which wedding took place a few days before the massacre?"),
       [("Henri de Navarre et Marguerite de Valois", "Henry of Navarre and Margaret of Valois"), ("Henri II et Catherine de Médicis", "Henry II and Catherine de' Medici"), ("François II et Marie Stuart", "Francis II and Mary Stuart"), ("Louis XIII et Anne d'Autriche", "Louis XIII and Anne of Austria")],
       0, ("Henri de Navarre deviendra Henri IV.", "Henry of Navarre would become Henry IV.")),
  [BRIT("Massacre of Saint Bartholomew's Day", "event/Massacre-of-Saint-Bartholomews-Day"), GALLICA],
  tags=["guerres de religion", "france", "xvie"]),
],
"philosophy": [
 card("ph-022", "philosophy", ("Locke, le consentement et la tolérance", "Locke, consent and toleration"),
  ("Médecin et philosophe anglais, John Locke (1632–1704) publie en 1689–1690, au lendemain de la Glorieuse Révolution, trois livres décisifs. L'Essai sur l'entendement humain soutient que l'esprit naît comme une page blanche que l'expérience vient remplir. Les Deux Traités du gouvernement fondent le pouvoir sur le consentement des gouvernés, chargé de protéger la vie, la liberté et la propriété, et justifient la résistance à un gouvernement qui trahit cette mission. La Lettre sur la tolérance plaide pour la séparation des affaires de l'Église et de l'État.",
   "An English physician and philosopher, John Locke (1632–1704) published three decisive books in 1689–90, just after the Glorious Revolution. The Essay Concerning Human Understanding argues that the mind begins as a blank page that experience fills. The Two Treatises of Government ground power in the consent of the governed, charged with protecting life, liberty and property, and justify resistance to a government that betrays that trust. The Letter Concerning Toleration pleads for separating the affairs of Church and State."),
  ("Le pouvoir vient du consentement, et peut le perdre.", "Power comes from consent, and can forfeit it."),
  quiz(("À quoi Locke compare-t-il l'esprit à la naissance ?", "What does Locke compare the mind to at birth?"),
       [("Une caverne", "A cave"), ("Un miroir", "A mirror"), ("Une page blanche", "A blank page"), ("Une horloge", "A clock")],
       2, ("Pour Locke, toutes nos idées viennent de l'expérience.", "For Locke, all our ideas come from experience.")),
  [SEP("locke", "John Locke")], tags=["xviie", "angleterre", "liberté"]),
],
"politics": [
 card("pol-022", "politics", ("L'Espagne des autonomies", "Spain's autonomous communities"),
  ("Approuvée par référendum le 6 décembre 1978, trois ans après la mort de Franco, la Constitution espagnole fait du pays une monarchie parlementaire et reconnaît le droit à l'autonomie des « nationalités et régions ». L'Espagne compte dix-sept communautés autonomes, dont la Catalogne, le Pays basque et l'Andalousie, plus deux villes autonomes, Ceuta et Melilla. En 2017, un référendum d'indépendance organisé en Catalogne malgré son interdiction par le Tribunal constitutionnel conduit Madrid à suspendre l'autonomie de la région. Les uns défendent l'unité de la nation, d'autres réclament un État fédéral ou l'indépendance.",
   "Approved by referendum on 6 December 1978, three years after Franco's death, the Spanish Constitution made the country a parliamentary monarchy and recognised the right to autonomy of its “nationalities and regions”. Spain has seventeen autonomous communities, including Catalonia, the Basque Country and Andalusia, plus two autonomous cities, Ceuta and Melilla. In 2017 an independence referendum held in Catalonia despite being banned by the Constitutional Court led Madrid to suspend the region's autonomy. Some defend the unity of the nation; others call for a federal state or independence."),
  ("Un État ni centralisé ni fédéral, toujours en débat.", "A state neither centralised nor federal, still under debate."),
  quiz(("Combien l'Espagne compte-t-elle de communautés autonomes ?", "How many autonomous communities does Spain have?"),
       [("Neuf", "Nine"), ("Treize", "Thirteen"), ("Dix-sept", "Seventeen"), ("Vingt et une", "Twenty-one")],
       2, ("S'y ajoutent les deux villes autonomes de Ceuta et Melilla.", "The two autonomous cities of Ceuta and Melilla come on top.")),
  [S("Constitución Española", "Congreso de los Diputados", "https://www.congreso.es"), BRIT("Spain", "place/Spain")],
  tags=["espagne", "institutions", "débat"]),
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
