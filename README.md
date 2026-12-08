# Glossaire IMD

Glossaire et quiz de la formation en interactive media design (Eracom) : le vocabulaire en français avec ses équivalents anglais et allemands, des quiz rédigés par les enseignants et des quiz générés depuis le glossaire.

Site : https://eracom.github.io/glossaire-imd/

## Contenu

| Dossier | Contenu |
|---|---|
| `termes/` | une fiche Markdown par terme (source à éditer) |
| `quiz/` | les quiz rédigés, au format cours-web (bonne réponse cochée `[x]`) |
| `categories.yml` | les matières |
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

Les fiches peuvent s'éditer directement sur github.com (crayon ✎), le site se met à jour tout seul après chaque modification sur `main`.

## Ajouter un quiz

Créer `quiz/<id>.md` :

```markdown
---
id: css-grid-bases
titre: Grid Layout — bases
matiere: web
termes: [css-grid, flexbox, css]
---

**1. Quelle propriété permet de déclarer des colonnes avec CSS Grid ?**

- [ ] `columns`
- [x] `grid-template-columns`

<details>
  <summary>Voir la réponse</summary>
  <p>Explication…</p>
</details>

---
```

Deux options « Vrai. » / « Faux. » font une question vrai/faux ; plusieurs `[x]` une question à réponses multiples.

## Construire en local

```sh
pip install pyyaml
python3 scripts/build.py          # construit dist/
python3 scripts/build.py --check  # vérifie seulement
open dist/index.html              # le site marche aussi ouvert comme fichier
```
