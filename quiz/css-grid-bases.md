---
id: css-grid-bases
titre: Grid Layout — bases
matiere: web
termes: [css-grid, flexbox, css]
niveau: 1
source: https://cours-web.ch/css-grid/quiz.html
# Q8 à Q10 : test écrit « Développement d'interfaces 2 » du 7 juin 2024, sans corrigé (réponses déduites, à relire).
# Q8 reposait sur un schéma, Q9 et Q10 sur une grille à hachurer : transformées en QCM.
# Q10 : le test écrivait « grid-row-: 1 / 3 », corrigé en grid-row.
# Q11 : test formatif « Développement d'interfaces 2 » du 31 mars 2026 (grille à hachurer transformée en QCM, réponse déduite).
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

---

**8. Un élément est placé dans la première colonne d'une grille. Quelle propriété le déplace dans la troisième colonne ?**

- [ ] `grid-column-end: 3`
- [ ] `grid-row-start: 3`
- [x] `grid-column-start: 3`
- [ ] `grid-row-end: 3`

<details>
  <summary>Voir la réponse</summary>
  <p><code>grid-column-start: 3</code> fait commencer l'élément à la 3e ligne de grille verticale, donc dans la 3e colonne. <code>grid-column-end: 3</code> le ferait finir avant la 3e colonne, et les propriétés <code>grid-row</code> agissent sur les rangées.</p>
</details>

---

