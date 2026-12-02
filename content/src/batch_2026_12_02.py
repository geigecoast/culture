"""New cards, 2 Dec 2026. Appends to content/cards/*.json (skips ids that already exist)."""
import json
from common import *
BRIT = lambda title, path: S(title, "Encyclopaedia Britannica", f"https://www.britannica.com/{path}")

new = {
"art": [
 card("art-011", "art", ("Poussin et le classicisme", "Poussin and Classicism"),
  ("Né en 1594 aux Andelys, en Normandie, Nicolas Poussin s'installe à Rome en 1624 et y passe presque toute sa carrière ; appelé à Paris par Louis XIII et Richelieu en 1640, il regagne Rome dès 1642 et y meurt en 1665. Sujets antiques, bibliques ou mythologiques, compositions méditées, dessin rigoureux : sa peinture s'adresse à la raison autant qu'aux yeux. L'Académie royale de peinture fera de lui le modèle du classicisme français, et Les Bergers d'Arcadie, au Louvre, en demeurent l'emblème.",
   "Born in 1594 at Les Andelys in Normandy, Nicolas Poussin settled in Rome in 1624 and spent almost his whole career there; summoned to Paris by Louis XIII and Richelieu in 1640, he returned to Rome as early as 1642 and died there in 1665. Ancient, biblical or mythological subjects, carefully pondered compositions, rigorous drawing: his painting speaks to reason as much as to the eye. The Royal Academy of Painting made him the model of French Classicism, and The Arcadian Shepherds, in the Louvre, remains its emblem."),
  ("Le plus français des peintres a vécu à Rome.", "The most French of painters lived in Rome."),
  quiz(("Dans quelle ville Poussin a-t-il passé l'essentiel de sa carrière ?", "In which city did Poussin spend most of his career?"),
       [("Paris", "Paris"), ("Rome", "Rome"), ("Venise", "Venice"), ("Anvers", "Antwerp")],
       1, ("Son séjour parisien, de 1640 à 1642, fut bref.", "His stay in Paris, from 1640 to 1642, was brief.")),
  [BRIT("Nicolas Poussin", "biography/Nicolas-Poussin"), S("Les Bergers d'Arcadie", "Musée du Louvre", "https://www.louvre.fr")],
  tags=["grand siècle", "peinture", "classicisme"]),
],
"geopolitics": [
 card("geo-010", "geopolitics", ("Le canal de Panama", "The Panama Canal"),
  ("Long d'environ 80 km, le canal de Panama relie l'Atlantique, par la mer des Caraïbes, au Pacifique. Après l'échec de la compagnie française de Ferdinand de Lesseps dans les années 1880, les États-Unis l'achèvent et l'ouvrent en 1914 ; les traités Torrijos-Carter de 1977 en transfèrent le contrôle au Panama le 31 décembre 1999. Ses écluses hissent les navires jusqu'au lac Gatún, un réservoir d'eau douce : les sécheresses peuvent donc y restreindre le trafic, ce qui rappelle la fragilité de ce raccourci du commerce mondial.",
   "Some 80 km long, the Panama Canal links the Atlantic, through the Caribbean Sea, to the Pacific. After the failure of Ferdinand de Lesseps's French company in the 1880s, the United States completed it and opened it in 1914; the Torrijos–Carter Treaties of 1977 transferred control to Panama on 31 December 1999. Its locks lift ships up to Gatún Lake, a freshwater reservoir: droughts can therefore restrict traffic, a reminder of how fragile this shortcut of world trade is."),
  ("Un raccourci entre deux océans, rendu au Panama en 1999.", "A shortcut between two oceans, handed to Panama in 1999."),
  quiz(("Qui a dirigé la tentative française de percement dans les années 1880 ?", "Who led the French attempt to dig the canal in the 1880s?"),
       [("Jules Ferry", "Jules Ferry"), ("Ferdinand de Lesseps", "Ferdinand de Lesseps"), ("Le baron Haussmann", "Baron Haussmann"), ("Napoléon III", "Napoleon III")],
       1, ("Lesseps avait auparavant mené à bien le canal de Suez, ouvert en 1869.", "Lesseps had earlier completed the Suez Canal, opened in 1869.")),
  [S("Panama Canal Authority", "Autoridad del Canal de Panamá", "https://pancanal.com"), BRIT("Panama Canal", "topic/Panama-Canal")],
  facts_as_of="2026-12-02", tags=["amériques", "commerce", "détroits"]),
],
"history": [
 card("his-011", "history", ("La chute de Constantinople (1453)", "The Fall of Constantinople (1453)"),
  ("Le 29 mai 1453, après un siège de près de deux mois, le sultan ottoman Mehmed II s'empare de Constantinople. Le dernier empereur byzantin, Constantin XI Paléologue, meurt dans les combats : l'Empire romain d'Orient, héritier de Rome depuis plus de mille ans, disparaît. La ville devient la capitale ottomane, et Sainte-Sophie est transformée en mosquée ; la date sert souvent de borne entre le Moyen Âge et les Temps modernes.",
   "On 29 May 1453, after a siege of nearly two months, the Ottoman sultan Mehmed II took Constantinople. The last Byzantine emperor, Constantine XI Palaiologos, died in the fighting: the Eastern Roman Empire, heir to Rome for over a thousand years, came to an end. The city became the Ottoman capital, and Hagia Sophia was turned into a mosque; the date is often used as the boundary between the Middle Ages and the early modern era."),
  ("La fin de Byzance, et pour beaucoup la fin du Moyen Âge.", "The end of Byzantium, and for many the end of the Middle Ages."),
  quiz(("Quel sultan s'empare de Constantinople en 1453 ?", "Which sultan took Constantinople in 1453?"),
       [("Soliman le Magnifique", "Suleiman the Magnificent"), ("Mehmed II", "Mehmed II"), ("Sélim Ier", "Selim I"), ("Osman Ier", "Osman I")],
       1, ("Mehmed II y gagna le surnom de « Conquérant ».", "Mehmed II earned the name “the Conqueror”.")),
  [BRIT("Fall of Constantinople", "event/Fall-of-Constantinople-1453")],
  tags=["moyen âge", "byzance", "empire ottoman"]),
],
"music": [
 card("mus-011", "music", ("Lully, la musique du Roi-Soleil", "Lully, the Sun King's composer"),
  ("Né à Florence en 1632, Jean-Baptiste Lully arrive en France adolescent et devient en 1661 surintendant de la musique de la chambre de Louis XIV. Après les comédies-ballets écrites avec Molière, dont Le Bourgeois gentilhomme (1670), il obtient le privilège de l'Académie royale de musique et invente avec le librettiste Quinault la tragédie en musique, l'opéra à la française. Il meurt en 1687 de la gangrène, après s'être frappé le pied avec le bâton qui lui servait à battre la mesure.",
   "Born in Florence in 1632, Jean-Baptiste Lully came to France as a youth and in 1661 became superintendent of the music of Louis XIV's chamber. After the comédies-ballets written with Molière, including The Bourgeois Gentleman (1670), he secured the privilege of the Royal Academy of Music and, with the librettist Quinault, invented the tragédie en musique, opera in the French manner. He died in 1687 of gangrene, after striking his foot with the staff he used to beat time."),
  ("Un Florentin a donné à la France son opéra.", "A Florentine gave France its own opera."),
  quiz(("Quel genre Lully crée-t-il avec Quinault ?", "Which genre did Lully create with Quinault?"),
       [("L'opéra bouffe", "Opera buffa"), ("La tragédie en musique", "The tragédie en musique"), ("L'opéra-comique", "Opéra-comique"), ("L'oratorio", "The oratorio")],
       1, ("Cadmus et Hermione (1673) en est le premier exemple.", "Cadmus et Hermione (1673) is the first example.")),
  [BRIT("Jean-Baptiste Lully", "biography/Jean-Baptiste-Lully"), S("Centre de musique baroque de Versailles", "CMBV", "https://cmbv.fr")],
  tags=["grand siècle", "opéra", "versailles"]),
],
"politics": [
 card("pol-010", "politics", ("Le modèle de Westminster", "The Westminster model"),
  ("Né au Royaume-Uni, le régime parlementaire de Westminster repose sur un principe simple : le gouvernement est issu de la majorité de la Chambre des communes et responsable devant elle, tandis que le souverain règne sans gouverner. Le Premier ministre, chef du parti majoritaire, dispose ainsi de leviers puissants, sans constitution écrite codifiée en un texte unique. Ses partisans louent la stabilité et la clarté des responsabilités, que le Canada, l'Australie ou l'Inde ont reprises ; ses critiques y voient, selon le mot de Lord Hailsham, une « dictature élective ».",
   "Born in the United Kingdom, the Westminster parliamentary system rests on a simple principle: the government is drawn from the majority in the House of Commons and answerable to it, while the sovereign reigns but does not govern. The Prime Minister, as leader of the majority party, thus holds powerful levers, with no constitution codified in a single document. Its supporters praise its stability and clear lines of accountability, adopted by Canada, Australia and India; its critics see in it, in Lord Hailsham's phrase, an “elective dictatorship”."),
  ("Le pouvoir procède d'une majorité aux Communes.", "Power flows from a majority in the Commons."),
  quiz(("Devant quelle chambre le gouvernement britannique est-il responsable ?", "To which chamber is the British government answerable?"),
       [("La Chambre des lords", "The House of Lords"), ("La Chambre des communes", "The House of Commons"), ("La Cour suprême", "The Supreme Court"), ("Le Conseil privé", "The Privy Council")],
       1, ("Les Lords, non élus, peuvent retarder la plupart des lois, non les bloquer durablement.", "The unelected Lords can delay most bills but not block them for good.")),
  [S("How Parliament works", "UK Parliament", "https://www.parliament.uk"), BRIT("Parliament", "topic/Parliament-British-government")],
  tags=["royaume-uni", "institutions", "débat"]),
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
