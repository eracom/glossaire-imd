---
id: ui-ux-bases
titre: UI et UX — bases
matiere: uiux
termes: [user-experience, user-interface, affordance, loi-de-fitts, persona, user-testing, heuristic-evaluation, user-flow, user-journey, wireframe, mobile-first, alternative-textuelle, modal, optimisation-attente, breadcrumb, design-emotionnel]
niveau: 1
---

**1. Quelle affirmation décrit le mieux la relation entre UX et UI ?**

- [x] L’UX concerne l’expérience globale d’un produit, l’UI en est la partie visible et interactive.
- [ ] L’UX concerne le design pour mobile, l’UI le design pour ordinateur.
- [ ] L’UX et l’UI sont deux noms pour la même chose.
- [ ] L’UI s’occupe de la recherche utilisateur, l’UX des couleurs et des icônes.

<details>
  <summary>Voir la réponse</summary>
  <p>L’expérience utilisateur (UX) englobe la recherche, l’architecture de l’information, les parcours et les tests : est-ce utile, facile, agréable ? L’interface (UI) en est une partie : l’apparence et le comportement des écrans, boutons, menus, typographies et couleurs.</p>
</details>

---

**2. Que désigne l’affordance d’un élément d’interface ?**

- [x] Sa capacité à suggérer lui-même son usage
- [ ] Son coût de développement
- [ ] Sa vitesse de chargement
- [ ] Sa conformité aux règles d’accessibilité

<details>
  <summary>Voir la réponse</summary>
  <p>Sa capacité à suggérer son usage : un bouton en relief invite à appuyer, un texte souligné en couleur invite à cliquer. Quand l’affordance est faible, l’utilisateur ne sait pas ce qui est interactif ; c’est un reproche souvent fait au flat design.</p>
</details>

---

**3. Selon la loi de Fitts, de quoi dépend le temps nécessaire pour atteindre une cible (un bouton, par exemple) ?**

- [x] De sa distance et de sa taille
- [ ] De sa couleur et de son contraste
- [ ] De son texte et de sa langue
- [ ] Du nombre de pages visitées avant

<details>
  <summary>Voir la réponse</summary>
  <p>De sa distance et de sa taille : plus une cible est grande et proche, plus elle est rapide à atteindre. D’où des boutons importants assez grands, des zones tactiles d’au moins 44 px environ et des actions liées placées près les unes des autres.</p>
</details>

---

**4. Qu’est-ce qu’un persona ?**

- [x] Un personnage fictif mais réaliste, construit à partir de recherches, qui représente un groupe d’utilisateurs typiques
- [ ] Un vrai client qui teste le produit avant sa sortie
- [ ] L’avatar que l’utilisateur choisit dans son profil
- [ ] Le personnage d’une mascotte de marque

<details>
  <summary>Voir la réponse</summary>
  <p>Un personnage fictif mais réaliste (âge, contexte, objectifs, frustrations), construit à partir d’entretiens et de données. On s’y réfère pendant tout le projet pour décider en fonction des besoins réels plutôt que de ses propres goûts.</p>
</details>

---

**5. Lors d’un test utilisateur, combien de participants suffisent souvent à révéler la majorité des problèmes importants ?**

- [x] Environ 5
- [ ] 1 seul
- [ ] Au moins 50
- [ ] Au moins 500

<details>
  <summary>Voir la réponse</summary>
  <p>Environ 5, selon une recommandation de Jakob Nielsen. Au-delà, on retrouve surtout les mêmes problèmes : mieux vaut corriger, puis refaire un petit test. Les études quantitatives (comme un test A/B) demandent en revanche beaucoup plus de participants.</p>
</details>

---

**6. Une évaluation heuristique par des experts remplace les tests avec de vrais utilisateurs.**

- [ ] Vrai.
- [x] Faux.

<details>
  <summary>Voir la réponse</summary>
  <p>Faux. L’évaluation heuristique confronte l’interface à des principes reconnus, comme les 10 heuristiques de Nielsen. Elle est rapide et peu coûteuse, mais elle ne montre pas comment de vraies personnes du public cible se comportent : les deux méthodes se complètent.</p>
</details>

---

**7. Quelle est la différence entre un flux utilisateur (user flow) et un parcours utilisateur (user journey) ?**

- [x] Le flux détaille les écrans et actions d’une tâche précise ; le parcours couvre toute l’expérience avec un service, émotions et points de contact compris.
- [ ] Le flux concerne les applications mobiles, le parcours les sites web.
- [ ] Le parcours détaille les écrans d’une tâche précise ; le flux couvre toute l’expérience avec un service.
- [ ] Il n’y a aucune différence.

<details>
  <summary>Voir la réponse</summary>
  <p>Le flux utilisateur enchaîne écrans et actions pour une tâche (s’inscrire, acheter) et sert à concevoir les écrans. Le parcours utilisateur (customer journey map) suit la personne sur tous les points de contact (site, magasin, e-mail), avec ses pensées et émotions, pour repérer les moments de frustration.</p>
</details>

---

**8. Que montre un wireframe ?**

- [x] La structure de la page et la place des contenus, sans couleurs ni images définitives
- [ ] Le design final, prêt à être développé
- [ ] Le code HTML de la page
- [ ] Les statistiques de visite de la page

<details>
  <summary>Voir la réponse</summary>
  <p>La structure, la hiérarchie et la place des contenus et fonctions, avec des boîtes grises et des textes fictifs. Il permet de valider l’organisation avant de travailler l’apparence, qui viendra avec le prototype haute définition.</p>
</details>

---

**9. Que signifie la démarche « mobile first » ?**

- [x] Concevoir d’abord pour les petits écrans, puis enrichir la mise en page pour les plus grands
- [ ] Ne développer qu’une application mobile, sans site web
- [ ] Afficher en priorité les publicités sur mobile
- [ ] Tester le site uniquement sur smartphone

<details>
  <summary>Voir la réponse</summary>
  <p>Concevoir d’abord pour le mobile, ce qui oblige à prioriser l’essentiel, puis enrichir pour les écrans plus larges. En CSS, on écrit les styles de base pour le mobile et on ajoute des media queries <code>min-width</code>.</p>
</details>

---

**10. Quelle alternative textuelle donner à une image purement décorative ?**

- [x] Un attribut alt vide : alt=""
- [ ] Le nom du fichier de l’image
- [ ] Le mot « image »
- [ ] Une description détaillée de l’image

<details>
  <summary>Voir la réponse</summary>
  <p>Un attribut <code>alt=""</code> vide : les lecteurs d’écran ignorent alors l’image au lieu de lire une information inutile. Pour une image qui porte du sens, l’alternative décrit sa fonction ou son contenu utile.</p>
</details>

---

**11. Qu’est-ce qui caractérise une fenêtre modale ?**

- [x] Elle s’affiche par-dessus la page et bloque l’interaction avec le reste jusqu’à ce qu’on la ferme ou qu’on réponde.
- [ ] Elle s’ouvre dans un nouvel onglet du navigateur.
- [ ] Elle reste fixée en bas de l’écran pendant le défilement.
- [ ] Elle ne s’affiche que sur mobile.

<details>
  <summary>Voir la réponse</summary>
  <p>Elle bloque le reste de la page tant qu’on ne l’a pas fermée. Efficace pour une confirmation ou une alerte, elle devient vite agaçante si elle interrompt sans raison, et doit pouvoir se fermer facilement, y compris au clavier. La lightbox en est un cas particulier.</p>
</details>

---

**12. Que sont les écrans squelettes (skeleton screens) ?**

- [x] Des écrans qui montrent la structure de la page pendant que le contenu se charge
- [ ] Des wireframes réalisés à la main
- [ ] Des pages d’erreur 404
- [ ] Des versions du site sans CSS

<details>
  <summary>Voir la réponse</summary>
  <p>Des blocs gris à la place des contenus, affichés pendant le chargement. Avec les indicateurs de progression et le chargement progressif, ils rendent l’attente plus supportable : le temps ressenti compte autant que le temps réel.</p>
</details>

---

**13. À quoi sert un fil d’Ariane (par exemple Accueil › Formations › IMD) ?**

- [x] À indiquer où l’on se trouve dans la hiérarchie du site et à remonter d’un niveau en un clic
- [ ] À afficher l’historique de toutes les pages visitées
- [ ] À guider l’utilisateur pas à pas dans un formulaire
- [ ] À lister les pages destinées aux moteurs de recherche

<details>
  <summary>Voir la réponse</summary>
  <p>Il montre la position de la page dans la hiérarchie du site, pas l’historique de navigation. Il aide à se repérer, surtout sur les sites profonds. La liste de pages pour les moteurs de recherche est le fichier sitemap.xml.</p>
</details>

---

**14. Selon Don Norman, à quels trois niveaux agit le design émotionnel ?**

- [x] Viscéral, comportemental, réflexif
- [ ] Visuel, sonore, tactile
- [ ] Attention, intérêt, désir
- [ ] Cognitif, social, économique

<details>
  <summary>Voir la réponse</summary>
  <p>Viscéral (la première impression esthétique), comportemental (le plaisir d’utilisation) et réflexif (le sens et l’image de soi). Micro-animations, illustrations et ton rédactionnel sont des leviers typiques. « Attention, intérêt, désir » sont les premières étapes du modèle AIDA, en marketing.</p>
</details>
