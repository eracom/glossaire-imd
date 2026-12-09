# Glossaire IMD

Glossaire et quiz de la formation en interactive media design (Eracom) : le vocabulaire en français avec ses équivalents anglais et allemands, des quiz rédigés par les enseignants et des quiz générés depuis le glossaire.

Site : https://code.eracom-pedagogique.ch/glossaire-imd/

## Construire en local

```sh
pip install pyyaml
python3 scripts/build.py          # construit dist/
python3 scripts/build.py --check  # vérifie seulement
open dist/index.html              # le site marche aussi ouvert comme fichier
```

## Contenu

| Dossier | Contenu |
|---|---|
| `termes/` | une fiche Markdown par terme (source à éditer) |
| `quiz/` | les quiz rédigés, en Markdown (une question par titre `##`, bonne réponse cochée `[x]`) |
| `categories.yml` | les matières |
| `sources.yml` | les ouvrages et sites cités dans les fiches |
| `consignes.yml` | les cartes « consignes » du mode Défi |
| `src/template.html` | le site (HTML, CSS et JavaScript dans un seul fichier) |
| `scripts/build.py` | vérifie les données et construit `dist/` |

## Ajouter ou modifier un terme

Créer ou éditer `termes/<id>.md` :

```markdown
---
id: interlignage
fr: "Interlignage"
en: "Leading"
de: "Zeilenabstand"
categories: [graph, web]
voir-aussi: [gris-typographique, grid-system]
ne-pas-confondre: [interlettrage]
statut: brouillon
statut-en: brouillon
statut-de: brouillon
---
Distance verticale entre deux lignes de texte…

## EN

The vertical distance between two lines of text…

## DE

Der vertikale Abstand zwischen zwei Textzeilen…
```

- `id` = nom du fichier, en minuscules avec tirets ; ne plus le changer une fois publié (les liens et les quiz s'y réfèrent).
- Le texte avant le premier titre est la définition **française** (obligatoire, langue de référence). Les sections `## EN` et `## DE` sont facultatives : s'il en manque une, le site affiche le français avec la mention « pas encore traduit ».
- `statut` (français), `statut-en`, `statut-de` : `brouillon` ou `valide`. Passer à `valide` après relecture, langue par langue.
- Allemand : orthographe suisse (ss, pas de ß).
- `note` (facultatif) : un point à vérifier, affiché sur la fiche.
- « ne pas confondre » est rendu réciproque automatiquement.
- `sources` (facultatif) : les ouvrages qui traitent du terme, avec leur définition citée telle quelle (voir ci-dessous).

## Sources

Les ouvrages sont décrits une fois dans `sources.yml` (clé → `sigle`, `auteurs`, `titre`, `editeur`, `annee`, `url`). Une source sans `titre` s'affiche « à identifier ».

Dans une fiche, chaque source citée renvoie à une clé de `sources.yml`, avec si on l'a la définition de l'ouvrage, mot pour mot, dans sa langue (`citation-fr`, `citation-en` ou `citation-de`) et, si utile, le nom de l'entrée dans l'ouvrage :

```yaml
sources:
  - source: qualite-web
    entree: "Arborescence du site"
    citation-fr: "Organisation apparente des pages du site…"
  - source: portfolio-munn        # traité dans l'ouvrage, sans citation
```

Les citations s'affichent sous la définition, dans la rubrique « Sources » de la fiche ; la page `#sources` liste tous les ouvrages et leurs termes. Notre définition reste rédigée par nous : les citations la complètent, elles ne la remplacent pas.

Les fiches peuvent s'éditer directement sur github.com (crayon ✎) : le site se met à jour tout seul une ou deux minutes après chaque modification sur `main` (suivi dans l'onglet **Actions**). Si la construction échoue, le journal de l'étape « python3 scripts/build.py » indique le fichier en cause.

## Ajouter un quiz

Créer `quiz/<id>.md` :

```markdown
---
id: css-grid-bases
titre: Grid Layout — bases
matiere: web
termes: [css-grid, flexbox, css]
---

## Quelle propriété permet de déclarer des colonnes avec CSS Grid ?

- [ ] `columns`
- [x] `grid-template-columns`

> Explication affichée après la réponse (facultative).

## Le format WebP gère la transparence.

- [x] Vrai
- [ ] Faux
```

- `matiere` : une clé de `categories.yml` (`com`, `graph`, `uiux`, `web`, `av`).
- `termes` : les `id` des fiches concernées ; le quiz apparaît alors dans « Questions liées » sur ces fiches.
- Chaque question commence par `## ` (le site numérote tout seul) ; les réponses sont des cases `- [x]` (juste) ou `- [ ]` (fausse) ; l'explication, facultative, est une ligne qui commence par `>`. Pas de séparateur `---` ni de HTML.
- Deux options « Vrai » / « Faux » font une question vrai/faux ; plusieurs `[x]` une question à réponses multiples. Pour garder des cases à cocher quand une seule réponse est juste (sans trahir qu'il n'y en a qu'une), ajouter la ligne `(plusieurs réponses)` sous la question. Chaque question doit avoir au moins une bonne réponse cochée.

## Modifier les consignes du mode Défi

La page **Défi** (`#defi`) tire une carte concept (un terme du glossaire) et une carte consigne, d'après la méthode de R. Adragna (2016), citée en tête de `consignes.yml`. Chaque consigne :

```yaml
  - id: dessin                  # unique
    strategie: double-codage    # une clé de « strategies » (en tête du fichier)
    fr: "Dessine ce concept : un croquis, un schéma ou un pictogramme."
    en: "Draw this concept: a sketch, a diagram or a pictogram."
    de: "Zeichne diesen Begriff: eine Skizze, ein Schema oder ein Piktogramm."
    statut: brouillon
  - id: difference
    strategie: comparaison
    concepts: 2                 # deux concepts tirés : le texte contient {1} et {2}
    fr: "Explique pourquoi {1} est différent de {2}."
  - id: code
    strategie: double-codage
    matieres: [web]             # facultatif : consigne réservée aux termes de ces matières
    fr: "Écris ou esquisse quelques lignes de code…"
```

Pour une comparaison, le second concept est pris d'abord dans « ne pas confondre » ou « voir aussi » du premier, sinon dans la même matière. Les cartes notées « à revoir » restent dans le navigateur de l'élève.

## Fichiers publiés

En plus du site, la construction publie :

| Adresse | Contenu |
|---|---|
| [`glossaire.json`](https://code.eracom-pedagogique.ch/glossaire-imd/glossaire.json) | toutes les fiches (FR/EN/DE) |
| [`quiz.json`](https://code.eracom-pedagogique.ch/glossaire-imd/quiz.json) | tous les quiz rédigés |
| `exports/<id-du-quiz>.gift.txt` | chaque quiz rédigé au format GIFT, à importer dans Moodle (Banque de questions › Importer) |

Pour une sélection de questions (rédigées ou automatiques) en GIFT ou Kahoot, utiliser la page **Composer** du site.

Pour réviser les fiches dans Anki, le lien **Télécharger pour Anki** de la liste des termes produit un fichier texte tabulé (UTF-8) : une carte par terme affiché (matière, recherche et langue en cours), recto le terme, verso la définition, avec la matière en étiquette. Dans Anki : Fichier › Importer, type de note « Basique ».


