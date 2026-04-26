#!/usr/bin/env python3
"""
Inject a shared navigation placeholder into all HTML files.

Replaces any existing <nav id="mainNav">...</nav> block with:

  <div id="site-nav"></div>
  <script>fetch('/components/_nav.html')...</script>

Also ensures an "active" class is applied to the current page link.

Safety:
- Does not touch <main> content.
- Works for static hosting (client-side fetch).
"""

from __future__ import annotations

import re
from pathlib import Path


NAV_PATTERN = re.compile(r"<nav\b[^>]*\bid=[\"']mainNav[\"'][\s\S]*?</nav>", re.IGNORECASE)


INJECTION = """<div id="site-nav"></div>
<script>
  (function () {
    function normalizePath(p) {
      if (!p) return "/";
      // remove query/hash if any (safety)
      p = p.split("?")[0].split("#")[0];
      // treat /index.html as /
      if (p === "/index.html") p = "/";
      // normalize trailing slash (keep root)
      if (p.length > 1 && p.endsWith("/")) p = p.slice(0, -1);
      return p;
    }

    function normalizeHref(href) {
      if (!href) return "/";
      // keep only pathname for absolute URLs
      try {
        if (href.startsWith("http")) return normalizePath(new URL(href).pathname);
      } catch (e) {}
      return normalizePath(href);
    }

    fetch('/components/_nav.html')
      .then(r => r.text())
      .then(html => {
        var mount = document.getElementById('site-nav');
        if (!mount) return;
        mount.innerHTML = html;

        var current = normalizePath(window.location.pathname || "/");
        var links = mount.querySelectorAll('nav a[href]');
        links.forEach(function (a) {
          var target = normalizeHref(a.getAttribute('href'));
          if (target === current) {
            a.classList.add('active');
          }
        });
      });
  })();
</script>"""


def should_process(path: Path) -> bool:
  # Skip generated Next preview app, node_modules, and components partial files
  p = str(path).replace("\\", "/")
  if "/node_modules/" in p:
    return False
  if "/darneo-next-preview/" in p:
    return False
  if p.endswith("/components/_nav.html"):
    return False
  return path.suffix.lower() == ".html"


def process_file(path: Path) -> bool:
  raw = path.read_text(encoding="utf-8", errors="ignore")
  if "id=\"site-nav\"" in raw or "id='site-nav'" in raw:
    return False

  m = NAV_PATTERN.search(raw)
  if not m:
    return False

  updated = raw[: m.start()] + INJECTION + raw[m.end() :]
  path.write_text(updated, encoding="utf-8")
  return True


def main() -> None:
  repo_root = Path(__file__).resolve().parents[1]
  html_files = [p for p in repo_root.rglob("*.html") if should_process(p)]

  changed = 0
  for p in html_files:
    if process_file(p):
      changed += 1

  print(f"✅ Navigation injectée: {changed} fichier(s) modifié(s).")


if __name__ == "__main__":
  main()

