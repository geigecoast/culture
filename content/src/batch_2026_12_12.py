"""New cards, 12 Dec 2026. Appends to content/cards/*.json (skips ids that already exist)."""
import json
from common import *
SEP = lambda slug, title: S(title, "Stanford Encyclopedia of Philosophy", f"https://plato.stanford.edu/entries/{slug}/")
BRIT = lambda title, path: S(title, "Encyclopaedia Britannica", f"https://www.britannica.com/{path}")
GALLICA = S("Éditions anciennes numérisées", "Gallica — BnF", "https://gallica.bnf.fr")

new = {
"books": [
 dict(card("bk-018", "books", ("Laclos, Les Liaisons dangereuses", "Laclos, Dangerous Liaisons"),
  ("Publié en 1782 par Pierre Choderlos de Laclos, officier d'artillerie, Les Liaisons dangereuses est un roman par lettres. La marquise de Merteuil et le vicomte de Valmont, anciens amants et libertins, y jouent avec les cœurs comme on mène une campagne militaire : séduire la jeune Cécile de Volanges, perdre la vertueuse présidente de Tourvel. Le jeu finit mal pour tous : Valmont meurt en duel et Merteuil, démasquée, est ruinée et défigurée. Sous l'élégance du style, une anatomie glaçante du pouvoir et de la manipulation.",
   "Published in 1782 by Pierre Choderlos de Laclos, an artillery officer, Dangerous Liaisons is a novel in letters. The Marquise de Merteuil and the Vicomte de Valmont, former lovers and libertines, toy with hearts as one wages a military campaign: seducing the young Cécile de Volanges, ruining the virtuous Présidente de Tourvel. The game ends badly for all: Valmont dies in a duel and Merteuil, unmasked, is ruined and disfigured. Beneath the elegance of the style lies a chilling anatomy of power and manipulation."),
  ("La séduction comme stratégie, la société comme champ de bataille.", "Seduction as strategy, society as battlefield."),
  quiz(("Sous quelle forme Les Liaisons dangereuses est-il écrit ?", "In what form is Dangerous Liaisons written?"),
       [("Un journal intime", "A diary"), ("Des mémoires", "Memoirs"), ("Des lettres", "Letters"), ("Un dialogue de théâtre", "A stage dialogue")],
       2, ("Le lecteur découvre les intrigues à travers la correspondance des personnages.", "The reader discovers the intrigues through the characters' correspondence.")),
  [BRIT("Pierre Choderlos de Laclos", "biography/Pierre-Choderlos-de-Laclos"), GALLICA],
  tags=["xviiie", "haute société", "pouvoir"]),
  book={"author": "Pierre Choderlos de Laclos", "year": "1782", "originalTitle": "Les Liaisons dangereuses"}),
],
"history": [
 card("his-019", "history", ("Waterloo (1815)", "Waterloo (1815)"),
  ("Le 18 juin 1815, au sud de Bruxelles, Napoléon, revenu de l'île d'Elbe pour les Cent-Jours, affronte l'armée de Wellington. La pluie de la veille retarde l'attaque française ; les assauts se brisent sur les carrés anglais, et l'arrivée des Prussiens de Blücher dans l'après-midi décide de la bataille. Napoléon abdique quatre jours plus tard et finit ses jours en exil à Sainte-Hélène, où il meurt en 1821. Le nom de Waterloo est resté synonyme de défaite sans appel.",
   "On 18 June 1815, south of Brussels, Napoleon, back from Elba for the Hundred Days, faced Wellington's army. The previous day's rain delayed the French attack; the assaults broke against the British squares, and the arrival of Blücher's Prussians in the afternoon decided the battle. Napoleon abdicated four days later and ended his days in exile on Saint Helena, where he died in 1821. The name Waterloo has become a byword for crushing defeat."),
  ("La fin des Cent-Jours et de l'épopée napoléonienne.", "The end of the Hundred Days and of the Napoleonic epic."),
  quiz(("Quel général prussien vint appuyer Wellington à Waterloo ?", "Which Prussian general came to Wellington's support at Waterloo?"),
       [("Blücher", "Blücher"), ("Clausewitz", "Clausewitz"), ("Moltke", "Moltke"), ("Bismarck", "Bismarck")],
       0, ("Grouchy, chargé de retenir les Prussiens, n'arriva jamais sur le champ de bataille.", "Grouchy, sent to hold off the Prussians, never reached the battlefield.")),
  [BRIT("Battle of Waterloo", "event/Battle-of-Waterloo"), GALLICA],
  tags=["xixe", "napoléon", "guerre"]),
],
"music": [
 card("mus-018", "music", ("Chopin, le poète du piano", "Chopin, the poet of the piano"),
  ("Né en 1810 près de Varsovie, Frédéric Chopin quitte la Pologne en 1830 et s'installe à Paris, qu'il ne quittera plus guère. Il écrit presque exclusivement pour le piano : nocturnes, études, ballades, et ces polonaises et mazurkas où vibre la nostalgie de sa patrie. Adulé des salons, il partage près de dix ans la vie de la romancière George Sand, notamment à Nohant. Il meurt à Paris en 1849, à trente-neuf ans ; il repose au Père-Lachaise, mais son cœur fut rapporté à Varsovie.",
   "Born in 1810 near Warsaw, Frédéric Chopin left Poland in 1830 and settled in Paris, which he rarely left again. He wrote almost exclusively for the piano: nocturnes, études, ballades, and the polonaises and mazurkas that throb with longing for his homeland. Idolised in the salons, he shared nearly ten years of the novelist George Sand's life, notably at Nohant. He died in Paris in 1849, aged thirty-nine; he lies in Père-Lachaise, but his heart was taken back to Warsaw."),
  ("Un Polonais de Paris qui fit chanter le piano.", "A Pole in Paris who made the piano sing."),
  quiz(("Où repose le cœur de Chopin ?", "Where does Chopin's heart rest?"),
       [("À Paris", "In Paris"), ("À Nohant", "At Nohant"), ("À Varsovie", "In Warsaw"), ("À Cracovie", "In Kraków")],
       2, ("Son corps est inhumé au Père-Lachaise, à Paris.", "His body is buried in Père-Lachaise, in Paris.")),
  [BRIT("Frédéric Chopin", "biography/Frederic-Chopin"), S("Fryderyk Chopin Institute", "Narodowy Instytut Fryderyka Chopina", "https://nifc.pl")],
  tags=["romantisme", "piano", "pologne"]),
],
"philosophy": [
 card("ph-018", "philosophy", ("Hegel, le maître et l'esclave", "Hegel, master and slave"),
  ("Georg Wilhelm Friedrich Hegel (1770–1831) achève la Phénoménologie de l'esprit à Iéna en 1806, au moment où Napoléon y remporte sa victoire ; il écrit alors avoir vu passer « l'âme du monde » à cheval. Dans un passage célèbre, deux consciences luttent à mort pour être reconnues : celle qui craint la mort se soumet et devient esclave. Mais en travaillant et en transformant le monde, l'esclave prend conscience de lui-même, tandis que le maître dépend de lui. Cette dialectique nourrira Marx, puis la pensée française à travers les cours de Kojève.",
   "Georg Wilhelm Friedrich Hegel (1770–1831) finished the Phenomenology of Spirit in Jena in 1806, just as Napoleon won his victory there; he then wrote that he had seen “the world-soul” pass by on horseback. In a famous passage, two consciousnesses fight to the death to be recognised: the one that fears death submits and becomes a slave. But by working and transforming the world, the slave becomes conscious of himself, while the master comes to depend on him. This dialectic would nourish Marx, then French thought through Kojève's lectures."),
  ("Par le travail, l'esclave finit par dominer son maître.", "Through work, the slave ends up mastering his master."),
  quiz(("Par quoi l'esclave accède-t-il à la conscience de soi, selon Hegel ?", "Through what does the slave attain self-consciousness, according to Hegel?"),
       [("La prière", "Prayer"), ("Le travail", "Work"), ("La guerre", "War"), ("La contemplation", "Contemplation")],
       1, ("En façonnant le monde, il s'y reconnaît.", "In shaping the world, he recognises himself in it.")),
  [SEP("hegel", "Georg Wilhelm Friedrich Hegel")], tags=["xixe", "allemagne", "dialectique"]),
],
"politics": [
 card("pol-018", "politics", ("Le Bill of Rights américain", "The US Bill of Rights"),
  ("Ratifiés en 1791 et rédigés pour l'essentiel par James Madison, les dix premiers amendements de la Constitution américaine forment le Bill of Rights. Le premier protège la liberté de religion, d'expression, de la presse et de réunion ; d'autres interdisent les perquisitions abusives, les peines cruelles ou l'obligation de témoigner contre soi-même. Le deuxième, sur le droit de détenir et de porter des armes, reste le plus disputé : les uns y lisent un droit individuel, ce que la Cour suprême a consacré en 2008, les autres un droit lié aux milices.",
   "Ratified in 1791 and drafted largely by James Madison, the first ten amendments to the US Constitution form the Bill of Rights. The First protects freedom of religion, speech, the press and assembly; others forbid unreasonable searches, cruel punishments or being compelled to testify against oneself. The Second, on the right to keep and bear arms, remains the most disputed: some read it as an individual right, as the Supreme Court held in 2008, others as a right tied to militias."),
  ("Dix amendements qui bornent le pouvoir fédéral.", "Ten amendments that set limits on federal power."),
  quiz(("Quel amendement protège la liberté d'expression aux États-Unis ?", "Which amendment protects freedom of speech in the United States?"),
       [("Le premier", "The First"), ("Le deuxième", "The Second"), ("Le cinquième", "The Fifth"), ("Le dixième", "The Tenth")],
       0, ("Le cinquième permet de refuser de témoigner contre soi-même.", "The Fifth allows one to refuse to testify against oneself.")),
  [S("The Bill of Rights", "U.S. National Archives", "https://www.archives.gov"), S("Constitution Annotated", "Library of Congress", "https://www.loc.gov")],
  tags=["états-unis", "droits", "débat"]),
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
