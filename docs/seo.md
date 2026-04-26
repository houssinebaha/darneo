# SEO — Darneo

## Objectif
Maximiser la visibilité organique (Google) et la conversion, sans duplication ni contenu faible.

## Templates title / meta (à adapter par type de page)
- **Accueil**
  - title: `Darneo — [À COMPLÉTER: promesse principale]`
  - description: `[À COMPLÉTER: 150–160 caractères]`
- **Catégorie**
  - title: `[Catégorie] au Maroc | Darneo`
  - description: `Trouvez [catégorie] au Maroc. Comparer, contacter, obtenir un devis.`
- **Ville / Quartier**
  - title: `[Catégorie] à [Ville/Quartier] | Darneo`
  - description: `Sélection de [catégorie] à [Ville/Quartier]. Infos, prix, conseils, contact.`
- **Fiche (annonce / profil)**
  - title: `[Nom] — [Catégorie] à [Ville] | Darneo`
  - description: `Détails, photos, localisation, contact.`
- **Article**
  - title: `[Titre] | Blog Darneo`
  - description: `[Chapeau / résumé]`

## Structure URL (règles)
- minuscules, tirets, sans accents, sans paramètres inutiles
- hiérarchie stable:
  - `/categories/[slug]`
  - `/villes/[slug]`
  - `/quartiers/[slug]`
  - `/annonces/[slug]`
  - `/blog/[slug]`
  - [À COMPLÉTER: structure finale]

## Open Graph & Twitter (minimum)
- `og:title`, `og:description`, `og:type`, `og:url`, `og:image`
- `twitter:card=summary_large_image`, `twitter:title`, `twitter:description`, `twitter:image`
- Image OG: 1200×630, poids optimisé, texte lisible.

## Données structurées (Schema.org)
- `Organization` / `LocalBusiness` (si applicable)
- `BreadcrumbList`
- `Article` (blog)
- `Product` / `Offer` (si annonces)
- `FAQPage` (pages FAQ)
- [À COMPLÉTER: types exacts selon modèle]

## Mots-clés cibles (référence)
- Thèmes: [À COMPLÉTER: marketplace/annuaire — quelles catégories ?]
- Géos: Maroc, régions, villes, quartiers (Agadir, etc.)
- Intentions:
  - “prix”, “devis”, “meilleur”, “comparatif”, “près de moi”
  - “à [ville]”, “à [quartier]”

## Règles anti-duplication
- 1 intention = 1 page
- canonical propre
- contenu unique (intro, FAQ, sections différenciantes)
- éviter pages auto-générées vides.

## Maillage interne
- Lier:
  - catégorie → villes/quartiers
  - fiche → catégorie + zone + contenus conseils
  - article → pages money + articles connexes
- ancres naturelles, variation (pas 100% exact match).

## Indexation / robots
- Par défaut: index/follow
- noindex: pages filtres, pages résultats sans valeur, tests, pages “empty”
- Sitemap: généré + soumis GSC.

