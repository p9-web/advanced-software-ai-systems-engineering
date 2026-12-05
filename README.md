# Advanced Software & AI Systems Engineering

Cours francophone par projets. L’entrée du site est dans [docs/index.md](docs/index.md), le parcours dans [docs/parcours.md](docs/parcours.md) et les laboratoires Python dans [examples](examples).

## Démarrage

Prérequis locaux. Node.js 24, npm et Python 3.11 ou supérieur.

```sh
npm ci
npm run dev
bash scripts/check-examples.sh
```

Pour reproduire le contrôle du site avec Chromium, lance les commandes suivantes depuis la racine. Si Chromium est déjà installé, passe son chemin exécutable via `CHROMIUM_PATH` à la place de l’installation.

```sh
npx playwright-core install chromium
npm run build
npm run preview -- --host 127.0.0.1 --port 4173 --strictPort
```

Dans un autre terminal, lance `npm run test:site`. Les pages compilées se trouvent dans `docs/.vitepress/dist`. Pour servir sous un préfixe, fournis `COURSE_BASE` au build et à la prévisualisation, et l’adresse complète du préfixe via `COURSE_TEST_URL` au test.

## GitHub Pages

Le workflow `.github/workflows/pages.yml` vérifie les PR et les commits sur `main`, puis publie l’artefact des commits sur `main`. Le dépôt doit utiliser GitHub Actions comme source dans Settings → Pages. Le préfixe est dérivé du nom du dépôt. Vérifier l’URL indiquée par le job de déploiement et y ouvrir l’accueil, une leçon et un projet.

## Archive livrée

Le dossier `site` de l’archive contient le site compilé. Après extraction, lance `python3 -m http.server 8080 --directory site` depuis la racine de l’archive, puis ouvre [le cours](http://localhost:8080/advanced-software-ai-systems-engineering/). L’archive contient aussi les sources sous `sources` et leur historique Git dans `cours.bundle`.
