"""New cards, 27 Dec 2026. Appends to content/cards/*.json (skips ids that already exist)."""
import json
from common import *
SEP = lambda slug, title: S(title, "Stanford Encyclopedia of Philosophy", f"https://plato.stanford.edu/entries/{slug}/")
BRIT = lambda title, path: S(title, "Encyclopaedia Britannica", f"https://www.britannica.com/{path}")
GALLICA = S("Éditions anciennes numérisées", "Gallica — BnF", "https://gallica.bnf.fr")

new = {
"books": [
 dict(card("bk-029", "books", ("Chateaubriand, Mémoires d'outre-tombe", "Chateaubriand, Memoirs from Beyond the Grave"),
  ("Voyageur en Amérique, émigré sous la Révolution, auteur du Génie du christianisme, puis ministre des Affaires étrangères et ambassadeur, François-René de Chateaubriand (1768–1848) a traversé deux mondes, l'Ancien Régime et le siècle nouveau. Il consacre des décennies à ses Mémoires, qu'il veut voir paraître seulement après sa mort, d'où leur titre : ils sont publiés en 1849–1850. Souvenirs d'enfance à Combourg, portrait de Napoléon, méditations sur la fuite du temps : c'est à la fois une autobiographie et une fresque de l'histoire de France.",
   "A traveller in America, an émigré during the Revolution, author of The Genius of Christianity, then Foreign Minister and ambassador, François-René de Chateaubriand (1768–1848) lived through two worlds, the Old Regime and the new century. He spent decades on his Memoirs, which he wanted published only after his death, hence their title: they appeared in 1849–50. Childhood memories at Combourg, a portrait of Napoleon, meditations on passing time: it is at once an autobiography and a fresco of French history."),
  ("Une vie entre deux siècles, racontée d'outre-tombe.", "A life between two centuries, told from beyond the grave."),
  quiz(("Pourquoi les Mémoires de Chateaubriand sont-ils dits « d'outre-tombe » ?", "Why are Chateaubriand's Memoirs called “from beyond the grave”?"),
       [("Ils racontent sa mort", "They tell of his death"), ("Ils furent publiés après sa mort", "They were published after his death"), ("Ils furent écrits dans un cimetière", "They were written in a cemetery"), ("Ils évoquent des fantômes", "They tell of ghosts")],
       1, ("Chateaubriand mourut en 1848 ; la publication commença l'année suivante.", "Chateaubriand died in 1848; publication began the following year.")),
  [BRIT("François-Auguste-René, vicomte de Chateaubriand", "biography/Francois-Auguste-Rene-vicomte-de-Chateaubriand"), GALLICA],
  tags=["xixe", "romantisme", "mémoires"]),
  book={"author": "François-René de Chateaubriand", "year": "1849–1850", "originalTitle": "Mémoires d'outre-tombe"}),
],
"geopolitics": [
 card("geo-029", "geopolitics", ("La Baltique, mer de l'OTAN ?", "The Baltic, a NATO sea?"),
  ("Avec l'adhésion de la Finlande à l'OTAN en avril 2023, puis de la Suède en mars 2024, tous les États riverains de la mer Baltique sont désormais membres de l'Alliance, à l'exception de la Russie, qui y garde deux accès : le golfe de Finlande autour de Saint-Pétersbourg et l'enclave de Kaliningrad. Certains parlent d'un « lac de l'OTAN » ; Moscou y voit un encerclement. Câbles sous-marins, gazoducs et routes commerciales font de ses fonds un enjeu de sécurité, comme l'ont montré les explosions qui ont endommagé les gazoducs Nord Stream en septembre 2022.",
   "With Finland joining NATO in April 2023, then Sweden in March 2024, every state on the Baltic Sea is now a member of the Alliance, except Russia, which keeps two outlets: the Gulf of Finland around St Petersburg and the Kaliningrad exclave. Some speak of a “NATO lake”; Moscow sees encirclement. Undersea cables, pipelines and trade routes make its seabed a security issue, as shown by the explosions that damaged the Nord Stream pipelines in September 2022."),
  ("Une mer presque entièrement bordée par l'Alliance.", "A sea almost entirely ringed by the Alliance."),
  quiz(("Quel pays riverain de la Baltique n'est pas membre de l'OTAN ?", "Which Baltic coastal state is not a NATO member?"),
       [("La Suède", "Sweden"), ("La Finlande", "Finland"), ("La Russie", "Russia"), ("La Pologne", "Poland")],
       2, ("La Suède et la Finlande ont rejoint l'Alliance en 2024 et 2023.", "Sweden and Finland joined the Alliance in 2024 and 2023.")),
  [S("NATO member countries", "OTAN", "https://www.nato.int"), BRIT("Baltic Sea", "place/Baltic-Sea")],
  facts_as_of="2026-12-27", tags=["europe du nord", "otan", "russie"]),
],
"history": [
 card("his-029", "history", ("La Commune de Paris (1871)", "The Paris Commune (1871)"),
  ("Après la défaite contre la Prusse et un long siège, Paris se soulève le 18 mars 1871, quand le gouvernement d'Adolphe Thiers tente de reprendre les canons de Montmartre. Une Commune élue gouverne la ville pendant deux mois et adopte des mesures sociales et laïques. Du 21 au 28 mai, l'armée de Versailles reprend Paris lors de la « Semaine sanglante » : combats de barricades, incendies des Tuileries et de l'Hôtel de Ville, exécutions de masse. Pour les uns, une révolution sociale pionnière ; pour d'autres, une insurrection contre la République légale.",
   "After defeat by Prussia and a long siege, Paris rose up on 18 March 1871, when Adolphe Thiers's government tried to retrieve the cannons of Montmartre. An elected Commune governed the city for two months and adopted social and secular measures. From 21 to 28 May the Versailles army retook Paris during the “Bloody Week”: barricade fighting, the burning of the Tuileries and the Hôtel de Ville, mass executions. For some it was a pioneering social revolution; for others, an insurrection against the lawful Republic."),
  ("Soixante-douze jours de Commune, une semaine de sang.", "Seventy-two days of Commune, one week of blood."),
  quiz(("Comment appelle-t-on la répression de mai 1871 ?", "What is the May 1871 repression called?"),
       [("La Grande Peur", "The Great Fear"), ("La Semaine sanglante", "The Bloody Week"), ("La Terreur", "The Terror"), ("Les Trois Glorieuses", "The Three Glorious Days")],
       1, ("La Terreur désigne 1793–1794 ; les Trois Glorieuses, juillet 1830.", "The Terror refers to 1793–94; the Three Glorious Days, July 1830.")),
  [BRIT("Commune of Paris", "event/Commune-of-Paris-1871"), GALLICA],
  tags=["xixe", "paris", "révolution"]),
],
"music": [
 card("mus-029", "music", ("Brahms, l'héritier de Beethoven", "Brahms, Beethoven's heir"),
  ("Né à Hambourg en 1833, Johannes Brahms est salué à vingt ans par Robert Schumann comme le génie attendu ; il restera toute sa vie l'ami de Clara Schumann. Écrasé par l'ombre de Beethoven, il met près de vingt ans à achever sa Première Symphonie (1876). Son Requiem allemand (1868) remplace le texte latin de la messe des morts par des passages de la Bible de Luther, pour consoler les vivants plutôt que prier pour les défunts. Fidèle aux formes classiques, il fut opposé, souvent malgré lui, aux novateurs Liszt et Wagner.",
   "Born in Hamburg in 1833, Johannes Brahms was hailed at twenty by Robert Schumann as the long-awaited genius; he remained Clara Schumann's friend all his life. Weighed down by Beethoven's shadow, he took nearly twenty years to finish his First Symphony (1876). His German Requiem (1868) replaces the Latin text of the Mass for the dead with passages from Luther's Bible, to console the living rather than pray for the departed. Faithful to classical forms, he was set, often despite himself, against the innovators Liszt and Wagner."),
  ("Le classicisme au cœur du romantisme.", "Classicism at the heart of Romanticism."),
  quiz(("Sur quels textes repose Un requiem allemand ?", "What texts is A German Requiem based on?"),
       [("La messe latine des morts", "The Latin Mass for the dead"), ("Des passages de la Bible de Luther", "Passages from Luther's Bible"), ("Des poèmes de Goethe", "Poems by Goethe"), ("Des chants populaires", "Folk songs")],
       1, ("Brahms choisit lui-même ces passages en allemand.", "Brahms chose these German passages himself.")),
  [BRIT("Johannes Brahms", "biography/Johannes-Brahms"), S("Brahms", "Philharmonie de Paris", "https://philharmoniedeparis.fr")],
  tags=["romantisme", "symphonie", "allemagne"]),
],
"philosophy": [
 card("ph-029", "philosophy", ("Simone de Beauvoir, Le Deuxième Sexe", "Simone de Beauvoir, The Second Sex"),
  ("En 1949, Simone de Beauvoir (1908–1986) publie Le Deuxième Sexe, deux volumes qui font scandale et deviennent un texte fondateur du féminisme. Appliquant les idées existentialistes, elle montre que la femme a été pensée comme « l'Autre » de l'homme, et que la féminité est une construction sociale plutôt qu'un destin : « On ne naît pas femme : on le devient. » Compagne intellectuelle de Sartre, elle obtient le prix Goncourt en 1954 pour Les Mandarins. Le Deuxième Sexe est mis à l'Index par le Vatican en 1956.",
   "In 1949 Simone de Beauvoir (1908–1986) published The Second Sex, two volumes that caused a scandal and became a founding text of feminism. Applying existentialist ideas, she showed that woman had been thought of as man's “Other”, and that femininity is a social construction rather than a destiny: “One is not born, but rather becomes, a woman.” Sartre's intellectual companion, she won the Prix Goncourt in 1954 for The Mandarins. The Vatican placed The Second Sex on the Index in 1956."),
  ("La féminité, non un destin, mais une histoire.", "Femininity, not a destiny, but a history."),
  quiz(("Quelle phrase célèbre ouvre le second tome du Deuxième Sexe ?", "Which famous sentence opens the second volume of The Second Sex?"),
       [("« L'enfer, c'est les autres »", "“Hell is other people”"), ("« On ne naît pas femme : on le devient »", "“One is not born, but rather becomes, a woman”"), ("« Je pense, donc je suis »", "“I think, therefore I am”"), ("« L'homme est condamné à être libre »", "“Man is condemned to be free”")],
       1, ("« L'enfer, c'est les autres » et « condamné à être libre » sont de Sartre.", "“Hell is other people” and “condemned to be free” are Sartre's.")),
  [SEP("beauvoir", "Simone de Beauvoir")], tags=["xxe", "france", "féminisme"]),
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
