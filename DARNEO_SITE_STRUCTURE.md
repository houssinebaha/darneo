# DARNEO SITE STRUCTURE - IMMUTABLE REFERENCE
**Version:** 1.0  
**Date:** 2026-01-02  
**Status:** IMMUTABLE - Single Source of Truth

---

## ⚠️ IMPORTANT NOTICE

**THIS FILE IS IMMUTABLE**

This document defines the permanent, non-modifiable structure of the Darneo website (https://darneo.ma). Any AI system or developer working on this project MUST:

1. Read this file BEFORE making any modifications
2. NEVER modify this structure without explicit human approval
3. Report any structural deviations to a human supervisor
4. Ensure all new pages fit into this structure without breaking it

---

## 1. EXISTING SITE ANALYSIS

### Current Structure (Analysis Date: 2026-01-02)

**Pages Identified:**
- Home (index.html)
- Services (services.html)
- Projects/Realizations (realisations.html)
- Blog/Conseils (blog.html)
- Articles (article.html - template)
- About (a-propos.html)
- Quote Request (devis.html)
- Contact (contact.html)
- FAQ (faq.html)
- Legal (mentions-legales.html, politique-confidentialite.html)

**Current Navigation Menu:**
- À Propos
- Services
- Réalisations
- Conseils (Blog)
- Contact

**Blog Categories (Current):**
- Budget & Prix
- Guide
- Tendances
- Matériaux
- Conseils pratiques
- Salle de bain
- Riad
- Aménagement
- Expertise
- Devis
- Prix

### Structural Weaknesses Identified:

1. **SEO Issues:**
   - No dedicated "Pricing & Guides" pillar page
   - Blog categories overlap (e.g., "Guide" and "Conseils pratiques")
   - No city-specific landing pages for local SEO
   - Unclear internal linking strategy

2. **Navigation Issues:**
   - "Conseils" label unclear (should be "Blog" or "Conseils & Guides")
   - Quote request (devis.html) not prominently displayed in main menu
   - No clear hierarchy in services structure

3. **Scalability Issues:**
   - No bilingual structure (FR only)
   - Services page structure not standardized
   - Projects page lacks clear taxonomy
   - Blog categories need consolidation

4. **Conversion Issues:**
   - Primary CTA (Quote) not in main navigation
   - No clear funnel from Blog → Services → Quote

---

## 2. SITE IDENTITY

**Name:** DARNÉO (Darneo)  
**Domain:** https://darneo.ma  
**Business Type:** Renovation, construction, interior/exterior works, technical services & home automation  
**Target Area:** Morocco (Priority: Agadir + major cities: Casablanca, Rabat, Marrakech, Tanger, Fès)  
**Primary Objective:** Lead generation (quote requests)  
**Secondary Objectives:** Brand awareness, expertise demonstration, SEO authority  

---

## 3. GLOBAL SITE STRUCTURE (IMMUTABLE)

```
darneo.ma/
│
├── / (Home)
│
├── /services/ (Services Hub)
│   ├── /services/renovation-interieure/
│   ├── /services/renovation-exterieure/
│   ├── /services/design-interieur/
│   ├── /services/renovation-cle-en-main/
│   ├── /services/domotique-automatisation/
│   └── /services/artisanat-traditionnel/
│
├── /realisations/ (Projects Hub)
│   ├── /realisations/ (Listing)
│   ├── /realisations/villas/
│   ├── /realisations/riads/
│   ├── /realisations/appartements/
│   ├── /realisations/commerciaux/
│   └── /realisations/[project-slug]/ (Individual project pages)
│
├── /blog/ (Blog Hub)
│   ├── /blog/ (Listing)
│   ├── /blog/guides/ (Category)
│   ├── /blog/prix-budget/ (Category)
│   ├── /blog/conseils-pratiques/ (Category)
│   ├── /blog/tendances/ (Category)
│   └── /blog/[article-slug]/ (Individual articles)
│
├── /prix-guides/ (Pillar Page - Pricing & Guides Hub)
│   ├── /prix-guides/ (Hub page)
│   ├── /prix-guides/budget-renovation/
│   ├── /prix-guides/devis-renovation/
│   └── [Additional pricing guides]
│
├── /villes/ (Local SEO - Cities)
│   ├── /villes/agadir/
│   ├── /villes/casablanca/
│   ├── /villes/rabat/
│   ├── /villes/marrakech/
│   └── [Additional cities as needed]
│
├── /a-propos/ (About)
│
├── /devis/ (Quote Request - Primary CTA)
│
├── /contact/ (Contact)
│
├── /faq/ (FAQ)
│
└── /legal/ (Legal Pages)
    ├── /legal/mentions-legales/
    └── /legal/politique-confidentialite/

ARABIC VERSION (/ar/)
├── /ar/ (Home)
├── /ar/services/
├── /ar/realisations/
├── /ar/blog/
├── /ar/prix-guides/
├── /ar/villes/
├── /ar/a-propos/
├── /ar/devis/
├── /ar/contact/
├── /ar/faq/
└── /ar/legal/
```

**URL Structure Rules:**
- All URLs lowercase
- Hyphens as separators (no underscores)
- No trailing slashes for files (e.g., `/blog.html` not `/blog/`)
- Language prefix `/ar/` for Arabic version
- Clean, descriptive slugs (max 3-4 words)

---

## 4. MAIN NAVIGATION MENU (FIXED ORDER – NON-MODIFIABLE)

**Desktop Navigation (Left to Right):**
1. **Accueil** (Home) → `/`
2. **Services** → `/services.html`
3. **Réalisations** → `/realisations.html`
4. **Blog** → `/blog.html`
5. **Prix & Guides** → `/prix-guides.html` (NEW - Pillar page)
6. **À Propos** → `/a-propos.html`
7. **Devis Gratuit** → `/devis.html` (Primary CTA - Button style)
8. **Contact** → `/contact.html`

**Mobile Navigation:**
- Same order, collapsible menu
- "Devis Gratuit" as prominent button at bottom of menu

**Footer Navigation:**
- All main pages listed
- Organized in 3-4 columns
- Legal pages in separate section

**Language Switcher:**
- Top-right corner (FR / AR)
- Visible on all pages
- Maintains current page context

---

## 5. STANDARD SERVICE PAGE STRUCTURE (SINGLE MODEL)

Every service page (`/services/[service-slug].html`) MUST follow this exact structure:

### Mandatory Sections (In Order):

1. **Hero Section**
   - H1 with service name + location (e.g., "Rénovation Intérieure à Agadir")
   - Short value proposition (1-2 sentences)
   - Primary CTA: "Demander un devis gratuit"
   - Secondary CTA: "Voir nos réalisations"

2. **Service Overview** (H2)
   - What the service is (2-3 paragraphs)
   - Key benefits/outcomes
   - Target audience

3. **Client Problems Addressed** (H2)
   - 3-5 pain points this service solves
   - Visual/structured format (cards or list)

4. **Included Services / What's Included** (H2)
   - Detailed breakdown of what's included
   - Optional: Pricing ranges (if applicable)

5. **Intervention Process** (H2)
   - Step-by-step process (4-6 steps)
   - Timeline for each phase
   - Visual format (timeline or numbered steps)

6. **Darneo Advantages** (H2)
   - Why choose Darneo for this service
   - 4-6 key differentiators
   - Trust signals (guarantees, experience, certifications)

7. **Service FAQ** (H2)
   - Minimum 4 questions
   - Maximum 8 questions
   - Schema.org FAQ markup required

8. **Quote Call-to-Action** (H2)
   - Prominent CTA section
   - Link to `/devis.html`
   - Contact options (phone, WhatsApp, form)

### Optional Sections (If Needed):

- **Related Services** (links to other service pages)
- **Case Studies / Examples** (links to relevant projects)
- **Related Blog Articles** (links to relevant blog posts)

---

## 6. PROJECTS / CASE STUDIES STRUCTURE

### Projects Listing Page (`/realisations.html`)

**Structure:**
- Hero section with H1
- Filter system (optional): Villa / Riad / Appartement / Commercial
- Grid of project cards (12-20 projects)
- Each card: Image, title, type, location, short description, "Voir le projet" link
- Pagination (if >20 projects)

### Individual Project Page (`/realisations/[project-slug].html`)

**Mandatory Sections:**

1. **Hero Section**
   - Project name as H1
   - Location and type
   - Before/After comparison (if available)

2. **Project Overview**
   - Type of project (Villa/Riad/etc.)
   - Location
   - Surface area
   - Duration
   - Budget range (optional)

3. **Challenge / Objectives**
   - What the client wanted
   - Key challenges faced

4. **Solutions Implemented**
   - Services used (links to service pages)
   - Materials used
   - Special techniques

5. **Results / Gallery**
   - Before/After photos
   - Key improvements
   - Client satisfaction indicators

6. **Services Used** (H2)
   - Links to relevant service pages
   - Clear call-to-action to services

7. **Related Projects**
   - 3-4 similar projects
   - Links to other project pages

### Internal Linking Rules:

- Every project MUST link to at least 2 service pages
- Projects should link to relevant blog articles
- Projects should link to relevant city pages (if applicable)
- Link from services → projects (relevant case studies)

---

## 7. BLOG STRUCTURE (SEO-FOCUSED)

### Blog Categories (IMMUTABLE LIST)

1. **Guides** (`/blog/guides/`)
   - Comprehensive how-to guides
   - Step-by-step processes
   - Educational content

2. **Prix & Budget** (`/blog/prix-budget/`)
   - Pricing information
   - Budget planning guides
   - Cost breakdowns

3. **Conseils Pratiques** (`/blog/conseils-pratiques/`)
   - Practical tips
   - Best practices
   - Advice articles

4. **Tendances** (`/blog/tendances/`)
   - Design trends
   - Industry trends
   - Style guides

### Article Types (Allowed):

1. **Guides Complets** (2000-3000 words)
   - Comprehensive guides
   - Detailed processes
   - Examples and case studies

2. **Guides Prix** (1500-2500 words)
   - Pricing guides
   - Budget calculators
   - Cost breakdowns

3. **Conseils & Astuces** (1200-2000 words)
   - Practical advice
   - Tips and tricks
   - Best practices

4. **Articles Tendances** (1000-1800 words)
   - Trend analysis
   - Style guides
   - Inspiration pieces

### Article Structure Requirements:

**Every blog article MUST include:**

1. **Introduction** (3 paragraphs)
   - First paragraph: text-lg class
   - Context and value proposition
   - Internal links (minimum 2)

2. **Main Content** (H2/H3 hierarchy)
   - Minimum 4 H2 sections
   - Proper heading hierarchy (H1 → H2 → H3)
   - Tables for comparisons/pricing
   - Info boxes (bg-primary/5) for key points

3. **FAQ Section** (H2: "Questions Fréquentes")
   - Minimum 4 questions
   - Maximum 8 questions
   - Schema.org FAQ markup

4. **Summary Section** (H2: "Résumé : Points Clés à Retenir")
   - Key takeaways
   - Bulleted list format
   - Visual format (bg-primary/5 box)

5. **Call-to-Action** (H2)
   - Link to `/devis.html`
   - Contact information
   - Prominent styling

### Internal Linking Rules (STRICT):

**Articles → Services:**
- Every article MUST link to at least 2 service pages
- Links must be contextual and natural

**Articles → Quote:**
- Every article MUST have at least 1 link to `/devis.html`
- CTA section is mandatory

**Articles → Other Articles:**
- Every article MUST link to at least 3 related articles
- Links within content (natural placement)

**Articles → Projects (Optional):**
- Link to relevant case studies when applicable

### Article Funnel:

```
Blog Article → Services → Quote Request
     ↓              ↓           ↓
(Education)   (Solution)   (Conversion)
```

Every article must guide readers through this funnel naturally.

---

## 8. MULTI-LANGUAGE STRUCTURE

### Language Implementation:

- **French (FR):** Default language, root URLs (`/`, `/services.html`, etc.)
- **Arabic (AR):** Secondary language, prefixed URLs (`/ar/`, `/ar/services.html`, etc.)

### URL Structure:

**French (Default):**
- `/index.html` → Home
- `/services.html` → Services
- `/blog.html` → Blog
- etc.

**Arabic:**
- `/ar/index.html` → Home (Arabic)
- `/ar/services.html` → Services (Arabic)
- `/ar/blog.html` → Blog (Arabic)
- etc.

### Language Switcher:

- **Location:** Top-right corner of header (all pages)
- **Format:** "FR | AR" or language selector dropdown
- **Behavior:** 
  - Clicking switches to same page in other language
  - Maintains current page context
  - Default language indicator (bold/active)

### Content Requirements:

- **Structure:** Identical structure in both languages
- **URLs:** Mirror structure (same slugs, different language prefix)
- **Content:** Fully translated (not machine translation for production)
- **SEO:** Separate hreflang tags for each page
- **Sitemap:** Separate sitemap entries for FR and AR versions

### Hreflang Implementation:

Every page MUST include:
```html
<link rel="alternate" hreflang="fr" href="https://darneo.ma/[page].html" />
<link rel="alternate" hreflang="ar" href="https://darneo.ma/ar/[page].html" />
<link rel="alternate" hreflang="x-default" href="https://darneo.ma/[page].html" />
```

---

## 9. NON-NEGOTIABLE SEO STRUCTURAL RULES

### 1. One Page = One Search Intent

- Each page targets ONE primary keyword/search intent
- No keyword cannibalization between pages
- Clear differentiation between similar pages

### 2. URL Structure

- **Short:** Maximum 3-4 words in slug
- **Descriptive:** Clearly indicates page content
- **Stable:** Never change URLs once published
- **Hyphens:** Use hyphens, not underscores
- **Lowercase:** All URLs lowercase
- **No Parameters:** Avoid query parameters for content pages

**Good Examples:**
- `/services/renovation-interieure.html`
- `/blog/prix-renovation-maroc.html`
- `/villes/agadir.html`

**Bad Examples:**
- `/services/renovation/interieure.html` (too deep)
- `/blog/article_123.html` (non-descriptive)
- `/page.php?id=5` (parameters)

### 3. Heading Hierarchy

**Rules:**
- ONE H1 per page (page title)
- H2 for main sections
- H3 for subsections
- Never skip levels (H1 → H2 → H3, not H1 → H3)
- Maximum depth: H4 (rarely used)

**Structure Example:**
```
H1: Page Title
  H2: Main Section 1
    H3: Subsection 1.1
    H3: Subsection 1.2
  H2: Main Section 2
    H3: Subsection 2.1
```

### 4. Pillar Pages > Supporting Pages

**Pillar Pages (Hub Pages):**
- `/services.html` → Services hub
- `/blog.html` → Blog hub
- `/prix-guides.html` → Pricing hub (NEW)
- `/realisations.html` → Projects hub

**Supporting Pages:**
- Individual service pages
- Individual blog articles
- Individual projects
- Individual pricing guides

**Linking Strategy:**
- Pillar pages link to all supporting pages
- Supporting pages link back to pillar pages
- Supporting pages link to related supporting pages

### 5. Internal Linking Rules

**Minimum Requirements Per Page Type:**

- **Service Pages:**
  - Link to 2+ other services
  - Link to relevant projects (2+)
  - Link to relevant blog articles (2+)
  - Link to `/devis.html`

- **Blog Articles:**
  - Link to 2+ service pages
  - Link to 3+ related articles
  - Link to `/devis.html` (CTA)
  - Link to relevant projects (optional)

- **Project Pages:**
  - Link to 2+ service pages (used services)
  - Link to 3+ related projects
  - Link to `/devis.html`

- **Home Page:**
  - Link to all main sections
  - Link to key services
  - Link to featured projects
  - Link to featured blog articles

### 6. Meta Tags Requirements

**Every page MUST have:**
- Title tag (50-60 characters)
- Meta description (150-160 characters)
- Canonical URL
- Open Graph tags (for social sharing)
- Language tags (hreflang)

**Title Tag Format:**
- Service pages: "[Service Name] à [City] | DARNÉO"
- Blog articles: "[Article Title] | DARNÉO"
- Project pages: "[Project Name] | Réalisations DARNÉO"

### 7. Content Requirements

**Minimum Word Counts:**
- Service pages: 800-1200 words
- Blog articles: 1200-3000 words (depending on type)
- Project pages: 600-1000 words
- Pillar pages: 1000-1500 words

**Content Quality:**
- Original content only
- No duplicate content
- Value-focused (solves user problems)
- Natural keyword integration
- No keyword stuffing

---

## 10. PRICING & GUIDES PILLAR PAGE (NEW)

### Purpose:

Central hub for all pricing and guide content. Improves SEO by consolidating pricing-related queries.

### Structure (`/prix-guides.html`):

1. **Hero Section**
   - H1: "Prix & Guides Rénovation Maroc"
   - Value proposition

2. **Quick Access Sections**
   - Budget calculators
   - Pricing by service type
   - Guide categories

3. **Featured Guides** (Links)
   - Top pricing guides
   - Budget planning guides
   - Quote request guides

4. **Service Pricing Overview**
   - Links to detailed pricing by service
   - Pricing ranges
   - Links to service pages

5. **FAQ Section**
   - Common pricing questions
   - Budget questions

6. **CTA Section**
   - Link to `/devis.html`
   - Contact options

### Supporting Pages (Under `/prix-guides/`):

- `/prix-guides/budget-renovation.html`
- `/prix-guides/devis-renovation.html`
- Additional pricing guides as needed

### Internal Linking:

- Pillar page links to all pricing guides
- Pricing guides link back to pillar page
- Pricing guides link to relevant services
- Pricing guides link to `/devis.html`

---

## 11. LOCAL SEO STRUCTURE (Cities)

### Purpose:

Target local search queries for major Moroccan cities.

### City Pages Structure (`/villes/[city].html`):

**Priority Cities:**
1. Agadir (primary)
2. Casablanca
3. Rabat
4. Marrakech
5. Tanger
6. Fès

**Page Structure:**

1. **Hero Section**
   - H1: "Rénovation à [City] | DARNÉO"
   - Local value proposition

2. **Local Overview**
   - Services in [City]
   - Local expertise
   - Coverage area

3. **Services in [City]**
   - Links to service pages (with local context)
   - Local pricing considerations

4. **Local Projects** (if available)
   - Links to projects in [City]
   - Case studies

5. **Local Blog Articles**
   - Links to relevant articles mentioning [City]

6. **Local Contact Info**
   - Service area
   - Contact methods
   - Link to `/devis.html`

### SEO Optimization:

- Include city name in title, H1, and throughout content
- Local schema markup (LocalBusiness)
- Geo-targeting meta tags
- Links from service pages to relevant city pages

---

## 12. LEGAL PAGES STRUCTURE

### Location: `/legal/` directory

**Pages:**
- `/legal/mentions-legales.html` (Legal Notice)
- `/legal/politique-confidentialite.html` (Privacy Policy)

**Requirements:**
- Accessible from footer (all pages)
- No index (if required by law) OR index with proper content
- Standard legal content
- Links to contact page

---

## 13. QUOTE REQUEST PAGE (`/devis.html`)

### Purpose:

Primary conversion page. Must be optimized for lead generation.

### Structure:

1. **Hero Section**
   - Clear value proposition
   - Trust signals
   - Visual appeal

2. **Quote Request Form**
   - Required fields (minimize friction)
   - Project type selection
   - Budget range (optional)
   - Contact information

3. **Alternative Contact Methods**
   - Phone number (clickable)
   - WhatsApp link
   - Email

4. **Why Choose Darneo**
   - Key benefits
   - Trust signals

5. **FAQ Section**
   - Common questions about quotes
   - Process questions

6. **Next Steps**
   - What happens after quote request
   - Timeline expectations

---

## 14. CONTACT PAGE (`/contact.html`)

### Structure:

1. **Hero Section**
   - H1: "Contactez DARNÉO"
   - Value proposition

2. **Contact Information**
   - Address
   - Phone (clickable)
   - Email (mailto link)
   - WhatsApp link

3. **Contact Form**
   - Alternative to quote form
   - General inquiries

4. **Office Hours** (if applicable)
   - Business hours
   - Response times

5. **Location Map** (if applicable)
   - Google Maps embed
   - Address

6. **CTA Section**
   - Link to `/devis.html`
   - Quote request emphasis

---

## 15. ABOUT PAGE (`/a-propos.html`)

### Structure:

1. **Hero Section**
   - Company story
   - Mission/vision

2. **Company History**
   - Founding story
   - Milestones

3. **Expertise & Values**
   - Core competencies
   - Values
   - Differentiators

4. **Team** (if applicable)
   - Key team members
   - Expertise areas

5. **Certifications & Guarantees**
   - Certifications
   - Guarantees
   - Trust signals

6. **CTA Section**
   - Link to `/devis.html`
   - Contact information

---

## 16. HOME PAGE STRUCTURE (`/index.html`)

### Mandatory Sections (In Order):

1. **Hero Section**
   - H1: Main value proposition
   - Short description
   - Primary CTA: "Demander un devis gratuit"
   - Secondary CTA: "Voir nos réalisations"

2. **Services Overview**
   - 4-6 main services (cards)
   - Links to service pages
   - Short descriptions

3. **Why Choose Darneo**
   - Key differentiators (4-6 points)
   - Trust signals

4. **Featured Projects**
   - 3-6 featured projects
   - Links to project pages
   - Before/after visuals

5. **Blog Highlights**
   - 3-6 latest/featured articles
   - Links to blog articles
   - Link to blog hub

6. **Testimonials** (if available)
   - Client testimonials
   - Trust signals

7. **CTA Section**
   - Primary CTA: Link to `/devis.html`
   - Contact information

8. **Trust Signals**
   - Guarantees
   - Certifications
   - Experience indicators

---

## 17. FOOTER STRUCTURE (All Pages)

### Mandatory Footer Sections:

1. **Company Information**
   - Logo
   - Tagline
   - Contact information

2. **Navigation Links**
   - Main pages (Services, Projects, Blog, etc.)
   - Organized in columns

3. **Legal Links**
   - Mentions Légales
   - Politique de Confidentialité

4. **Social Media Links** (if applicable)
   - Instagram
   - Facebook
   - LinkedIn

5. **Copyright**
   - Copyright notice
   - Year (dynamic)

6. **Credits**
   - Website creator credit (if required)

**Language Switcher:**
- Footer language selector (optional, if not in header)

---

## 18. TECHNICAL REQUIREMENTS

### File Naming Conventions:

- HTML files: lowercase, hyphens (`services.html`, not `Services.html`)
- Image files: descriptive names, hyphens
- JavaScript files: camelCase or kebab-case
- CSS files: kebab-case

### Required Files:

- `robots.txt` (root)
- `sitemap.xml` (root)
- `.htaccess` (root, for URL rewriting if needed)
- `articles-data.js` (for blog articles)

### Performance Requirements:

- Page load time: < 3 seconds
- Mobile-first design
- Responsive design (all breakpoints)
- Image optimization (WebP format preferred)
- Lazy loading for images below fold

### Accessibility Requirements:

- WCAG 2.1 AA compliance
- Alt text for all images
- Proper semantic HTML
- Keyboard navigation support
- Screen reader compatibility

---

## 19. CONTENT MANAGEMENT RULES

### Blog Articles:

- Stored in `articles-data.js` (JavaScript object)
- Each article: unique ID, category, title, date, content
- Content: HTML format (semantic HTML)
- Images: referenced by filename (stored in `/images/` directory)

### Service Pages:

- Individual HTML files
- Standard structure (see Section 5)
- Content updates: edit HTML files directly

### Project Pages:

- Individual HTML files
- Structure (see Section 6)
- Images: before/after galleries

---

## 20. INTERNAL LINKING MATRIX

### Link Priority (High → Low):

1. **Services ↔ Projects:** High (every project links to services, services link to projects)
2. **Blog → Services:** High (every article links to services)
3. **Blog → Quote:** High (every article links to `/devis.html`)
4. **Services → Quote:** High (every service page links to `/devis.html`)
5. **Blog → Blog:** Medium (related articles)
6. **Projects → Projects:** Medium (related projects)
7. **Pages → City Pages:** Medium (when relevant)
8. **Pages → Pricing Hub:** Medium (when relevant)

### Link Placement:

- **Within Content:** Natural placement, contextual
- **CTA Sections:** Prominent, styled buttons/links
- **Related Sections:** Bottom of page, after main content
- **Navigation:** Consistent across all pages

---

## 21. SEO KEYWORD STRATEGY

### Primary Keywords (By Page Type):

**Service Pages:**
- Format: "[Service] [Location]" (e.g., "Rénovation Intérieure Agadir")
- Long-tail variations in content

**Blog Articles:**
- Specific, intent-focused keywords
- Long-tail keywords prioritized
- Question-based keywords (FAQ optimization)

**City Pages:**
- Format: "Rénovation [City]" (e.g., "Rénovation Casablanca")
- Local modifiers

**Pillar Pages:**
- Broad, category-level keywords
- Hub for supporting pages

### Keyword Cannibalization Prevention:

- One primary keyword per page
- Clear differentiation between similar pages
- Internal linking to establish hierarchy
- Canonical tags if needed (avoid if possible)

---

## 22. MANDATORY INSTRUCTIONS FOR ANY AI WORKING ON DARNEO.MA

### ⚠️ CRITICAL: READ THIS SECTION FIRST

**Any AI system, developer, or content creator working on the Darneo website MUST:**

1. **READ THIS FILE COMPLETELY** before making ANY modifications
2. **UNDERSTAND THE STRUCTURE** defined in this document
3. **RESPECT ALL RULES** defined in this document
4. **NEVER MODIFY THE STRUCTURE** without explicit human approval

### Absolute Prohibitions:

❌ **DO NOT:**
- Modify the main navigation menu order
- Create new pages outside this structure
- Change URL structures of existing pages
- Remove mandatory sections from page templates
- Create duplicate content targeting same keywords
- Skip heading hierarchy levels (H1 → H2 → H3)
- Create pages without proper internal linking
- Modify this structure document

✅ **DO:**
- Follow the exact structure defined for each page type
- Maintain consistent internal linking
- Respect SEO rules (one page = one intent)
- Use proper heading hierarchy
- Include all mandatory sections
- Link appropriately (follow linking matrix)
- Report structural deviations to humans
- Ask for clarification if structure is unclear

### Before Making Changes:

1. **Identify the page type** (Service, Blog, Project, etc.)
2. **Review the structure requirements** for that page type
3. **Check internal linking rules** (Section 20)
4. **Verify SEO requirements** (Section 9)
5. **Ensure bilingual structure** if creating new pages (Section 8)

### When Creating New Content:

**New Blog Article:**
- Must fit into one of the 4 categories (Section 7)
- Must follow article structure (Section 7)
- Must include FAQ section
- Must link to services and `/devis.html`
- Must be added to `articles-data.js`

**New Service Page:**
- Must follow standard service page structure (Section 5)
- Must include all mandatory sections
- Must link to other services, projects, and `/devis.html`
- Must have French AND Arabic versions

**New Project Page:**
- Must follow project page structure (Section 6)
- Must link to relevant services
- Must link to related projects
- Must link to `/devis.html`

### Reporting Deviations:

If you encounter:
- Pages that don't fit this structure
- Missing mandatory sections
- Incorrect internal linking
- SEO rule violations
- Structural inconsistencies

**YOU MUST REPORT THESE TO A HUMAN SUPERVISOR BEFORE PROCEEDING.**

### Modification Approval Process:

1. Identify needed change
2. Review impact on structure
3. Document proposed change
4. Request human approval
5. Implement ONLY after approval
6. Update this document if structure changes (human approval required)

---

## 23. VERSION CONTROL

**This Document:**
- Version: 1.0
- Last Updated: 2026-01-02
- Status: IMMUTABLE

**Change Log:**
- Version 1.0 (2026-01-02): Initial immutable structure definition

**Future Updates:**
- Any structural changes MUST be documented
- Version number MUST be incremented
- Change log MUST be updated
- Human approval REQUIRED for all changes

---

## END OF DOCUMENT

**This structure is now the single source of truth for the Darneo website.**

**All future development, content creation, and modifications MUST conform to this structure.**

**Questions or clarifications? Report to human supervisor.**

---

**Document Status: IMMUTABLE**  
**Effective Date: 2026-01-02**  
**Next Review: As needed (human approval required)**




