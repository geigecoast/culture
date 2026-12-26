"""New cards, 26 Dec 2026. Appends to content/cards/*.json (skips ids that already exist)."""
import json
from common import *
BRIT = lambda title, path: S(title, "Encyclopaedia Britannica", f"https://www.britannica.com/{path}")
GALLICA = S("Éditions anciennes numérisées", "Gallica — BnF", "https://gallica.bnf.fr")

new = {
"art": [
 card("art-029", "art", ("Delacroix, La Liberté guidant le peuple", "Delacroix, Liberty Leading the People"),
  ("Chef de file du romantisme français, Eugène Delacroix (1798–1863) préfère la couleur, le mouvement et la passion à la ligne parfaite d'Ingres. Après les trois journées révolutionnaires de juillet 1830, les « Trois Glorieuses », il peint La Liberté guidant le peuple : une femme coiffée du bonnet phrygien, drapeau tricolore en main, entraîne ouvriers, bourgeois et gamins de Paris par-dessus les barricades. Acquis par l'État en 1831, le tableau est aujourd'hui au Louvre. Un voyage au Maroc en 1832 nourrira ensuite toute son œuvre.",
   "The leader of French Romanticism, Eugène Delacroix (1798–1863) preferred colour, movement and passion to Ingres's perfect line. After the three revolutionary days of July 1830, the “Three Glorious Days”, he painted Liberty Leading the People: a woman in a Phrygian cap, tricolour in hand, leads workers, bourgeois and Paris street boys over the barricades. Bought by the State in 1831, the painting is now in the Louvre. A journey to Morocco in 1832 would go on to nourish all his work."),
  ("La couleur au service de la révolution.", "Colour in the service of revolution."),
  quiz(("Quel événement La Liberté guidant le peuple évoque-t-elle ?", "Which event does Liberty Leading the People evoke?"),
       [("La prise de la Bastille (1789)", "The storming of the Bastille (1789)"), ("Les Trois Glorieuses (1830)", "The Three Glorious Days (1830)"), ("La révolution de 1848", "The 1848 Revolution"), ("La Commune (1871)", "The Commune (1871)")],
       1, ("Ces journées de juillet 1830 renversent Charles X.", "Those July days of 1830 overthrew Charles X.")),
  [BRIT("Eugène Delacroix", "biography/Eugene-Delacroix"), S("La Liberté guidant le peuple", "Musée du Louvre", "https://www.louvre.fr")],
  tags=["romantisme", "xixe", "peinture"]),
],
"books": [
 dict(card("bk-028", "books", ("Madame de Staël, De l'Allemagne", "Madame de Staël, On Germany"),
  ("Fille du ministre Necker, Germaine de Staël (1766–1817) tient à Coppet, au bord du lac Léman, un salon qui fédère les opposants à Napoléon, lequel l'a exilée de Paris. En 1810, la police de l'Empereur fait saisir et détruire la première édition de De l'Allemagne, jugé peu français ; le livre paraît finalement à Londres en 1813. Elle y révèle aux Français Goethe, Schiller et la pensée allemande, et oppose la littérature classique à une littérature « romantique ». Le livre fit d'elle l'une des passeuses majeures du romantisme européen.",
   "The daughter of the minister Necker, Germaine de Staël (1766–1817) held at Coppet, on Lake Geneva, a salon that drew together the opponents of Napoleon, who had exiled her from Paris. In 1810 the Emperor's police seized and destroyed the first edition of On Germany, judged insufficiently French; the book finally appeared in London in 1813. In it she revealed Goethe, Schiller and German thought to the French, and set classical literature against a “Romantic” one. The book made her one of the great conveyors of European Romanticism."),
  ("Le livre que Napoléon fit mettre au pilon.", "The book Napoleon had pulped."),
  quiz(("Qui fit détruire la première édition de De l'Allemagne en 1810 ?", "Who had the first edition of On Germany destroyed in 1810?"),
       [("Louis XVIII", "Louis XVIII"), ("La police de Napoléon", "Napoleon's police"), ("L'Église", "The Church"), ("L'Académie française", "The Académie française")],
       1, ("Le livre parut à Londres trois ans plus tard.", "The book appeared in London three years later.")),
  [BRIT("Germaine de Staël", "biography/Germaine-de-Stael"), GALLICA],
  tags=["xixe", "romantisme", "pouvoir"]),
  book={"author": "Madame de Staël", "year": "1810 (publié en 1813)", "originalTitle": "De l'Allemagne"}),
],
"history": [
 card("his-028", "history", ("La défenestration de Prague (1618)", "The Defenestration of Prague (1618)"),
  ("Le 23 mai 1618, des nobles protestants de Bohême, révoltés contre la politique catholique des Habsbourg, envahissent la chancellerie du château de Prague et jettent par la fenêtre deux régents impériaux et leur secrétaire. Les trois hommes survivent à une chute de plusieurs mètres : miracle, disent les catholiques ; tas de fumier, répliquent les protestants. L'insurrection de Bohême, écrasée à la Montagne Blanche en 1620, ouvre la guerre de Trente Ans, qui ne s'achèvera qu'avec les traités de Westphalie en 1648.",
   "On 23 May 1618, Protestant nobles of Bohemia, in revolt against the Habsburgs' Catholic policy, burst into the chancellery of Prague Castle and threw two imperial regents and their secretary out of the window. All three men survived a fall of several metres: a miracle, said the Catholics; a dung heap, replied the Protestants. The Bohemian revolt, crushed at the White Mountain in 1620, opened the Thirty Years' War, which ended only with the Peace of Westphalia in 1648."),
  ("Trois hommes par la fenêtre, trente ans de guerre.", "Three men out of a window, thirty years of war."),
  quiz(("Combien des hommes jetés par la fenêtre moururent de leur chute ?", "How many of the men thrown from the window died of the fall?"),
       [("Aucun", "None"), ("Un", "One"), ("Deux", "Two"), ("Tous les trois", "All three")],
       0, ("Tous trois survécurent, ce qui alimenta les polémiques.", "All three survived, which fuelled the polemics.")),
  [BRIT("Defenestration of Prague", "event/Defenestration-of-Prague"), BRIT("Thirty Years' War", "event/Thirty-Years-War")],
  tags=["xviie", "bohême", "guerres de religion"]),
],
"music": [
 card("mus-028", "music", ("Monteverdi, les Vêpres de la Vierge", "Monteverdi, the Vespers of the Blessed Virgin"),
  ("En 1610, alors au service des Gonzague à Mantoue, Claudio Monteverdi (1567–1643) publie à Venise ses Vêpres de la Vierge, dédiées au pape Paul V. Il y réunit l'ancienne polyphonie de la Renaissance et le style nouveau, où une voix soliste expressive se détache sur la basse continue. Psaumes, motets et hymnes y alternent avec une splendeur inouïe. Trois ans plus tard, Monteverdi devient maître de chapelle de la basilique Saint-Marc de Venise, poste qu'il occupe jusqu'à sa mort.",
   "In 1610, then in the service of the Gonzagas in Mantua, Claudio Monteverdi (1567–1643) published in Venice his Vespers of the Blessed Virgin, dedicated to Pope Paul V. In them he brought together the old polyphony of the Renaissance and the new style, in which an expressive solo voice stands out over the basso continuo. Psalms, motets and hymns alternate with unheard-of splendour. Three years later Monteverdi became music director of St Mark's Basilica in Venice, a post he held until his death."),
  ("La Renaissance et le baroque réunis en une seule œuvre.", "Renaissance and Baroque united in a single work."),
  quiz(("À quel pape Monteverdi dédie-t-il ses Vêpres ?", "To which pope did Monteverdi dedicate his Vespers?"),
       [("Jules II", "Julius II"), ("Urbain VIII", "Urban VIII"), ("Paul V", "Paul V"), ("Léon X", "Leo X")],
       2, ("Paul V fut pape de 1605 à 1621.", "Paul V was pope from 1605 to 1621.")),
  [BRIT("Claudio Monteverdi", "biography/Claudio-Monteverdi"), S("Monteverdi", "Philharmonie de Paris", "https://philharmoniedeparis.fr")],
  tags=["baroque", "venise", "musique sacrée"]),
],
"politics": [
 card("pol-028", "politics", ("La Constitution d'Eidsvoll (1814)", "The Eidsvoll Constitution (1814)"),
  ("En janvier 1814, le Danemark vaincu cède la Norvège à la Suède. Refusant d'être un simple butin, des représentants norvégiens se réunissent à Eidsvoll et adoptent le 17 mai 1814 une constitution inspirée des idées de séparation des pouvoirs et de souveraineté nationale. La Norvège doit ensuite accepter l'union avec la Suède, mais conserve sa constitution et son parlement, le Storting ; l'union est dissoute en 1905. Plusieurs fois révisée, la Constitution d'Eidsvoll est l'une des plus anciennes constitutions écrites encore en vigueur, et le 17 mai est la fête nationale.",
   "In January 1814 defeated Denmark ceded Norway to Sweden. Refusing to be mere spoils, Norwegian representatives met at Eidsvoll and adopted on 17 May 1814 a constitution inspired by the ideas of separation of powers and national sovereignty. Norway then had to accept union with Sweden, but kept its constitution and its parliament, the Storting; the union was dissolved in 1905. Revised many times, the Eidsvoll Constitution is one of the oldest written constitutions still in force, and 17 May is the national day."),
  ("Une constitution de 1814, toujours en vigueur.", "A constitution from 1814, still in force."),
  quiz(("Quel jour les Norvégiens célèbrent-ils leur Constitution ?", "On which day do Norwegians celebrate their Constitution?"),
       [("Le 14 juillet", "14 July"), ("Le 17 mai", "17 May"), ("Le 6 juin", "6 June"), ("Le 4 juillet", "4 July")],
       1, ("C'est le jour de son adoption à Eidsvoll en 1814.", "It is the day it was adopted at Eidsvoll in 1814.")),
  [S("The Constitution", "Stortinget", "https://www.stortinget.no"), BRIT("Norway", "place/Norway")],
  tags=["norvège", "institutions", "xixe"]),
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
