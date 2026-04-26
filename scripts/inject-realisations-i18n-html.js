/**
 * Adds data-i18n attributes to realisations.html project cards.
 * Run: node scripts/inject-realisations-i18n-html.js
 */
const fs = require("fs");
const path = "/Users/apple/Desktop/DAR NEO/realisations.html";
let html = fs.readFileSync(path, "utf8");

const articles = html.match(/<article class="group"[\s\S]*?<\/article>/g);
if (!articles || articles.length !== 15) {
    console.error("Expected 15 articles, got", articles ? articles.length : 0);
    process.exit(1);
}

function addToImg(tag, key) {
    if (/data-i18n-alt=/.test(tag)) return tag;
    return tag.replace(/<img\s/, '<img data-i18n-alt="' + key + '" ');
}

articles.forEach(function (art, idx) {
    const n = idx + 1;
    const imgs = art.match(/<img[^>]+(?:\/>|>)/g);
    if (!imgs || imgs.length < 2) {
        console.error("Article", n, "img count", imgs && imgs.length);
        process.exit(1);
    }
    let newArt = art;
    newArt = newArt.replace(imgs[0], addToImg(imgs[0], "realP" + n + "AltA"));
    newArt = newArt.replace(imgs[1], addToImg(imgs[1], "realP" + n + "AltB"));
    newArt = newArt.replace(
        /<h3 class="font-display text-xl text-text-main-light dark:text-gray-100 font-medium">([^<]*)<\/h3>/,
        '<h3 class="font-display text-xl text-text-main-light dark:text-gray-100 font-medium" data-i18n="realP' + n + 'Title">$1</h3>'
    );
    newArt = newArt.replace(
        /<p class="font-body text-sm text-gray-500 dark:text-gray-400 font-light(?: tracking-wide)?">([^<]*)<\/p>/,
        '<p class="font-body text-sm text-gray-500 dark:text-gray-400 font-light" data-i18n="realP' + n + 'Loc">$1</p>'
    );
    const spans = newArt.match(/<span class="rounded-md bg-primary\/10[^"]*"[^>]*>[^<]*<\/span>/g);
    if (!spans || spans.length < 3) {
        console.error("Article", n, "spans", spans && spans.length);
        process.exit(1);
    }
    for (var t = 0; t < 3; t++) {
        var tk = "realP" + n + "T" + (t + 1);
        var oldS = spans[t];
        if (/data-i18n=/.test(oldS)) continue;
        var withData = oldS.replace(/<span\s/, '<span data-i18n="' + tk + '" ');
        newArt = newArt.replace(oldS, withData);
    }
    html = html.replace(art, newArt);
});

fs.writeFileSync(path, html);
console.log("injected ok");
