# SEO, Checklist DARNÉO (darneo.ma)

Récapitulatif des actions réalisées dans le dépôt et des étapes à faire côté production / outils.

## Réalisé (code)

1. **Blog en HTML statique**, `npm run build` exécute `build.js` → `generate-blog.js` puis `scripts/generate-sitemap.js`. Chaque article est servi sous `blog/<slug>/index.html` avec contenu, `<title>`, meta description et maillage interne dans le HTML initial. Le gabarit `article.html` reste en `noindex` si configuré ainsi (vérifier le fichier).
2. **Sitemap**, `sitemap.xml` à la racine, généré automatiquement (pages statiques, `renovation-*.html`, articles blog). Base d’URL : `https://www.darneo.ma`.
3. **robots.txt**, `Allow: /`, pas de blocage blog/services ; sitemaps `www` + apex déclarés.
4. **Hiérarchie H1**, Homepage : un seul `<h1>` (section héro) ; section « solution » en `<h2>`. Pages clés vérifiées (services, devis, réalisations, FAQ, MRE, contact) : un H1.
5. **Title & meta description**, Valeurs cibles appliquées sur `index.html`, `services.html`, `realisations.html`, `devis.html`, `mre.html`, `faq.html` ; articles générés avec titre + Agadir/Maroc via le script blog.
6. **Schema.org**, `HomeAndConstructionBusiness` (JSON-LD) ajouté dans le `<head>` des pages mises à jour (services, devis, réalisations, mre, faq, + index si déjà présent). `BreadcrumbList` sur pages internes concernées. `FAQPage` sur `faq.html` (structure HTML du `<head>` corrigée : JSON-LD et CSS n’étaient plus mélangés).
7. **NAP**, Harmonisation sur `+212 642 599 470` et `https://wa.me/212642599470` sur les pages principales et articles régénérés. *(Un fichier hors site dans `stitch_darneo_services/` peut encore contenir un faux numéro +33, ne pas déployer ce dossier tel quel.)*
8. **Hreflang**, `fr` / `fr-MA` / `ar` (quand `ar/*.html` existe) / `x-default` sur les pages qui l’avaient. Commentaires HTML sur `mre.html` et `faq.html` : pas de version AR statique → pas de `hreflang="ar"` effectif tant qu’il n’y a pas de fichier dédié.
9. **Open Graph & Twitter**, Ajoutés ou alignés (image canonique `https://www.darneo.ma/assets/hero-visual-new.png`, `og:locale` `fr_MA`) sur services, devis, réalisations, mre, faq.
10. **Maillage interne**, Grille « Expertises clés » sur `index.html` : liens vers `services.html#plomberie` et `services.html#exterieur` ; ancres `id="plomberie"` et `id="exterieur"` + `scroll-mt-28` sur `services.html`. Articles blog : liens contextuels gérés par `generate-blog.js`.
11. **Canonical**, Conservé / aligné sur `https://www.darneo.ma/...` sur les pages éditées.

## À faire manuellement (production & outils)

- **Image Open Graph / schema**, Déposer un fichier réel à l’URL publique `https://www.darneo.ma/assets/hero-visual-new.png` (actuellement absente du dépôt) ou mettre à jour toutes les références vers une image existante (OG, Twitter, JSON-LD `image`).
- **Google Search Console**, Soumettre / mettre à jour le sitemap `https://www.darneo.ma/sitemap.xml` ; inspecter quelques URLs `blog/.../` et `renovation-...html` après déploiement ; vérifier la version canonique (www vs non-www) et les redirections 301 si besoin.
- **Pages AR**, Créer `ar/mre.html`, `ar/faq.html`, etc. si vous voulez un `hreflang="ar"` valide, puis ajouter les balises `alternate` correspondantes sur les pages FR.
- **Déploiement**, Après modification de `articles-data.js` ou du template blog : `npm run build` puis uploader `blog/`, `sitemap.xml`, et les HTML modifiés.
- **Contrôles rapides post-déploiement**, Test « affichage sans JS » sur 2–3 articles et une page quartier ; rich results test (FAQ, LocalBusiness) ; lien WhatsApp et `tel:` sur une page contact/footer.

## Commandes utiles

```bash
npm run build      # articles statiques + sitemap.xml
npm run generate-blog
npm run sitemap
```

---

*Document généré dans le cadre du chantier SEO technique, avril 2026.*
