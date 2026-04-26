/**
 * Barre #appeler-devis : visible à partir de la moitié de page (mobile).
 * Ajoute la classe mobile-sticky-cta-bar--visible sur #appeler-devis.
 */
(function () {
    function ensureBar() {
        var existing = document.getElementById("appeler-devis");
        if (existing) return existing;

        var barEl = document.createElement("div");
        barEl.id = "appeler-devis";
        barEl.className =
            "md:hidden fixed bottom-0 left-0 right-0 z-[60] mobile-sticky-cta-bar bg-primary/95 backdrop-blur-md border-t border-white/10 shadow-[0_-4px_20px_rgba(0,0,0,0.15)]";
        barEl.setAttribute("role", "region");
        barEl.setAttribute("aria-label", "Contact rapide");
        barEl.innerHTML =
            '<div class="flex gap-3 px-4 py-3">' +
            '  <a href="tel:+212642599470" class="flex-1 inline-flex items-center justify-center gap-2 bg-white/10 hover:bg-white/20 active:bg-white/15 transition-colors rounded-xl px-4 py-3.5 text-white text-sm font-semibold min-h-[52px]" aria-label="Appeler DARNÉO au téléphone">' +
            '    <svg class="shrink-0 text-xl" viewBox="0 0 24 24" width="24" height="24" fill="currentColor" aria-hidden="true" focusable="false"><path d="M20.01 15.38c-1.23 0-2.42-.2-3.53-.56-.35-.12-.74-.03-1.01.24l-1.57 1.97c-2.83-1.44-5.15-3.75-6.59-6.59l1.94-1.57c.27-.27.35-.66.25-1.01-.37-1.11-.56-2.3-.56-3.53 0-.54-.45-.99-.99-.99H4.19C3.65 3 3 3.24 3 3.99 3 13.28 10.73 21 20.01 21c.71 0 .99-.63.99-1.18v-3.45c0-.54-.45-.99-.99-.99z"/></svg>' +
            "    <span>Appeler</span>" +
            "  </a>" +
            '  <a href="/devis.html" class="flex-1 inline-flex items-center justify-center gap-2 rounded-xl px-4 py-3.5 text-sm font-semibold min-h-[52px] shadow-lg bg-secondary text-text-main-light hover:bg-secondary-hover transition-colors" aria-label="Demander un devis">' +
            "    <span>Devis</span>" +
            "  </a>" +
            "</div>";

        document.body.appendChild(barEl);

        // Évite que la barre masque le bas de page (mobile uniquement).
        if (!document.getElementById("mobile-cta-safe-area-style")) {
            var style = document.createElement("style");
            style.id = "mobile-cta-safe-area-style";
            style.textContent =
                "@media (max-width: 767px){body{padding-bottom:calc(88px + env(safe-area-inset-bottom, 0px));}}";
            document.head.appendChild(style);
        }

        return barEl;
    }

    var bar = ensureBar();

    var mqMobile = window.matchMedia("(max-width: 767px)");

    function update() {
        if (!mqMobile.matches) {
            bar.classList.remove("mobile-sticky-cta-bar--visible");
            return;
        }
        var doc = document.documentElement;
        var body = document.body;
        var scrollTop = window.scrollY || doc.scrollTop || body.scrollTop || 0;
        var viewH = window.innerHeight || doc.clientHeight || 0;
        var fullH = Math.max(body.scrollHeight, doc.scrollHeight, body.offsetHeight, doc.offsetHeight);
        var maxScroll = Math.max(1, fullH - viewH);
        var progress = scrollTop / maxScroll; // 0 → top, 1 → bottom
        var show = progress >= 0.5;
        bar.classList.toggle("mobile-sticky-cta-bar--visible", show);
    }

    if (typeof mqMobile.addEventListener === "function") {
        mqMobile.addEventListener("change", update);
    } else if (typeof mqMobile.addListener === "function") {
        mqMobile.addListener(update);
    }

    if (document.readyState === "loading") {
        document.addEventListener("DOMContentLoaded", update);
    } else {
        update();
    }
    window.addEventListener("scroll", update, { passive: true });
    window.addEventListener("resize", update, { passive: true });
})();
