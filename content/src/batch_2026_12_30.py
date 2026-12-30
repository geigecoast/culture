"""New cards, 30 Dec 2026. Appends to content/cards/*.json (skips ids that already exist)."""
import json
from common import *
SEP = lambda slug, title: S(title, "Stanford Encyclopedia of Philosophy", f"https://plato.stanford.edu/entries/{slug}/")
BRIT = lambda title, path: S(title, "Encyclopaedia Britannica", f"https://www.britannica.com/{path}")
GALLICA = S("Éditions anciennes numérisées", "Gallica — BnF", "https://gallica.bnf.fr")

new = {
"music": [
 card("mus-031", "music", ("Stravinsky, Le Sacre du printemps", "Stravinsky, The Rite of Spring"),
  ("Après L'Oiseau de feu (1910) et Petrouchka (1911), Igor Stravinsky (1882–1971) compose pour les Ballets russes de Serge Diaghilev Le Sacre du printemps, sous-titré « Tableaux de la Russie païenne ». La création, le 29 mai 1913 au théâtre des Champs-Élysées, sous la direction de Pierre Monteux et dans une chorégraphie de Vaslav Nijinski, tourne au chahut : sifflets et protestations couvrent l'orchestre. Dès le solo de basson dans l'aigu qui ouvre l'œuvre, puis avec ses rythmes asymétriques et ses accords martelés, le Sacre bouscule tout. Il devient l'une des œuvres fondatrices de la musique du XXe siècle.",
   "After The Firebird (1910) and Petrushka (1911), Igor Stravinsky (1882–1971) composed The Rite of Spring for Serge Diaghilev's Ballets Russes, subtitled “Pictures of Pagan Russia”. The premiere, on 29 May 1913 at the Théâtre des Champs-Élysées, conducted by Pierre Monteux and choreographed by Vaslav Nijinsky, descended into uproar: whistles and protests drowned out the orchestra. From the high bassoon solo that opens the work, then with its asymmetrical rhythms and hammered chords, the Rite overturned everything. It became one of the founding works of 20th-century music."),
  ("Un scandale en 1913, un classique aujourd'hui.", "A scandal in 1913, a classic today."),
  quiz(("Où le Sacre du printemps est-il créé en 1913 ?", "Where was The Rite of Spring premiered in 1913?"),
       [("À l'Opéra Garnier", "At the Opéra Garnier"), ("Au théâtre des Champs-Élysées", "At the Théâtre des Champs-Élysées"), ("Au théâtre Mariinsky", "At the Mariinsky Theatre"), ("Au Bolchoï", "At the Bolshoi")],
       1, ("Le théâtre, avenue Montaigne, venait d'ouvrir en 1913.", "The theatre, on avenue Montaigne, had just opened in 1913.")),
  [BRIT("The Rite of Spring", "topic/The-Rite-of-Spring"), BRIT("Igor Stravinsky", "biography/Igor-Stravinsky")],
  tags=["xxe", "ballet", "russie"]),
],
"politics": [
 card("pol-031", "politics", ("Le référendum sous la Ve République", "The referendum in the Fifth Republic"),
  ("La Constitution de 1958 permet au président de soumettre directement une question au peuple. En 1962, le général de Gaulle fait ainsi adopter, par la voie contestée de l'article 11 plutôt que de l'article 89, l'élection du président au suffrage universel. En 1969, son projet de réforme du Sénat et des régions est rejeté et il démissionne le lendemain. En 2005, les Français rejettent le traité établissant une constitution pour l'Europe ; depuis, aucun référendum national n'a été organisé. Depuis la révision de 2008, un référendum peut aussi être déclenché par un cinquième des parlementaires soutenu par un dixième des électeurs.",
   "The 1958 Constitution allows the President to put a question directly to the people. In 1962 General de Gaulle used it to have the election of the President by universal suffrage adopted, through the contested route of Article 11 rather than Article 89. In 1969 his plan to reform the Senate and the regions was rejected and he resigned the next day. In 2005 the French rejected the treaty establishing a constitution for Europe; no national referendum has been held since. Since the 2008 revision, a referendum can also be triggered by one fifth of parliamentarians backed by one tenth of voters."),
  ("Demander au peuple, c'est aussi risquer sa réponse.", "Asking the people also means risking their answer."),
  quiz(("Quel président démissionne après l'échec d'un référendum ?", "Which President resigned after losing a referendum?"),
       [("Charles de Gaulle, en 1969", "Charles de Gaulle, in 1969"), ("Georges Pompidou, en 1972", "Georges Pompidou, in 1972"), ("François Mitterrand, en 1992", "François Mitterrand, in 1992"), ("Jacques Chirac, en 2005", "Jacques Chirac, in 2005")],
       0, ("Chirac resta en fonction après le « non » de 2005.", "Chirac stayed in office after the 2005 “no”.")),
  [S("Le référendum", "Conseil constitutionnel", "https://www.conseil-constitutionnel.fr"), S("Les référendums sous la Ve République", "vie-publique.fr", "https://www.vie-publique.fr")],
  tags=["ve république", "institutions", "france"]),
],
"geopolitics": [
 card("geo-031", "geopolitics", ("Le Rhin, du fleuve-frontière au fleuve européen", "The Rhine, from border river to European river"),
  ("Né dans les Alpes suisses, le Rhin coule sur plus de 1 200 km jusqu'à la mer du Nord, où son delta abrite Rotterdam, le premier port d'Europe. Il sert de frontière entre la Suisse et l'Allemagne, puis entre la France et l'Allemagne le long de l'Alsace. Dès 1815, le congrès de Vienne crée la Commission centrale pour la navigation du Rhin, considérée comme la plus ancienne organisation internationale encore active ; la convention de Mannheim (1868) y consacre la liberté de navigation, et la Commission siège à Strasbourg depuis 1920. Longtemps enjeu des rivalités franco-allemandes, le Rhin est devenu un axe économique majeur de l'Europe.",
   "Rising in the Swiss Alps, the Rhine flows for more than 1,200 km to the North Sea, where its delta holds Rotterdam, the largest port in Europe. It forms the border between Switzerland and Germany, then between France and Germany along Alsace. As early as 1815, the Congress of Vienna created the Central Commission for the Navigation of the Rhine, considered the oldest international organisation still active; the Mannheim Convention (1868) enshrined freedom of navigation, and the Commission has sat in Strasbourg since 1920. Long a stake in Franco-German rivalry, the Rhine has become a major economic axis of Europe."),
  ("La plus vieille organisation internationale est née pour un fleuve.", "The oldest international organisation was born for a river."),
  quiz(("Où siège la Commission centrale pour la navigation du Rhin ?", "Where does the Central Commission for the Navigation of the Rhine sit?"),
       [("À Bâle", "In Basel"), ("À Strasbourg", "In Strasbourg"), ("À Mannheim", "In Mannheim"), ("À Rotterdam", "In Rotterdam")],
       1, ("Elle siégeait à Mannheim avant 1920.", "It sat in Mannheim before 1920.")),
  [S("Commission centrale pour la navigation du Rhin", "CCNR", "https://www.ccr-zkr.org"), BRIT("Rhine River", "place/Rhine-River")],
  facts_as_of="2026-12-30", tags=["europe", "fleuves", "frontières"]),
],
"books": [
 dict(card("bk-031", "books", ("Bodin, Les Six Livres de la République", "Bodin, The Six Books of the Commonwealth"),
  ("En 1576, quatre ans après la Saint-Barthélemy, le juriste angevin Jean Bodin (vers 1529–1596) publie Les Six Livres de la République. Face aux guerres de Religion qui déchirent la France, il cherche ce qui fait tenir un État et le trouve dans la souveraineté, qu'il définit comme une puissance absolue et perpétuelle. Sa première marque est le pouvoir de donner et de casser la loi ; le souverain reste pourtant soumis aux lois de Dieu et de la nature. Proche des « politiques », qui placent la paix civile au-dessus des querelles religieuses, Bodin pose l'une des pierres de la théorie moderne de l'État.",
   "In 1576, four years after the St Bartholomew's Day massacre, the Angevin jurist Jean Bodin (c. 1529–1596) published The Six Books of the Commonwealth. Faced with the Wars of Religion tearing France apart, he looked for what holds a state together and found it in sovereignty, which he defined as an absolute and perpetual power. Its first mark is the power to make and unmake law; yet the sovereign remains subject to the laws of God and of nature. Close to the “politiques”, who placed civil peace above religious quarrels, Bodin laid one of the foundation stones of the modern theory of the state."),
  ("Pour sortir de la guerre civile, Bodin invente la souveraineté.", "To escape civil war, Bodin invented sovereignty."),
  quiz(("Comment Bodin définit-il la souveraineté ?", "How did Bodin define sovereignty?"),
       [("Le pouvoir du peuple assemblé", "The power of the assembled people"), ("Une puissance absolue et perpétuelle", "An absolute and perpetual power"), ("Un contrat entre le roi et ses sujets", "A contract between king and subjects"), ("La séparation des pouvoirs", "The separation of powers")],
       1, ("La séparation des pouvoirs est l'idée de Montesquieu, deux siècles plus tard.", "The separation of powers is Montesquieu's idea, two centuries later.")),
  [BRIT("Jean Bodin", "biography/Jean-Bodin"), GALLICA],
  tags=["renaissance", "pouvoir", "souveraineté"]),
  book={"author": "Jean Bodin", "year": "1576", "originalTitle": "Les Six Livres de la République",
        "quote": "La souveraineté est la puissance absolue et perpétuelle d'une République.",
        "quoteTranslation": L("La souveraineté est la puissance absolue et perpétuelle d'un État.", "Sovereignty is the absolute and perpetual power of a commonwealth."),
        "quoteSource": "Livre I, chapitre 8"}),
],
"philosophy": [
 card("ph-031", "philosophy", ("Mill, De la liberté", "Mill, On Liberty"),
  ("Élevé par son père James Mill, ami de Jeremy Bentham, John Stuart Mill (1806–1873) apprend le grec à trois ans et traverse à vingt ans une profonde crise intérieure. En 1859, il publie De la liberté, où il pose un principe simple : la seule raison légitime d'exercer un pouvoir sur un individu contre sa volonté est d'empêcher qu'il nuise à autrui. Sur ce qui ne concerne que lui, l'individu est souverain ; la liberté d'opinion doit être défendue même pour les idées fausses. Député de Westminster, il propose en 1867 d'accorder le vote aux femmes, cause qu'il défend dans De l'assujettissement des femmes (1869).",
   "Raised by his father James Mill, a friend of Jeremy Bentham, John Stuart Mill (1806–1873) learned Greek at three and went through a deep inner crisis at twenty. In 1859 he published On Liberty, which sets out a simple principle: the only legitimate reason for exercising power over an individual against his will is to prevent harm to others. Over what concerns only himself, the individual is sovereign; freedom of opinion must be defended even for false ideas. As MP for Westminster, he proposed in 1867 to give women the vote, a cause he defended in The Subjection of Women (1869)."),
  ("Ma liberté s'arrête où commence le tort fait à autrui.", "My freedom ends where harm to others begins."),
  quiz(("Selon Mill, quand peut-on contraindre un individu ?", "According to Mill, when may an individual be coerced?"),
       [("Pour son propre bien", "For his own good"), ("Pour empêcher qu'il nuise à autrui", "To prevent harm to others"), ("Quand la majorité le désapprouve", "When the majority disapproves"), ("Jamais", "Never")],
       1, ("Pour Mill, son propre bien n'est pas une raison suffisante.", "For Mill, one's own good is not a sufficient reason.")),
  [SEP("mill", "John Stuart Mill"), BRIT("John Stuart Mill", "biography/John-Stuart-Mill")],
  tags=["xixe", "libéralisme", "angleterre"]),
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
