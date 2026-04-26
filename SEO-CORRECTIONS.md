# Rapport SEO — corrections 5 à 8 (darneo.ma)

Date de synthèse : 14 avril 2026.

---

## Étape 0 — Analyse (rappel)

| Élément | Constat |
|--------|---------|
| Fichiers HTML | Environ 70+ fichiers (racine, `blog/*/index.html`, `ar/*.html`, pages quartiers, etc.). |
| CMS / config | Site statique HTML ; pas de CMS. Scripts Python/JS (`generate-sitemap.py`, `articles-data.js`, etc.) pour génération / données. |
| Assets | Dossier `assets/` (dont `assets/realisations-luxe/` pour la galerie « luxe »). |
| `<title>` / meta description | Présents page par page dans le `<head>` de chaque HTML ; variantes longueur selon pages. |
| Navigation | Blocs header/footer répétés dans chaque fichier (pas de composant serveur unique). |

---

## Correction 5 — Titres et meta descriptions

### Fichiers modifiés dans cette passe

- `blog.html` — `<title>`, `<meta name="description">`, `<meta name="robots" content="index, follow">` (créé).
- `devis.html` — idem + alignement Open Graph / Twitter avec le `<title>` et la description.
- `mre.html` — idem + OG/Twitter.
- `faq.html` — idem + OG/Twitter.
- `a-propos.html` — `<title>`, description, `meta robots` (créé).
- `realisations.html` — `<title>`, description, OG/Twitter, `meta robots`, alts galerie, JSON-LD ImageGallery (voir correction 8).

### Ajustements par rapport au brief (limites 50–60 / 145–155 caractères)

- **`services.html`** : le titre demandé (« Services Rénovation Agadir — Clé en Main & Finitions | DARNÉO ») dépasse 60 caractères ; la version en place reste **« Services rénovation Agadir, clé en main & finitions \| DARNÉO »** (60 car.), avec la **meta description** demandée (145 car.).
- **`realisations.html`** : titre porté sur **« Réalisations rénovation Agadir — Photos chantiers \| DARNÉO »** (58 car.) ; **meta description** = texte demandé (155 car., plafond OK).
- **`devis.html`** : titre utilisateur « Devis Rénovation Agadir Gratuit Sous 48h \| DARNÉO » = 49 car. ; version retenue **« Devis Rénovation Agadir — gratuit sous 48h \| DARNÉO »** (51 car.) pour rester dans la plage 50–60.
- **`mre.html`** : **meta description** demandée = 144 car. ; ajout de **« pour vous. »** en fin de phrase → **154 car.** (plage 145–155).
- **`a-propos.html`** : titre demandé = 49 car. ; version retenue **« À propos DARNÉO — entreprise rénovation Agadir depuis 2015 »** (58 car.).

### Pages quartiers `renovation-*-agadir.html`

Déjà alignées (exemple vérifié : `renovation-founty-agadir.html`) : pattern titre **« Rénovation [Quartier] Agadir — Devis Gratuit 48h \| DARNÉO »**, meta type « Rénovation appartement et villa à [Quartier], Agadir… », `meta robots` présent.

**Fichiers concernés (10)** : `renovation-founty-agadir.html`, `renovation-tildi-agadir.html`, `renovation-talborjt-agadir.html`, `renovation-hay-mohammadi-agadir.html`, `renovation-cite-suisse-agadir.html`, `renovation-hay-riad-salam-agadir.html`, `renovation-hay-adrar-agadir.html`, `renovation-ait-melloul-agadir.html`, `renovation-dakhla-agadir.html`, `renovation-bensergao-agadir.html` (Bensergao : page quartier supplémentaire, non listée dans votre énumération mais traitée de la même façon).

### Articles `/blog/*/index.html`

**Non modifiés en masse** : la majorité des titres contiennent déjà **Agadir** ou **Maroc** et le suffixe **« \| DARNÉO Agadir »**, avec une longueur maîtrisée. Une reformulation fichier par fichier sortirait du principe « changements minimaux » sans liste d’articles ciblés.

### `meta name="robots" content="index, follow"` — pages où il a été **ajouté** (était absent)

- `blog.html`, `devis.html`, `mre.html`, `faq.html`, `a-propos.html`, `realisations.html`  
- (`services.html` et pages quartiers l’avaient déjà.)

---

## Correction 6 — Numéro de téléphone (Maroc)

### Occurrences corrigées (cette passe)

| Fichier | Modifications |
|---------|----------------|
| `articles-data.js` | 3 remplacements : affichage **+212 642-599 470** (bloc contact) et 2 listes « Téléphone » dans le contenu article. |
| `articles-data-server-check.js` | 1 lien **WhatsApp** `wa.me/212642599470`. |
| `articles-data-server-verify.js` | 2 liens **WhatsApp** `wa.me/212642599470`. |
| `apply-darneo-site-premium.py` | `WA_NUMBER = "212642599470"`. |

**Total substitutions ciblées (+33 / wa.me français / contenu)** : **7** (hors lignes de migration dans `generate-blog.js` qui remplacent encore d’anciennes chaînes à la génération).

### Vérifications

- **`robots.txt`** / **`sitemap.xml`** : aucun numéro français en dur.
- **`services.html`** : liens **tel:** / **wa.me** déjà en **212642599470** (passe antérieure).

### Non traité (hors périmètre du numéro réel DARNÉO)

- `stitch_darneo_services/darneo_website_footer/code.html` : contient un faux numéro **+33 1 23 45 67 89** (maquette Stitch), pas le +33 7 52… — laissé tel quel.

---

## Correction 7 — Ancres services

### `services.html` — les 6 `id` présents

| `id` | Rôle |
|------|------|
| `plomberie` | Carte Plomberie & salles de bain |
| `electricite` | Ancre après liste carte 1 |
| `peinture` | Ancre carte 1 |
| `carrelage` | Ancre carte 1 |
| `menuiserie` | Carte clé en main / cuisines |
| `isolation` | Isolation & façades (remplace l’ancien `exterieur` si présent) |

### `index.html`

Les 6 liens prestations pointent respectivement vers  
`#plomberie`, `#electricite`, `#peinture`, `#carrelage`, `#menuiserie`, `#isolation`.

---

## Correction 8 — Images galerie `assets/realisations-luxe/`

### Renommages (fichiers **.png** conservés, pas de conversion .jpg)

| Ancien | Nouveau |
|--------|---------|
| `luxe-01.png` | `renovation-salon-moderne-agadir.png` |
| `luxe-02.png` | `renovation-cuisine-agadir-darneo.png` |
| `luxe-03.png` | `renovation-salon-bois-lumiere-agadir.png` |
| `luxe-04.png` | `renovation-salle-de-bain-douche-agadir.png` |
| `luxe-05.png` | `renovation-salon-tv-boiseries-agadir.png` |
| `luxe-06.png` | `renovation-salon-bibliotheque-agadir.png` |
| `luxe-07.png` | `renovation-cuisine-premium-agadir.png` |
| `luxe-08.png` | `renovation-salon-baie-vitree-agadir.png` |
| `luxe-09.png` | `renovation-salon-design-agadir.png` |
| `luxe-10.png` | `renovation-terrasse-vue-agadir.png` |

### `realisations.html`

- `src` / `href` / `og:image` / `twitter:image` mis à jour vers les nouveaux noms.
- **Attributs `alt`** : alignés sur la liste fournie (10 images).
- **`meta name="robots" content="index, follow"`** ajouté si absent.
- **JSON-LD `@type: ImageGallery`** inséré **après** le bloc `#lux-gallery`, avant la lightbox.

### Fichiers non modifiés pour la galerie (hors consigne stricte « realisations.html »)

- **`ar/realisations.html`** : chemins d’images mis à jour lors d’une passe antérieure ; pas de duplication du bloc ImageGallery / alts FR dans ce rapport si inchangé depuis.

---

## Impossibilités / réserves

| Sujet | Raison |
|-------|--------|
| Titre `services.html` mot pour mot « Clé en Main » avec tirets longs | Dépasse **61** caractères ; version **60** car. conservée. |
| Articles blog | Reformulation conditionnelle non appliquée en masse (titres déjà orientés SEO + Agadir/Maroc). |

---

## Liste synthétique des fichiers touchés (corrections 5–8, ensemble dépôt)

`blog.html`, `devis.html`, `mre.html`, `faq.html`, `a-propos.html`, `realisations.html`, `services.html`, `index.html`, `ar/realisations.html` (chemins images), les **10** `renovation-*-agadir.html`, les **10** fichiers sous `assets/realisations-luxe/`, `articles-data.js`, `articles-data-server-check.js`, `articles-data-server-verify.js`, `apply-darneo-site-premium.py`, et ce fichier **`SEO-CORRECTIONS.md`**.
