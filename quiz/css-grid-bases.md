---
id: css-grid-bases
titre: Grid Layout — bases
matiere: web
termes: [css-grid, flexbox, css]
niveau: 1
source: https://cours-web.ch/css-grid/quiz.html
---

**1. Quelle propriété permet de déclarer des colonnes avec CSS Grid ?**

- [ ] `columns`
- [ ] `grid`
- [ ] `grid-columns`
- [x] `grid-template-columns`

<details>
  <summary>Voir la réponse</summary>
  <p><code>grid-template-columns</code>. <code>columns</code> sert à la mise en page multicolonne (comme un journal), et <code>grid-columns</code> n'existe pas.</p>
</details>

---

**2. Comment déclarer deux colonnes ?**

- [ ] `2cols`
- [x] `1fr 1fr`
- [ ] `2x`
- [ ] `1fr / 1fr`

<details>
  <summary>Voir la réponse</summary>
  <p><code>grid-template-columns: 1fr 1fr</code> : une valeur par colonne. La barre oblique sert à séparer lignes et colonnes dans d'autres propriétés, comme <code>grid-template</code>.</p>
</details>

---

**3. Que désigne l’unité `fr` dans Grid Layout ?**

- [ ] frequency
- [ ] french (français)
- [x] fraction de l’espace disponible
- [ ] framerate

<details>
  <summary>Voir la réponse</summary>
  <p>Une fraction de l'espace disponible : <code>1fr 2fr</code> donne un tiers et deux tiers de la place restante.</p>
</details>

---

**4. Grid Layout est présent depuis la création du CSS.**

- [ ] Vrai.
- [x] Faux.

<details>
  <summary>Voir la réponse</summary>
  <p>Faux. Le CSS a été créé en 1996, et le module Grid Layout est utilisable depuis 2017.</p>
</details>

---

**5. Grid Layout rend Flexbox inutile.**

- [ ] Vrai.
- [x] Faux.

<details>
  <summary>Voir la réponse</summary>
  <p>Faux. Flexbox et Grid ont des usages différents, l'un ne remplace pas l'autre.</p>
</details>

---

**6. Grid Layout permet de faire des mises en page sur deux axes.**

- [x] Vrai.
- [ ] Faux.

<details>
  <summary>Voir la réponse</summary>
  <p>Vrai. C'est la principale différence avec Flexbox, qui fonctionne sur un seul axe.</p>
</details>

---

**7. Si on ne déclare pas le nombre de colonnes, leur nombre sera de 12 par défaut.**

- [ ] Vrai.
- [x] Faux.

<details>
  <summary>Voir la réponse</summary>
  <p>Faux. Si on ne déclare pas leur nombre, la grille comportera une seule colonne.</p>
</details>
