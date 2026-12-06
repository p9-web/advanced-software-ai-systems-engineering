import { defineConfig } from 'vitepress'

const sidebar = [
  {
    "text": "Fondements",
    "items": [
      {
        "text": "Mesurer et comparer",
        "link": "/cours/bases"
      },
      {
        "text": "Mathématiques",
        "link": "/cours/mathematiques"
      },
      {
        "text": "Probabilités et statistiques",
        "link": "/cours/probabilites"
      },
      {
        "text": "Algorithmique",
        "link": "/cours/algorithmes"
      }
    ]
  },
  {
    "text": "Construire un service fiable",
    "items": [
      {
        "text": "Backend et systèmes",
        "link": "/cours/systemes"
      },
      {
        "text": "Méthodes formelles",
        "link": "/cours/formel"
      },
      {
        "text": "Concurrence et distribution",
        "link": "/cours/distribution"
      },
      {
        "text": "Rejouer l’incident",
        "link": "/premiere-enquete"
      },
      {
        "text": "P1 · Réservation",
        "link": "/projets/reservation"
      }
    ]
  },
  {
    "text": "Faire fonctionner le service",
    "items": [
      {
        "text": "Ingénierie des données",
        "link": "/cours/donnees"
      },
      {
        "text": "Observabilité et SRE",
        "link": "/cours/exploitation"
      },
      {
        "text": "P2 · Exploitation",
        "link": "/projets/exploitation"
      }
    ]
  },
  {
    "text": "Apprendre à partir des données",
    "items": [
      {
        "text": "Méthodologie expérimentale",
        "link": "/cours/experimentation"
      },
      {
        "text": "Apprentissage automatique",
        "link": "/cours/ml"
      },
      {
        "text": "Apprentissage profond",
        "link": "/cours/deep"
      },
      {
        "text": "Évaluation scientifique de l’IA",
        "link": "/cours/evaluation"
      },
      {
        "text": "P3 · Maintenance",
        "link": "/projets/maintenance"
      }
    ]
  },
  {
    "text": "Passer de la prédiction à la décision",
    "items": [
      {
        "text": "IA symbolique",
        "link": "/cours/symbolique"
      },
      {
        "text": "Optimisation et décision",
        "link": "/cours/decision"
      },
      {
        "text": "P4 · Décision",
        "link": "/projets/decision"
      }
    ]
  },
  {
    "text": "Repères",
    "items": [
      {
        "text": "Vue d’ensemble des projets",
        "link": "/projets/"
      },
      {
        "text": "Référentiels et diagnostic",
        "link": "/conception"
      },
      {
        "text": "Journal et validation",
        "link": "/validation"
      }
    ]
  }
]

export default defineConfig({
  lang: 'fr-CA',
  title: 'Advanced Software & AI Systems Engineering',
  titleTemplate: 'Software & AI Systems Engineering',
  description: 'Formation par projets en ingénierie logicielle et en systèmes d’intelligence artificielle.',
  base: process.env.COURSE_BASE || '/',
  markdown: {math: true, theme: {light: 'github-light-high-contrast', dark: 'github-dark-high-contrast'}},
  themeConfig: {
    siteTitle: 'Software & AI Systems',
    nav: [
      {text: 'Commencer', link: '/cours/bases'},
      {text: 'Parcours', link: '/parcours'},
      {text: 'Cours', link: '/cours/bases'},
      {text: 'Projets', link: '/projets/'}
    ],
    sidebar,
    outline: {label: 'Sur cette page', level: [2, 3]},
    docFooter: {prev: 'Précédent', next: 'Suivant'},
    sidebarMenuLabel: 'Parcours et contenu',
    returnToTopLabel: 'Haut de page',
    darkModeSwitchLabel: 'Thème',
    langMenuLabel: 'Langue',
    skipToContentLabel: 'Aller au contenu',
    search: {
      provider: 'local',
      options: {translations: {
        button: {buttonText: 'Rechercher', buttonAriaLabel: 'Rechercher'},
        modal: {
          noResultsText: 'Aucun résultat',
          resetButtonTitle: 'Effacer la recherche',
          displayDetails: 'Afficher les détails',
          footer: {selectText: 'sélectionner', navigateText: 'naviguer', closeText: 'fermer'}
        }
      }}
    }
  }
})
