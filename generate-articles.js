#!/usr/bin/env node
/**
 * Génère des pages HTML statiques pour chaque article du blog à partir de articles-data.js.
 * Sortie : blog/<slug>/index.html (contenu réel dans le HTML pour le SEO / Googlebot).
 *
 * Usage : node generate-articles.js
 */

const fs = require("fs");
const path = require("path");

const ROOT = __dirname;
const SITE = "https://www.darneo.ma";
const ARTICLE_TEMPLATE = path.join(ROOT, "article.html");
const DATA_FILE = path.join(ROOT, "articles-data.js");
const OUT_DIR = path.join(ROOT, "blog");

function loadArticles() {
  const src = fs.readFileSync(DATA_FILE, "utf8");
  const run = new Function(src + "\nreturn articles;");
  return run();
}

function stripHtml(html) {
  return String(html)
    .replace(/<[^>]+>/g, " ")
    .replace(/\s+/g, " ")
    .trim();
}

function buildMetaDescription(article) {
  const stripped = stripHtml(article.content || "");
  if (stripped.length >= 120) {
    const t = stripped.slice(0, 158);
    return t.endsWith(" ") ? t.trim() + "…" : t + "…";
  }
  const fallback = `${article.title}, ${article.category} · DARNÉO Agadir`;
  return fallback.slice(0, 160);
}

function escapeHtmlAttr(s) {
  return String(s)
    .replace(/&/g, "&amp;")
    .replace(/"/g, "&quot;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;");
}

function jsonLdEscape(s) {
  return String(s).replace(/\\/g, "\\\\").replace(/"/g, '\\"').replace(/\n/g, " ");
}

function buildStaticPage(template, slug, article) {
  const canonical = `${SITE}/blog/${slug}/`;
  const metaDesc = buildMetaDescription(article);
  const title = `${article.title} | DARNÉO`;

  let html = template;

  // Title & meta
  html = html.replace(
    /<title[^>]*>[\s\S]*?<\/title>/,
    `<title>${escapeHtmlAttr(title)}</title>`
  );
  html = html.replace(
    /<meta[^>]*id="article-description"[^>]*>/,
    `<meta id="article-description" name="description" content="${escapeHtmlAttr(metaDesc)}"/>`
  );
  html = html.replace(
    /<link[^>]*id="article-canonical"[^>]*>/,
    `<link rel="canonical" id="article-canonical" href="${escapeHtmlAttr(canonical)}"/>`
  );

  // hreflang : fr + ar (ar = page d’accueil langue AR tant qu’il n’y a pas d’article traduit)
  html = html.replace(
    /<link[^>]*id="article-hreflang-fr-MA"[^>]*>/,
    `<link rel="alternate" id="article-hreflang-fr-MA" hreflang="fr-MA" href="${escapeHtmlAttr(canonical)}"/>`
  );
  html = html.replace(
    /<link[^>]*id="article-hreflang-fr"[^>]*>/,
    `<link rel="alternate" id="article-hreflang-fr" hreflang="fr" href="${escapeHtmlAttr(canonical)}"/>`
  );
  html = html.replace(
    /<link[^>]*id="article-hreflang-default"[^>]*>/,
    `<link rel="alternate" id="article-hreflang-default" hreflang="x-default" href="${escapeHtmlAttr(canonical)}"/>`
  );

  // Open Graph
  const ogBlock = `
    <meta property="og:type" content="article"/>
    <meta property="og:title" content="${escapeHtmlAttr(title)}"/>
    <meta property="og:description" content="${escapeHtmlAttr(metaDesc)}"/>
    <meta property="og:url" content="${escapeHtmlAttr(canonical)}"/>
    <meta property="og:locale" content="fr_MA"/>
    <meta name="twitter:card" content="summary_large_image"/>`;
  if (!html.includes('property="og:title"')) {
    html = html.replace(/<\/head>/i, `${ogBlock}\n</head>`);
  }

  // JSON-LD Article
  const ld = {
    "@context": "https://schema.org",
    "@type": "Article",
    headline: jsonLdEscape(article.title),
    description: jsonLdEscape(metaDesc),
    url: canonical,
    articleSection: jsonLdEscape(article.category),
    publisher: {
      "@type": "Organization",
      name: "DARNÉO",
      url: SITE + "/",
    },
  };
  const ldScript = `<script type="application/ld+json">${JSON.stringify(ld)}</script>`;
  if (!html.includes('"@type":"Article"')) {
    html = html.replace(/<\/head>/i, `${ldScript}\n</head>`);
  }

  // Masquer chargement / erreur ; afficher l’article
  html = html.replace(
    /<div id="loading" class="py-24 px-4 sm:px-6">/,
    `<div id="loading" class="hidden py-24 px-4 sm:px-6">`
  );
  html = html.replace(
    /<article id="article-content" class="hidden">/,
    `<article id="article-content">`
  );

  // Fil d’Ariane & en-tête
  html = html.replace(
    /<span id="breadcrumb-category"[^>]*><\/span>/,
    `<span id="breadcrumb-category" class="text-text-main-light dark:text-text-main-dark">${escapeHtmlAttr(article.category)}</span>`
  );
  html = html.replace(
    /<span id="article-category"[^>]*><\/span>/,
    `<span id="article-category" class="inline-block text-xs text-white/80 font-semibold uppercase tracking-wide bg-white/10 px-3 py-1 rounded-full">${escapeHtmlAttr(article.category)}</span>`
  );
  html = html.replace(
    /<h1 id="article-title-header"[^>]*><\/h1>/,
    `<h1 id="article-title-header" class="font-display text-4xl md:text-5xl lg:text-6xl font-bold text-white mb-6 leading-tight">${escapeHtmlAttr(article.title)}</h1>`
  );
  html = html.replace(
    /<span id="article-date" class="flex items-center gap-2">\s*<span class="material-symbols-outlined[^>]*>calendar_today<\/span>\s*<\/span>/,
    `<span id="article-date" class="flex items-center gap-2"><span class="material-symbols-outlined text-base">calendar_today</span> ${escapeHtmlAttr(article.date)}</span>`
  );
  html = html.replace(
    /<span id="article-reading-time" class="flex items-center gap-2">\s*<span class="material-symbols-outlined[^>]*>schedule<\/span>\s*<\/span>/,
    `<span id="article-reading-time" class="flex items-center gap-2"><span class="material-symbols-outlined text-base">schedule</span> ${escapeHtmlAttr(article.readingTime)}</span>`
  );

  // Corps HTML
  html = html.replace(
    /<div id="article-body" class="article-content bg-white dark:bg-surface-dark rounded-xl shadow-lg p-8 md:p-12 prose prose-lg max-w-none">\s*<!-- Content will be inserted here -->\s*<\/div>/,
    `<div id="article-body" class="article-content bg-white dark:bg-surface-dark rounded-xl shadow-lg p-8 md:p-12 prose prose-lg max-w-none">${article.content}</div>`
  );

  // Remplacer tout le bloc <!-- Scripts --> … </body> par scripts statiques (sans loadArticle)
  const staticFooter = `<!-- Scripts -->
<script>
    function toggleMobileMenu() {
        const menu = document.getElementById('mobileMenu');
        menu.classList.toggle('hidden');
    }
</script>
<script>
if (typeof fetch !== 'undefined') {
  fetch('/api/track-view.php?article=' + encodeURIComponent(${JSON.stringify(slug)})).catch(function(){});
}
</script>
<script>
(function() {
    function updateYear() {
        var el = document.getElementById('copyright-year');
        if (el) el.textContent = new Date().getFullYear();
    }
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', updateYear);
    else updateYear();
})();
</script>

</body>`;
  html = html.replace(/<!-- Scripts -->[\s\S]*<\/body>/, staticFooter);

  return html;
}

function main() {
  if (!fs.existsSync(ARTICLE_TEMPLATE)) {
    console.error("Fichier manquant : article.html");
    process.exit(1);
  }
  let articles;
  try {
    articles = loadArticles();
  } catch (e) {
    console.error("Impossible de charger articles-data.js :", e.message);
    process.exit(1);
  }

  const template = fs.readFileSync(ARTICLE_TEMPLATE, "utf8");
  const slugs = Object.keys(articles);
  let n = 0;

  for (const slug of slugs) {
    const article = articles[slug];
    if (!article || !article.content) {
      console.warn("Ignoré (pas de contenu) :", slug);
      continue;
    }
    const dir = path.join(OUT_DIR, slug);
    fs.mkdirSync(dir, { recursive: true });
    const outPath = path.join(dir, "index.html");
    const html = buildStaticPage(template, slug, article);
    fs.writeFileSync(outPath, html, "utf8");
    n++;
    console.log("OK", outPath);
  }

  console.log(`\n✅ ${n} article(s) statique(s) généré(s) sous blog/<slug>/index.html`);
}

main();
