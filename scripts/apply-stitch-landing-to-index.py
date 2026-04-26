#!/usr/bin/env python3
"""Replace index.html <body> with darneo-stitch-frontend landing (nav→footer)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / "index.html"
STITCH = ROOT / "darneo-stitch-frontend" / "index.html"

BODY_OPEN = (
    '<body class="darneo-home darneo-home-premium bg-background-light '
    'dark:bg-background-dark text-text-main-light dark:text-text-main-dark '
    'font-body transition-colors duration-300 scroll-smooth" '
    'data-i18n-page="index">\n'
)

SCRIPTS = """
<script src="js/stitch-landing.js" defer></script>
<script src="js/overflow-debug.js" defer></script>
<script src="js/i18n-darneo.js" defer></script>
<script src="js/mobile-cta-reveal.js" defer></script>
<script>
(function() {
    function updateYear() {
        var el = document.getElementById("copyright-year");
        if (el) el.textContent = new Date().getFullYear();
    }
    if (document.readyState === "loading") {
        document.addEventListener("DOMContentLoaded", updateYear);
    } else {
        updateYear();
    }
})();
</script>
</body>
</html>
"""


def main():
    idx = INDEX.read_text(encoding="utf-8")
    st = STITCH.read_text(encoding="utf-8")

    i = idx.find("<body")
    if i < 0:
        raise SystemExit("index.html: no <body>")
    j = idx.find(">", i)
    body_tag_end = j + 1

    n = st.find("<nav ")
    f = st.find("</footer>") + len("</footer>")
    if n < 0 or f <= n:
        raise SystemExit("stitch index: nav/footer not found")
    chunk = st[n:f]

    ei = chunk.find('<section id="expertise"')
    if ei != -1 and "</main>" not in chunk[:ei]:
        chunk = chunk[:ei] + "\n</main>\n" + chunk[ei:]

    chunk = chunk.replace("DARNEO</span>", "DARNÉO</span>")
    chunk = chunk.replace('uppercase">DARNEO</h2>', 'uppercase">DARNÉO</h2>')
    chunk = chunk.replace(
        'href="https://www.darneo.ma/devis.html"',
        'href="devis.html"',
    )
    chunk = chunk.replace(
        "<p>© 2026 DARNEO.",
        '<p>© <span id="copyright-year">2026</span> DARNÉO.',
    )
    chunk = chunk.replace(
        'href="https://www.instagram.com"',
        'href="https://www.instagram.com/darneo.ma/"',
    )
    chunk = chunk.replace(
        'href="https://www.linkedin.com"',
        'href="https://www.linkedin.com/company/dar-neo/"',
    )

    disc = (
        '<a class="text-primary font-semibold text-sm flex items-center gap-1 '
        'group-hover:gap-2 transition-all" href="#">\n                        Découvrir'
    )
    chunk = chunk.replace(
        disc,
        '<a class="text-primary font-semibold text-sm flex items-center gap-1 '
        'group-hover:gap-2 transition-all" href="services.html">\n                        Découvrir',
        3,
    )

    chunk = chunk.replace(
        'rounded-full text-white bg-primary hover:bg-secondary hover:border-secondary transition-all duration-300 shadow-lg hover:shadow-xl transform hover:-translate-y-1" href="#">\n                    Demander un devis gratuit',
        'rounded-full text-white bg-primary hover:bg-secondary hover:border-secondary transition-all duration-300 shadow-lg hover:shadow-xl transform hover:-translate-y-1" href="devis.html">\n                    Demander un devis gratuit',
    )
    chunk = chunk.replace(
        'transform hover:-translate-y-0.5 group" href="#">\n                Devis gratuit',
        'transform hover:-translate-y-0.5 group" href="devis.html">\n                Devis gratuit',
    )

    chunk = chunk.replace(
        'href="https://www.darneo.ma/mentions-legales.html"',
        'href="mentions-legales.html"',
    )
    chunk = chunk.replace(
        'href="https://www.darneo.ma/politique-confidentialite.html"',
        'href="politique-confidentialite.html"',
    )

    out = idx[:i] + BODY_OPEN + chunk + SCRIPTS
    INDEX.write_text(out, encoding="utf-8")
    print("Updated", INDEX)


if __name__ == "__main__":
    main()
