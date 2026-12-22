"""New cards, 22 Dec 2026. Appends to content/cards/*.json (skips ids that already exist)."""
import json
from common import *
SEP = lambda slug, title: S(title, "Stanford Encyclopedia of Philosophy", f"https://plato.stanford.edu/entries/{slug}/")
BRIT = lambda title, path: S(title, "Encyclopaedia Britannica", f"https://www.britannica.com/{path}")
GALLICA = S("Éditions anciennes numérisées", "Gallica — BnF", "https://gallica.bnf.fr")

new = {
"books": [
 dict(card("bk-025", "books", ("Le cardinal de Retz, Mémoires", "Cardinal de Retz, Memoirs"),
  ("Jean-François Paul de Gondi, futur cardinal de Retz (1613–1679), coadjuteur de l'archevêque de Paris, fut l'un des meneurs de la Fronde contre Mazarin. Arrêté en 1652, emprisonné, il s'évade en 1654 et connaît des années d'exil. Retiré, il rédige vers 1675 des Mémoires qui ne paraissent qu'en 1717. Portraits ciselés de ses contemporains, récits d'intrigues, maximes sur l'art de manœuvrer les hommes : c'est un bréviaire de la politique écrit par un conspirateur de génie.",
   "Jean-François Paul de Gondi, later Cardinal de Retz (1613–1679), coadjutor to the Archbishop of Paris, was one of the leaders of the Fronde against Mazarin. Arrested in 1652 and imprisoned, he escaped in 1654 and spent years in exile. In retirement, around 1675, he wrote Memoirs that appeared only in 1717. Finely chiselled portraits of his contemporaries, tales of intrigue, maxims on the art of handling men: it is a breviary of politics written by a conspirator of genius."),
  ("La politique racontée de l'intérieur, par un frondeur.", "Politics told from the inside, by a rebel of the Fronde."),
  quiz(("Quand les Mémoires du cardinal de Retz furent-ils publiés ?", "When were Cardinal de Retz's Memoirs published?"),
       [("De son vivant, en 1660", "In his lifetime, in 1660"), ("En 1717, après sa mort", "In 1717, after his death"), ("En 1789", "In 1789"), ("En 1830", "In 1830")],
       1, ("Retz était mort en 1679.", "Retz had died in 1679.")),
  [BRIT("Jean-François-Paul de Gondi, cardinal de Retz", "biography/Jean-Francois-Paul-de-Gondi-cardinal-de-Retz"), GALLICA],
  tags=["grand siècle", "pouvoir", "fronde"]),
  book={"author": "Cardinal de Retz", "year": "rédigés vers 1675", "originalTitle": "Mémoires"}),
],
"geopolitics": [
 card("geo-025", "geopolitics", ("Le Kosovo", "Kosovo"),
  ("Province de la Serbie peuplée en majorité d'Albanais, le Kosovo voit son autonomie supprimée en 1989, puis s'embrase en 1998. Après la campagne de bombardements de l'OTAN en 1999, il passe sous administration de l'ONU, et une force internationale, la KFOR, y est déployée. Le 17 février 2008, il proclame son indépendance, reconnue par de nombreux États, dont la plupart des membres de l'Union européenne, mais rejetée par la Serbie, la Russie et la Chine, ainsi que par cinq pays de l'UE. En 2010, la Cour internationale de justice a estimé que cette déclaration ne violait pas le droit international.",
   "A province of Serbia with an Albanian majority, Kosovo had its autonomy abolished in 1989, then erupted in 1998. After NATO's bombing campaign in 1999 it came under UN administration, and an international force, KFOR, was deployed there. On 17 February 2008 it declared independence, recognised by many states, including most members of the European Union, but rejected by Serbia, Russia and China, as well as by five EU countries. In 2010 the International Court of Justice found that the declaration did not violate international law."),
  ("Un État reconnu par les uns, nié par les autres.", "A state recognised by some, denied by others."),
  quiz(("Quelle juridiction a rendu en 2010 un avis sur la déclaration d'indépendance du Kosovo ?", "Which court gave an opinion in 2010 on Kosovo's declaration of independence?"),
       [("La Cour pénale internationale", "The International Criminal Court"), ("La Cour internationale de justice", "The International Court of Justice"), ("La Cour européenne des droits de l'homme", "The European Court of Human Rights"), ("La Cour de justice de l'UE", "The EU Court of Justice")],
       1, ("La CIJ, organe judiciaire de l'ONU, siège à La Haye.", "The ICJ, the UN's judicial organ, sits in The Hague.")),
  [BRIT("Kosovo", "place/Kosovo"), S("Accordance with International Law of the Unilateral Declaration of Independence in respect of Kosovo", "Cour internationale de justice", "https://www.icj-cij.org")],
  facts_as_of="2026-12-22", tags=["balkans", "europe", "souveraineté"]),
],
"history": [
 card("his-025", "history", ("Hastings (1066)", "Hastings (1066)"),
  ("À la mort d'Édouard le Confesseur, en janvier 1066, Harold Godwinson se fait couronner roi d'Angleterre ; mais le duc Guillaume de Normandie affirme que la couronne lui a été promise. Harold doit d'abord repousser au nord l'invasion du roi de Norvège, Harald Hardrada, puis redescendre à marche forcée. Le 14 octobre 1066, près de Hastings, il est tué et son armée défaite. Guillaume, désormais « le Conquérant », est couronné à Westminster le jour de Noël. La tapisserie de Bayeux, longue d'environ soixante-dix mètres, raconte cette conquête.",
   "On the death of Edward the Confessor in January 1066, Harold Godwinson had himself crowned King of England; but Duke William of Normandy claimed the crown had been promised to him. Harold first had to repel, in the north, the invasion of the King of Norway, Harald Hardrada, then march south at full speed. On 14 October 1066, near Hastings, he was killed and his army defeated. William, henceforth “the Conqueror”, was crowned at Westminster on Christmas Day. The Bayeux Tapestry, some seventy metres long, tells the story of this conquest."),
  ("Un duc normand devient roi d'Angleterre.", "A Norman duke becomes King of England."),
  quiz(("Quel roi meurt à la bataille de Hastings ?", "Which king died at the Battle of Hastings?"),
       [("Harald Hardrada", "Harald Hardrada"), ("Édouard le Confesseur", "Edward the Confessor"), ("Harold II", "Harold II"), ("Guillaume le Conquérant", "William the Conqueror")],
       2, ("Harald Hardrada avait été tué quelques semaines plus tôt à Stamford Bridge.", "Harald Hardrada had been killed a few weeks earlier at Stamford Bridge.")),
  [BRIT("Battle of Hastings", "event/Battle-of-Hastings"), S("La Tapisserie de Bayeux", "Bayeux Museum", "https://www.bayeuxmuseum.com")],
  tags=["moyen âge", "angleterre", "normandie"]),
],
"music": [
 card("mus-026", "music", ("Rossini, Le Barbier de Séville", "Rossini, The Barber of Seville"),
  ("Créé à Rome en février 1816 dans un chahut mémorable, Le Barbier de Séville de Gioachino Rossini, d'après la comédie de Beaumarchais, triomphe dès les représentations suivantes. Figaro, barbier rusé, y aide le comte Almaviva à enlever la jeune Rosine à son tuteur. Maître de l'opéra bouffe et du crescendo, Rossini compose ensuite à Paris Guillaume Tell (1829), puis, à trente-sept ans, renonce à l'opéra. Il vit encore près de quarante ans, en gastronome célèbre : le tournedos Rossini porte son nom.",
   "First performed in Rome in February 1816 amid memorable uproar, Gioachino Rossini's The Barber of Seville, after Beaumarchais's comedy, triumphed from the following performances. In it Figaro, a crafty barber, helps Count Almaviva steal young Rosina from her guardian. A master of opera buffa and of the crescendo, Rossini went on to write William Tell in Paris (1829), then, at thirty-seven, gave up opera. He lived nearly forty more years as a celebrated gourmet: the tournedos Rossini bears his name."),
  ("Le génie comique qui prit sa retraite à trente-sept ans.", "The comic genius who retired at thirty-seven."),
  quiz(("Quel fut le dernier opéra de Rossini ?", "What was Rossini's last opera?"),
       [("Le Barbier de Séville", "The Barber of Seville"), ("La Cenerentola", "La Cenerentola"), ("Otello", "Otello"), ("Guillaume Tell", "William Tell")],
       3, ("Il fut créé à l'Opéra de Paris en 1829.", "It was first performed at the Paris Opéra in 1829.")),
  [BRIT("Gioachino Rossini", "biography/Gioachino-Rossini"), S("Rossini Opera Festival", "Rossini Opera Festival, Pesaro", "https://www.rossinioperafestival.it")],
  tags=["opéra", "italie", "xixe"]),
],
"philosophy": [
 card("ph-026", "philosophy", ("Héraclite, tout s'écoule", "Heraclitus, everything flows"),
  ("Philosophe d'Éphèse vers 500 av. J.-C., Héraclite ne nous est connu que par des fragments si énigmatiques qu'on le surnomma « l'Obscur ». Pour lui, le monde est un perpétuel changement, gouverné par une loi, le logos, et dont le feu est l'image : « On ne peut entrer deux fois dans le même fleuve », rapporte Platon. Les contraires s'y engendrent sans cesse : le jour et la nuit, la guerre et la paix. La tradition en fit le philosophe qui pleure, face à Démocrite qui rit des folies du monde.",
   "A philosopher of Ephesus around 500 BC, Heraclitus is known to us only through fragments so enigmatic that he was nicknamed “the Obscure”. For him the world is perpetual change, governed by a law, the logos, and imaged by fire: “You cannot step twice into the same river”, Plato reports. Opposites constantly give rise to each other: day and night, war and peace. Tradition made him the weeping philosopher, set against Democritus who laughs at the world's follies."),
  ("Rien ne demeure : seul le changement est permanent.", "Nothing stays: only change is permanent."),
  quiz(("Selon Héraclite, dans quoi ne peut-on entrer deux fois ?", "According to Heraclitus, what can you not step into twice?"),
       [("La même maison", "The same house"), ("Le même fleuve", "The same river"), ("La même ville", "The same city"), ("Le même temple", "The same temple")],
       1, ("Les eaux qui coulent ne sont jamais les mêmes.", "The flowing waters are never the same.")),
  [SEP("heraclitus", "Heraclitus")], tags=["antiquité", "grèce", "devenir"]),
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
