---
id: css-unites
titre: Unités CSS — bases
matiere: web
termes: [css, viewport, responsive, pixel]
niveau: 1
source: "Test écrit « Développement d'interfaces 2 », 7 juin 2024"
# Le test d'origine n'a pas de corrigé : toutes les bonnes réponses sont déduites (à relire).
# Q4 (réponse à écrire) est transformée en QCM, leurres ajoutés.
# À vérifier : Q2, height: 100% compté faux (il ne remplit la fenêtre que si tous les parents font 100%).
# Q5 (em) ajoutée par Manuel le 2026-12-08, bonne réponse donnée par lui.
---

**1. Quelles unités sont relatives ?**

- [ ] `px`
- [x] `rem`
- [x] `%`
- [ ] `pt`

<details>
  <summary>Voir la réponse</summary>
  <p><code>rem</code> dépend de la taille de texte de la racine, <code>%</code> de la taille du parent. <code>px</code> et <code>pt</code> sont des unités absolues.</p>
</details>

---

**2. On veut qu'un élément remplisse exactement la hauteur de la fenêtre. Quelle(s) valeur(s) peut-on utiliser ?**

- [ ] `height: vmax`
- [x] `height: 100vh`
- [ ] `height: 100%`
- [ ] `height: auto`

<details>
  <summary>Voir la réponse</summary>
  <p><code>100vh</code> vaut 100 % de la hauteur du viewport. <code>vmax</code> seul n'a pas de nombre, <code>100%</code> dépend de la hauteur du parent, et <code>auto</code> s'adapte au contenu.</p>
</details>

---

**3. Quelle est la valeur par défaut de `1em` ?**

- [ ] 10px
- [ ] 12px
- [x] 16px
- [ ] Elle varie selon la taille de l'écran.

<details>
  <summary>Voir la réponse</summary>
  <p>La taille de texte par défaut des navigateurs est de 16px, donc <code>1em</code> vaut 16px tant qu'on ne change rien. Elle dépend de la taille de texte, pas de l'écran.</p>
</details>

---

**4. Quel problème rencontre-t-on si on code une mise en page uniquement en pixels ?**

- [x] La mise en page ne s'adapte pas aux différentes tailles d'écran.
- [ ] Les navigateurs récents n'affichent plus les pixels.
- [ ] La page se charge plus lentement.
- [ ] Les couleurs s'affichent mal.

<details>
  <summary>Voir la réponse</summary>
  <p>Des tailles fixes en pixels ne suivent ni la largeur de l'écran ni la taille de texte choisie par l'utilisateur. Les unités relatives (<code>%</code>, <code>rem</code>, <code>vw</code>, <code>fr</code>) rendent la mise en page responsive.</p>
</details>

---

**5. En développement web, laquelle de ces unités permet de définir une taille de typographie de manière dite « responsive » ?**

- [ ] `px`
- [ ] `pt`
- [ ] `mm`
- [x] `em`

<details>
  <summary>Voir la réponse</summary>
  <p><code>em</code> est relatif à la taille de texte du parent : la typographie suit les réglages du navigateur et les changements de taille définis ailleurs. <code>px</code>, <code>pt</code> et <code>mm</code> sont des unités fixes.</p>
</details>
