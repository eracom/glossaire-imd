---
id: css-flexbox
titre: Flexbox — bases
matiere: web
termes: [flexbox, css, css-grid]
niveau: 1
source: "Test écrit « Développement d'interfaces 2 », 7 juin 2024"
# Le test d'origine n'a pas de corrigé : toutes les bonnes réponses sont déduites (à relire).
# Q3 (réponse à écrire) est transformée en QCM.
# Q7 ajoutée par Manuel le 2026-12-08, bonne réponse donnée par lui.
# À vérifier : Q6, « display:flex obligatoire sur le conteneur » comptée vraie.
---

## Comment initialiser Flexbox ?

- [ ] `position: flex`
- [ ] `flexbox: auto`
- [x] `display: flex`
- [ ] `display: flexbox`

> `display: flex` sur le conteneur : ses enfants directs deviennent des éléments flex.

## Quelles valeurs la propriété `justify-content` peut-elle prendre ?

- [x] `space-evenly`
- [ ] `space-everywhere`
- [x] `space-between`
- [x] `space-around`

> `space-between`, `space-around` et `space-evenly` répartissent l'espace libre de trois façons différentes. `space-everywhere` n'existe pas.

## Quelle est la valeur par défaut de `justify-content` dans une Flexbox ?

- [x] `flex-start`
- [ ] `center`
- [ ] `space-between`
- [ ] `stretch`

> Les éléments se placent au début de l'axe principal (à gauche, en ligne). La valeur initiale s'écrit `normal`, qui se comporte comme `flex-start` dans une Flexbox.

## Quelle est la valeur par défaut de `align-items` dans une Flexbox ?

- [ ] `flex-start`
- [ ] `flex-end`
- [ ] `center`
- [x] `stretch`

> Par défaut, les éléments s'étirent sur toute la hauteur du conteneur (s'ils n'ont pas de hauteur fixée). La valeur initiale s'écrit `normal`, qui se comporte comme `stretch`.

## Que se passe-t-il si on applique `flex: 1` sur les éléments enfants d'une Flexbox ?

- [x] Ils sont de largeur égale.
- [ ] Leur taille devient minuscule.
- [x] Ils occupent toute la largeur disponible.
- [ ] Ils recouvrent les autres éléments de la page.

> `flex: 1` donne à chaque enfant une part égale de l'espace : ensemble, ils remplissent toute la largeur du conteneur.

## Quelles affirmations concernant Flexbox sont vraies ?

- [x] La mise en page Flexbox s'applique sur les éléments enfants du conteneur.
- [ ] Il est déconseillé d'utiliser Flexbox plusieurs fois sur une même page web.
- [x] Il est obligatoire de déclarer `display: flex` sur l'élément conteneur.
- [x] L'ordre d'affichage des éléments flex peut être modifié en CSS avec `order`.

> On déclare `display: flex` sur le conteneur et cela agit sur ses enfants directs. On peut l'utiliser autant de fois qu'on veut (une barre de navigation, une rangée de cartes…), et `order` change l'ordre d'affichage sans toucher au HTML.

## Lequel de ces modules CSS est important pour la mise en page ?

- [x] CSS Flexbox
- [ ] CSS Transitions
- [ ] CSS Variables
- [ ] CSS Animations

> Flexbox sert à disposer des éléments sur une ligne ou une colonne, comme Grid Layout sur deux axes. Les transitions et les animations gèrent le mouvement, et les variables (propriétés personnalisées) stockent des valeurs réutilisables, comme une couleur.
