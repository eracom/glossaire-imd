# Glossaire IMD — notes pour Claude Code

Site pédagogique de l'Eracom (formation interactive media design) : glossaire FR/EN/DE + quiz. Public : enseignants et apprenants. Tout le contenu et l'interface sont en français.

## Architecture
- Site statique sans framework : `src/template.html` contient tout le HTML, le CSS et le JavaScript. `scripts/build.py` y injecte les données (`__DATA__`, `__QUIZ__`) et écrit `dist/index.html`.
- Sources de contenu : `termes/*.md` (front matter YAML + définition française, puis sections facultatives `## EN` et `## DE` ; statut par langue : `statut`, `statut-en`, `statut-de`), `quiz/*.md` (format cours-web, bonne réponse `[x]`, explication dans `<details>`), `categories.yml`.
- Publication : GitHub Actions (`.github/workflows/pages.yml`) → GitHub Pages, à chaque push sur `main`. Les PR ne font que la vérification.
- Navigation par hash : `#<id-terme>` fiche, `#quiz`, `#quiz-<id>` (quiz rédigé), `#quiz-glossaire[-<matière>]` (généré), `#test-<id-terme>`, `#composer`.
- Les questions « automatiques » sont générées dans le navigateur à partir des fiches (définition → terme, terme → définition, équivalent anglais), de façon déterministe (graine = id du terme). Les leurres viennent d'abord de `ne-pas-confondre`.

## Commandes
- `python3 scripts/build.py` construit ; `--check` vérifie seulement. Toujours lancer après une modification de données ou du gabarit.
- Pour vérifier l'affichage : ouvrir `dist/index.html` (fonctionne en `file://`).

## Conventions
- Un terme = un fichier, `id` identique au nom du fichier, jamais renommé après publication (liens partagés, quiz).
- `statut: brouillon` tant qu'un enseignant n'a pas relu ; ne jamais passer une fiche à `valide` sans qu'on le demande.
- Définitions : 2 à 4 phrases, pour des apprenants ; pas de copier-coller de sources externes. Le français fait référence : quand on le modifie, signaler (ou mettre à jour) les sections EN/DE et repasser leur statut à `brouillon`.
- Allemand en orthographe suisse (ss, jamais ß). Le sélecteur FR/EN/DE du site change le nom des entrées, la définition et la langue des quiz automatiques ; l'interface reste en français.
- Garder le site sans dépendance externe à l'exécution (sauf Google Fonts) et lisible en mode clair et sombre.
- Messages de commit en français. Ne pas ajouter de ligne Co-Authored-By aux commits.
