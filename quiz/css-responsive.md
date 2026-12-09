---
id: css-responsive
titre: Media queries et mise en page
matiere: web
termes: [responsive, breakpoint, mobile-first, viewport, flexbox, css]
niveau: 1
source: "Test formatif « Développement d'interfaces 2 », 31 mars 2026"
# Le test d'origine n'a pas de corrigé : toutes les bonnes réponses sont déduites (à relire).
# Q3 : évaluation « Développement d'interfaces 2 » du 28 avril 2026, sans corrigé (réponses déduites).
---

## Quelles affirmations sur les media queries sont correctes ?

- [x] Une media query permet de changer le CSS selon la taille de l'écran.
- [ ] Les media queries ne peuvent pas être combinées avec CSS Grid Layout.
- [x] La déclaration d'une media query commence par `@media`.
- [x] Les media queries permettent d'écrire du CSS selon la méthode « mobile first ».

> `@media (min-width: 768px) { … }` n'applique son contenu qu'au-dessus de cette largeur. On écrit d'abord le CSS pour mobile, puis on ajoute des règles pour les écrans plus larges (mobile first). Une media query peut contenir n'importe quelle règle, Grid compris.

## Dans quels cas ce code est-il appliqué : `@media (max-width: 768px) { div { flex-direction: column; } }` ?
(plusieurs réponses)

- [ ] Dans tous les navigateurs qui comprennent Flexbox.
- [ ] Dans toute fenêtre plus large que 768px.
- [x] Dans toute fenêtre dont la largeur est égale ou inférieure à 768px.
- [ ] Sur tout écran tenu en orientation verticale.

> `max-width: 768px` veut dire « jusqu'à 768px compris ». L'orientation se teste à part, avec `(orientation: portrait)` : un téléphone en mode portrait n'est concerné que parce que sa largeur est inférieure à 768px.

## Que peuvent détecter les media queries ?

- [x] La largeur de la fenêtre.
- [x] L'orientation verticale ou horizontale de l'écran.
- [x] La préférence de l'utilisateur pour le mode sombre.
- [ ] Le modèle exact de l'appareil (par exemple un iPhone 15).

> En plus de la taille, on peut tester `(orientation: portrait)` ou `(prefers-color-scheme: dark)`. Les media queries décrivent des caractéristiques de l'affichage, pas un modèle d'appareil : c'est ce qui permet au même CSS de s'adapter à des écrans qu'on ne connaît pas encore.
