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

**1. Comment initialiser Flexbox ?**

- [ ] `position: flex`
- [ ] `flexbox: auto`
- [x] `display: flex`
- [ ] `display: flexbox`

<details>
  <summary>Voir la réponse</summary>
  <p><code>display: flex</code> sur le conteneur : ses enfants directs deviennent des éléments flex.</p>
</details>

---

**2. Quelles valeurs la propriété `justify-content` peut-elle prendre ?**

- [x] `space-evenly`
- [ ] `space-everywhere`
- [x] `space-between`
- [x] `space-around`

<details>
  <summary>Voir la réponse</summary>
  <p><code>space-between</code>, <code>space-around</code> et <code>space-evenly</code> répartissent l'espace libre de trois façons différentes. <code>space-everywhere</code> n'existe pas.</p>
</details>

---

**3. Quelle est la valeur par défaut de `justify-content` dans une Flexbox ?**

- [x] `flex-start`
- [ ] `center`
- [ ] `space-between`
- [ ] `stretch`

<details>
  <summary>Voir la réponse</summary>
  <p>Les éléments se placent au début de l'axe principal (à gauche, en ligne). La valeur initiale s'écrit <code>normal</code>, qui se comporte comme <code>flex-start</code> dans une Flexbox.</p>
</details>

---

**4. Quelle est la valeur par défaut de `align-items` dans une Flexbox ?**

- [ ] `flex-start`
- [ ] `flex-end`
- [ ] `center`
- [x] `stretch`

<details>
  <summary>Voir la réponse</summary>
  <p>Par défaut, les éléments s'étirent sur toute la hauteur du conteneur (s'ils n'ont pas de hauteur fixée). La valeur initiale s'écrit <code>normal</code>, qui se comporte comme <code>stretch</code>.</p>
</details>

---

**5. Que se passe-t-il si on applique `flex: 1` sur les éléments enfants d'une Flexbox ?**

- [x] Ils sont de largeur égale.
- [ ] Leur taille devient minuscule.
- [x] Ils occupent toute la largeur disponible.
- [ ] Ils recouvrent les autres éléments de la page.

<details>
  <summary>Voir la réponse</summary>
  <p><code>flex: 1</code> donne à chaque enfant une part égale de l'espace : ensemble, ils remplissent toute la largeur du conteneur.</p>
</details>

---

**6. Quelles affirmations concernant Flexbox sont vraies ?**

- [x] La mise en page Flexbox s'applique sur les éléments enfants du conteneur.
- [ ] Il est déconseillé d'utiliser Flexbox plusieurs fois sur une même page web.
- [x] Il est obligatoire de déclarer `display: flex` sur l'élément conteneur.
- [x] L'ordre d'affichage des éléments flex peut être modifié en CSS avec `order`.

<details>
  <summary>Voir la réponse</summary>
  <p>On déclare <code>display: flex</code> sur le conteneur et cela agit sur ses enfants directs. On peut l'utiliser autant de fois qu'on veut (une barre de navigation, une rangée de cartes…), et <code>order</code> change l'ordre d'affichage sans toucher au HTML.</p>
</details>

---

**7. Lequel de ces modules CSS est important pour la mise en page ?**

- [x] CSS Flexbox
- [ ] CSS Transitions
- [ ] CSS Variables
- [ ] CSS Animations

<details>
  <summary>Voir la réponse</summary>
  <p>Flexbox sert à disposer des éléments sur une ligne ou une colonne, comme Grid Layout sur deux axes. Les transitions et les animations gèrent le mouvement, et les variables (propriétés personnalisées) stockent des valeurs réutilisables, comme une couleur.</p>
</details>
