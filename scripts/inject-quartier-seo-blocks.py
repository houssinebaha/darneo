#!/usr/bin/env python3
"""Injecte blocs SEO uniques + FAQ JSON-LD dans renovation-*-agadir.html depuis data/quartiers.json."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / "data" / "quartiers.json").read_text(encoding="utf-8"))

FILE_SLUG = {
    "renovation-founty-agadir.html": "founty",
    "renovation-tildi-agadir.html": "tildi",
    "renovation-talborjt-agadir.html": "talborjt",
    "renovation-hay-mohammadi-agadir.html": "hay-mohammadi",
    "renovation-cite-suisse-agadir.html": "cite-suisse",
    "renovation-hay-riad-salam-agadir.html": "hay-riad-salam",
    "renovation-hay-adrar-agadir.html": "hay-adrar",
    "renovation-ait-melloul-agadir.html": "ait-melloul",
    "renovation-dakhla-agadir.html": "dakhla",
    "renovation-bensergao-agadir.html": "bensergao",
}

MARKER = "<!-- SEO-QUARTIER-BLOCS -->"


def travaux_items(s: str):
    parts = [p.strip() for p in s.split(",") if p.strip()]
    return "\n".join(f'                <li>{p[0].upper() + p[1:] if p else ""}</li>' for p in parts)


def build_blocks(q: dict) -> str:
    nom = q["nom"]
    sp1 = q["quartiers_proches"][0]
    sp2 = q["quartiers_proches"][1]
    sl1 = q["slug_proches"][0]
    sl2 = q["slug_proches"][1]
    return f"""{MARKER}
            <section class="quartier-profil not-prose mt-10 border-t border-gray-200 dark:border-gray-700 pt-8">
                <h2 class="font-display text-2xl sm:text-3xl font-bold text-primary dark:text-white mb-4">Rénover à {nom} : ce qu'il faut savoir</h2>
                <p class="text-text-main-light dark:text-gray-300 leading-relaxed mb-4">{q["caracteristiques"].strip()} — {q["profil_client"].strip()}.</p>
                <p class="text-text-main-light dark:text-gray-300 leading-relaxed">{q["specificite_locale"].strip()}</p>
            </section>
            <section class="travaux-frequents not-prose mt-10">
                <h2 class="font-display text-2xl sm:text-3xl font-bold text-primary dark:text-white mb-4">Travaux les plus demandés à {nom}</h2>
                <ul class="list-disc pl-6 space-y-2 text-text-main-light dark:text-gray-300">
{travaux_items(q["travaux_frequents"])}
                </ul>
            </section>
            <section class="realisation-exemple not-prose mt-10">
                <h2 class="font-display text-2xl sm:text-3xl font-bold text-primary dark:text-white mb-4">Exemple de réalisation à {nom}</h2>
                <p class="text-text-main-light dark:text-gray-300 leading-relaxed">{q["realisation_exemple"].strip()}</p>
            </section>
            <section class="budget-delais not-prose mt-10">
                <h2 class="font-display text-2xl sm:text-3xl font-bold text-primary dark:text-white mb-4">Budget et délais à {nom}</h2>
                <div class="not-prose overflow-x-auto w-full">
                    <table class="mx-auto w-full max-w-2xl border border-gray-200 dark:border-gray-600 rounded-lg text-sm">
                        <thead class="bg-primary/10 dark:bg-surface-dark">
                            <tr>
                                <th class="text-left px-4 py-3 font-semibold text-text-main-light dark:text-white">Type de bien</th>
                                <th class="text-left px-4 py-3 font-semibold text-text-main-light dark:text-white">Fourchette de prix</th>
                                <th class="text-left px-4 py-3 font-semibold text-text-main-light dark:text-white">Délai moyen</th>
                            </tr>
                        </thead>
                        <tbody class="text-text-main-light dark:text-gray-300">
                            <tr class="border-t border-gray-200 dark:border-gray-600">
                                <td class="px-4 py-3">{q["type_dominant"]}</td>
                                <td class="px-4 py-3">{q["fourchette_prix"]}</td>
                                <td class="px-4 py-3">{q["delai_moyen"]}</td>
                            </tr>
                        </tbody>
                    </table>
                </div>
            </section>
            <section class="quartiers-proches not-prose mt-10 mb-8">
                <h2 class="font-display text-2xl sm:text-3xl font-bold text-primary dark:text-white mb-4">Nous intervenons aussi dans les quartiers voisins</h2>
                <ul class="list-disc pl-6 space-y-2 text-text-main-light dark:text-gray-300">
                    <li><a href="renovation-{sl1}-agadir.html" class="text-primary font-semibold hover:underline">Rénovation {sp1}</a></li>
                    <li><a href="renovation-{sl2}-agadir.html" class="text-primary font-semibold hover:underline">Rénovation {sp2}</a></li>
                </ul>
            </section>
"""


def faq_ld(q: dict) -> str:
    nom = q["nom"]
    d = q["delai_moyen"]
    f = q["fourchette_prix"]
    payload = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": f"Quel est le délai pour rénover un appartement à {nom} ?",
                "acceptedAnswer": {
                    "@type": "Answer",
                    "text": f"{d} selon l'état et les prestations. DARNÉO établit un planning détaillé dès le devis.",
                },
            },
            {
                "@type": "Question",
                "name": f"Quel budget prévoir pour rénover à {nom} ?",
                "acceptedAnswer": {
                    "@type": "Answer",
                    "text": f"Comptez {f} selon le type de bien et les travaux envisagés. Devis gratuit sous 48h.",
                },
            },
            {
                "@type": "Question",
                "name": f"DARNÉO intervient-il à {nom} ?",
                "acceptedAnswer": {
                    "@type": "Answer",
                    "text": f"Oui, DARNÉO intervient à {nom} et dans tout Agadir depuis 2015. Nous nous déplaçons pour une visite et un chiffrage personnalisé.",
                },
            },
        ],
    }
    import json as _json

    return (
        '            <script type="application/ld+json">\n            '
        + _json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
        + "\n            </script>"
    )


def main():
    for fname, slug in FILE_SLUG.items():
        path = ROOT / fname
        if not path.is_file():
            print("skip missing", fname)
            continue
        q = DATA[slug]
        text = path.read_text(encoding="utf-8")
        if MARKER in text:
            print("already patched", fname)
            continue
        # Insert after first closing </ul> that follows "Nos services de rénovation"
        m = re.search(
            r'(<h2 class="font-display[^"]*"[^>]*>Nos services de rénovation à [^<]+</h2>\s*<ul class="space-y-4[^"]*">[\s\S]*?</ul>)',
            text,
        )
        if not m:
            print("NO MATCH services ul", fname)
            continue
        insert_at = m.end()
        new_text = text[:insert_at] + "\n" + build_blocks(q) + text[insert_at:]
        # Replace FAQPage script (first application/ld+json after FAQ heading block)
        new_text, n = re.subn(
            r'<script type="application/ld\+json">\s*\{"@context":"https://schema\.org","@type":"FAQPage"[\s\S]*?</script>',
            faq_ld(q),
            new_text,
            count=1,
        )
        if n != 1:
            print("WARN FAQ replace count", n, fname)
        path.write_text(new_text, encoding="utf-8")
        print("OK", fname)


if __name__ == "__main__":
    main()
