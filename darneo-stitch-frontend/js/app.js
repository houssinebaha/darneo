(function () {
  "use strict";

  /**
   * Before/after image comparison (Stitch nos projets)
   * @param {HTMLInputElement} input
   */
  window.updateSlider = function (input) {
    var container = input.closest(".image-comparison-container");
    if (!container) return;
    var foreground = container.querySelector(".slider-foreground");
    var handleLine = container.querySelector(".slider-line");
    var handleButton = container.querySelector(".slider-button");
    if (!foreground || !handleLine || !handleButton) return;
    var value = input.value;
    foreground.style.clipPath = "inset(0 " + (100 - value) + "% 0 0)";
    handleLine.style.left = value + "%";
    handleButton.style.left = value + "%";
  };

  function initNav() {
    var toggle = document.getElementById("nav-toggle");
    var panel = document.getElementById("mobile-menu");
    if (!toggle || !panel) return;

    toggle.addEventListener("click", function () {
      var open = panel.classList.toggle("hidden");
      open = !open;
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });

    panel.querySelectorAll("a").forEach(function (link) {
      link.addEventListener("click", function () {
        if (!panel.classList.contains("hidden")) {
          panel.classList.add("hidden");
          toggle.setAttribute("aria-expanded", "false");
        }
      });
    });
  }

  document.addEventListener("DOMContentLoaded", initNav);
})();
