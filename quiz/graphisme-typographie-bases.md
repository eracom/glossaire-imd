---
id: graphisme-typographie-bases
titre: Graphisme et typographie — bases
matiere: graph
termes: [kerning, interlettrage, interlignage, justification, gris-typographique, serif-sans-serif, cmjn, rgb, color-theory, raster-vector, svg, resolution, contrast-ratio, gestalt, semiotique, charte-graphique]
niveau: 1
---

**1. Comment appelle-t-on l’ajustement de l’espace entre deux lettres précises, par exemple entre A et V ?**

- [x] Le crénage
- [ ] L’interlettrage
- [ ] L’interlignage
- [ ] La justification

<details>
  <summary>Voir la réponse</summary>
  <p>Le crénage (kerning). L’interlettrage, lui, modifie uniformément l’espace entre toutes les lettres d’un mot ou d’un bloc de texte, et l’interlignage règle la distance entre les lignes.</p>
</details>

---

**2. Pour du texte courant, quel interlignage vise-t-on en général ?**

- [ ] Exactement la taille du corps
- [x] Environ 1,3 à 1,6 fois la taille du corps
- [ ] Environ 2 à 3 fois la taille du corps
- [ ] La moitié de la taille du corps

<details>
  <summary>Voir la réponse</summary>
  <p>Environ 1,3 à 1,6 fois la taille du corps. Un interlignage trop serré étouffe le texte, trop large le disperse. En CSS, il se règle avec <code>line-height</code>.</p>
</details>

---

**3. Quel défaut peut apparaître dans un texte justifié sans césure soignée ?**

- [x] Des lézardes, c’est-à-dire des trous blancs entre les mots
- [ ] Un crénage excessif entre les lettres
- [ ] Un interlignage irrégulier
- [ ] Une perte de couleur à l’impression

<details>
  <summary>Voir la réponse</summary>
  <p>Des lézardes. Pour aligner le texte sur ses deux bords, la justification fait varier les espaces entre les mots, ce qui peut creuser des trous blancs. Sur le web, on lui préfère souvent le fer à gauche.</p>
</details>

---

**4. Le gris typographique désigne la couleur d’encre grise utilisée pour le texte courant.**

- [ ] Vrai.
- [x] Faux.

<details>
  <summary>Voir la réponse</summary>
  <p>Faux. Le gris typographique est l’impression de densité que donne un bloc de texte vu de loin. Il dépend de la police, de la graisse, du corps, de l’interlignage et de l’espacement.</p>
</details>

---

**5. Laquelle de ces polices est sans empattement ?**

- [x] Helvetica
- [ ] Times
- [ ] Garamond
- [ ] Baskerville

<details>
  <summary>Voir la réponse</summary>
  <p>Helvetica, une linéale. Times, Garamond et Baskerville ont des empattements, les petites terminaisons au bout des traits des lettres.</p>
</details>

---

**6. Quel mode de couleur utilise-t-on pour un document destiné à l’impression ?**

- [x] CMJN
- [ ] RVB
- [ ] sRGB
- [ ] Hexadécimal

<details>
  <summary>Voir la réponse</summary>
  <p>CMJN (cyan, magenta, jaune, noir), un mode soustractif obtenu en superposant des encres. RVB, sRGB et la notation hexadécimale servent aux écrans. La gamme imprimable est plus réduite : une couleur RVB très vive peut perdre en éclat une fois convertie.</p>
</details>

---

**7. En RVB, le rouge, le vert et le bleu au maximum donnent du blanc.**

- [x] Vrai.
- [ ] Faux.

<details>
  <summary>Voir la réponse</summary>
  <p>Vrai. Le RVB est un mode additif : on mélange de la lumière. En CMJN, mode soustractif, superposer les encres assombrit au contraire la couleur.</p>
</details>

---

**8. Quel format choisir pour un logo qui doit pouvoir être agrandi sans perte de qualité ?**

- [x] SVG
- [ ] JPEG
- [ ] PNG
- [ ] GIF

<details>
  <summary>Voir la réponse</summary>
  <p>SVG, un format vectoriel : l’image est décrite par des formes mathématiques et reste nette à toutes les tailles. JPEG, PNG et GIF sont des formats matriciels (grilles de pixels), qui deviennent flous ou pixelisés quand on les agrandit.</p>
</details>

---

**9. Quelle résolution vise-t-on habituellement pour une image destinée à l’impression ?**

- [x] 300 ppp
- [ ] 72 ppp
- [ ] 30 ppp
- [ ] 3000 ppp

<details>
  <summary>Voir la réponse</summary>
  <p>300 ppp (points par pouce) à la taille d’impression, pour un document vu de près comme une brochure. Les 72 ppp sont une vieille convention de l’écran ; une affiche vue de loin peut se contenter de moins.</p>
</details>

---

**10. Quel ratio de contraste minimum les règles WCAG demandent-elles pour le texte courant ?**

- [x] 4,5:1
- [ ] 3:1
- [ ] 1,5:1
- [ ] 21:1

<details>
  <summary>Voir la réponse</summary>
  <p>4,5:1. Le seuil de 3:1 vaut pour les grands textes et les éléments d’interface, et 21:1 est le maximum possible (noir sur blanc).</p>
</details>

---

**11. Selon le principe de proximité de la Gestalt…**

- [x] les éléments proches les uns des autres sont perçus comme un groupe
- [ ] l’œil regarde d’abord l’élément le plus proche du centre
- [ ] les couleurs proches sur le cercle chromatique s’harmonisent
- [ ] un texte se lit mieux quand on s’en approche

<details>
  <summary>Voir la réponse</summary>
  <p>Les éléments proches sont perçus comme un groupe. C’est pourquoi on rapproche un titre de son paragraphe et on éloigne les blocs qui ne vont pas ensemble. Les autres principes de la Gestalt sont la similarité, la continuité, la clôture et la relation figure/fond.</p>
</details>

---

**12. Quel document définit les règles d’utilisation d’une identité visuelle (logo, couleurs, typographies, ce qu’il ne faut pas faire) ?**

- [x] La charte graphique
- [ ] La planche de tendances
- [ ] Le brief
- [ ] Le key visual

<details>
  <summary>Voir la réponse</summary>
  <p>La charte graphique. La planche de tendances fixe une ambiance avant la création, le brief décrit la demande du client, et le key visual est l’image principale d’une campagne.</p>
</details>

---

**13. Parmi les contrastes de couleur, lequel fait appel aux couleurs complémentaires ?**

- [ ] Contraste clair-obscur
- [ ] Contraste chaud / froid
- [x] Contraste simultané
- [ ] Contraste de quantité

<details>
  <summary>Voir la réponse</summary>
  <p>Le contraste simultané. Face à une couleur, l’œil produit de lui-même sa complémentaire : un gris posé sur un fond rouge paraît légèrement verdâtre. Itten décrit aussi un « contraste des complémentaires », qui juxtapose directement deux couleurs opposées sur le cercle chromatique. Le clair-obscur joue sur la luminosité, le chaud/froid sur la température des couleurs, et la quantité sur la surface occupée par chaque couleur.</p>
</details>

---

**14. Pour Charles Sanders Peirce, un symbole, c’est :**

- [ ] Un tableau symboliste qui contient des signes à décoder
- [ ] Une icône
- [x] Un signe qui ne ressemble pas à son objet
- [ ] Le nom d’une fameuse statue grecque de l’Antiquité

<details>
  <summary>Voir la réponse</summary>
  <p>Un signe qui ne ressemble pas à son objet. Peirce distingue trois types de signes : l’icône, qui ressemble à ce qu’elle représente (un pictogramme de téléphone) ; l’indice, qui a un lien physique avec son objet (la fumée pour le feu) ; et le symbole, dont le sens repose sur une convention qu’il faut apprendre (les lettres, un drapeau, la colombe pour la paix).</p>
</details>

---

**15. Quelles sont les couleurs secondaires dans le cadre de la synthèse additive ?**

- [x] Cyan
- [ ] Rouge
- [x] Magenta
- [x] Jaune
- [ ] Vert
- [ ] Bleu
- [ ] Blanc

<details>
  <summary>Voir la réponse</summary>
  <p>Cyan, magenta et jaune. En synthèse additive (la lumière, les écrans), les primaires sont le rouge, le vert et le bleu ; en mélanger deux donne une secondaire : vert + bleu = cyan, rouge + bleu = magenta, rouge + vert = jaune. Les trois primaires ensemble donnent du blanc. Les secondaires de l’additive sont les primaires de la synthèse soustractive (CMJN).</p>
</details>

---

**16. Fontes variables : elles permettent d’utiliser un seul fichier pour charger toutes les variations d’une fonte.**

- [x] Vrai.
- [ ] Faux.

<details>
  <summary>Voir la réponse</summary>
  <p>Vrai. Une fonte variable regroupe dans un seul fichier toutes les variations prévues le long de ses axes (graisse, largeur, etc.), au lieu d’un fichier par style. Sur le web, cela réduit souvent le nombre de requêtes et le poids total.</p>
</details>

---

**17. Fontes variables : elles ne doivent pas être utilisées sur le web, car peu de navigateurs les supportent actuellement.**

- [ ] Vrai.
- [x] Faux.

<details>
  <summary>Voir la réponse</summary>
  <p>Faux. Tous les navigateurs actuels (Chrome, Firefox, Safari, Edge) prennent en charge les fontes variables depuis 2018 environ. On les règle en CSS avec <code>font-weight</code>, <code>font-stretch</code> ou <code>font-variation-settings</code>.</p>
</details>

---

**18. Fontes variables : elles doivent obligatoirement contenir les axes « weight », « width » et « x-height ».**

- [ ] Vrai.
- [x] Faux.

<details>
  <summary>Voir la réponse</summary>
  <p>Faux. Aucun axe n’est obligatoire : chaque fonte variable a les axes que son dessinateur a choisis, parfois un seul. Les axes standards sont la graisse (wght), la largeur (wdth), l’inclinaison (slnt), l’italique (ital) et la taille optique (opsz) ; la hauteur d’x n’en fait pas partie.</p>
</details>

---

**19. Fontes variables : celles qui possèdent un axe « optical size » améliorent la lisibilité des petits corps de texte.**

- [x] Vrai.
- [ ] Faux.

<details>
  <summary>Voir la réponse</summary>
  <p>Vrai. L’axe de taille optique (opsz) adapte le dessin des lettres au corps utilisé : aux petites tailles, les lettres sont plus ouvertes, les déliés plus épais et l’approche plus large, ce qui améliore la lisibilité. Les navigateurs l’ajustent automatiquement selon la taille du texte.</p>
</details>
