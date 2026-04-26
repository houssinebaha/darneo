#!/usr/bin/env python3
"""Réordonne index.html : Expertise → Pourquoi → Témoignages → Stats → Services (flux Stitch)."""
from pathlib import Path
from typing import Optional, Tuple

ROOT = Path(__file__).resolve().parents[1]
path = ROOT / "index.html"
html = path.read_text(encoding="utf-8")
if "id=\"darneo-trust-strip\"" in html:
    print("Déjà réordonné (darneo-trust-strip présent). Arrêt.")
    raise SystemExit(0)

MARK_POURQUOI_START = "<!-- Pourquoi DARNÉO Section -->"
MARK_TEMOIN_START = "<!-- Témoignages Section -->"
MARK_SERVICES_START = "<!-- Services Section -->"
MARK_PROCESS_START = "<!-- Processus Section"

# Extraire blocs Pourquoi et Témoignages (entre leurs marqueurs et </section> suivant)
def extract_section(html: str, start_marker: str, next_marker: Optional[str]) -> Tuple[str, str]:
    i = html.find(start_marker)
    if i < 0:
        raise SystemExit(f"Missing {start_marker}")
    if next_marker:
        j = html.find(next_marker, i)
    else:
        j = len(html)
    chunk = html[i:j]
    # trim to last </section> in chunk
    last = chunk.rfind("</section>")
    if last < 0:
        raise SystemExit("No </section> in chunk")
    section = chunk[: last + len("</section>")]
    rest_before = html[:i]
    rest_after = html[i + len(section) :]
    return section, rest_before + rest_after


# 1) Retirer Pourquoi puis Témoignages (ordre actuel : après Services)
pourquoi, html = extract_section(html, MARK_POURQUOI_START, MARK_TEMOIN_START)
temoignages, html = extract_section(html, MARK_TEMOIN_START, MARK_PROCESS_START)

# 2) html ne contient plus pourquoi/temoignages ; insérer trust hors de services
si = html.find(MARK_SERVICES_START)
if si < 0:
    raise SystemExit("Services not found")

# Trouver le bloc trust dans services (première occurrence après services start)
trust_start = html.find("<!-- Trust Elements -->", si)
if trust_start < 0:
    raise SystemExit("Trust Elements not found")
trust_end = html.find("<!-- Nos prestations", trust_start)
if trust_end < 0:
    raise SystemExit("Nos prestations not found")
trust_block = html[trust_start:trust_end]
html_wo_trust = html[:trust_start] + html[trust_end:]

# Section stats isolée (comme Stitch : après témoignages)
trust_section = (
    '<!-- Chiffres clés (après avis, comme maquette Stitch) -->\n'
    '<section id="darneo-trust-strip" class="darneo-premium-trust-strip py-12 sm:py-16 px-4 sm:px-6 scroll-mt-24" aria-label="Chiffres clés DARNÉO">\n'
    '    <div class="max-w-5xl mx-auto">\n'
    '        <h2 class="font-display text-xl sm:text-2xl md:text-3xl text-center text-text-main-light dark:text-white font-bold mb-8 sm:mb-10 tracking-tight">\n'
    '            <span data-i18n="trustStripH2">Des solutions complètes pour chaque projet</span>\n'
    "        </h2>\n"
    + trust_block.replace(
        'class="darneo-trust-stats grid grid-cols-2 md:grid-cols-4 gap-4 sm:gap-6 mb-16 sm:mb-20"',
        'class="darneo-trust-stats grid grid-cols-1 sm:grid-cols-3 gap-4 sm:gap-6 mb-0"',
    )
    + "    </div>\n</section>\n\n"
)

# Ne pas modifier le HTML du trust ici : le script `reorder-index-stitch-flow.py` est idempotent
# seulement si les marqueurs existent. Pour 3 cartes uniquement, éditer index.html à la main.

# Réinsérer : après modal, avant Services : pourquoi, temoignages, trust_section
insert_anchor = html_wo_trust.find(MARK_SERVICES_START)
if insert_anchor < 0:
    raise SystemExit("Services anchor lost")

block = "\n" + pourquoi + "\n\n" + temoignages + "\n\n" + trust_section

new_html = html_wo_trust[:insert_anchor] + block + html_wo_trust[insert_anchor:]

path.write_text(new_html, encoding="utf-8")
print("OK index.html réordonné (Pourquoi → Témoignages → Stats → Services).")
