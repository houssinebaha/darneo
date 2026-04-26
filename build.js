#!/usr/bin/env node
/**
 * SEO FIX: build statique, régénère les articles blog puis le sitemap.
 * Usage : npm run build
 */
const { execSync } = require("child_process");
const path = require("path");

const root = __dirname;

function run(cmd) {
  console.log("→", cmd);
  execSync(cmd, { stdio: "inherit", cwd: root, env: process.env });
}

try {
  run("node generate-blog.js");
} catch (e) {
  console.error("generate-blog.js a échoué (articles-data.js manquant ?)");
  process.exit(1);
}

try {
  run("node scripts/generate-sitemap.js");
} catch (e) {
  console.error("generate-sitemap.js a échoué");
  process.exit(1);
}

console.log("\n✅ build terminé (blog statique + sitemap.xml)");
