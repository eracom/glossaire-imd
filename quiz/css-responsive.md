---
id: css-responsive
titre: Media queries et mise en page
matiere: web
termes: [responsive, breakpoint, mobile-first, viewport, flexbox, css]
niveau: 1
source: "Test formatif « Développement d'interfaces 2 », 31 mars 2026"
# Le test d'origine n'a pas de corrigé : toutes les bonnes réponses sont déduites (à relire).
# Q4 reposait sur un schéma (blocs image + texte alternés) : décrit en mots.
# À vérifier : Q2, « si l'écran est plus étroit que 50rem, les marges seront de zéro » comptée vraie
# (margin: auto vaut zéro quand il ne reste pas d'espace libre).
# Q5 : évaluation « Développement d'interfaces 2 » du 28 avril 2026, sans corrigé (réponses déduites).
---

**1. Quelles affirmations sur les media queries sont correctes ?**

- [x] Une media query permet de changer le CSS selon la taille de l'écran.
- [ ] Les media queries ne peuvent pas être combinées avec CSS Grid Layout.
- [x] La déclaration d'une media query commence par `@media`.
- [x] Les media queries permettent d'écrire du CSS selon la méthode « mobile first ».

<details>
  <summary>Voir la réponse</summary>
  <p><code>@media (min-width: 768px) { … }</code> n'applique son contenu qu'au-dessus de cette largeur. On écrit d'abord le CSS pour mobile, puis on ajoute des règles pour les écrans plus larges (mobile first). Une media query peut contenir n'importe quelle règle, Grid compris.</p>
</details>

---

**2. Un conteneur a `max-width: 50rem; margin-left: auto; margin-right: auto;`. Quelles affirmations sont correctes ?**

- [x] La largeur du conteneur est limitée à 50rem.
- [x] Si l'écran est plus étroit que 50rem, les marges seront de zéro.
- [x] Si l'écran est plus large que 50rem, le conteneur sera centré.
- [ ] Les marges seront de zéro, car `auto` n'est pas une unité.

<details>
  <summary>Voir la réponse</summary>
  <p>C'est la façon classique de centrer une colonne de contenu : les marges <code>auto</code> se partagent l'espace qui reste à gauche et à droite. Quand l'écran est plus étroit que 50rem, il ne reste rien à partager et le conteneur prend toute la largeur.</p>
</details>

---

**3. Dans quels cas ce code est-il appliqué : `@media (max-width: 768px) { div { flex-direction: column; } }` ?**
<!-- plusieurs réponses -->

- [ ] Dans tous les navigateurs qui comprennent Flexbox.
- [ ] Dans toute fenêtre plus large que 768px.
- [x] Dans toute fenêtre dont la largeur est égale ou inférieure à 768px.
- [ ] Sur tout écran tenu en orientation verticale.

<details>
  <summary>Voir la réponse</summary>
  <p><code>max-width: 768px</code> veut dire « jusqu'à 768px compris ». L'orientation se teste à part, avec <code>(orientation: portrait)</code> : un téléphone en mode portrait n'est concerné que parce que sa largeur est inférieure à 768px.</p>
</details>

---

**4. Une page empile des blocs « image + texte », et l'image passe alternativement à gauche puis à droite. Quelles propriétés CSS peuvent servir à reproduire cette mise en page ?**

- [x] `flex-direction: row-reverse;`
- [x] `:nth-of-type(even)` pour l'alternance
- [ ] `display: none;`
- [ ] `position: fixed;`

<details>
  <summary>Voir la réponse</summary>
  <p>Chaque bloc est une Flexbox en ligne ; <code>:nth-of-type(even)</code> cible un bloc sur deux, auquel on applique <code>flex-direction: row-reverse</code> pour inverser l'ordre de l'image et du texte, sans toucher au HTML.</p>
</details>

---

**5. Que peuvent détecter les media queries ?**

- [x] La largeur de la fenêtre.
- [x] L'orientation verticale ou horizontale de l'écran.
- [x] La préférence de l'utilisateur pour le mode sombre.
- [ ] Le modèle exact de l'appareil (par exemple un iPhone 15).

<details>
  <summary>Voir la réponse</summary>
  <p>En plus de la taille, on peut tester <code>(orientation: portrait)</code> ou <code>(prefers-color-scheme: dark)</code>. Les media queries décrivent des caractéristiques de l'affichage, pas un modèle d'appareil : c'est ce qui permet au même CSS de s'adapter à des écrans qu'on ne connaît pas encore.</p>
</details>
