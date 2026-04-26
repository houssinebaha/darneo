#!/usr/bin/env node
/**
 * Assure une seule entité JSON-LD HomeAndConstructionBusiness (@id #business) par page.
 * - Remplace l'ancien @graph LocalBusiness des pages renovation-*-agadir.html
 * - Remplace le bloc généré par generate-blog.js sur les articles statiques
 * - Remplace le bloc multi-ligne « HomeAndConstructionBusiness JSON-LD » (services, devis, etc.)
 * - Sinon insère le bloc avant </head>
 */
"use strict";

const fs = require("fs");
const path = require("path");
const { localBusinessJsonLd } = require("../data/schema-base.js");

const ROOT = path.join(__dirname, "..");
const MARKER = "https://www.darneo.ma/#business";
const SCRIPT = `    <!-- SEO: LocalBusiness global (@id canonical entreprise) — une seule entité par page -->
    <script type="application/ld+json" id="darneo-global-business">
${JSON.stringify(localBusinessJsonLd, null, 6)}
    </script>`;

const OLD_QUARTIER_LD =
  /<script type="application\/ld\+json">\s*\{"@context":"https:\/\/schema\.org","@graph":\[\{"@type":"LocalBusiness"[\s\S]*?\}\]\}\s*<\/script>/;

const RE_BLOG_BLOCK =
  /<!-- SEO: LocalBusiness \(HomeAndConstructionBusiness\) -->\s*\n?\s*<script type="application\/ld\+json">[\s\S]*?<\/script>/;

const RE_HEAD_MULTILINE =
  /<!-- SEO: HomeAndConstructionBusiness JSON-LD -->\s*\n?\s*<script type="application\/ld\+json">[\s\S]*?<\/script>/;

function walkHtml(dir, out) {
  const entries = fs.readdirSync(dir, { withFileTypes: true });
  for (const e of entries) {
    const full = path.join(dir, e.name);
    if (e.isDirectory()) {
      if (e.name === "node_modules" || e.name === ".git") continue;
      walkHtml(full, out);
    } else if (e.isFile() && e.name.endsWith(".html")) {
      if (/\.(backup|git-version)/i.test(e.name)) continue;
      out.push(full);
    }
  }
}

function ensureBusiness(html) {
  if (html.includes(MARKER)) return html;

  let h = html;
  if (OLD_QUARTIER_LD.test(h)) h = h.replace(OLD_QUARTIER_LD, SCRIPT);
  if (h.includes(MARKER)) return h;

  if (RE_BLOG_BLOCK.test(h)) h = h.replace(RE_BLOG_BLOCK, SCRIPT);
  if (h.includes(MARKER)) return h;

  if (RE_HEAD_MULTILINE.test(h)) h = h.replace(RE_HEAD_MULTILINE, SCRIPT);
  if (h.includes(MARKER)) return h;

  const idx = h.search(/<\/head>/i);
  if (idx === -1) return html;
  return h.slice(0, idx) + SCRIPT + "\n" + h.slice(idx);
}

function main() {
  const files = [];
  walkHtml(ROOT, files);

  let n = 0;
  for (const file of files) {
    const before = fs.readFileSync(file, "utf8");
    const after = ensureBusiness(before);
    if (after !== before) {
      fs.writeFileSync(file, after, "utf8");
      n++;
    }
  }

  console.log(`inject-global-business-schema: ${n} fichier(s) mis à jour.`);
}

main();
