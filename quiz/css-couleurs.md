---
id: css-couleurs
titre: Couleurs en CSS
matiere: web
termes: [rgb, colorimetrie, pixel, css]
niveau: 1
source: "Test formatif « Développement d'interfaces 2 », 31 mars 2026"
# Le test d'origine n'a pas de corrigé : toutes les bonnes réponses sont déduites (à relire).
# La page 5 manque dans le PDF reçu : la question « Couleurs 3 » n'a pas pu être reprise.
# À vérifier : Q1, « 140 mots-clés » comptée vraie (on en compte en réalité un peu plus, environ 148 avec les variantes grey/gray).
# À vérifier : Q2, « synthèse additive, comme un prisme ou un arc-en-ciel » comptée vraie.
# À vérifier : Q4, « Tomato » compté comme proche du rouge.
---

**1. Quelles valeurs de couleur peut-on utiliser en CSS ?**

- [x] Un code hexadécimal avec transparence : `#34ff6e70`
- [ ] Une couleur Pantone : `pantone(15-2718)`
- [x] L'un des mots-clés définis, de `aliceblue` à `yellowgreen`
- [x] Teinte, saturation, luminosité : `hsl(281, 36%, 43%)`

<details>
  <summary>Voir la réponse</summary>
  <p>Le CSS accepte les codes hexadécimaux (avec deux chiffres de plus pour la transparence), les noms de couleurs prédéfinis, et des fonctions comme <code>rgb()</code> et <code>hsl()</code>. Pantone est un nuancier d'impression : il n'existe pas de fonction <code>pantone()</code>.</p>
</details>

---

**2. Concernant l'affichage des couleurs sur un écran, quelles affirmations sont vraies ?**

- [x] Un écran RGB utilise la synthèse additive des couleurs, comme un prisme ou un arc-en-ciel.
- [ ] Sur un écran actuel, chaque pixel parvient à afficher 8 × 8 × 8 couleurs.
- [ ] Avec un sélecteur de couleur HSL, on peut afficher plus de couleurs qu'avec RGB.
- [x] Au microscope, on voit sur un écran une mosaïque de sous-pixels rouges, verts et bleus.

<details>
  <summary>Voir la réponse</summary>
  <p>L'écran additionne de la lumière rouge, verte et bleue : les trois ensemble donnent du blanc. Chaque canal a 256 niveaux (8 bits), soit 256 × 256 × 256 ≈ 16,7 millions de couleurs. HSL n'est qu'une autre façon de décrire les mêmes couleurs que RGB.</p>
</details>

---

**3. Parmi ces couleurs, lesquelles présentent de la transparence ?**

- [x] `#00ff00aa`
- [ ] `rgb(200, 100, 100)`
- [x] `hsla(30, 50%, 50%, 0.5)`
- [x] `rgba(0, 0, 0, 10%)`

<details>
  <summary>Voir la réponse</summary>
  <p>La transparence (canal alpha) s'écrit avec les deux derniers chiffres d'un code hexadécimal à huit chiffres, ou avec une quatrième valeur dans <code>rgba()</code> et <code>hsla()</code>. <code>rgb(200, 100, 100)</code> n'a que trois valeurs : il est opaque.</p>
</details>

---

**4. Parmi ces couleurs, lesquelles sont rouges (ou très proches du rouge) ?**

- [ ] `#00ff00`
- [x] `rgba(255, 0, 0, 1)`
- [x] `tomato`
- [ ] `hsl(0, 0%, 100%)`

<details>
  <summary>Voir la réponse</summary>
  <p><code>rgba(255, 0, 0, 1)</code> est un rouge pur et opaque, et <code>tomato</code> un rouge orangé. <code>#00ff00</code> est un vert pur, et <code>hsl(0, 0%, 100%)</code> du blanc : la teinte 0 est rouge, mais sans saturation et à 100 % de luminosité.</p>
</details>
