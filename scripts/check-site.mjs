import { readdir } from 'node:fs/promises'
import { join } from 'node:path'
import { chromium } from 'playwright-core'
import axe from 'axe-core'

async function htmlFiles(path) {
  const files = await readdir(path, { withFileTypes: true })
  const nested = await Promise.all(files.map(async (file) => {
    const name = join(path, file.name)
    if (file.isDirectory()) return htmlFiles(name)
    return name.endsWith('.html') && file.name !== '404.html' ? [name] : []
  }))
  return nested.flat()
}

const host = process.env.COURSE_TEST_URL || 'http://127.0.0.1:4173/'
const prefix = 'docs/.vitepress/dist/'
const routes = (await htmlFiles(prefix)).map((path) => path.slice(prefix.length))
const browser = await chromium.launch({
  executablePath: process.env.CHROMIUM_PATH || undefined,
  args: ['--no-sandbox']
})
const page = await browser.newPage()
const failures = []
const anchors = new Map()
const links = new Set()
const errors = new Set()
page.on('pageerror', (error) => errors.add(error.message))

try {
  for (const width of [390, 1440]) {
    await page.setViewportSize({ width, height: 900 })
    for (const route of routes.sort()) {
      const url = new URL(route.replace(/(^|\/)index\.html$/, '$1'), host).href
      const response = await page.goto(url)
      if (!response?.ok()) failures.push(`${url} returned ${response?.status()}`)
      const info = await page.evaluate(() => ({
        headings: document.querySelectorAll('#VPContent h1').length,
        language: document.documentElement.lang,
        width: document.documentElement.scrollWidth,
        mathErrors: document.querySelectorAll('mjx-merror, [data-mml-node="merror"]').length,
        ids: Array.from(document.querySelectorAll('[id]'), (el) => el.id),
        links: Array.from(document.querySelectorAll('a[href]'), (el) => el.href)
      }))
      if (info.headings !== 1 || info.language !== 'fr-CA' || info.width > width || info.mathErrors) {
        failures.push(`${route} at ${width}: invalid heading, language, overflow or equation ${JSON.stringify([info.headings, info.language, info.width, info.mathErrors])}`)
      }
      if (width === 390) {
        anchors.set(new URL(url).pathname, new Set(info.ids))
        for (const link of info.links) links.add(link)
      }
      await page.evaluate(axe.source)
      const violations = await page.evaluate(async () => (await window.axe.run({
        runOnly: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa']
      })).violations.map(({id, nodes}) => `${id} (${nodes.map((node) => node.target.join(' ')).join(', ')})`))
      for (const violation of violations) failures.push(`${route} at ${width}: ${violation}`)
    }
  }
  for (const href of links) {
    const link = new URL(href)
    if (link.origin !== new URL(host).origin) continue
    const ids = anchors.get(link.pathname.replace(/(^|\/)index\.html$/, '$1'))
    if (!ids || (link.hash && !ids.has(decodeURIComponent(link.hash.slice(1))))) failures.push(`Broken link: ${link.href}`)
  }

  await page.setViewportSize({ width: 390, height: 900 })
  await page.goto(host)
  await page.keyboard.press('Tab')
  const skip = await page.locator(':focus').getAttribute('href')
  if (skip !== '#VPContent') failures.push(`Unexpected first focus: ${skip}`)
  await page.keyboard.press('Enter')
  await page.getByRole('link', {name: 'Commencer par les bases'}).click()
  await page.waitForURL('**/cours/bases.html')
  await page.locator('.pager-link.next').click()
  await page.waitForURL('**/cours/mathematiques.html')
  await page.goto(new URL('premiere-enquete.html', host).href)
  await page.waitForURL('**/premiere-enquete.html')
  const advance = page.getByRole('button', {name: 'Exécuter l’étape suivante'})
  for (let index = 0; index < 4; index++) await advance.click()
  await page.getByRole('status').filter({hasText: 'Incident reproduit'}).waitFor()
  await page.getByLabel('Implémentation').selectOption('atomic')
  for (let index = 0; index < 4; index++) await advance.click()
  await page.getByRole('status').filter({hasText: 'Une confirmation et un refus'}).waitFor()
  await page.getByLabel('Créneau de B').selectOption('adjacent')
  for (let index = 0; index < 4; index++) await advance.click()
  await page.getByRole('status').filter({hasText: 'Deux confirmations sur des créneaux qui se suivent'}).waitFor()
  await page.getByRole('button', {name: 'Parcours et contenu'}).click()
  await page.getByRole('link', {name: 'Apprentissage automatique', exact: true}).click()
  await page.waitForURL('**/cours/ml.html')
  await page.getByRole('button', {name: 'Rechercher', exact: true}).click()
  await page.getByRole('searchbox').fill('rétropropagation')
  await page.getByRole('listbox').getByRole('option').first().waitFor()
  await page.keyboard.press('Escape')
  await page.getByRole('searchbox').waitFor({state: 'hidden'})

  for (const [slug, initial, key, expected] of [
    ['mathematiques', '60 min', 'End', 'peuvent être confirmées'],
    ['probabilites', '26,9', 'Home', '15,4']
  ]) {
    await page.goto(new URL('cours/' + slug + '.html', host).href)
    const panel = page.locator('figure.experiment')
    await panel.getByText(initial, {exact: false}).first().waitFor()
    await panel.getByRole('slider').press(key)
    await panel.locator('[aria-live]').filter({hasText: expected}).waitFor()
  }

  for (const error of errors) failures.push(`Browser error: ${error}`)
  if (failures.length) throw new Error(failures.join('\n'))
  console.log(`${routes.length} pages, two viewports, internal links and anchors, search, keyboard entry and WCAG axe checks passed.`)
} finally {
  await browser.close()
}
