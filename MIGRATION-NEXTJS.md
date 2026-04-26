# Plan de migration Next.js — Blog DARNÉO

## Pourquoi Next.js ?
- Génération statique (SSG) avec getStaticProps + getStaticPaths
- Chaque article devient une page HTML pré-rendue
- Indexable par Google sans JS
- Déploiement Vercel gratuit

## Étapes de migration :
1. npx create-next-app@latest darneo-next
2. Déplacer les articles vers /content/blog/[slug].md
3. Créer /pages/blog/[slug].js avec getStaticPaths + getStaticProps
4. Migrer les composants Header/Footer existants
5. Configurer next.config.js avec output: 'export' pour HTML statique
6. Tester le rendu avec: npm run build && npm run start
7. Vérifier chaque URL dans GSC après déploiement

## Estimation : 2-3 jours de développement
