# Checklist Google Search Console — Vérification rendu JS
## Outil à utiliser : GSC > Inspection d'URL

### Articles à inspecter en priorité (copier-coller chaque URL dans GSC)

- [ ] https://www.darneo.ma/blog/cout-renovation-appartement-maroc-2025/
- [ ] https://www.darneo.ma/blog/budget-renovation-maroc-2026-prix-reels-calculs/
- [ ] https://www.darneo.ma/blog/prix-m2-achat-agadir-par-quartier-2026/
- [ ] https://www.darneo.ma/blog/mre-achat-immobilier-agadir-renovation-guide/
- [ ] https://www.darneo.ma/blog/entreprise-renovation-agadir-pourquoi-darneo/
- [ ] https://www.darneo.ma/blog/renovation-villa-maroc-guide-budget/
- [ ] https://www.darneo.ma/blog/renovation-appartement-maroc-guide-prix/
- [ ] https://www.darneo.ma/blog/devis-renovation-agadir-guide-2026/
- [ ] https://www.darneo.ma/blog/renovation-cuisine-maroc-guide-prix-2026/
- [ ] https://www.darneo.ma/blog/renovation-salle-de-bain-maroc-guide-2026/

## Que vérifier pour chaque URL dans GSC :
1. Cliquer "Inspecter l'URL" et attendre le rendu
2. Cliquer "Afficher la page testée" → onglet "HTML" 
   → vérifier que le contenu H1, H2 et tableaux sont présents
3. Cliquer "Captures d'écran" → vérifier que la page s'affiche 
   correctement visuellement
4. Si le HTML ne contient que "Chargement de l'article..." → 
   le rendu JS échoue → passer à la Correction 12 (SSR)
5. Si le contenu est présent → le rendu JS fonctionne → 
   soumettre à l'indexation via "Demander l'indexation"

## URLs en erreur confirmées (déjà identifiées) :
- [ ] Corriger et resoumettre : 
      darneo.ma/blog/cout-renovation-appartement-maroc-2026/
      ?article=cout-renovation-appartement-maroc-2026

## Actions post-vérification :
- [ ] Soumettre le sitemap dans GSC : 
      https://www.darneo.ma/sitemap.xml
- [ ] Vérifier la couverture d'index : GSC > Couverture > Erreurs
- [ ] Vérifier les Core Web Vitals : GSC > Expérience > 
      Signaux Web essentiels
