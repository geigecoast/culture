"""New cards, 29 Dec 2026. Appends to content/cards/*.json (skips ids that already exist)."""
import json
from common import *
BRIT = lambda title, path: S(title, "Encyclopaedia Britannica", f"https://www.britannica.com/{path}")
GALLICA = S("Éditions anciennes numérisées", "Gallica — BnF", "https://gallica.bnf.fr")

new = {
"art": [
 card("art-031", "art", ("Hokusai, La Grande Vague", "Hokusai, The Great Wave"),
  ("Katsushika Hokusai (1760–1849) a près de soixante-dix ans quand il publie, vers 1830–1833, la série des Trente-six vues du mont Fuji. La plus célèbre, Sous la vague au large de Kanagawa, montre trois barques prises sous une énorme vague, tandis que le Fuji, minuscule, se dresse au loin. C'est une estampe gravée sur bois, tirée à de nombreux exemplaires, et le bleu de Prusse, pigment importé d'Europe, y joue un rôle majeur. En Europe, l'estampe japonaise nourrit le japonisme : Debussy fit reproduire la Grande Vague sur la couverture de la partition de La Mer en 1905.",
   "Katsushika Hokusai (1760–1849) was nearly seventy when, around 1830–1833, he published the series Thirty-Six Views of Mount Fuji. The most famous, Under the Wave off Kanagawa, shows three boats caught beneath a huge wave while Fuji, tiny, rises in the distance. It is a woodblock print, pulled in many impressions, and Prussian blue, a pigment imported from Europe, plays a major part in it. In Europe, Japanese prints fed Japonisme: Debussy had the Great Wave reproduced on the cover of the score of La Mer in 1905."),
  ("Une estampe tirée en grand nombre, devenue l'image du Japon.", "A print pulled in great numbers that became the image of Japan."),
  quiz(("Quelle technique Hokusai utilise-t-il pour La Grande Vague ?", "What technique did Hokusai use for The Great Wave?"),
       [("La peinture à l'huile", "Oil painting"), ("La gravure sur bois", "Woodblock printing"), ("La fresque", "Fresco"), ("La lithographie", "Lithography")],
       1, ("Chaque couleur correspond à une planche de bois gravée.", "Each colour corresponds to a carved woodblock.")),
  [S("Under the Wave off Kanagawa (The Great Wave)", "Art Institute of Chicago", "https://www.artic.edu/artworks/24645"), BRIT("Hokusai", "biography/Hokusai")],
  tags=["japon", "estampe", "xixe"]),
],
"music": [
 card("mus-030", "music", ("Ravel, le Boléro", "Ravel, Boléro"),
  ("Né à Ciboure, au Pays basque, en 1875, Maurice Ravel échoue plusieurs fois au prix de Rome ; en 1905, son élimination avant l'épreuve finale fait scandale et le directeur du Conservatoire, Théodore Dubois, démissionne. En 1928, il compose pour la danseuse Ida Rubinstein le Boléro, créé à l'Opéra de Paris en novembre : une seule mélodie, répétée sur un rythme immuable de caisse claire, s'amplifie d'un instrument à l'autre en un long crescendo. Ravel est aussi un orchestrateur hors pair : il orchestre en 1922 les Tableaux d'une exposition de Moussorgski. Il meurt à Paris en 1937.",
   "Born at Ciboure, in the French Basque Country, in 1875, Maurice Ravel failed the Prix de Rome several times; in 1905 his elimination before the final round caused a scandal, and the director of the Conservatoire, Théodore Dubois, resigned. In 1928 he composed Boléro for the dancer Ida Rubinstein, premiered at the Paris Opéra in November: a single melody, repeated over an unchanging snare-drum rhythm, swells from one instrument to the next in one long crescendo. Ravel was also a peerless orchestrator: in 1922 he orchestrated Mussorgsky's Pictures at an Exhibition. He died in Paris in 1937."),
  ("Une mélodie, un rythme, et tout l'orchestre qui monte.", "One melody, one rhythm, and the whole orchestra rising."),
  quiz(("Pour qui Ravel compose-t-il le Boléro ?", "For whom did Ravel compose Boléro?"),
       [("Pour la danseuse Ida Rubinstein", "For the dancer Ida Rubinstein"), ("Pour Serge Diaghilev et les Ballets russes", "For Sergei Diaghilev and the Ballets Russes"), ("Pour le pianiste Paul Wittgenstein", "For the pianist Paul Wittgenstein"), ("Pour Claude Debussy", "For Claude Debussy")],
       0, ("Pour Paul Wittgenstein, qui avait perdu le bras droit à la guerre, Ravel écrivit le Concerto pour la main gauche.", "For Paul Wittgenstein, who had lost his right arm in the war, Ravel wrote the Concerto for the Left Hand.")),
  [BRIT("Maurice Ravel", "biography/Maurice-Ravel"), S("Maurice Ravel", "Philharmonie de Paris", "https://philharmoniedeparis.fr")],
  tags=["xxe", "france", "orchestre"]),
],
"history": [
 card("his-031", "history", ("Luther et les 95 thèses (1517)", "Luther and the 95 Theses (1517)"),
  ("Le 31 octobre 1517, Martin Luther, moine augustin et professeur à Wittenberg, adresse à l'archevêque de Mayence 95 thèses contre la vente des indulgences ; la tradition veut qu'il les ait aussi affichées sur la porte de l'église du château. Grâce à l'imprimerie, ses écrits se répandent en quelques semaines dans tout l'Empire. Excommunié par le pape Léon X en 1521, il refuse de se rétracter devant la diète de Worms et est mis au ban de l'Empire. Caché au château de la Wartburg par l'électeur Frédéric le Sage, il y traduit le Nouveau Testament en allemand, publié en 1522.",
   "On 31 October 1517, Martin Luther, an Augustinian friar and professor at Wittenberg, sent the Archbishop of Mainz 95 theses against the sale of indulgences; tradition holds that he also posted them on the door of the castle church. Thanks to printing, his writings spread across the Empire within weeks. Excommunicated by Pope Leo X in 1521, he refused to recant before the Diet of Worms and was placed under the ban of the Empire. Hidden at Wartburg Castle by the Elector Frederick the Wise, he translated the New Testament into German there, published in 1522."),
  ("Une querelle sur les indulgences qui coupa l'Europe en deux.", "A quarrel over indulgences that split Europe in two."),
  quiz(("Contre quelle pratique sont dirigées les 95 thèses ?", "What practice were the 95 Theses aimed at?"),
       [("Le célibat des prêtres", "Priestly celibacy"), ("La vente des indulgences", "The sale of indulgences"), ("Le culte des reliques", "The cult of relics"), ("La messe en latin", "The Latin Mass")],
       1, ("Les indulgences promettaient la remise des peines du purgatoire.", "Indulgences promised remission of the punishments of purgatory.")),
  [BRIT("Martin Luther", "biography/Martin-Luther"), BRIT("Ninety-five Theses", "event/Ninety-five-Theses")],
  tags=["réforme", "renaissance", "allemagne"]),
],
"politics": [
 card("pol-030", "politics", ("La Knesset et la proportionnelle intégrale", "The Knesset and pure proportional representation"),
  ("Le Parlement israélien, la Knesset, compte 120 députés élus pour quatre ans à la proportionnelle, dans une circonscription unique couvrant tout le pays ; seules les listes qui dépassent 3,25 % des voix obtiennent des sièges. Aucun parti n'a jamais remporté seul la majorité absolue : tous les gouvernements ont été des coalitions, où de petits partis peuvent peser lourd. Faute de majorité stable, le pays a voté cinq fois entre avril 2019 et novembre 2022. Israël n'a pas de constitution écrite unique : depuis 1958, la Knesset adopte des « lois fondamentales » appelées à en tenir lieu.",
   "The Israeli parliament, the Knesset, has 120 members elected for four years by proportional representation in a single constituency covering the whole country; only lists that pass 3.25% of the vote win seats. No party has ever won an absolute majority alone: every government has been a coalition, in which small parties can carry great weight. Lacking a stable majority, the country voted five times between April 2019 and November 2022. Israel has no single written constitution: since 1958 the Knesset has adopted “Basic Laws” meant to take its place."),
  ("Un pays, une circonscription, et toujours des coalitions.", "One country, one constituency, and always coalitions."),
  quiz(("Combien de sièges compte la Knesset ?", "How many seats does the Knesset have?"),
       [("100", "100"), ("120", "120"), ("150", "150"), ("577", "577")],
       1, ("577 est le nombre de députés à l'Assemblée nationale française.", "577 is the number of deputies in the French National Assembly.")),
  [S("The Knesset", "Knesset", "https://main.knesset.gov.il"), BRIT("Knesset", "topic/Knesset")],
  tags=["israël", "élections", "institutions"]),
],
"books": [
 dict(card("bk-030", "books", ("Montesquieu, Lettres persanes", "Montesquieu, Persian Letters"),
  ("En 1721 paraissent, sans nom d'auteur, les Lettres persanes : deux Persans, Usbek et Rica, voyagent jusqu'à Paris et décrivent à leurs proches la France de la fin du règne de Louis XIV et de la Régence. Le regard faussement naïf de l'étranger permet à Montesquieu de railler le roi, le pape, la mode et les salons. Mais le roman a un double fond : resté à Ispahan, le sérail d'Usbek, gardé par des eunuques, sombre dans la révolte, et sa favorite Roxane finit par s'empoisonner. Le despotisme qu'Usbek critique chez les autres, il l'exerce chez lui.",
   "In 1721 the Persian Letters appeared without an author's name: two Persians, Usbek and Rica, travel to Paris and describe to those at home the France of the end of Louis XIV's reign and of the Regency. The falsely naive gaze of the foreigner lets Montesquieu mock the king, the pope, fashion and the salons. But the novel has a false bottom: back in Isfahan, Usbek's seraglio, guarded by eunuchs, falls into revolt, and his favourite Roxane ends by poisoning herself. The despotism Usbek criticises in others he practises at home."),
  ("Le regard de l'étranger, pour voir enfin ce qu'on ne voit plus.", "The stranger's gaze, to see at last what we no longer see."),
  quiz(("Comment s'appellent les deux voyageurs persans ?", "What are the names of the two Persian travellers?"),
       [("Zadig et Candide", "Zadig and Candide"), ("Usbek et Rica", "Usbek and Rica"), ("Usbek et Roxane", "Usbek and Roxane"), ("Rica et Ibben", "Rica and Ibben")],
       1, ("Roxane est la favorite restée au sérail ; Zadig et Candide sont des héros de Voltaire.", "Roxane is the favourite left in the seraglio; Zadig and Candide are Voltaire's heroes.")),
  [BRIT("Montesquieu", "biography/Montesquieu"), GALLICA],
  tags=["lumières", "pouvoir", "satire"]),
  book={"author": "Montesquieu", "year": "1721", "originalTitle": "Lettres persanes",
        "quote": "Comment peut-on être Persan ?",
        "quoteTranslation": L("Comment peut-on être Persan ?", "How can anyone be Persian?"),
        "quoteSource": "Lettre XXX"}),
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
