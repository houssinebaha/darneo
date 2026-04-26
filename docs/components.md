# Composants récurrents — Darneo (structure)

Objectif: définir des “blocs” réutilisables et cohérents (UI + contenu), pour pages SEO et pages conversion.

## Header (site)
- **Zones**:
  - Logo (lien `/`)
  - Nav principale: Catégories / Villes / Blog / À propos / Contact [À COMPLÉTER]
  - CTA principal: “Déposer une annonce” / “Obtenir un devis” [À COMPLÉTER]
- **Comportement**: sticky, menu mobile, focus states.

## Footer
- **Colonnes**:
  - À propos (résumé)
  - Liens: catégories, villes, blog
  - Légal: mentions, confidentialité
  - Contact: email/téléphone [À COMPLÉTER]
- **Microcopy**: réassurance + zone de service.

## Carte annonce (Listing Card)
- **Structure**
  - Image (ratio stable) + badges (nouveau / vérifié)
  - Titre (H3) + localisation
  - Prix (si applicable) + meta (surface, pièces, etc.)
  - CTA: “Voir” + “Contacter”
- **Règles**
  - cliquable (link wrapper) + accessibilité
  - pas de texte tronqué illisible
  - skeleton/loading state [À COMPLÉTER]

## Bouton CTA
- Variantes:
  - Primary (accent)
  - Secondary (outline)
  - Ghost (texte)
  - Icon button (si nécessaire)
- États: hover/active/disabled/loading
- Taille: `sm`, `md`, `lg` (à harmoniser)

## Section “Concept / How it works”
- 3–4 items:
  - icône
  - titre court
  - description 1–2 lignes

## Section “Trust / Réassurance”
- 3 items max:
  - icône
  - promesse
  - preuve / explication

## Formulaire lead
- Champs minimum (nom, tel/email, besoin)
- Validation + message de succès
- Mentions: consentement contact, confidentialité
- Anti-spam: [À COMPLÉTER: honeypot / rate limit / captcha]

