#!/usr/bin/env node
/**
 * SEO: génère sitemap.xml statique (toutes les URLs crawlables).
 * Usage : node scripts/generate-sitemap.js
 */
const fs = require("fs");
const path = require("path");

const ROOT = path.join(__dirname, "..");
const SITE = "https://www.darneo.ma";
const OUT = path.join(ROOT, "sitemap.xml");

const today = new Date().toISOString().slice(0, 10);

const staticPages = [
  { path: "/", priority: "1.0", changefreq: "weekly" },
  { path: "/a-propos.html", priority: "0.8", changefreq: "monthly" },
  { path: "/services.html", priority: "0.9", changefreq: "monthly" },
  { path: "/devis.html", priority: "0.9", changefreq: "monthly" },
  { path: "/estimation.ia/", priority: "0.85", changefreq: "monthly" },
  { path: "/mre.html", priority: "0.8", changefreq: "monthly" },
  { path: "/realisations.html", priority: "0.9", changefreq: "weekly" },
  { path: "/blog.html", priority: "0.8", changefreq: "weekly" },
  { path: "/faq.html", priority: "0.7", changefreq: "monthly" },
  { path: "/contact.html", priority: "0.7", changefreq: "monthly" },
  { path: "/mentions-legales.html", priority: "0.3", changefreq: "yearly" },
  { path: "/politique-confidentialite.html", priority: "0.3", changefreq: "yearly" },
  /* URL canonique unique (pages pointent vers /domotique/ ; .htaccess peut réécrire vers domotique.html) */
  { path: "/domotique/", priority: "0.8", changefreq: "monthly" },
];

function collectRenovationPages() {
  const dir = ROOT;
  return fs
    .readdirSync(dir)
    .filter((f) => /^renovation-.+\.html$/i.test(f))
    .map((f) => ({
      path: `/${f}`,
      priority: "0.7",
      changefreq: "monthly",
    }));
}

function collectBlogArticles() {
  const blogDir = path.join(ROOT, "blog");
  if (!fs.existsSync(blogDir)) return [];
  return fs.readdirSync(blogDir, { withFileTypes: true })
    .filter((d) => d.isDirectory())
    .map((d) => d.name)
    .filter((name) => fs.existsSync(path.join(blogDir, name, "index.html")))
    .map((slug) => ({
      path: `/blog/${slug}/`,
      priority: "0.75",
      changefreq: "monthly",
    }));
}

function urlEntry(locPath, priority, changefreq) {
  const loc = `${SITE}${locPath.startsWith("/") ? locPath : "/" + locPath}`;
  return `    <url>
        <loc>${loc}</loc>
        <lastmod>${today}</lastmod>
        <changefreq>${changefreq}</changefreq>
        <priority>${priority}</priority>
    </url>
`;
}

function main() {
  const urls = [];

  for (const p of staticPages) {
    const full = path.join(ROOT, p.path.replace(/^\//, ""));
    if (p.path.endsWith("/")) {
      const idx = path.join(full, "index.html");
      if (fs.existsSync(idx)) urls.push(p);
    } else if (fs.existsSync(full)) {
      urls.push(p);
    }
  }

  for (const p of collectRenovationPages()) {
    urls.push({ ...p });
  }

  for (const p of collectBlogArticles()) {
    urls.push({ ...p });
  }

  // Dédupliquer par path
  const seen = new Set();
  const unique = urls.filter((u) => {
    if (seen.has(u.path)) return false;
    seen.add(u.path);
    return true;
  });

  let xml = `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
        xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
        xsi:schemaLocation="http://www.sitemaps.org/schemas/sitemap/0.9
        http://www.sitemaps.org/schemas/sitemap/0.9/sitemap.xsd">
`;
  for (const u of unique) {
    xml += urlEntry(u.path, u.priority, u.changefreq);
  }
  xml += `</urlset>
`;

  fs.writeFileSync(OUT, xml, "utf8");
  console.log("SEO: sitemap.xml écrit (" + unique.length + " URLs) →", OUT);
}

main();
