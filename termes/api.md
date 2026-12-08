---
id: api
fr: "API"
en: "API (Application Programming Interface)"
de: "API (Programmierschnittstelle)"
categories: [web]
voir-aussi: [web-app, optimisation-attente]
ne-pas-confondre: []
sources:
  - source: fondamentaux-design-interactif
    citation-fr: "Élément logiciel ou outil qui permet aux logiciels de se «parler». Ainsi, une API Google permet à un programmeur de connecter son site web aux données de Google et d'afficher le contenu Google sur sa page."
  - source: fundamentals-interactive-design
    citation-en: "A software component or tool that allows software to ‘talk’ to each other. So a Google API allows a programmer to connect their website to Google's data and to pull that content from Google onto their page."
  - source: back-office-glossaire
    entree: "API, Ajax"
  - source: qualite-web
    citation-fr: "Utilisation de JavaScript pour la gestion des requêtes, permettant d'optimiser la gestion des contenus dynamiques en limitant les échanges client/serveur à la seule partie concernée de la page."
statut: brouillon
statut-en: brouillon
statut-de: brouillon
---
Interface qui permet à des programmes de communiquer entre eux selon des règles définies. Sur le web, une API permet par exemple de récupérer des données (météo, horaires, contenus d'un CMS) au format JSON pour les afficher sur un site, ou de publier depuis une autre application. Avec fetch() en JavaScript (autrefois appelé AJAX), une page interroge une API en arrière-plan et met à jour une partie de son contenu sans se recharger : suggestions de recherche, bouton « charger plus ».

## EN

An interface that lets programs communicate with each other according to defined rules. On the web, an API can for example provide data (weather, timetables, CMS content) in JSON format to display on a site, or let you publish from another application. With fetch() in JavaScript (formerly called AJAX), a page queries an API in the background and updates part of its content without reloading: search suggestions, a 'load more' button.

## DE

Eine Schnittstelle, über die Programme nach festgelegten Regeln miteinander kommunizieren. Im Web liefert eine API zum Beispiel Daten (Wetter, Fahrpläne, Inhalte aus einem CMS) im JSON-Format, die man auf einer Website anzeigt, oder ermöglicht das Veröffentlichen aus einer anderen Anwendung. Mit fetch() in JavaScript (früher AJAX genannt) fragt eine Seite eine API im Hintergrund ab und aktualisiert einen Teil ihres Inhalts, ohne neu zu laden: Suchvorschläge, «Mehr laden»-Button.
