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

**9. Dans une grille de 3 colonnes et 3 rangées, quelle zone occupe un élément avec `grid-row-start: 2; grid-column-start: 2; grid-column-end: 4;` ?**

- [ ] La 2e rangée, de la 2e à la 4e colonne.
- [x] La 2e rangée, 2e et 3e colonnes.
- [ ] La 2e colonne, 2e et 3e rangées.
- [ ] Les 2e et 3e rangées, 2e et 3e colonnes.

<details>
  <summary>Voir la réponse</summary>
  <p>Les nombres désignent les lignes de la grille, pas les cellules : de la ligne 2 à la ligne 4, l'élément couvre les colonnes 2 et 3. Sans <code>grid-row-end</code>, il n'occupe qu'une rangée, la 2e.</p>
</details>

---

**10. Dans la même grille, quelle zone occupe un élément avec `grid-column: 1 / 2; grid-row: 1 / 3;` ?**

- [x] La 1re colonne, 1re et 2e rangées.
- [ ] La 1re colonne, de la 1re à la 3e rangée.
- [ ] Les 1re et 2e colonnes, 1re à 3e rangées.
- [ ] La 1re rangée, 1re et 2e colonnes.

<details>
  <summary>Voir la réponse</summary>
  <p><code>grid-column: 1 / 2</code> va de la ligne 1 à la ligne 2 : une seule colonne, la 1re. <code>grid-row: 1 / 3</code> couvre les rangées 1 et 2.</p>
</details>
