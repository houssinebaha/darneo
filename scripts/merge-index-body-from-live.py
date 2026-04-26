#!/usr/bin/env python3
"""
Replace index.html <body> with the body from a fetched live darneo.ma homepage,
while keeping the local <head> (design system, Tailwind, premium CSS, etc.).

- Strips AR language toggle buttons from the live body (FR-only repo policy).
- Injects darneo-home-premium + scroll-smooth on <body> if missing.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOCAL_INDEX = ROOT / "index.html"
LIVE_FILE = ROOT / "_fetched-darneo-index.html"


def extract_body(html: str) -> str:
    m = re.search(r"<body[^>]*>", html, re.IGNORECASE)
    if not m:
        raise ValueError("no <body> in live HTML")
    end = html.lower().rfind("</body>")
    if end == -1:
        raise ValueError("no </body> in live HTML")
    return html[m.start() : end + len("</body>")]


def strip_ar_toggles(body: str) -> str:
    body = re.sub(
        r'\s*<button[^>]*data-set-lang="ar"[^>]*>AR</button>\s*',
        "",
        body,
        flags=re.IGNORECASE,
    )
    return body


def enhance_body_tag(body: str) -> str:
    def repl(m: re.Match[str]) -> str:
        cls = m.group(1)
        parts = cls.split()
        if "darneo-home-premium" not in parts:
            if "darneo-home" in parts:
                i = parts.index("darneo-home")
                parts.insert(i + 1, "darneo-home-premium")
            else:
                parts.insert(0, "darneo-home-premium")
        if "scroll-smooth" not in parts:
            parts.append("scroll-smooth")
        return f'<body class="{" ".join(parts)}"'

    return re.sub(r"<body\s+class=\"([^\"]*)\"", repl, body, count=1, flags=re.IGNORECASE)


def main() -> int:
    if not LOCAL_INDEX.is_file():
        print("Missing", LOCAL_INDEX, file=sys.stderr)
        return 1
    if not LIVE_FILE.is_file():
        print("Missing", LIVE_FILE, "— run curl first", file=sys.stderr)
        return 1

    local = LOCAL_INDEX.read_text(encoding="utf-8", errors="replace")
    live = LIVE_FILE.read_text(encoding="utf-8", errors="replace")

    i_body = local.lower().find("<body")
    if i_body == -1:
        print("Local index has no <body>", file=sys.stderr)
        return 1
    local_head = local[:i_body].rstrip() + "\n\n"

    body = extract_body(live)
    body = strip_ar_toggles(body)
    body = enhance_body_tag(body)

    out = local_head + body + "\n</html>\n"

    # Safety: single html root
    if out.lower().count("<html") != 1:
        print("Unexpected <html count>", file=sys.stderr)
        return 1

    LOCAL_INDEX.write_text(out, encoding="utf-8")
    print("Wrote", LOCAL_INDEX, "bytes", len(out))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
