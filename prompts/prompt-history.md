# Prompt History

MS:

Idées en vrac:

* Un site de "termes de vocabulaire de la formation IMD". Il existe déjà un padlet: https://padlet.com/eracom/imd_glossary - mais un site dédié serait super.
* Un site qui répertorie des questions et réponses autour de matières tels que Frontend dev, design numérique, production audiovisuelle... Des questions dans un format ouvert qui peuvent être importées / exportées vers d'autres outils. Un site utilitaire pour enseignants et apprenants.

Claude: 

Ces deux idées gagneraient à être **un seul projet avec deux faces**. Il s'agit dans les deux cas de contenu structuré, rédigé par des enseignants, classé par matière, et qu'on veut consulter, chercher, imprimer et exporter. Si les définitions et les questions vivent dans le même dépôt, elles peuvent se citer : une question sur flexbox renvoie à la définition, et la fiche d'un terme affiche « 3 questions liées ».

1) Le glossaire IMD

- Pour chaque terme : définition courte et définition longue, équivalents EN/DE (utile en Suisse, et le vocabulaire du métier est souvent anglais), exemple ou illustration, « à ne pas confondre avec », termes liés, matière et année de formation.
- Une recherche instantanée et une page par terme, avec une URL partageable à coller dans un cours ou un Moodle.
- Un **lexique imprimable** en PDF par matière ou par année, dans l'esprit de vos autres outils.
- Un « terme du jour » ou des flashcards générées automatiquement depuis le glossaire.

2) La banque de questions

- Pour chaque question : type (ouverte, QCM, vrai/faux, réponse courte, code à compléter), réponse modèle, critères d'évaluation pour les questions ouvertes, niveau, matière, tags, auteur et licence.
- Trois usages :
  - **réviser** : mode flashcards ou quiz, côté apprenant ;
  - **composer** : un enseignant coche des questions et obtient une fiche d'exercices ou un examen en PDF, avec ou sans corrigé ;
  - **exporter** : GIFT pour Moodle (le format le plus simple et le plus répandu), Moodle XML, CSV pour Anki, Quizlet ou Kahoot, et éventuellement QTI, le standard d'échange entre plateformes.
- L'import dans l'autre sens (GIFT, CSV) permet d'alimenter la banque avec ce que les collègues ont déjà.
- Une licence CC BY-SA affichée rendrait le partage avec d'autres écoles naturel, et ce serait un vrai argument du projet.

Architecture possible

Le contenu serait stocké en fichiers Markdown ou YAML dans un dépôt GitHub, et un générateur de site statique (Eleventy ou Astro) produirait le site, avec Pagefind pour la recherche. Il n'y aurait ni base de données ni serveur, et un historique complet des modifications. Le point délicat, c'est la contribution : les collègues ne feront pas de pull requests. Il faudrait donc une interface d'édition par-dessus, Pages CMS ou Decap CMS, qui éditent directement les fichiers du dépôt. Si vous préférez rester dans un terrain connu, WordPress avec des types de contenu ACF ferait aussi l'affaire, mais l'export vers GIFT, Anki ou Moodle demanderait plus de travail.