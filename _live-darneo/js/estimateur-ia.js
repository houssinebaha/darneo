/**
 * estimation.ia, POST /api/estimate-renovation.php si disponible (PHP),
 * sinon même calcul heuristique côté navigateur (local sans PHP, ou API indisponible).
 */
(function () {
    function formatMad(n) {
        var x = Math.round(Number(n) || 0);
        return String(x).replace(/\B(?=(\d{3})+(?!\d))/g, "\u00a0");
    }

    function esc(s) {
        return String(s || "")
            .replace(/&/g, "&amp;")
            .replace(/</g, "&lt;")
            .replace(/>/g, "&gt;")
            .replace(/"/g, "&quot;");
    }

    function getLang() {
        var lock = document.body && document.body.getAttribute("data-darneo-lang-lock");
        if (lock === "fr" || lock === "ar") return lock;
        return document.documentElement.getAttribute("lang") === "ar" ? "ar" : "fr";
    }

    /**
     * Aligné sur api/estimate-renovation.php → darneo_heuristic_estimate()
     */
    function heuristicLocal(payload) {
        var surface = Number(payload.surface);
        var projectType = payload.project_type || "apartment";
        var scopes = payload.scopes || [];
        var finish = payload.finish || "medium";
        var lang = payload.lang || "fr";

        var typeMult = { apartment: 1, villa: 1.12, commercial: 1.18, office: 1.08 };
        var tm = typeMult[projectType] != null ? typeMult[projectType] : 1;
        var finishMult = { standard: 0.88, medium: 1, high: 1.22 };
        var fm = finishMult[finish] != null ? finishMult[finish] : 1;

        var scopeLabels = {
            full_reno: 0.35,
            kitchen: 0.12,
            bathroom: 0.1,
            flooring: 0.08,
            paint: 0.06,
            electric: 0.08,
            plumbing: 0.08,
            facade: 0.12,
            extension: 0.18
        };
        var scopeBoost = 1;
        scopes.forEach(function (s) {
            var k = String(s).replace(/[^a-z_]/gi, "");
            if (scopeLabels[k] != null) scopeBoost += scopeLabels[k];
        });
        scopeBoost = Math.min(scopeBoost, 2);

        var lowPerM2 = 240 * tm * fm * scopeBoost;
        var highPerM2 = 580 * tm * fm * scopeBoost;
        var minMad = Math.round(surface * lowPerM2 / 1000) * 1000;
        var maxMad = Math.round(surface * highPerM2 / 1000) * 1000;
        if (maxMad <= minMad) maxMad = minMad + 10000;

        var nf = formatMad(minMad);
        var xf = formatMad(maxMad);

        var textFr =
            "Fourchette indicative : environ " +
            nf +
            " à " +
            xf +
            " MAD (hors imprévus, selon l’état réel des lieux et les finitions définitives). " +
            "Cette estimation repose sur des ordres de grandeur courants à Agadir et la région ; elle ne remplace pas une visite et un devis détaillé.";

        var textAr =
            "تقدير تقريبي: حوالي " +
            nf +
            " إلى " +
            xf +
            " درهم (حسب حالة المكان والتشطيبات النهائية). " +
            "يعتمد هذا التقدير على معدلات شائعة في أكادير والجهة، ولا يغني عن زيارة ميدانية وتقدير تفصيلي مع الفريق.";

        var dFr =
            "Estimation indicative, ne constitue pas un devis contractuel. Un chargé DARNÉO validera votre projet sur place ou à distance.";
        var dAr = "تقدير استرشادي, لا يُعد عرض سعر تعاقدي. سيتم التحقق من مشروعكم مع فريق DARNÉO.";

        return {
            ok: true,
            mode: "heuristic",
            min_mad: minMad,
            max_mad: maxMad,
            text: lang === "ar" ? textAr : textFr,
            disclaimer: lang === "ar" ? dAr : dFr
        };
    }

    function renderResult(b, outInner) {
        var modeLabel =
            b.mode === "ai"
                ? getLang() === "ar"
                    ? "تقدير بالذكاء الاصطناعي"
                    : "Estimation IA"
                : getLang() === "ar"
                  ? "تقدير تلقائي (بدون اتصال بالذكاء الاصطناعي)"
                  : "Estimation automatique (sans IA)";

        var html = [];
        html.push(
            '<p class="text-xs font-semibold uppercase tracking-wide text-primary dark:text-secondary mb-2">' +
                esc(modeLabel) +
                "</p>"
        );
        html.push('<div class="flex flex-wrap gap-4 mb-4">');
        html.push(
            '<div class="rounded-xl bg-primary/10 dark:bg-white/10 px-4 py-3"><span class="block text-xs text-text-main-light/70 dark:text-white/70">' +
                (getLang() === "ar" ? "من" : "À partir de") +
                '</span><span class="text-xl font-bold text-primary dark:text-white">' +
                esc(formatMad(b.min_mad)) +
                " MAD</span></div>"
        );
        html.push(
            '<div class="rounded-xl bg-primary/10 dark:bg-white/10 px-4 py-3"><span class="block text-xs text-text-main-light/70 dark:text-white/70">' +
                (getLang() === "ar" ? "إلى" : "Jusqu’à") +
                '</span><span class="text-xl font-bold text-primary dark:text-white">' +
                esc(formatMad(b.max_mad)) +
                " MAD</span></div>"
        );
        html.push("</div>");
        html.push(
            '<p class="text-sm leading-relaxed text-text-main-light dark:text-gray-200 mb-3">' + esc(b.text) + "</p>"
        );
        html.push(
            '<p class="text-xs text-text-main-light/65 dark:text-gray-400 border-t border-primary/15 dark:border-white/10 pt-3">' +
                esc(b.disclaimer) +
                "</p>"
        );
        outInner.innerHTML = html.join("");
    }

    document.addEventListener("DOMContentLoaded", function () {
        var form = document.getElementById("estimation-form");
        var out = document.getElementById("estimation-result");
        var outInner = document.getElementById("estimation-result-inner");
        var errBox = document.getElementById("estimation-error");
        var btn = document.getElementById("estimation-submit");

        if (!form || !out || !outInner) return;

        form.addEventListener("submit", function (e) {
            e.preventDefault();
            if (errBox) {
                errBox.textContent = "";
                errBox.classList.add("hidden");
            }
            out.classList.remove("hidden");
            outInner.innerHTML =
                '<p class="text-sm text-text-main-light/70 dark:text-white/70 animate-pulse">' +
                (getLang() === "ar" ? "جاري الحساب…" : "Calcul en cours…") +
                "</p>";
            if (btn) btn.disabled = true;

            var fd = new FormData(form);
            var scopes = [];
            form.querySelectorAll('input[name="scopes[]"]:checked').forEach(function (cb) {
                scopes.push(cb.value);
            });

            var payload = {
                surface: parseFloat(String(fd.get("surface") || "0").replace(",", ".")),
                project_type: fd.get("project_type") || "apartment",
                scopes: scopes,
                finish: fd.get("finish") || "medium",
                city: (fd.get("city") || "").trim(),
                notes: (fd.get("notes") || "").trim(),
                lang: getLang()
            };

            if (!isFinite(payload.surface) || payload.surface < 8 || payload.surface > 5000) {
                if (btn) btn.disabled = false;
                outInner.innerHTML = "";
                if (errBox) {
                    errBox.textContent =
                        getLang() === "ar"
                            ? "أدخل مساحة بين 8 و 5000 م²."
                            : "Indiquez une surface entre 8 et 5 000 m².";
                    errBox.classList.remove("hidden");
                }
                return;
            }

            function finishWithBody(b) {
                if (btn) btn.disabled = false;
                if (errBox) errBox.classList.add("hidden");
                renderResult(b, outInner);
            }

            function useLocalFallback(noteOffline) {
                var b = heuristicLocal(payload);
                if (noteOffline) {
                    if (getLang() === "fr") {
                        b.text =
                            "Aperçu local : l’API PHP n’est pas exécutée (ex. serveur Python statique). Le calcul ci-dessous reprend la même formule que sur darneo.ma. " +
                            b.text;
                    } else {
                        b.text = "عرض محلي (بدون PHP). " + b.text;
                    }
                }
                finishWithBody(b);
            }

            fetch("/api/estimate-renovation.php", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(payload)
            })
                .then(function (r) {
                    return r.text().then(function (t) {
                        var j = null;
                        try {
                            j = JSON.parse(t);
                        } catch (e1) {
                            j = null;
                        }
                        return { okHttp: r.ok, body: j };
                    });
                })
                .then(function (res) {
                    if (res.body && res.body.ok) {
                        finishWithBody(res.body);
                        return;
                    }
                    useLocalFallback(true);
                })
                .catch(function () {
                    useLocalFallback(true);
                });
        });
    });
})();
