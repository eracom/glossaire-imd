---
id: css-grid-bases
titre: Grid Layout — bases
matiere: web
termes: [css-grid, flexbox, css]
niveau: 1
source: https://cours-web.ch/css-grid/quiz.html
# Q8 : test écrit « Développement d'interfaces 2 » du 7 juin 2024, sans corrigé (réponse déduite ; schéma décrit en mots).
---

## Quelle propriété permet de déclarer des colonnes avec CSS Grid ?

- [ ] `columns`
- [ ] `grid`
- [ ] `grid-columns`
- [x] `grid-template-columns`

> `grid-template-columns`. `columns` sert à la mise en page multicolonne (comme un journal), et `grid-columns` n'existe pas.

## Comment déclarer deux colonnes ?

- [ ] `2cols`
- [x] `1fr 1fr`
- [ ] `2x`
- [ ] `1fr / 1fr`

> `grid-template-columns: 1fr 1fr` : une valeur par colonne. La barre oblique sert à séparer lignes et colonnes dans d'autres propriétés, comme `grid-template`.

## Que désigne l’unité `fr` dans Grid Layout ?

- [ ] frequency
- [ ] french (français)
- [x] fraction de l’espace disponible
- [ ] framerate

> Une fraction de l'espace disponible : `1fr 2fr` donne un tiers et deux tiers de la place restante.

## Grid Layout est présent depuis la création du CSS.

- [ ] Vrai.
- [x] Faux.

> Faux. Le CSS a été créé en 1996, et le module Grid Layout est utilisable depuis 2017.

## Grid Layout rend Flexbox inutile.

- [ ] Vrai.
- [x] Faux.

> Faux. Flexbox et Grid ont des usages différents, l'un ne remplace pas l'autre.

## Grid Layout permet de faire des mises en page sur deux axes.

- [x] Vrai.
- [ ] Faux.

> Vrai. C'est la principale différence avec Flexbox, qui fonctionne sur un seul axe.

## Si on ne déclare pas le nombre de colonnes, leur nombre sera de 12 par défaut.

- [ ] Vrai.
- [x] Faux.

> Faux. Si on ne déclare pas leur nombre, la grille comportera une seule colonne.

## Un élément est placé dans la première colonne d'une grille. Quelle propriété le déplace dans la troisième colonne ?

- [ ] `grid-column-end: 3`
- [ ] `grid-row-start: 3`
- [x] `grid-column-start: 3`
- [ ] `grid-row-end: 3`

> `grid-column-start: 3` fait commencer l'élément à la 3e ligne de grille verticale, donc dans la 3e colonne. `grid-column-end: 3` le ferait finir avant la 3e colonne, et les propriétés `grid-row` agissent sur les rangées.
