#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Prévisualisation locale : réécrit l’URL guide vers téléchargement.html
(équivalent Apache de .htaccess), car python -m http.server n’applique pas .htaccess.
"""
from __future__ import annotations

import argparse
import http.server
import os
import socketserver
from urllib.parse import unquote, urlparse

PORT_DEFAULT = 8899
OFF_MARKET_TARGET = "http://localhost:3000/off-market"
GUIDE_CANONICAL_PATHS = frozenset(
    (
        "/guide-complet-renover-appartement",
        "/Guide_Complet_pour_Rénover_votre_Appartement",
    )
)


class DarneoHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def _maybe_redirect_off_market(self) -> bool:
        parsed = urlparse(self.path)
        path_decoded = unquote(parsed.path)
        base = path_decoded.rstrip("/") or "/"
        if base == "/off-market":
            self.send_response(302)
            self.send_header("Location", OFF_MARKET_TARGET)
            self.end_headers()
            return True
        return False

    def _rewrite_guide_path(self) -> None:
        parsed = urlparse(self.path)
        path_decoded = unquote(parsed.path)
        base = path_decoded.rstrip("/") or "/"
        if base in GUIDE_CANONICAL_PATHS:
            q = parsed.query
            self.path = "/téléchargement.html" + (f"?{q}" if q else "")

    def do_GET(self):
        if self._maybe_redirect_off_market():
            return None
        self._rewrite_guide_path()
        return super().do_GET()

    def do_HEAD(self):
        if self._maybe_redirect_off_market():
            return None
        self._rewrite_guide_path()
        return super().do_HEAD()


def main() -> None:
    parser = argparse.ArgumentParser(description="Prévisualisation locale DARNÉO")
    parser.add_argument(
        "-p",
        "--port",
        type=int,
        default=int(os.environ.get("PORT", PORT_DEFAULT)),
        help=f"Port (défaut: {PORT_DEFAULT})",
    )
    args = parser.parse_args()
    root = os.path.dirname(os.path.abspath(__file__))
    os.chdir(root)
    with socketserver.TCPServer(("", args.port), DarneoHTTPRequestHandler) as httpd:
        print(f"http://127.0.0.1:{args.port}/  (racine: {root})")
        print("Guide (URL canonique): http://127.0.0.1:{}/guide-complet-renover-appartement".format(args.port))
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nArrêt du serveur.")


if __name__ == "__main__":
    main()
