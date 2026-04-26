/**
 * Menu mobile #mainNav / #mobileMenu — clic fiable (addEventListener + global pour onclick).
 */
function toggleMobileMenu() {
    var menu = document.getElementById("mobileMenu");
    var btn = document.getElementById("mobileMenuBtn");
    if (!menu) {
        return;
    }
    menu.classList.toggle("hidden");
    var open = !menu.classList.contains("hidden");
    if (btn) {
        btn.setAttribute("aria-expanded", open ? "true" : "false");
    }
    if (typeof window.darneoSyncMenuAria === "function") {
        window.darneoSyncMenuAria();
    }
    document.body.classList.toggle("mobile-menu-open", open);
}
window.toggleMobileMenu = toggleMobileMenu;

function darneoInitMobileMenuLinks() {
    var menu = document.getElementById("mobileMenu");
    if (!menu) {
        return;
    }
    menu.querySelectorAll("a[href]").forEach(function (link) {
        if (link.getAttribute("data-darneo-nav-close") === "1") {
            return;
        }
        link.setAttribute("data-darneo-nav-close", "1");
        link.addEventListener("click", function () {
            menu.classList.add("hidden");
            var btn = document.getElementById("mobileMenuBtn");
            if (btn) {
                btn.setAttribute("aria-expanded", "false");
            }
            document.body.classList.remove("mobile-menu-open");
            if (typeof window.darneoSyncMenuAria === "function") {
                window.darneoSyncMenuAria();
            }
        });
    });
}

function darneoBindMobileMenuButton() {
    var btn = document.getElementById("mobileMenuBtn");
    if (!btn || btn.getAttribute("data-darneo-bound") === "1") {
        return;
    }
    btn.setAttribute("data-darneo-bound", "1");
    btn.addEventListener(
        "click",
        function (e) {
            e.preventDefault();
            e.stopPropagation();
            toggleMobileMenu();
        },
        { passive: false }
    );
}

function closeMobileMenu() {
    var menu = document.getElementById("mobileMenu");
    var btn = document.getElementById("mobileMenuBtn");
    if (menu) {
        menu.classList.add("hidden");
    }
    if (btn) {
        btn.setAttribute("aria-expanded", "false");
    }
    document.body.classList.remove("mobile-menu-open");
    if (typeof window.darneoSyncMenuAria === "function") {
        window.darneoSyncMenuAria();
    }
}
window.closeMobileMenu = closeMobileMenu;

function darneoBindCloseButton() {
    var closeBtn = document.getElementById("mobileMenuCloseBtn");
    if (!closeBtn || closeBtn.getAttribute("data-darneo-bound") === "1") {
        return;
    }
    closeBtn.setAttribute("data-darneo-bound", "1");
    closeBtn.addEventListener("click", function (e) {
        e.preventDefault();
        e.stopPropagation();
        closeMobileMenu();
    });
}

function darneoInitNavMobile() {
    darneoBindMobileMenuButton();
    darneoBindCloseButton();
    darneoInitMobileMenuLinks();
}

if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", darneoInitNavMobile);
} else {
    darneoInitNavMobile();
}
