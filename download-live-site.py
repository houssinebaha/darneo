#!/usr/bin/env python3
"""
Télécharge le site darneo.ma en local (miroir statique).

- Lit sitemap.xml
- Télécharge chaque page HTML
- Extrait les assets (img/link/script) et les télécharge aussi
- Conserve l'arborescence relative au domaine
"""
from __future__ import annotations

import html
import os
import re
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

BASE = "https://www.darneo.ma"
OUT = Path(__file__).parent / "_live-darneo"
HTML_EXTS = {".html", ".htm", ""}
UA = "Mozilla/5.0 (DARNEO local mirror)"

ASSET_ATTR_RE = re.compile(
    r"""(?:src|href|data-src|data-bg|srcset)\s*=\s*["']([^"']+)["']""",
    re.IGNORECASE,
)
URL_PAREN_RE = re.compile(r"""url\(\s*["']?([^)"']+)["']?\s*\)""", re.IGNORECASE)


def fetch(url: str) -> bytes | None:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.read()
    except Exception as e:
        print(f"  ! {url} -> {e}")
        return None


def url_to_local(url: str) -> Path | None:
    p = urllib.parse.urlparse(url)
    if p.netloc and p.netloc not in {"darneo.ma", "www.darneo.ma"}:
        return None
    path = urllib.parse.unquote(p.path)
    if path.endswith("/") or path == "":
        path = path + "index.html"
    return OUT / path.lstrip("/")


def save(url: str, data: bytes) -> Path | None:
    local = url_to_local(url)
    if not local:
        return None
    local.parent.mkdir(parents=True, exist_ok=True)
    local.write_bytes(data)
    return local


def extract_assets(html_text: str, page_url: str) -> set[str]:
    urls: set[str] = set()
    for m in ASSET_ATTR_RE.finditer(html_text):
        raw = html.unescape(m.group(1)).strip()
        if raw.startswith(("data:", "mailto:", "tel:", "javascript:", "#")):
            continue
        if "srcset" in m.group(0).lower():
            for part in raw.split(","):
                token = part.strip().split(" ")[0]
                if token:
                    urls.add(urllib.parse.urljoin(page_url, token))
        else:
            urls.add(urllib.parse.urljoin(page_url, raw))
    for m in URL_PAREN_RE.finditer(html_text):
        raw = m.group(1).strip()
        if raw.startswith("data:"):
            continue
        urls.add(urllib.parse.urljoin(page_url, raw))
    return urls


def is_html(url: str) -> bool:
    p = urllib.parse.urlparse(url)
    ext = os.path.splitext(p.path)[1].lower()
    return ext in HTML_EXTS


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)

    sitemap_path = OUT / "sitemap.xml"
    if not sitemap_path.exists():
        data = fetch(f"{BASE}/sitemap.xml")
        if not data:
            sys.exit("Impossible de récupérer sitemap.xml")
        sitemap_path.write_bytes(data)
    sitemap_xml = sitemap_path.read_text(encoding="utf-8")
    root = ET.fromstring(sitemap_xml)
    ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    pages = [el.text.strip() for el in root.findall("sm:url/sm:loc", ns) if el.text]
    pages = [u for u in pages if urllib.parse.urlparse(u).netloc.endswith("darneo.ma")]

    extra = [f"{BASE}/robots.txt", f"{BASE}/favicon.png", f"{BASE}/logo.png", f"{BASE}/logo-darneo.png"]

    asset_queue: set[str] = set()
    done: set[str] = set()

    print(f"Pages HTML depuis sitemap : {len(pages)}")
    for i, url in enumerate(pages, 1):
        if url in done:
            continue
        print(f"[{i}/{len(pages)}] {url}")
        data = fetch(url)
        done.add(url)
        if not data:
            continue
        save(url, data)
        try:
            text = data.decode("utf-8", errors="replace")
        except Exception:
            text = ""
        for a in extract_assets(text, url):
            if a not in done:
                asset_queue.add(a)

    for u in extra:
        asset_queue.add(u)

    print(f"\nAssets à télécharger : {len(asset_queue)}")
    for i, url in enumerate(sorted(asset_queue), 1):
        if url in done:
            continue
        local = url_to_local(url)
        if not local:
            continue
        if local.exists():
            done.add(url)
            continue
        print(f"  [{i}/{len(asset_queue)}] {url}")
        data = fetch(url)
        done.add(url)
        if not data:
            continue
        save(url, data)
        if local.suffix.lower() == ".css":
            try:
                css = data.decode("utf-8", errors="replace")
            except Exception:
                css = ""
            for a in extract_assets(css, url):
                asset_queue.add(a)
        time.sleep(0.02)

    print(f"\nTerminé. Dossier local : {OUT}")


if __name__ == "__main__":
    main()
