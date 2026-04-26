# Darneo — Référence Projet (Source de vérité)

## Résumé
Darneo (darneo.ma) est un projet orienté **marketplace / annuaire** au Maroc.
Objectif: acquisition SEO + conversion (leads) via pages catégories, pages villes/quartiers, fiches, contenus.

## Stack (à figer)
- **Front**: [À COMPLÉTER: Next.js / Astro / WordPress / hybride]
- **Rendu**: [À COMPLÉTER: SSR/SSG/ISR]
- **Styles**: [À COMPLÉTER: Tailwind / CSS modules / design system CSS]
- **Backend**: [À COMPLÉTER: API routes / PHP / headless CMS]
- **Analytics**: [À COMPLÉTER: GA4 / GSC / autre]
- **Hébergement**: [À COMPLÉTER: Vercel / Hostinger]

## Principes produit
- **SEO-first**: structure propre, contenu utile, performance, maillage.
- **Conversion**: CTA visibles, formulaires courts, réassurance.
- **Qualité**: pas de duplication de contenu, pas de pages “vides”.

## Conventions de nommage
- **Routes / URLs**: minuscules, tirets, sans accents.
  - Ex: `/villes/agadir`, `/quartiers/bensergao`, `/annonces/appartement-agadir`.
- **Fichiers**:
  - Pages: `kebab-case` (ex: `off-market`, `mentions-legales`)
  - Composants: `PascalCase` (ex: `Header`, `ListingCard`)
- **Assets**: `assets/` + noms explicites (ex: `hero-agadir.jpg`).

## Identité visuelle (référence rapide)
- **Couleurs**: voir `/docs/design.md`
- **Typo**: voir `/docs/design.md`
- **Iconographie**: [À COMPLÉTER: Material Symbols / SVG]

## Ton éditorial (résumé)
- Français, direct, premium mais accessible.
- “Vous” (pas de tutoiement).
- Promesses vérifiables, éviter le flou marketing.
- Voir `/docs/content.md`

## Dossier `/docs` (à relire à chaque session)
- `/docs/design.md`: design system
- `/docs/seo.md`: SEO & meta
- `/docs/content.md`: contenu & articles
- `/docs/components.md`: composants récurrents (structure)

## Règles de travail (important)
- **Toujours relire** `PROJECT.md` + la doc concernée avant toute modif.
- **Ne pas dupliquer**: si une règle existe dans `/docs`, on référence, on n’écrit pas une variante.
- **Placeholders**: `[À COMPLÉTER]` si info manquante.

