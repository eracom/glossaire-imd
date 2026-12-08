---
id: css-selecteurs
titre: Sélecteurs CSS et spécificité
matiere: web
termes: [css]
niveau: 1
source: "Test écrit « Développement d'interfaces 2 », 7 juin 2024"
# Le test d'origine n'a pas de corrigé : toutes les bonnes réponses sont déduites (à relire).
# Q3 (cocher − et +) est coupée en deux QCM (Q3 et Q4) ; Q5 (a, b, c à écrire) devient un QCM ;
# l'exercice « relier sélecteur et spécificité » devient Q6 et Q7 (deux des quatre paires).
# Q8 et Q9 : test formatif « Développement d'interfaces 2 » du 31 mars 2026, sans corrigé (réponses déduites).
# Q9 : l'affirmation du test sur !important (« augmente la spécificité », ambiguë) est reformulée à la demande de Manuel : « donne la priorité quelle que soit la spécificité », comptée vraie.
# Q10 ajoutée par Manuel le 2026-12-08 (vrai/faux) ; réponse « faux » déduite.
---

**1. Quelles affirmations sont vraies concernant le sélecteur de classe ?**

- [x] On le déclare avec un point dans le CSS : `.class {}`
- [ ] Il ne peut être déclaré que sur des `div`.
- [x] Plusieurs balises HTML peuvent porter la même classe.
- [x] On peut déclarer plusieurs classes sur une même balise HTML.

<details>
  <summary>Voir la réponse</summary>
  <p>Une classe se met sur n'importe quel élément, peut être réutilisée autant qu'on veut, et un élément peut en avoir plusieurs, séparées par une espace : <code>class="carte active"</code>.</p>
</details>

---

**2. Quelles affirmations sont vraies concernant le sélecteur `*` (par exemple `* { margin: 0 }`) ?**
<!-- plusieurs réponses -->

- [ ] Sa spécificité est très forte.
- [x] On le nomme sélecteur universel, car il affecte tous les éléments d'une page.
- [ ] On ne doit utiliser ce sélecteur qu'une seule fois dans une feuille de style.
- [ ] Il ne fonctionne que dans les navigateurs récents.

<details>
  <summary>Voir la réponse</summary>
  <p>Le sélecteur universel vise tous les éléments, mais sa spécificité est nulle (0, 0, 0) : n'importe quelle autre règle l'emporte. Il fonctionne partout depuis les débuts du CSS et peut servir plusieurs fois.</p>
</details>

---

**3. Lequel de ces sélecteurs est le moins spécifique ?**

- [ ] `.class`
- [x] `a`
- [ ] `#menu`
- [ ] `a:hover`

<details>
  <summary>Voir la réponse</summary>
  <p><code>a</code> ne compte qu'un élément : (0, 0, 1). <code>a:hover</code> ajoute une pseudo-classe (0, 1, 1), <code>.class</code> vaut (0, 1, 0) et <code>#menu</code> (1, 0, 0).</p>
</details>

---

**4. Lequel de ces sélecteurs est le plus spécifique ?**

- [ ] `.class`
- [ ] `a`
- [x] `#menu`
- [ ] `a:hover`

<details>
  <summary>Voir la réponse</summary>
  <p>Un id l'emporte sur n'importe quel nombre de classes et d'éléments : <code>#menu</code> vaut (1, 0, 0).</p>
</details>

---

**5. La spécificité s'écrit avec trois valeurs (a, b, c) : ids, classes et pseudo-classes, éléments. Quelle est celle de `#NewsBox a:hover` ?**

- [x] 1, 1, 1
- [ ] 1, 0, 2
- [ ] 0, 1, 1
- [ ] 1, 1, 0

<details>
  <summary>Voir la réponse</summary>
  <p>Un id (<code>#NewsBox</code>), une pseudo-classe (<code>:hover</code>) et un élément (<code>a</code>) : 1, 1, 1.</p>
</details>

---

**6. Quelle est la spécificité de `.intro h1` ?**

- [ ] 1, 1, 1
- [ ] 2, 1, 0
- [x] 0, 1, 1
- [ ] 0, 0, 2

<details>
  <summary>Voir la réponse</summary>
  <p>Une classe (<code>.intro</code>) et un élément (<code>h1</code>) : 0, 1, 1. Par comparaison, <code>header nav</code> vaut 0, 0, 2 (deux éléments).</p>
</details>

---

**7. Quelle est la spécificité de `#nav.active #mobile` ?**

- [ ] 1, 1, 1
- [x] 2, 1, 0
- [ ] 0, 1, 1
- [ ] 0, 0, 2

<details>
  <summary>Voir la réponse</summary>
  <p>Deux ids (<code>#nav</code>, <code>#mobile</code>) et une classe (<code>.active</code>) : 2, 1, 0. Par comparaison, <code>#carousel a:hover</code> vaut 1, 1, 1.</p>
</details>

---

**8. Quelles affirmations sont vraies concernant le sélecteur `.row > *` ?**

- [ ] Il s'applique uniquement si `*` est plus petit que l'élément ayant la classe `.row`.
- [ ] Il cible tous les éléments à l'intérieur du conteneur `.row`, à toutes les profondeurs.
- [x] Il cible tous les éléments qui sont des enfants directs du conteneur `.row`.
- [x] Il est utile pour gérer les éléments enfants d'un conteneur Flexbox.

<details>
  <summary>Voir la réponse</summary>
  <p><code>&gt;</code> est le combinateur d'enfant direct : il ne descend que d'un niveau, contrairement à l'espace (<code>.row *</code>) qui vise tous les descendants. Ce sont justement les enfants directs qui deviennent des éléments flex ou grid.</p>
</details>

---

**9. Quelles affirmations concernant la spécificité sont vraies ?**

- [x] Le mot-clé `!important` donne la priorité à une déclaration, quelle que soit la spécificité des autres règles.
- [ ] La spécificité n'a plus d'importance dans les navigateurs modernes.
- [x] En cas de conflit entre deux styles, la spécificité détermine quel style est appliqué.
- [x] Le sélecteur d'id a une spécificité élevée.

<details>
  <summary>Voir la réponse</summary>
  <p>Quand deux règles visent le même élément, la plus spécifique l'emporte, et un id pèse plus que n'importe quel nombre de classes. <code>!important</code> passe par-dessus : la déclaration l'emporte sur toutes celles qui n'ont pas <code>!important</code>, même plus spécifiques. Entre deux déclarations <code>!important</code>, c'est de nouveau la spécificité qui décide. À utiliser avec modération, car cela rend le CSS difficile à maintenir.</p>
</details>

---

**10. La spécificité ne concerne que les propriétés qui règlent la mise en page.**

- [ ] Vrai.
- [x] Faux.

<details>
  <summary>Voir la réponse</summary>
  <p>Faux. La spécificité départage deux règles en conflit pour n'importe quelle propriété : couleur, typographie, marges, affichage… Elle dépend du sélecteur, pas de la propriété.</p>
</details>
