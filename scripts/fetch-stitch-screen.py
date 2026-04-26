#!/usr/bin/env python3
"""
Télécharge le HTML et la capture d’un écran Stitch via l’API MCP HTTP (JSON-RPC 2.0).
Clé : https://stitch.withgoogle.com/settings (API Keys)

Usage:
  export STITCH_API_KEY="..."
  python3 scripts/fetch-stitch-screen.py

Variables optionnelles :
  STITCH_PROJECT_ID, STITCH_SCREEN_ID, STITCH_OUT_DIR
"""
from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

MCP_URL = "https://stitch.googleapis.com/mcp"
DEFAULT_PROJECT = "3785068560607181271"
DEFAULT_SCREEN = "2a930f7b222e492386d8cc6e14dc20ff"
_JSONRPC_ID = 1


def stitch_call(api_key: str, tool: str, arguments: dict) -> dict:
    payload = {
        "jsonrpc": "2.0",
        "id": _JSONRPC_ID,
        "method": "tools/call",
        "params": {"name": tool, "arguments": arguments},
    }
    data = json.dumps(payload).encode("utf-8")
    headers = {"Content-Type": "application/json"}
    if api_key:
        headers["X-Goog-Api-Key"] = api_key
    req = urllib.request.Request(MCP_URL, data=data, headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=120) as resp:
        return json.loads(resp.read().decode("utf-8"))


def download(url: str, dest: Path) -> None:
    req = urllib.request.Request(url, method="GET")
    with urllib.request.urlopen(req, timeout=120) as resp:
        dest.write_bytes(resp.read())


def unwrap_tool_result(raw: dict) -> dict:
    if raw.get("error"):
        err = raw["error"]
        raise RuntimeError(err.get("message", str(err)))
    result = raw.get("result")
    if not isinstance(result, dict):
        raise RuntimeError(f"Réponse MCP inattendue: {raw!r}"[:500])
    if result.get("isError"):
        parts = []
        for item in result.get("content") or []:
            if isinstance(item, dict) and item.get("text"):
                parts.append(str(item["text"]))
        raise RuntimeError("\n".join(parts) or "Erreur MCP sans message")
    for item in result.get("content") or []:
        if not isinstance(item, dict):
            continue
        if item.get("type") == "text" and item.get("text"):
            try:
                return json.loads(item["text"])
            except json.JSONDecodeError:
                continue
    if "htmlCode" in result or "screenshot" in result:
        return result
    raise RuntimeError("Pas de données écran parsables dans la réponse MCP.")


def main() -> int:
    api_key = os.environ.get("STITCH_API_KEY", "").strip()
    if not api_key:
        print("Définis STITCH_API_KEY (clé depuis stitch.withgoogle.com/settings).", file=sys.stderr)
        return 1

    project_id = os.environ.get("STITCH_PROJECT_ID", DEFAULT_PROJECT).strip()
    screen_id = os.environ.get("STITCH_SCREEN_ID", DEFAULT_SCREEN).strip()
    name = f"projects/{project_id}/screens/{screen_id}"

    root = Path(__file__).resolve().parents[1]
    out_raw = (os.environ.get("STITCH_OUT_DIR") or "").strip()
    if out_raw:
        out_dir = Path(out_raw).expanduser()
    else:
        out_dir = root / "stitch_darneo_services" / "darneo_premium_landing_redesign"
    out_dir.mkdir(parents=True, exist_ok=True)

    try:
        raw = stitch_call(
            api_key,
            "get_screen",
            {"name": name, "projectId": project_id, "screenId": screen_id},
        )
        screen = unwrap_tool_result(raw)
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        print(f"HTTP {e.code}: {body}", file=sys.stderr)
        return 1
    except urllib.error.URLError as e:
        print(f"Réseau: {e}", file=sys.stderr)
        return 1
    except RuntimeError as e:
        print(str(e), file=sys.stderr)
        return 1

    html_meta = screen.get("htmlCode") or {}
    shot_meta = screen.get("screenshot") or {}
    html_url = html_meta.get("downloadUrl") if isinstance(html_meta, dict) else None
    img_url = shot_meta.get("downloadUrl") if isinstance(shot_meta, dict) else None

    if not html_url and not img_url:
        print("Pas d’URL de téléchargement:", json.dumps(screen, indent=2)[:3000], file=sys.stderr)
        return 1

    if not html_url and img_url:
        print(
            "Note : l’API ne fournit pas encore htmlCode (export HTML vide). "
            "Exporte le code depuis l’éditeur Stitch ou réessaie plus tard.",
            file=sys.stderr,
        )

    try:
        if html_url:
            download(html_url, out_dir / "code.html")
            print("HTML →", out_dir / "code.html")
        if img_url:
            download(img_url, out_dir / "screen.png")
            print("Capture →", out_dir / "screen.png")
    except urllib.error.URLError as e:
        print(f"Téléchargement: {e}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
