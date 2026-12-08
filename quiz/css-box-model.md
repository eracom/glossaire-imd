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

**1. Quelles sont les trois zones qui encadrent le contenu d'une boîte, de l'intérieur vers l'extérieur ?**

- [x] padding, border, margin
- [ ] margin, border, padding
- [ ] border, padding, margin
- [ ] padding, margin, border

<details>
  <summary>Voir la réponse</summary>
  <p>Autour du contenu : le <code>padding</code> (marge intérieure), puis la <code>border</code> (bordure), puis la <code>margin</code> (marge extérieure, qui sépare la boîte des autres).</p>
</details>

---

**2. Avec `margin: 10px auto`, quelle marge sera appliquée en bas ?**

- [x] 10px
- [ ] 20px
- [ ] zéro, car non définie
- [ ] automatique (selon l'espace disponible)

<details>
  <summary>Voir la réponse</summary>
  <p>Avec deux valeurs, la première vaut pour le haut et le bas, la seconde pour la gauche et la droite. Le bas reçoit donc 10px ; <code>auto</code> à gauche et à droite centre l'élément.</p>
</details>

---

**3. Avec `margin: 48px 10px 24px 12px`, quelle marge est appliquée en haut ?**

- [x] 48px
- [ ] 10px
- [ ] 24px
- [ ] 12px

<details>
  <summary>Voir la réponse</summary>
  <p>Avec quatre valeurs, l'ordre suit les aiguilles d'une montre en partant du haut : haut, droite, bas, gauche. Le haut reçoit 48px.</p>
</details>

---

**4. Avec `margin: 48px 10px 24px 12px`, quelle marge est appliquée à gauche ?**

- [ ] 48px
- [ ] 10px
- [ ] 24px
- [x] 12px

<details>
  <summary>Voir la réponse</summary>
  <p>Haut, droite, bas, gauche : la quatrième valeur, 12px, est la marge de gauche.</p>
</details>

---

**5. Un élément a `width: 500px; padding: 0 10px; border: 1px solid black;`. Quelle est sa largeur à l'écran ?**

- [ ] 500px
- [ ] 510px
- [ ] 520px
- [x] 522px

<details>
  <summary>Voir la réponse</summary>
  <p>Par défaut (<code>box-sizing: content-box</code>), <code>width</code> ne compte que le contenu : 500px + 2 × 10px de padding + 2 × 1px de bordure = 522px.</p>
</details>

---

**6. Même élément (`width: 500px; padding: 0 10px; border: 1px solid black;`) avec `box-sizing: border-box`. Quelle est sa largeur ?**

- [x] 500px
- [ ] 478px
- [ ] 520px
- [ ] 522px

<details>
  <summary>Voir la réponse</summary>
  <p>En <code>border-box</code>, <code>width</code> inclut le padding et la bordure : l'élément mesure 500px, et c'est le contenu qui rétrécit à 478px.</p>
</details>

---

**7. Quelles affirmations sur `box-sizing` sont vraies ?**

- [x] Le box-sizing définit comment la largeur d'un élément est calculée.
- [x] Il est possible d'appliquer le mode border-box sur toute la page web.
- [x] Le mode box-sizing par défaut se nomme content-box.
- [ ] Le box-sizing n'a pas d'effet sur les appareils mobiles.

<details>
  <summary>Voir la réponse</summary>
  <p>Beaucoup de feuilles de style commencent par <code>* { box-sizing: border-box; }</code> pour l'appliquer partout. La valeur par défaut est <code>content-box</code>, et le calcul est le même sur tous les écrans.</p>
</details>

---

**8. Un `<h1>` avec `margin: 30px` est suivi d'un `<p>` avec `margin: 20px`. Quel est l'espacement vertical entre les deux ?**

- [ ] 20px
- [x] 30px
- [ ] 50px
- [ ] 25px

<details>
  <summary>Voir la réponse</summary>
  <p>Les marges verticales voisines fusionnent : seule la plus grande est gardée, soit 30px (et non 30 + 20), quel que soit l'élément qui la porte. Cette fusion n'a lieu que dans le flux normal : entre les enfants d'un conteneur flex ou grid, les marges s'additionnent.</p>
</details>

---

**9. Quelles affirmations sur la question précédente (h1 à 30px, p à 20px) sont vraies ?**
<!-- plusieurs réponses -->

- [x] C'est un cas de figure où se produit la fusion des marges.
- [ ] Ce principe s'applique sur l'axe horizontal et vertical.
- [ ] Le résultat est différent si on applique box-sizing: border-box.
- [ ] Le même principe s'applique avec les valeurs border et padding.

<details>
  <summary>Voir la réponse</summary>
  <p>La fusion des marges (margin collapsing) ne concerne que les marges verticales, et seulement les marges : ni le padding ni la bordure ne fusionnent, et <code>box-sizing</code> n'y change rien.</p>
</details>

---

**10. Quelle propriété définit la marge intérieure ?**

- [ ] `margin`
- [x] `padding`
- [ ] `interior-margin`
- [ ] `border`

<details>
  <summary>Voir la réponse</summary>
  <p><code>padding</code> est l'espace entre le contenu et la bordure. <code>margin</code> est la marge extérieure, au-delà de la bordure, et <code>interior-margin</code> n'existe pas.</p>
</details>
