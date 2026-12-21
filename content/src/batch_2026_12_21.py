"""New cards, 21 Dec 2026. Appends to content/cards/*.json (skips ids that already exist)."""
import json
from common import *
SEP = lambda slug, title: S(title, "Stanford Encyclopedia of Philosophy", f"https://plato.stanford.edu/entries/{slug}/")
BRIT = lambda title, path: S(title, "Encyclopaedia Britannica", f"https://www.britannica.com/{path}")

new = {
"art": [
 card("art-025", "art", ("Turner, le peintre de la lumière", "Turner, the painter of light"),
  ("Fils d'un barbier londonien, Joseph Mallord William Turner (1775–1851) entre à quatorze ans aux écoles de la Royal Academy, dont il devient membre à vingt-six ans. Tempêtes, incendies, couchers de soleil sur la Tamise ou sur Venise : peu à peu, ses paysages se dissolvent dans la lumière, la vapeur et la couleur. Dans Pluie, vapeur et vitesse (1844), un train fonce dans la brume. Il lègue une grande partie de son œuvre à la nation, et le plus célèbre prix d'art contemporain britannique porte son nom.",
   "The son of a London barber, Joseph Mallord William Turner (1775–1851) entered the Royal Academy Schools at fourteen and became a full member at twenty-six. Storms, fires, sunsets over the Thames or over Venice: little by little his landscapes dissolve into light, steam and colour. In Rain, Steam and Speed (1844), a train rushes through the haze. He bequeathed much of his work to the nation, and Britain's best-known contemporary art prize bears his name."),
  ("Le paysage devenu lumière pure.", "Landscape turned into pure light."),
  quiz(("Quel tableau de Turner montre un train lancé dans la brume ?", "Which Turner painting shows a train rushing through the haze?"),
       [("Le Dernier Voyage du Téméraire", "The Fighting Temeraire"), ("Pluie, vapeur et vitesse", "Rain, Steam and Speed"), ("Tempête de neige", "Snow Storm"), ("L'Incendie du Parlement", "The Burning of the Houses of Parliament")],
       1, ("Il est conservé à la National Gallery de Londres.", "It hangs in the National Gallery, London.")),
  [BRIT("J.M.W. Turner", "biography/J-M-W-Turner"), S("J.M.W. Turner", "Tate", "https://www.tate.org.uk")],
  tags=["romantisme", "angleterre", "paysage"]),
],
"geopolitics": [
 card("geo-024", "geopolitics", ("La Caspienne, mer ou lac ?", "The Caspian, sea or lake?"),
  ("Plus grande étendue d'eau fermée du monde, la Caspienne est bordée par cinq États : la Russie, le Kazakhstan, le Turkménistan, l'Iran et l'Azerbaïdjan. Sa nature juridique a longtemps divisé ses riverains, car le droit de la mer et celui des lacs ne partagent pas les fonds de la même façon, et ces fonds recèlent pétrole et gaz. La convention signée à Aktau en 2018 lui donne un statut particulier : les eaux de surface sont d'usage commun, le partage des fonds relève d'accords entre voisins, et les forces armées de pays non riverains y sont interdites.",
   "The largest enclosed body of water in the world, the Caspian is bordered by five states: Russia, Kazakhstan, Turkmenistan, Iran and Azerbaijan. Its legal nature long divided them, since the law of the sea and the law of lakes divide the seabed differently, and that seabed holds oil and gas. The convention signed at Aktau in 2018 gives it a special status: surface waters are for common use, dividing the seabed is left to agreements between neighbours, and armed forces of non-littoral countries are barred."),
  ("Ni tout à fait mer, ni tout à fait lac : un statut sur mesure.", "Neither quite sea nor quite lake: a tailor-made status."),
  quiz(("Combien d'États bordent la mer Caspienne ?", "How many states border the Caspian Sea?"),
       [("Trois", "Three"), ("Quatre", "Four"), ("Cinq", "Five"), ("Six", "Six")],
       2, ("Russie, Kazakhstan, Turkménistan, Iran et Azerbaïdjan.", "Russia, Kazakhstan, Turkmenistan, Iran and Azerbaijan.")),
  [BRIT("Caspian Sea", "place/Caspian-Sea")],
  facts_as_of="2026-12-21", tags=["asie centrale", "énergie", "droit international"]),
],
"music": [
 card("mus-025", "music", ("Bizet, Carmen", "Bizet, Carmen"),
  ("Créée à l'Opéra-Comique le 3 mars 1875, Carmen de Georges Bizet, sur un livret de Meilhac et Halévy d'après la nouvelle de Prosper Mérimée, déroute d'abord le public : une héroïne libre et sensuelle, poignardée sur scène par le brigadier Don José qu'elle a délaissé. Bizet meurt trois mois plus tard, à trente-six ans, sans connaître le triomphe de l'œuvre, aujourd'hui l'un des opéras les plus joués au monde. La célèbre Habanera, « L'amour est un oiseau rebelle », reprend une chanson de l'Espagnol Sebastián Yradier.",
   "First performed at the Opéra-Comique on 3 March 1875, Georges Bizet's Carmen, to a libretto by Meilhac and Halévy after Prosper Mérimée's novella, at first baffled the audience: a free, sensual heroine, stabbed on stage by the corporal Don José, whom she has cast aside. Bizet died three months later, aged thirty-six, without knowing the work's triumph; it is now one of the most performed operas in the world. The famous Habanera, “L'amour est un oiseau rebelle”, reworks a song by the Spaniard Sebastián Yradier."),
  ("L'opéra mal accueilli devenu le plus aimé du répertoire.", "The opera that was coolly received and became the repertoire's darling."),
  quiz(("De quel écrivain est la nouvelle qui inspira Carmen ?", "Who wrote the novella that inspired Carmen?"),
       [("Victor Hugo", "Victor Hugo"), ("Stendhal", "Stendhal"), ("Prosper Mérimée", "Prosper Mérimée"), ("Alfred de Musset", "Alfred de Musset")],
       2, ("La nouvelle de Mérimée parut en 1845.", "Mérimée's novella appeared in 1845.")),
  [BRIT("Georges Bizet", "biography/Georges-Bizet"), S("Opéra-Comique", "Opéra-Comique", "https://www.opera-comique.com")],
  tags=["romantisme", "opéra", "france"]),
],
"philosophy": [
 card("ph-025", "philosophy", ("Diogène le Cynique", "Diogenes the Cynic"),
  ("Exilé de Sinope, Diogène (IVe siècle av. J.-C.) vit à Athènes dans une grande jarre et méprise les conventions, les richesses et les honneurs ; on le surnomme le « chien », d'où le nom de cyniques donné à ses disciples. La tradition lui prête des gestes restés célèbres : il parcourt la ville en plein jour une lanterne à la main, disant chercher un homme ; il jette son écuelle en voyant un enfant boire dans le creux de sa main. À Alexandre le Grand qui lui demande ce qu'il désire, il aurait répondu : « Ôte-toi de mon soleil. »",
   "Exiled from Sinope, Diogenes (4th century BC) lived in Athens in a large jar and scorned conventions, riches and honours; he was nicknamed “the dog”, hence the name Cynics given to his followers. Tradition credits him with gestures that remain famous: he walked the city in broad daylight holding a lantern, saying he was looking for a man; he threw away his bowl on seeing a child drink from cupped hands. When Alexander the Great asked him what he wanted, he is said to have replied: “Stand out of my sunlight.”"),
  ("La liberté par le dépouillement, jusqu'à l'insolence.", "Freedom through stripping things back, to the point of insolence."),
  quiz(("Que répond Diogène à Alexandre, selon la tradition ?", "According to tradition, what did Diogenes reply to Alexander?"),
       [("« Ôte-toi de mon soleil »", "“Stand out of my sunlight”"), ("« Connais-toi toi-même »", "“Know thyself”"), ("« Je sais que je ne sais rien »", "“I know that I know nothing”"), ("« Carpe diem »", "“Seize the day”")],
       0, ("Le mot est rapporté notamment par Plutarque et Diogène Laërce.", "The line is reported notably by Plutarch and Diogenes Laertius.")),
  [BRIT("Diogenes", "biography/Diogenes-Greek-philosopher")], tags=["antiquité", "grèce", "liberté"]),
],
"politics": [
 card("pol-025", "politics", ("Le droit de grâce", "The power of pardon"),
  ("Héritier d'une prérogative royale, le droit de grâce permet au chef de l'État de dispenser un condamné de tout ou partie de sa peine, sans effacer la condamnation. En France, l'article 17 de la Constitution le réserve depuis 2008 aux grâces « à titre individuel » ; l'amnistie, qui efface l'infraction, relève au contraire du Parlement. Aux États-Unis, le président peut gracier pour les crimes fédéraux : Gerald Ford a ainsi gracié Richard Nixon en 1974. Pour les uns, c'est une soupape d'humanité face à la rigueur de la loi ; pour d'autres, un reste d'arbitraire incompatible avec la séparation des pouvoirs.",
   "Inherited from a royal prerogative, the power of pardon allows the head of state to spare a convicted person all or part of the sentence, without erasing the conviction. In France, Article 17 of the Constitution has restricted it since 2008 to pardons granted “on an individual basis”; amnesty, which erases the offence, belongs instead to Parliament. In the United States, the President can pardon federal crimes: Gerald Ford thus pardoned Richard Nixon in 1974. For some, it is a safety valve of humanity against the rigour of the law; for others, a remnant of arbitrary power at odds with the separation of powers."),
  ("Un pouvoir de roi dans les mains d'un président.", "A king's power in a president's hands."),
  quiz(("En France, qui peut voter une amnistie ?", "In France, who can pass an amnesty?"),
       [("Le président de la République", "The President of the Republic"), ("Le Parlement", "Parliament"), ("Le Conseil d'État", "The Conseil d'État"), ("La Cour de cassation", "The Court of Cassation")],
       1, ("La grâce, elle, appartient au président de la République.", "Pardon, by contrast, belongs to the President of the Republic.")),
  [S("Constitution du 4 octobre 1958", "Conseil constitutionnel", "https://www.conseil-constitutionnel.fr"), S("Office of the Pardon Attorney", "U.S. Department of Justice", "https://www.justice.gov")],
  tags=["france", "états-unis", "débat"]),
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
