import { defineConfig } from 'vitepress'

const lessons = [
  ['Mathématiques', 'mathematiques'],
  ['Probabilités et statistiques', 'probabilites'],
  ['Algorithmique', 'algorithmes'],
  ['Backend et systèmes', 'systemes'],
  ['Concurrence et distribution', 'distribution'],
  ['Méthodes formelles', 'formel'],
  ['Ingénierie des données', 'donnees'],
  ['Observabilité et SRE', 'exploitation'],
  ['Méthodologie expérimentale', 'experimentation'],
  ['Apprentissage automatique', 'ml'],
  ['Apprentissage profond', 'deep'],
  ['IA symbolique', 'symbolique'],
  ['Optimisation et décision', 'decision'],
  ['Évaluation scientifique de l’IA', 'evaluation']
]
const projects = [
  ['Vue d’ensemble', ''],
  ['Réservation', 'reservation'],
  ['Exploitation', 'exploitation'],
  ['Maintenance', 'maintenance'],
  ['Décision', 'decision']
]
const sidebar = [
  {text: 'Parcours', items: [
    {text: 'Première enquête', link: '/premiere-enquete'},
    {text: 'Missions et progression', link: '/parcours'},
    {text: 'Référentiels et diagnostic', link: '/conception'},
    {text: 'Journal et validation', link: '/validation'}
  ]},
  {text: 'Cours', items: lessons.map(([text, slug]) => ({text, link: '/cours/' + slug}))},
  {text: 'Projets', items: projects.map(([text, slug]) => ({text, link: '/projets/' + slug}))}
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
      {text: 'Commencer', link: '/premiere-enquete'},
      {text: 'Parcours', link: '/parcours'},
      {text: 'Cours', link: '/cours/mathematiques'},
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
