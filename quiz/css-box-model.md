---
id: css-box-model
titre: Box model — bases
matiere: web
termes: [css]
niveau: 1
source: "Test écrit « Développement d'interfaces 2 », 7 juin 2024"
# Le test d'origine n'a pas de corrigé : toutes les bonnes réponses sont déduites (à relire).
# Q1 (schéma à annoter), Q3 et Q4 (réponses à écrire) sont transformées en QCM, leurres ajoutés.
# Q10 ajoutée par Manuel le 2026-12-08, bonne réponse donnée par lui.
---

## Quelles sont les trois zones qui encadrent le contenu d'une boîte, de l'intérieur vers l'extérieur ?

- [x] padding, border, margin
- [ ] margin, border, padding
- [ ] border, padding, margin
- [ ] padding, margin, border

> Autour du contenu : le `padding` (marge intérieure), puis la `border` (bordure), puis la `margin` (marge extérieure, qui sépare la boîte des autres).

## Avec `margin: 10px auto`, quelle marge sera appliquée en bas ?

- [x] 10px
- [ ] 20px
- [ ] zéro, car non définie
- [ ] automatique (selon l'espace disponible)

> Avec deux valeurs, la première vaut pour le haut et le bas, la seconde pour la gauche et la droite. Le bas reçoit donc 10px ; `auto` à gauche et à droite centre l'élément.

## Avec `margin: 48px 10px 24px 12px`, quelle marge est appliquée en haut ?

- [x] 48px
- [ ] 10px
- [ ] 24px
- [ ] 12px

> Avec quatre valeurs, l'ordre suit les aiguilles d'une montre en partant du haut : haut, droite, bas, gauche. Le haut reçoit 48px.

## Avec `margin: 48px 10px 24px 12px`, quelle marge est appliquée à gauche ?

- [ ] 48px
- [ ] 10px
- [ ] 24px
- [x] 12px

> Haut, droite, bas, gauche : la quatrième valeur, 12px, est la marge de gauche.

## Un élément a `width: 500px; padding: 0 10px; border: 1px solid black;`. Quelle est sa largeur à l'écran ?

- [ ] 500px
- [ ] 510px
- [ ] 520px
- [x] 522px

> Par défaut (`box-sizing: content-box`), `width` ne compte que le contenu : 500px + 2 × 10px de padding + 2 × 1px de bordure = 522px.

## Même élément (`width: 500px; padding: 0 10px; border: 1px solid black;`) avec `box-sizing: border-box`. Quelle est sa largeur ?

- [x] 500px
- [ ] 478px
- [ ] 520px
- [ ] 522px

> En `border-box`, `width` inclut le padding et la bordure : l'élément mesure 500px, et c'est le contenu qui rétrécit à 478px.

## Quelles affirmations sur `box-sizing` sont vraies ?

- [x] Le box-sizing définit comment la largeur d'un élément est calculée.
- [x] Il est possible d'appliquer le mode border-box sur toute la page web.
- [x] Le mode box-sizing par défaut se nomme content-box.
- [ ] Le box-sizing n'a pas d'effet sur les appareils mobiles.

> Beaucoup de feuilles de style commencent par `* { box-sizing: border-box; }` pour l'appliquer partout. La valeur par défaut est `content-box`, et le calcul est le même sur tous les écrans.

## Un `<h1>` avec `margin: 30px` est suivi d'un `<p>` avec `margin: 20px`. Quel est l'espacement vertical entre les deux ?

- [ ] 20px
- [x] 30px
- [ ] 50px
- [ ] 25px

> Les marges verticales voisines fusionnent : seule la plus grande est gardée, soit 30px (et non 30 + 20), quel que soit l'élément qui la porte. Cette fusion n'a lieu que dans le flux normal : entre les enfants d'un conteneur flex ou grid, les marges s'additionnent.

## Quelles affirmations sur la question précédente (h1 à 30px, p à 20px) sont vraies ?
(plusieurs réponses)

- [x] C'est un cas de figure où se produit la fusion des marges.
- [ ] Ce principe s'applique sur l'axe horizontal et vertical.
- [ ] Le résultat est différent si on applique box-sizing: border-box.
- [ ] Le même principe s'applique avec les valeurs border et padding.

> La fusion des marges (margin collapsing) ne concerne que les marges verticales, et seulement les marges : ni le padding ni la bordure ne fusionnent, et `box-sizing` n'y change rien.

## Quelle propriété définit la marge intérieure ?

- [ ] `margin`
- [x] `padding`
- [ ] `interior-margin`
- [ ] `border`

> `padding` est l'espace entre le contenu et la bordure. `margin` est la marge extérieure, au-delà de la bordure, et `interior-margin` n'existe pas.
