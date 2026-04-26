import os
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent

PALETTE = {
    "primary": "#E86C2F",
    "secondary": "#E86C2F",
    "secondary_hover": "#C95A23",
    "background_light": "#F4ECE1",
    "surface_light": "#FAF8F5",
    "surface_dark": "#2F2F2F",
    "surface_elevated": "#E8DED2",
    "text_main_light": "#2F2F2F",
    "text_main_dark": "#FFFFFF",
    "accent": "#E86C2F",
    "border": "#D9CFC3",
}

WA_NUMBER = "212642599470"
WA_URL = f"https://wa.me/{WA_NUMBER}"


def update_tailwind_config(html: str) -> str:
    # Update `tailwind.config = { theme: { extend: { colors: { ... }}}}`
    repls = {
        r'primary:\s*"#(?:[0-9A-Fa-f]{6})"': f'primary: "{PALETTE["primary"]}"',
        r'secondary:\s*"#(?:[0-9A-Fa-f]{6})"': f'secondary: "{PALETTE["secondary"]}"',
        r'"secondary-hover"\s*:\s*"#(?:[0-9A-Fa-f]{6})"': f'"secondary-hover": "{PALETTE["secondary_hover"]}"',
        r'"background-light"\s*:\s*"#(?:[0-9A-Fa-f]{6})"': f'"background-light": "{PALETTE["background_light"]}"',
        r'"surface-light"\s*:\s*"#(?:[0-9A-Fa-f]{6})"': f'"surface-light": "{PALETTE["surface_light"]}"',
        r'"surface-dark"\s*:\s*"#(?:[0-9A-Fa-f]{6})"': f'"surface-dark": "{PALETTE["surface_dark"]}"',
        r'"surface-elevated"\s*:\s*"#(?:[0-9A-Fa-f]{6})"': f'"surface-elevated": "{PALETTE["surface_elevated"]}"',
        r'"text-main-light"\s*:\s*"#(?:[0-9A-Fa-f]{6})"': f'"text-main-light": "{PALETTE["text_main_light"]}"',
        r'"text-main-dark"\s*:\s*"#(?:[0-9A-Fa-f]{6})"': f'"text-main-dark": "{PALETTE["text_main_dark"]}"',
        r'"accent"\s*:\s*"#(?:[0-9A-Fa-f]{6})"': f'"accent": "{PALETTE["accent"]}"',
    }

    for pat, rep in repls.items():
        html = re.sub(pat, rep, html)

    return html


def update_critical_css(html: str) -> str:
    # Replace the “critical CSS inline” colors used at top-of-head.
    html = re.sub(r'background-color:#ECFDF5', f'background-color:{PALETTE["background_light"]}', html)
    html = re.sub(r'\.bg-primary\{background-color:#0D9488\}', f'.bg-primary{{background-color:{PALETTE["primary"]}}}', html)
    html = re.sub(r'\.text-primary\{color:#0D9488\}', f'.text-primary{{color:{PALETTE["primary"]}}}', html)
    html = re.sub(r'\.bg-background-light\{background-color:#ECFDF5\}', f'.bg-background-light{{background-color:{PALETTE["background_light"]}}}', html)
    html = re.sub(r'\.border-primary\{border-color:#0D9488\}', f'.border-primary{{border-color:{PALETTE["border"]}}}', html)

    html = re.sub(r'::-webkit-scrollbar-track\s*\{\s*background:\s*#ECFDF5;\s*\}', f'::-webkit-scrollbar-track {{ background: {PALETTE["background_light"]}; }}', html)
    html = re.sub(r'::-webkit-scrollbar-thumb\s*\{\s*background:\s*#0D9488;\s*', f'::-webkit-scrollbar-thumb {{\n            background: {PALETTE["primary"]};\n            ', html)

    # Pattern overlay (radial grid dots)
    html = re.sub(r'radial-gradient\(#0D9488\s*1px,\s*transparent\s*1px\)', f'radial-gradient({PALETTE["primary"]} 1px, transparent 1px)', html)
    html = re.sub(r'rgba\(\s*13,\s*148,\s*136,\s*0\.35\)', f'rgba(232, 108, 47, 0.35)', html)
    html = re.sub(r'radial-gradient\(circle,\s*rgba\(13,\s*148,\s*136,\s*0\.35\)\s*1px,\s*transparent\s*1px\)',
                   f'radial-gradient(circle, rgba(232, 108, 47, 0.35) 1px, transparent 1px)', html)

    return html


def update_theme_color(html: str) -> str:
    return re.sub(r'content="#0D9488"', 'content="#E86C2F"', html)


def update_hero_overlay_pattern(html: str) -> str:
    # Some pages embed a pattern overlay with rgba(13, 148, 136, ...).
    html = re.sub(r'rgba\(\s*13,\s*148,\s*136,', 'rgba(232, 108, 47,', html)
    return html


def update_header_cta(html: str) -> str:
    # Replace CTA button text.
    html = re.sub(r'>\s*Contactez-nous\s*<', '> Demander un devis <', html)

    # Change WhatsApp-CTA links to `devis.html`, but keep the footer WhatsApp icon.
    # Heuristic: if the anchor has aria-label="WhatsApp", do not replace.
    html = re.sub(
        rf'href="{re.escape(WA_URL)}"(?![^>]*aria-label="WhatsApp")',
        'href="devis.html"',
        html,
    )

    # Safety: restore the footer WhatsApp icon link if it was replaced.
    # (Some templates place aria-label in a position that can bypass the heuristic.)
    html = re.sub(
        rf'(<a[^>]*aria-label="WhatsApp"[^>]*?)href="devis\.html"',
        rf'\1href="{WA_URL}"',
        html,
    )
    return html


def update_footer(html: str) -> str:
    # Force footer background to charcoal (avoid orange when primary becomes orange).
    # Match common footer format: <footer class="bg-primary text-white ...
    html = re.sub(r'<footer\s+class="bg-primary\s+text-white', '<footer class="bg-[#2F2F2F] text-white', html)
    return html


def apply_site_updates(file_path: Path) -> bool:
    try:
        original = file_path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        original = file_path.read_text(encoding="latin-1")

    html = original

    html = update_tailwind_config(html)
    html = update_critical_css(html)
    html = update_theme_color(html)
    html = update_hero_overlay_pattern(html)
    html = update_header_cta(html)
    html = update_footer(html)

    if html != original:
        file_path.write_text(html, encoding="utf-8")
        return True
    return False


def main() -> None:
    files = []
    for root, _, filenames in os.walk(ROOT):
        for name in filenames:
            if name.endswith(".html"):
                files.append(Path(root) / name)

    changed = 0
    for fp in sorted(files):
        # Skip backups if present
        if any(tag in fp.name for tag in [".backup-", ".latest", ".git-version"]):
            continue
        if fp.name.endswith(".json") or fp.suffix != ".html":
            continue
        if apply_site_updates(fp):
            changed += 1

    print(f"Updated {changed} HTML files.")


if __name__ == "__main__":
    main()

