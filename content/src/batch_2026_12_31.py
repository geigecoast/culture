"""New cards, 31 Dec 2026. Appends to content/cards/*.json (skips ids that already exist)."""
import json
from common import *
SEP = lambda slug, title: S(title, "Stanford Encyclopedia of Philosophy", f"https://plato.stanford.edu/entries/{slug}/")
BRIT = lambda title, path: S(title, "Encyclopaedia Britannica", f"https://www.britannica.com/{path}")

new = {
"art": [
 card("art-032", "art", ("Seurat, Un dimanche à la Grande Jatte", "Seurat, A Sunday on La Grande Jatte"),
  ("De 1884 à 1886, Georges Seurat (1859–1891) peint une immense toile, de plus de deux mètres sur trois : des Parisiens endimanchés au bord de la Seine, sur l'île de la Grande Jatte. Inspiré par les théories de la couleur du chimiste Chevreul, il juxtapose de petites touches de couleurs pures que l'œil du spectateur mélange à distance. Exposé en 1886 à la huitième et dernière exposition impressionniste, le tableau fait de Seurat le chef de file de ce que le critique Félix Fénéon appelle le néo-impressionnisme. Seurat meurt à 31 ans ; la toile est aujourd'hui à l'Art Institute de Chicago.",
   "From 1884 to 1886, Georges Seurat (1859–1891) painted a huge canvas, more than two metres by three: Parisians in their Sunday best on the banks of the Seine, on the island of La Grande Jatte. Inspired by the colour theories of the chemist Chevreul, he set small touches of pure colour side by side, which the viewer's eye blends from a distance. Shown in 1886 at the eighth and last Impressionist exhibition, the painting made Seurat the leader of what the critic Félix Fénéon called Neo-Impressionism. Seurat died at 31; the canvas is now in the Art Institute of Chicago."),
  ("Des milliers de points, et c'est l'œil qui peint.", "Thousands of dots, and the eye does the painting."),
  quiz(("Comment appelle-t-on la technique de Seurat ?", "What is Seurat's technique called?"),
       [("Le sfumato", "Sfumato"), ("Le pointillisme", "Pointillism"), ("Le clair-obscur", "Chiaroscuro"), ("Le dripping", "Drip painting")],
       1, ("On parle aussi de divisionnisme : les couleurs sont divisées en touches pures.", "It is also called divisionism: colours are split into pure touches.")),
  [S("A Sunday on La Grande Jatte — 1884", "Art Institute of Chicago", "https://www.artic.edu/artworks/27992"), BRIT("Georges Seurat", "biography/Georges-Seurat")],
  tags=["xixe", "néo-impressionnisme", "peinture"]),
],
"history": [
 card("his-032", "history", ("Christophe Colomb, 1492", "Christopher Columbus, 1492"),
  ("Navigateur génois, Christophe Colomb veut atteindre l'Asie en traversant l'Atlantique vers l'ouest. Financé par Isabelle de Castille et Ferdinand d'Aragon, il quitte Palos le 3 août 1492 avec trois navires, la Niña, la Pinta et la Santa María. Le 12 octobre, il aborde une île des Bahamas que ses habitants, les Taïnos, appellent Guanahani et qu'il baptise San Salvador. Au fil de quatre voyages, il explore les Antilles et les côtes de l'Amérique centrale, mais meurt à Valladolid en 1506 convaincu d'avoir atteint les Indes. Le continent prendra le nom d'un autre navigateur, Amerigo Vespucci.",
   "A Genoese navigator, Christopher Columbus wanted to reach Asia by crossing the Atlantic westward. Funded by Isabella of Castile and Ferdinand of Aragon, he left Palos on 3 August 1492 with three ships, the Niña, the Pinta and the Santa María. On 12 October he landed on an island in the Bahamas that its inhabitants, the Taíno, called Guanahani and that he named San Salvador. Over four voyages he explored the Caribbean and the coasts of Central America, but died in Valladolid in 1506 convinced he had reached the Indies. The continent would take the name of another navigator, Amerigo Vespucci."),
  ("Il cherchait l'Asie ; il trouva un monde qu'il ne reconnut pas.", "He was looking for Asia; he found a world he did not recognise."),
  quiz(("Lequel de ces navires ne faisait pas partie du premier voyage ?", "Which of these ships was not part of the first voyage?"),
       [("La Niña", "The Niña"), ("La Pinta", "The Pinta"), ("La Santa María", "The Santa María"), ("La Victoria", "The Victoria")],
       3, ("La Victoria est le navire de l'expédition de Magellan qui boucla le premier tour du monde.", "The Victoria was the ship of Magellan's expedition that completed the first circumnavigation.")),
  [BRIT("Christopher Columbus", "biography/Christopher-Columbus")],
  tags=["grandes découvertes", "espagne", "amériques"]),
],
"politics": [
 card("pol-032", "politics", ("Le vote des femmes en France (1944)", "Women's suffrage in France (1944)"),
  ("La France proclame le suffrage « universel » masculin dès 1848, mais les femmes en restent exclues près d'un siècle. Entre les deux guerres, la Chambre des députés vote plusieurs fois en faveur du vote des femmes, mais le Sénat bloque à chaque fois. C'est finalement une ordonnance du 21 avril 1944, prise à Alger par le Comité français de libération nationale du général de Gaulle, qui accorde aux femmes le droit de vote et d'éligibilité. Elles votent pour la première fois aux municipales du 29 avril 1945. La Nouvelle-Zélande l'avait fait dès 1893 ; la Suisse attendra 1971 au niveau fédéral.",
   "France proclaimed “universal” male suffrage as early as 1848, but women remained excluded for nearly a century. Between the wars, the Chamber of Deputies voted several times in favour of women's suffrage, but the Senate blocked it each time. It was finally an ordinance of 21 April 1944, issued in Algiers by General de Gaulle's French Committee of National Liberation, that gave women the right to vote and to stand for election. They voted for the first time in the municipal elections of 29 April 1945. New Zealand had done so as early as 1893; Switzerland would wait until 1971 at federal level."),
  ("Un suffrage dit universel qui oubliait la moitié du pays.", "A so-called universal suffrage that left out half the country."),
  quiz(("Quelle assemblée bloque le vote des femmes entre les deux guerres ?", "Which assembly blocked women's suffrage between the wars?"),
       [("La Chambre des députés", "The Chamber of Deputies"), ("Le Sénat", "The Senate"), ("Le Conseil d'État", "The Council of State"), ("Le Conseil constitutionnel", "The Constitutional Council")],
       1, ("Le Conseil constitutionnel n'existe que depuis 1958.", "The Constitutional Council has only existed since 1958.")),
  [S("Le droit de vote des femmes", "Assemblée nationale", "https://www.assemblee-nationale.fr"), S("Droit de vote des femmes", "vie-publique.fr", "https://www.vie-publique.fr")],
  tags=["suffrage", "femmes", "france"]),
],
"geopolitics": [
 card("geo-032", "geopolitics", ("Le Tyrol du Sud, une autonomie négociée", "South Tyrol, a negotiated autonomy"),
  ("Autrichien pendant des siècles, le Tyrol du Sud, au sud du col du Brenner, est attribué à l'Italie par le traité de Saint-Germain-en-Laye en 1919, malgré sa population majoritairement germanophone. Le fascisme tente de l'italianiser, et en 1939 Hitler et Mussolini proposent aux habitants d'« opter » entre l'émigration vers le Reich et l'assimilation. Après la guerre, l'accord De Gasperi–Gruber de 1946 garantit des droits aux germanophones ; le statut d'autonomie de 1972 donne de larges pouvoirs à la province de Bolzano et organise le partage entre les groupes linguistiques. En 1992, l'Autriche déclare le différend clos devant l'ONU.",
   "Austrian for centuries, South Tyrol, south of the Brenner Pass, was awarded to Italy by the Treaty of Saint-Germain-en-Laye in 1919, despite its mostly German-speaking population. Fascism tried to Italianise it, and in 1939 Hitler and Mussolini offered the inhabitants the “option” of emigrating to the Reich or being assimilated. After the war, the De Gasperi–Gruber Agreement of 1946 guaranteed rights to German speakers; the 1972 autonomy statute gave broad powers to the province of Bolzano and organised power-sharing between the language groups. In 1992 Austria declared the dispute settled before the UN."),
  ("Une frontière contestée, apaisée par l'autonomie.", "A disputed border, calmed by autonomy."),
  quiz(("Quel traité attribue le Tyrol du Sud à l'Italie en 1919 ?", "Which treaty awarded South Tyrol to Italy in 1919?"),
       [("Le traité de Versailles", "The Treaty of Versailles"), ("Le traité de Saint-Germain-en-Laye", "The Treaty of Saint-Germain-en-Laye"), ("Le traité de Trianon", "The Treaty of Trianon"), ("Le traité de Sèvres", "The Treaty of Sèvres")],
       1, ("Saint-Germain règle le sort de l'Autriche, Trianon celui de la Hongrie.", "Saint-Germain settled Austria's fate, Trianon that of Hungary.")),
  [BRIT("Trentino–Alto Adige", "place/Trentino-Alto-Adige"), S("Autonomie", "Provincia autonoma di Bolzano – Alto Adige", "https://www.provincia.bz.it")],
  facts_as_of="2026-12-31", tags=["europe", "minorités", "frontières"]),
],
"philosophy": [
 card("ph-032", "philosophy", ("Bacon et les idoles de l'esprit", "Bacon and the idols of the mind"),
  ("Juriste et homme d'État, Francis Bacon (1561–1626) devient lord chancelier d'Angleterre avant d'être condamné pour corruption en 1621. En 1620, il publie le Novum Organum, qui veut remplacer la logique d'Aristote par une méthode fondée sur l'observation et l'induction. Avant de connaître la nature, il faut purger l'esprit de ses « idoles » : celles de la tribu (les penchants de l'espèce humaine), de la caverne (les préjugés de chacun), de la place publique (les pièges du langage) et du théâtre (les systèmes philosophiques reçus). Bacon est souvent tenu pour l'un des pères de la méthode expérimentale.",
   "A lawyer and statesman, Francis Bacon (1561–1626) became Lord Chancellor of England before being convicted of corruption in 1621. In 1620 he published the Novum Organum, which seeks to replace Aristotle's logic with a method based on observation and induction. Before knowing nature, the mind must be purged of its “idols”: those of the tribe (the leanings of the human species), of the cave (each person's prejudices), of the marketplace (the traps of language) and of the theatre (received philosophical systems). Bacon is often regarded as one of the fathers of the experimental method."),
  ("Pour bien voir le monde, il faut d'abord nettoyer ses lunettes.", "To see the world clearly, first clean your glasses."),
  quiz(("Que désignent les « idoles de la place publique » ?", "What are the “idols of the marketplace”?"),
       [("Les pièges du langage", "The traps of language"), ("Les préjugés de chacun", "Each person's prejudices"), ("Les systèmes philosophiques", "Philosophical systems"), ("Les faux dieux", "False gods")],
       0, ("Les mots mal définis faussent le raisonnement, là où les hommes se parlent.", "Ill-defined words distort reasoning, where people talk to one another.")),
  [SEP("francis-bacon", "Francis Bacon"), BRIT("Francis Bacon", "biography/Francis-Bacon-Viscount-Saint-Alban")],
  tags=["renaissance", "méthode", "angleterre"]),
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
