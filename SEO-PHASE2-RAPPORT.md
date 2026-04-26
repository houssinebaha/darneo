# SEO Phase 2 — Rapport final

<!--
ÉTAPE 0 — ANALYSE (réponses)

1. Stack : site majoritairement en HTML statique, CSS (fichiers locaux + Tailwind CDN sur plusieurs pages), JavaScript vanilla pour l’i18n, le blog dynamique (article.html) et utilitaires. Pas de framework type React/Next sur le site livré.

2. Articles blog : contenu principal dans articles-data.js (objet articles côté client). article.html charge l’article via paramètre d’URL (?article=) et du JS. Les URLs indexables /blog/<slug>/ sont des index.html statiques générés par generate-blog.js à partir du même fichier de données.

3. Pages quartiers : fichiers HTML distincts à la racine (renovation-*-agadir.html), pas de route SPA.

4. Layout partagé : pas de moteur de template unique ; en-tête et pied sont répétés par page (template article-template.html utilisé comme source pour la génération statique du blog).

5. Schema JSON-LD : déjà présent sur plusieurs pages avant cette phase ; consolidation vers HomeAndConstructionBusiness @id https://www.darneo.ma/#business + FAQPage là où une FAQ est visible.

6. Build : scripts Node (build.js, generate-blog.js, generate-sitemap.js, etc.) ; pas de bundler Webpack/Vite pour le site statique principal.
-->

## Corrections appliquées

- [x] **Correction 9** : fichier `data/quartiers.json` (données par quartier) + 10 pages `renovation-*-agadir.html` enrichies (9 quartiers demandés + Bensergao).  
  **Blocs ajoutés par page** : `quartier-profil`, `travaux-frequents`, `realisation-exemple`, `budget-delais`, `quartiers-proches` ; balise `canonical` unique par page.

- [x] **Correction 10 — LocalBusiness** : schéma global dans `data/schema-base.js` ; injection ou remplacement sur les pages HTML via `scripts/inject-global-business-schema.js` (67 fichiers mis à jour lors de l’exécution) + `index.html` (bloc `LocalBusiness` retiré du `@graph` dupliqué) + `article.html` / `article-template.html`.  
  **Fichiers** : tous les `.html` du dépôt parcourus par le script (hors sauvegardes type `*.backup*`), en particulier pages racine, `blog/**/index.html`, `ar/*.html`, landing `estimation-travaux-agadir`, `renovation-appartement-agadir`, `riad-renovation-agadir`, `domotique/`, etc. **Une seule entité** avec `@id` `https://www.darneo.ma/#business` par page dans le script `darneo-global-business` (ou équivalent `darneo-home-business` sur l’accueil).

- [x] **Correction 10 — FAQPage** : conservé ou présent sur les pages avec section FAQ visible — `index.html`, `faq.html`, 10 pages `renovation-*-agadir.html`, et les landings qui exposent une FAQ (`estimation-travaux-agadir/index.html`, `renovation-appartement-agadir/index.html`, `riad-renovation-agadir/index.html`). **Pas** de `FAQPage` sur `realisations.html` ni sur les articles statiques `blog/**` (pas de schéma FAQ injecté là).

- [x] **Correction 11** : mécanisme identifié — `article.html` + `articles-data.js` (chargement client, pas d’API externe pour le corps des articles) ; ajouts `<noscript>`, `<meta name="fragment" content="!">` sur `article.html` et `article-template.html` (propagés aux pages blog régénérées). Fichier **`GSC-CHECKLIST.md`** à la racine avec les 10 URLs et les étapes GSC demandées.

- [x] **Correction 12** : le dépôt utilisait déjà la génération statique (`generate-blog.js` + `articles-data.js`). **Ajouts** : `scripts/generate-blog.js` (délégation vers le générateur racine), script npm **`build:blog`** dans `package.json`, régénération des pages sous `blog/<slug>/index.html`. Fichier **`MIGRATION-NEXTJS.md`** (plan de migration documentaire, sans migration effectuée).

## Fichiers créés ou mis à jour (liste utile)

- `data/quartiers.json` (données quartiers — Correction 9)
- `data/schema-base.js` (schéma entreprise — Correction 10)
- `scripts/inject-global-business-schema.js` (injection / normalisation `#business`)
- `scripts/generate-blog.js` + `package.json` (`build:blog`)
- `GSC-CHECKLIST.md`
- `MIGRATION-NEXTJS.md`
- `SEO-PHASE2-RAPPORT.md` (ce fichier)
- `generate-blog.js` (fallback injection `#business` si template sans marqueur)

## Prochaines actions manuelles requises

1. Ouvrir GSC et suivre la checklist `GSC-CHECKLIST.md`.
2. Lancer `npm run build:blog` (ou `node generate-blog.js`) après toute modification d’`articles-data.js` ou d’`article-template.html`.
3. Valider les schémas sur https://validator.schema.org/
4. Soumettre / vérifier le sitemap dans GSC : `https://www.darneo.ma/sitemap.xml`
