---
id: html-balises
titre: HTML — balises de base
matiere: web
termes: [html, svg, raster-vector]
niveau: 1
source: "Test écrit « Développement d'interfaces 2 », 7 juin 2024"
# Le test d'origine n'a pas de corrigé : toutes les bonnes réponses sont déduites (à relire).
# Q10 (format SVG) ajoutée par Manuel le 2026-12-08, bonne réponse donnée par lui.
# Q11 (W3C) : test formatif « Développement d'interfaces 2 » du 31 mars 2026.
# Q2 à Q6 étaient des questions à compléter ; elles sont transformées en QCM (leurres ajoutés).
# À vérifier : Q2, <title> compté comme indispensable (obligatoire selon la norme HTML, mais une page s'affiche sans).
---

**1. Lesquelles de ces balises sont visibles dans une page web ?**

- [x] `<header>`
- [ ] `<link>`
- [x] `<h1>`
- [ ] `<meta>`

<details>
  <summary>Voir la réponse</summary>
  <p><code>&lt;header&gt;</code> et <code>&lt;h1&gt;</code> contiennent du contenu affiché. <code>&lt;link&gt;</code> et <code>&lt;meta&gt;</code> se placent dans le <code>&lt;head&gt;</code> : ils donnent des informations au navigateur (feuille de style, encodage, description) sans rien afficher.</p>
</details>

---

**2. Lesquelles de ces balises sont indispensables à la structure d'une page web ?**

- [x] `<html>`
- [x] `<head>`
- [x] `<title>`
- [x] `<body>`
- [ ] `<script>`
- [ ] `<link>`

<details>
  <summary>Voir la réponse</summary>
  <p>Le squelette minimal : <code>&lt;html&gt;</code> qui contient <code>&lt;head&gt;</code> (avec le <code>&lt;title&gt;</code>, affiché dans l'onglet) et <code>&lt;body&gt;</code> (le contenu visible). <code>&lt;script&gt;</code> et <code>&lt;link&gt;</code> sont facultatifs.</p>
</details>

---

**3. Quelle balise crée un hyperlien (avec l'attribut `target` pour choisir où il s'ouvre) ?**

- [ ] `<link>`
- [x] `<a>`
- [ ] `<href>`
- [ ] `<url>`

<details>
  <summary>Voir la réponse</summary>
  <p><code>&lt;a href="…" target="_blank"&gt;</code>. <code>href</code> est l'attribut qui donne l'adresse ; <code>&lt;link&gt;</code> relie un fichier (une feuille de style par exemple) dans le <code>&lt;head&gt;</code>, ce n'est pas un lien cliquable.</p>
</details>

---

**4. Quelle balise marque un texte d'importance forte, rendu en gras par défaut ?**

- [ ] `<b>`
- [x] `<strong>`
- [ ] `<em>`
- [ ] `<bold>`

<details>
  <summary>Voir la réponse</summary>
  <p><code>&lt;strong&gt;</code> donne un sens (importance forte), que les lecteurs d'écran peuvent restituer. <code>&lt;b&gt;</code> met en gras sans ce sens, et <code>&lt;bold&gt;</code> n'existe pas.</p>
</details>

---

**5. Quelle balise marque un texte avec emphase, rendu en italique par défaut ?**

- [ ] `<i>`
- [ ] `<strong>`
- [x] `<em>`
- [ ] `<italic>`

<details>
  <summary>Voir la réponse</summary>
  <p><code>&lt;em&gt;</code> (emphasis) indique une insistance. <code>&lt;i&gt;</code> met en italique sans ce sens, et <code>&lt;italic&gt;</code> n'existe pas.</p>
</details>

---

**6. Quelle balise délimite une section destinée à la navigation ?**

- [ ] `<menu>`
- [x] `<nav>`
- [ ] `<header>`
- [ ] `<navigation>`

<details>
  <summary>Voir la réponse</summary>
  <p><code>&lt;nav&gt;</code> regroupe les liens de navigation principaux. Elle peut se trouver dans un <code>&lt;header&gt;</code>, mais c'est elle qui porte le sens « navigation ».</p>
</details>

---

**7. Quelles balises forment une liste non ordonnée et ses éléments ?**

- [x] `<ul>`
- [ ] `<ol>`
- [x] `<li>`
- [ ] `<list>`

<details>
  <summary>Voir la réponse</summary>
  <p><code>&lt;ul&gt;</code> (unordered list) contient des <code>&lt;li&gt;</code> (list item). <code>&lt;ol&gt;</code> fait une liste numérotée.</p>
</details>

---

**8. Lesquelles de ces balises ont besoin d'une balise fermante (comme `<title>Hello</title>`) ?**

- [ ] `img`
- [x] `p`
- [x] `div`
- [ ] `br`

<details>
  <summary>Voir la réponse</summary>
  <p><code>&lt;p&gt;</code> et <code>&lt;div&gt;</code> entourent un contenu, il faut les refermer. <code>&lt;img&gt;</code> et <code>&lt;br&gt;</code> sont des éléments vides : ils n'ont pas de contenu, donc pas de balise fermante.</p>
</details>

---

**9. Quelle balise permet d'intégrer un fichier vidéo en HTML ?**

- [ ] `<media>`
- [ ] `<movie>`
- [x] `<video>`
- [ ] `<embed>`

<details>
  <summary>Voir la réponse</summary>
  <p><code>&lt;video src="film.mp4" controls&gt;&lt;/video&gt;</code>. L'attribut <code>controls</code> affiche les boutons de lecture.</p>
</details>

---

**10. Quel est le format habituellement utilisé pour afficher une image vectorielle dans un site Internet ?**

- [x] .svg
- [ ] .ai
- [ ] .eps
- [ ] .gif

<details>
  <summary>Voir la réponse</summary>
  <p>Le SVG est le format vectoriel du web : les navigateurs l'affichent directement, et il reste net à toutes les tailles. Les fichiers .ai (Illustrator) et .eps sont des formats de travail ou d'impression que les navigateurs n'affichent pas, et le GIF est une image matricielle (bitmap).</p>
</details>

---

**11. Quel organisme définit les standards HTML et CSS ?**

- [ ] GAFAM (Google, Apple, Facebook, Amazon, Microsoft)
- [ ] W3Schools
- [x] W3C
- [ ] ISO

<details>
  <summary>Voir la réponse</summary>
  <p>Le W3C (World Wide Web Consortium) publie les standards CSS ; le HTML est aujourd'hui maintenu par le WHATWG, en accord avec le W3C. W3Schools est un site de tutoriels sans lien officiel avec le W3C.</p>
</details>
