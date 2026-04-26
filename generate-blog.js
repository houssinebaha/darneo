#!/usr/bin/env node
/**
 * Génère les pages HTML statiques du blog à partir de articles-data.js.
 * Template : article-template.html (même en-tête / pied / CSS que article.html).
 * Sortie : blog/<slug>/index.html (contenu injecté en dur, pas de chargement dynamique du corps).
 *
 * Usage : node generate-blog.js
 */

const fs = require("fs");
const path = require("path");
const { localBusinessJsonLd } = require("./data/schema-base.js");

const ROOT = __dirname;
const BUSINESS_MARKER = "https://www.darneo.ma/#business";
const SITE = "https://www.darneo.ma";
const ARTICLE_TEMPLATE = path.join(ROOT, "article-template.html");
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
  let out;
  if (stripped.length >= 120) {
    const t = stripped.slice(0, 140);
    out = t.endsWith(" ") ? t.trim() + "…" : t + "…";
  } else {
    out = `${article.title}, ${article.category} · DARNÉO Agadir`;
  }
  if (!/agadir|maroc/i.test(out)) {
    out = `${out} Rénovation Agadir.`.replace(/\s+/g, " ").trim();
  }
  return out.slice(0, 160);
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
  let title = `${article.title} | Rénovation Agadir, DARNÉO`;
  if (title.length > 72) {
    title = `${(article.title || "").slice(0, 48)}… | DARNÉO Agadir`;
  }

  let bodyHtml = article.content || "";
  const hasDevis = /href\s*=\s*["'][^"']*devis\.html/i.test(bodyHtml);
  const hasServ = /href\s*=\s*["'][^"']*services\.html/i.test(bodyHtml);
  if (!hasDevis || !hasServ) {
    bodyHtml += `\n<!-- SEO: maillage interne -->\n<div class="mt-10 p-6 rounded-xl border border-primary/20 bg-primary/5 dark:bg-primary/10"><p class="text-gray-700 dark:text-gray-300 text-sm leading-relaxed">Pour un projet à <strong>Agadir</strong> ou dans la région : <a href="/devis.html" class="text-primary font-semibold hover:underline">demander un devis rénovation Agadir</a>, découvrez aussi <a href="/services.html" class="text-primary font-semibold hover:underline">nos services de rénovation</a>.</p></div>`;
  }

  let html = template;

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

  const ogImage = `${SITE}/assets/hero-visual-new.png`;
  const ogBlock = `
    <!-- SEO: Open Graph + Twitter -->
    <meta property="og:type" content="article"/>
    <meta property="og:title" content="${escapeHtmlAttr(title)}"/>
    <meta property="og:description" content="${escapeHtmlAttr(metaDesc)}"/>
    <meta property="og:image" content="${escapeHtmlAttr(ogImage)}"/>
    <meta property="og:url" content="${escapeHtmlAttr(canonical)}"/>
    <meta property="og:locale" content="fr_MA"/>
    <meta property="og:site_name" content="DARNÉO"/>
    <meta name="twitter:card" content="summary_large_image"/>
    <meta name="twitter:title" content="${escapeHtmlAttr(title)}"/>
    <meta name="twitter:description" content="${escapeHtmlAttr(metaDesc)}"/>
    <meta name="twitter:image" content="${escapeHtmlAttr(ogImage)}"/>`;
  if (!html.includes('property="og:title"')) {
    html = html.replace(/<\/head>/i, `${ogBlock}\n</head>`);
  }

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
  const ldScript = `<!-- SEO: Article JSON-LD -->\n<script type="application/ld+json">${JSON.stringify(ld)}</script>`;
  if (!html.includes('"@type":"Article"')) {
    html = html.replace(/<\/head>/i, `${ldScript}\n</head>`);
  }

  if (!html.includes(BUSINESS_MARKER)) {
    const orgScript = `<!-- SEO: LocalBusiness (HomeAndConstructionBusiness) -->\n<script type="application/ld+json" id="darneo-global-business">${JSON.stringify(localBusinessJsonLd)}</script>`;
    html = html.replace(/<\/head>/i, `${orgScript}\n</head>`);
  }

  html = html.replace(
    /<div id="loading" class="py-24 px-4 sm:px-6">/,
    `<div id="loading" class="hidden py-24 px-4 sm:px-6">`
  );
  html = html.replace(
    /<article id="article-content" class="hidden">/,
    `<article id="article-content">`
  );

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

  html = html.replace(
    /<div id="article-body" class="article-content bg-white dark:bg-surface-dark rounded-xl shadow-lg p-8 md:p-12 prose prose-lg max-w-none">\s*<!-- Content will be inserted here -->\s*<\/div>/,
    `<div id="article-body" class="article-content bg-white dark:bg-surface-dark rounded-xl shadow-lg p-8 md:p-12 prose prose-lg max-w-none">${bodyHtml}</div>`
  );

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

  /* SEO FIX: NAP + WhatsApp Maroc, contenu statique crawlable */
  html = html
    .replace(/33752939594/g, "212642599470")
    .replace(/\+33\s*7\s*52\s*93\s*95\s*94/g, "+212 642 599 470")
    .replace(/tel:\+33752939594/g, "tel:+212642599470");

  html = html.replace(/<html\s+lang="fr"/i, '<html lang="fr" data-static-article="1"');

  return html;
}

function main() {
  if (!fs.existsSync(ARTICLE_TEMPLATE)) {
    console.error("Fichier manquant : article-template.html");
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
