"""New cards, 8 Dec 2026. Appends to content/cards/*.json (skips ids that already exist)."""
import json
from common import *
SEP = lambda slug, title: S(title, "Stanford Encyclopedia of Philosophy", f"https://plato.stanford.edu/entries/{slug}/")
BRIT = lambda title, path: S(title, "Encyclopaedia Britannica", f"https://www.britannica.com/{path}")
GALLICA = S("Éditions anciennes numérisées", "Gallica — BnF", "https://gallica.bnf.fr")

new = {
"art": [
 card("art-016", "art", ("Goya, du peintre du roi aux Peintures noires", "Goya, from court painter to the Black Paintings"),
  ("Francisco de Goya (1746–1828) devient en 1799 premier peintre de la chambre du roi d'Espagne, mais une grave maladie l'a laissé sourd quelques années plus tôt. La même année, il publie Los Caprichos, quatre-vingts gravures qui raillent les vices et les superstitions de son temps. Témoin de la guerre contre Napoléon, il en grave les horreurs, puis couvre vers 1819–1823 les murs de sa maison près de Madrid de visions sombres, comme Saturne dévorant son fils : les Peintures noires, aujourd'hui au Prado. Il meurt en exil à Bordeaux.",
   "Francisco de Goya (1746–1828) became first painter of the chamber to the King of Spain in 1799, though a serious illness had left him deaf a few years earlier. That same year he published Los Caprichos, eighty prints mocking the vices and superstitions of his time. A witness to the war against Napoleon, he etched its horrors, then around 1819–23 covered the walls of his house near Madrid with dark visions, such as Saturn Devouring His Son: the Black Paintings, now in the Prado. He died in exile in Bordeaux."),
  ("Le peintre des rois devenu le peintre des cauchemars.", "The painter of kings who became the painter of nightmares."),
  quiz(("Où sont aujourd'hui conservées les Peintures noires ?", "Where are the Black Paintings kept today?"),
       [("Au musée du Prado", "In the Prado Museum"), ("Au Louvre", "In the Louvre"), ("À l'Escorial", "At the Escorial"), ("À Bordeaux", "In Bordeaux")],
       0, ("Peintes sur les murs, elles furent transposées sur toile à la fin du XIXe siècle.", "Painted on walls, they were transferred to canvas in the late 19th century.")),
  [BRIT("Francisco Goya", "biography/Francisco-Goya"), S("Francisco de Goya", "Museo Nacional del Prado", "https://www.museodelprado.es")],
  tags=["espagne", "peinture", "gravure"]),
],
"books": [
 dict(card("bk-016", "books", ("Érasme, Éloge de la folie", "Erasmus, The Praise of Folly"),
  ("Écrit en 1509 chez son ami Thomas More, en Angleterre, et publié en 1511, l'Éloge de la folie d'Érasme est un éclat de rire humaniste. C'est la Folie elle-même qui parle : elle se vante de gouverner le monde et passe en revue théologiens, moines, princes et papes, tous ses fidèles serviteurs. Le titre latin, Moriae Encomium, joue sur le nom de More. Érasme écrira aussi, en 1516, L'Institution du prince chrétien pour le futur Charles Quint, contre-point grave au Prince de Machiavel.",
   "Written in 1509 at the home of his friend Thomas More in England, and published in 1511, Erasmus's Praise of Folly is a burst of humanist laughter. It is Folly herself who speaks: she boasts of ruling the world and reviews theologians, monks, princes and popes, all her faithful servants. The Latin title, Moriae Encomium, puns on More's name. In 1516 Erasmus also wrote The Education of a Christian Prince for the future Charles V, a sober counterpoint to Machiavelli's Prince."),
  ("Faire parler la Folie pour dire leurs vérités aux puissants.", "Letting Folly speak, to tell the powerful some home truths."),
  quiz(("Qui prend la parole dans l'Éloge de la folie ?", "Who speaks in The Praise of Folly?"),
       [("Érasme lui-même", "Erasmus himself"), ("Thomas More", "Thomas More"), ("La Folie en personne", "Folly herself"), ("Un moine repenti", "A repentant monk")],
       2, ("Le livre est un long discours de la Folie à sa propre gloire.", "The book is a long speech by Folly in her own praise.")),
  [BRIT("Desiderius Erasmus", "biography/Desiderius-Erasmus"), GALLICA],
  tags=["renaissance", "humanisme", "pouvoir"]),
  book={"author": "Érasme", "year": "1511", "originalTitle": "Moriae Encomium"}),
],
"history": [
 card("his-015", "history", ("La prise de Grenade (1492)", "The fall of Granada (1492)"),
  ("Le 2 janvier 1492, après un long siège, l'émir Boabdil remet Grenade aux Rois catholiques, Isabelle de Castille et Ferdinand d'Aragon. Avec l'émirat nasride, héritier de l'Alhambra, disparaît le dernier État musulman de la péninsule Ibérique : la Reconquista s'achève. Les capitulations garantissaient aux musulmans la liberté de culte, promesse bientôt rompue par des conversions forcées. La même année, les Juifs sont expulsés d'Espagne et Christophe Colomb, financé par Isabelle, atteint l'Amérique.",
   "On 2 January 1492, after a long siege, Emir Boabdil handed Granada over to the Catholic Monarchs, Isabella of Castile and Ferdinand of Aragon. With the Nasrid emirate, builder of the Alhambra, the last Muslim state in the Iberian Peninsula disappeared: the Reconquista was over. The terms of surrender guaranteed Muslims freedom of worship, a promise soon broken by forced conversions. That same year the Jews were expelled from Spain and Christopher Columbus, funded by Isabella, reached America."),
  ("1492 : la fin d'al-Andalus et le début d'un empire.", "1492: the end of al-Andalus and the start of an empire."),
  quiz(("Quel souverain remit les clés de Grenade en 1492 ?", "Which ruler handed over Granada in 1492?"),
       [("Saladin", "Saladin"), ("Boabdil", "Boabdil"), ("Abd al-Rahman III", "Abd al-Rahman III"), ("Almanzor", "Almanzor")],
       1, ("Boabdil, ou Muhammad XII, fut le dernier émir nasride.", "Boabdil, or Muhammad XII, was the last Nasrid emir.")),
  [BRIT("Granada", "place/Granada-Spain"), BRIT("Reconquista", "event/Reconquista")],
  tags=["espagne", "xve", "al-andalus"]),
],
"music": [
 card("mus-015", "music", ("Purcell, Didon et Énée", "Purcell, Dido and Aeneas"),
  ("Organiste de l'abbaye de Westminster, Henry Purcell (1659–1695) est le plus grand compositeur anglais de son siècle. Son opéra Didon et Énée, sur un livret de Nahum Tate d'après le quatrième chant de l'Énéide, fut joué au plus tard en 1689 dans un pensionnat de jeunes filles de Chelsea. Abandonnée par Énée, la reine de Carthage meurt en chantant « When I am laid in earth », lamento bâti sur une basse obstinée qui descend inlassablement : l'une des pages les plus bouleversantes du baroque.",
   "Organist of Westminster Abbey, Henry Purcell (1659–1695) was the greatest English composer of his century. His opera Dido and Aeneas, to a libretto by Nahum Tate after the fourth book of the Aeneid, was performed by 1689 at the latest at a girls' boarding school in Chelsea. Abandoned by Aeneas, the Queen of Carthage dies singing “When I am laid in earth”, a lament built on a ground bass that descends relentlessly: one of the most moving pages of the Baroque."),
  ("Un opéra d'une heure, une plainte pour l'éternité.", "An hour-long opera, a lament for eternity."),
  quiz(("De quelle œuvre antique le livret est-il tiré ?", "Which ancient work is the libretto drawn from?"),
       [("L'Iliade", "The Iliad"), ("L'Odyssée", "The Odyssey"), ("Les Métamorphoses", "The Metamorphoses"), ("L'Énéide", "The Aeneid")],
       3, ("Virgile y raconte la passion de Didon pour Énée.", "In it Virgil tells of Dido's passion for Aeneas.")),
  [BRIT("Henry Purcell", "biography/Henry-Purcell"), S("Henry Purcell", "Westminster Abbey", "https://www.westminster-abbey.org")],
  tags=["baroque", "opéra", "angleterre"]),
],
"philosophy": [
 card("ph-015", "philosophy", ("Schopenhauer, le monde comme volonté", "Schopenhauer, the world as will"),
  ("Dans Le Monde comme volonté et comme représentation (1818), Arthur Schopenhauer (1788–1860) soutient que derrière le monde tel qu'il nous apparaît agit une volonté aveugle et insatiable. Toujours désirer, c'est toujours souffrir : la vie oscille, écrit-il, entre la douleur et l'ennui. On n'y échappe un temps que par l'art, et d'abord par la musique, puis par la compassion et le renoncement, idées qu'il rapproche de la pensée indienne. Longtemps ignoré, ce pessimisme fascinera Wagner et le jeune Nietzsche.",
   "In The World as Will and Representation (1818), Arthur Schopenhauer (1788–1860) argued that behind the world as it appears to us there works a blind, insatiable will. To desire endlessly is to suffer endlessly: life, he wrote, swings between pain and boredom. We escape it for a while only through art, music above all, then through compassion and renunciation, ideas he linked to Indian thought. Long ignored, this pessimism would fascinate Wagner and the young Nietzsche."),
  ("La vie oscille entre la douleur et l'ennui ; la musique console.", "Life swings between pain and boredom; music consoles."),
  quiz(("Quel art Schopenhauer place-t-il au-dessus de tous les autres ?", "Which art did Schopenhauer rank above all others?"),
       [("La peinture", "Painting"), ("La musique", "Music"), ("La poésie", "Poetry"), ("L'architecture", "Architecture")],
       1, ("Pour lui, la musique exprime directement la volonté elle-même.", "For him, music directly expresses the will itself.")),
  [SEP("schopenhauer", "Arthur Schopenhauer")], tags=["xixe", "allemagne", "pessimisme"]),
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
