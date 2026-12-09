# Glossaire IMD — notes pour Claude Code

Site pédagogique de l'Eracom (formation interactive media design) : glossaire FR/EN/DE + quiz. Public : enseignants et apprenants. L'interface et les quiz rédigés sont en français ; les fiches sont en français (référence) avec traductions anglaise et allemande.

Site publié : https://code.eracom-pedagogique.ch/glossaire-imd/ (dépôt : eracom/glossaire-imd).

## Architecture
- Site statique sans framework : `src/template.html` contient tout le HTML, le CSS et le JavaScript. `scripts/build.py` y injecte les données (`__DATA__`, `__QUIZ__`) et écrit `dist/index.html`.
- Sources de contenu : `termes/*.md` (front matter YAML + définition française, puis sections facultatives `## EN` et `## DE` ; statut par langue : `statut`, `statut-en`, `statut-de`), `quiz/*.md` (Markdown : question en titre `##`, réponses `- [x]` / `- [ ]`, explication facultative en citation `>`, `(plusieurs réponses)` pour forcer les cases à cocher), `categories.yml`, `sources.yml` (ouvrages cités ; les fiches y renvoient par leur champ `sources`, avec citations mot pour mot `citation-fr/en/de`), `consignes.yml` (cartes « consignes » du mode Défi, FR/EN/DE, avec la source de la méthode).
- Publication : GitHub Actions (`.github/workflows/pages.yml`) → GitHub Pages (domaine personnalisé ci-dessus), à chaque push sur `main`. Les PR ne font que la vérification. Sont publiés : `index.html`, `glossaire.json`, `quiz.json`, `exports/*.gift.txt`.
- Le site est servi dans un sous-dossier (`/glossaire-imd/`) : n'utiliser que des chemins relatifs, jamais de lien commençant par `/`.
- Navigation par hash : `#<id-terme>` fiche, `#quiz`, `#quiz-<id>` (quiz rédigé), `#quiz-glossaire[-<matière>]` (généré), `#test-<id-terme>`, `#defi`, `#defi-<id-terme>`, `#composer`, `#sources` (ces ancres sont interdites comme id de terme).
- Mode Défi (d'après Adragna, 2016) : tirage d'une carte concept (un terme) × une carte consigne de `consignes.yml`, sans corrigé automatique ; on retourne la carte pour voir la définition et on note « à revoir » (gardé dans `localStorage`). Une consigne à `concepts: 2` contient `{1}` et `{2}` ; le 2e concept vient d'abord de `ne-pas-confondre`/`voir-aussi`.
- Exports : page Composer (questions → GIFT pour Moodle, Kahoot) ; lien « Télécharger pour Anki » de la liste des termes (fiches affichées → texte tabulé avec en-têtes `#separator:tab`, `#html:false`, `#tags column:3`).
- Les questions « automatiques » sont générées dans le navigateur à partir des fiches dans la langue choisie (définition → terme, terme → définition, traduction : FR→EN, EN→FR, DE→FR), de façon déterministe (graine = id du terme). Les leurres viennent d'abord de `ne-pas-confondre`.

## Commandes
- `pip install pyyaml` (seule dépendance).
- `python3 scripts/build.py` construit ; `--check` vérifie seulement. Toujours lancer après une modification de données ou du gabarit, et corriger toute « ERREUR » avant de committer (elle ferait échouer la publication).
- Pour vérifier l'affichage : ouvrir `dist/index.html` (fonctionne en `file://`).

## Conventions
- Un terme = un fichier, `id` identique au nom du fichier, jamais renommé après publication (liens partagés, quiz).
- `statut: brouillon` tant qu'un enseignant n'a pas relu ; ne jamais passer une fiche à `valide` sans qu'on le demande.
- Définitions : 2 à 4 phrases, pour des apprenants ; pas de copier-coller de sources externes (les extraits d'ouvrages vont dans `sources`, en citation attribuée, jamais dans la définition). Le français fait référence : quand on le modifie, signaler (ou mettre à jour) les sections EN/DE et repasser leur statut à `brouillon`.
- Allemand en orthographe suisse (ss, jamais ß). Le sélecteur FR/EN/DE du site change le nom des entrées, la définition et la langue des quiz automatiques ; l'interface reste en français.
- Garder le site sans dépendance externe à l'exécution (sauf Google Fonts) et lisible en mode clair et sombre.
- Messages de commit en français. Ne pas ajouter de ligne Co-Authored-By aux commits.
