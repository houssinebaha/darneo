/**
 * Débogage overflow horizontal, activer avec ?debugOverflow=1 dans l’URL.
 * Ne pas laisser en production si vous ne voulez pas de logs console.
 * Alternative légère à ResizeObserver sur tous les nœuds.
 */
(function () {
  if (!/[?&]debugOverflow=1(?:&|$)/.test(location.search)) return;

  function outlineWide(w) {
    document.querySelectorAll('body *').forEach(function (el) {
      if (!(el instanceof HTMLElement)) return;
      var r = el.getBoundingClientRect();
      if (r.width > w + 2 || r.right > w + 2 || r.left < -2) {
        console.warn('[overflow-debug] élément large:', el, 'width=', Math.round(r.width), 'right=', Math.round(r.right));
        el.style.outline = '2px solid crimson';
        el.style.outlineOffset = '-1px';
      }
    });
  }

  function run() {
    var doc = document.documentElement;
    var cw = doc.clientWidth;
    var sw = doc.scrollWidth;
    if (sw > cw) {
      console.warn('[overflow-debug] document scrollWidth', sw, '> clientWidth', cw);
    }
    outlineWide(cw);
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', run);
  } else {
    run();
  }
  window.addEventListener('resize', function () {
    requestAnimationFrame(run);
  });
})();
