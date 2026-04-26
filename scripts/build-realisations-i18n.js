/**
 * One-off helper: prints realisations i18n fragment for i18n-darneo.js
 * Run: node scripts/build-realisations-i18n.js
 */
var fr = {
    _title: "Nos Réalisations | Rénovation Agadir, Avant/Après DARNÉO",
    nav_accueil: "Accueil",
    nav_about: "À Propos",
    nav_services: "Services",
    nav_mre: "MRE",
    nav_realisations: "Réalisations",
    nav_conseils: "Conseils",
    cta_devis: "Demander un devis",
    real_hero_h1_html: "Nos Réalisations<br/>dans la Région d'Agadir",
    real_hero_sub: "Découvrez nos rénovations, de la pierre brute aux finitions d'exception. Une transformation architecturale inspirée par l'élégance marocaine.",
    real_projects_h2_html: "Nos projets<span class=\"text-primary\">.</span>",
    real_projects_intro: "Glissez pour comparer l'avant et l'après de nos transformations.",
    real_filter_all: "Tous",
    real_filter_residential: "Résidentiel",
    real_filter_commercial: "Commercial",
    real_filter_artisanal: "Artisanat",
    real_label_before: "Avant",
    real_label_after: "Après",
    real_slider_aria: "Contrôle avant/après rénovation",
    real_cta_btn: "Devis gratuit",
    real_cta_sub: "Vous avez un projet ? Parlons-en.",
    footer_tagline: "Rénovation & architecture. L'art de vivre marocain, l'exigence européenne.",
    footer_rights: "Tous droits réservés.",
    footer_legal: "Mentions légales",
    footer_privacy: "Confidentialité",
    footer_faq: "FAQ",
    logo_alt: "DARNÉO · Rénovation et travaux",
    aria_lang: "Choisir la langue"
};

var projectsFr = [
    ["Rénovation Balcon", "Iligh, Agadir", "28 m²", "12 jours", "Carrelage & étanchéité"],
    ["Salon Marocain", "Hay Mohammadi", "42 m²", "5 semaines", "Rénovation salon & faux plafond"],
    ["Rénovation Escalier", "Talborjt, Agadir", "18 m²", "3 semaines", "Menuiserie & peinture"],
    ["Rénovation Chambre Parentale", "Hay Riad Salam", "22 m²", "4 semaines", "Sol, murs & éclairage"],
    ["Rénovation Chambre d'Enfants", "Hay Adrar, Agadir", "16 m²", "2 semaines", "Peinture & rangements"],
    ["Rénovation Villa", "Ait Melloul", "180 m²", "4 mois", "Rénovation lourde & façade"],
    ["Cuisine Moderne", "Hay Adrar, Agadir", "14 m²", "3 semaines", "Cuisine équipée & zellige"],
    ["Salle de Bain", "Talborjt, Agadir", "9 m²", "4 semaines", "Plomberie & carrelage"],
    ["Façade Villa", "Hay Tilila", "120 m²", "6 semaines", "Enduit & isolation façade"],
    ["Appartement Complet", "Hay Mohammadi", "95 m²", "3 mois", "Rénovation clé en main"],
    ["Bureau", "Centre-ville Agadir", "65 m²", "5 semaines", "Cloisons & réseaux"],
    ["Riad Traditionnel", "Iligh, Agadir", "210 m²", "5 mois", "Zellige & tadelakt"],
    ["Terrasse", "Hay Riad Salam", "45 m²", "3 semaines", "Étanchéité & carrelage"],
    ["Suite Parentale Luxe", "Iligh, Agadir", "35 m²", "6 semaines", "Salle de bain & dressing"],
    ["Local Commercial", "Hay Salam", "110 m²", "8 semaines", "Agencement & électricité"]
];

var altsFr = [
    ["Rénovation Balcon Après, balcon restauré, Agadir", "Rénovation Balcon Avant, balcon à rénover, Agadir"],
    ["Salon marocain Après, salon moderne", "Salon marocain Avant, salon à rénover"],
    ["Rénovation escalier Après, escalier moderne, Agadir", "Rénovation escalier Avant, escalier à rénover, Agadir"],
    ["Chambre parentale Après, chambre moderne", "Chambre parentale Avant, chambre à rénover"],
    ["Chambre d'enfants Après, chambre moderne, Agadir", "Chambre d'enfants Avant, chambre à rénover, Agadir"],
    ["Villa Après, villa modernisée", "Villa Avant, villa à rénover"],
    ["Cuisine rénovée, crédence en zellige et équipements neufs, Agadir", "Cuisine avant travaux, pièce à rénover"],
    ["Salle de bain Après, Agadir", "Salle de bain Avant"],
    ["Façade villa Après, Agadir", "Façade villa Avant"],
    ["Appartement complet Après, Agadir", "Appartement Avant"],
    ["Bureau Après, Agadir", "Bureau Avant"],
    ["Riad Après, Agadir", "Riad Avant"],
    ["Terrasse Après, Agadir", "Terrasse Avant"],
    ["Suite parentale luxe Après, Agadir", "Suite parentale Avant"],
    ["Local commercial Après, Agadir", "Local commercial Avant"]
];

for (var i = 0; i < projectsFr.length; i++) {
    var n = i + 1;
    var p = projectsFr[i];
    fr["real_p" + n + "_title"] = p[0];
    fr["real_p" + n + "_loc"] = p[1];
    fr["real_p" + n + "_t1"] = p[2];
    fr["real_p" + n + "_t2"] = p[3];
    fr["real_p" + n + "_t3"] = p[4];
    fr["real_p" + n + "_alt_a"] = altsFr[i][0];
    fr["real_p" + n + "_alt_b"] = altsFr[i][1];
}

var ar = {
    _title: "إنجازاتنا | تجديد أكادير, قبل/بعد DARNÉO",
    nav_accueil: "الرئيسية",
    nav_about: "من نحن",
    nav_services: "الخدمات",
    nav_mre: "مغاربة العالم",
    nav_realisations: "الإنجازات",
    nav_conseils: "نصائح",
    cta_devis: "طلب Devis",
    real_hero_h1_html: "إنجازاتنا<br/>في جهة أكادير",
    real_hero_sub: "نستعرض أعمال التجديد التي نفذناها، من الحالة الأولية إلى التشطيبات الراقية، في تحويل معماري يستلهم أناقة المغرب ويصاغ بعناية فائقة.",
    real_projects_h2_html: "مشاريعنا<span class=\"text-primary\">.</span>",
    real_projects_intro: "حرّك المؤشر لمقارنة صورتَي «قبل» و«بعد» لكل مشروع.",
    real_filter_all: "الكل",
    real_filter_residential: "سكني",
    real_filter_commercial: "تجاري",
    real_filter_artisanal: "حِرَفي",
    real_label_before: "قبل",
    real_label_after: "بعد",
    real_slider_aria: "مُحرّك المقارنة بين صورتي قبل وبعد التجديد",
    real_cta_btn: "Devis بلا مقابل",
    real_cta_sub: "هل لديكم مشروع؟ نحن في الخدمة للاستماع إليكم.",
    footer_tagline: "تجديد وعمارة. فن العيش المغربي، والجودة الأوروبية.",
    footer_rights: "جميع الحقوق محفوظة.",
    footer_legal: "المعلومات القانونية",
    footer_privacy: "الخصوصية",
    footer_faq: "أسئلة شائعة",
    logo_alt: "DARNÉO, التجديد والأشغال",
    aria_lang: "اختيار اللغة"
};

var projectsAr = [
    ["تجديد الشرفة", "إليغ، أكادير", "28 م²", "12 يومًا", "البلاط والعزل المائي"],
    ["صالون بأسلوب مغربي", "حي المحمدي", "42 م²", "5 أسابيع", "تجديد الصالون والسقف المستعار"],
    ["تجديد السلالم", "طلبورجت، أكادير", "18 م²", "3 أسابيع", "النجارة والدهان"],
    ["تجديد غرفة النوم الرئيسية", "حي الرياض سلام", "22 م²", "4 أسابيع", "الأرضية والجدران والإضاءة"],
    ["تجديد غرفة الأطفال", "حي أدرار، أكادير", "16 م²", "أسبوعان", "الدهان وخزائن التخزين"],
    ["تجديد الفيلا", "آيت ملول", "180 م²", "4 أشهر", "تجديد معمّق وواجهة"],
    ["مطبخ عصري", "حي أدرار، أكادير", "14 م²", "3 أسابيع", "مطبخ مجهّز وزليج"],
    ["حمّام", "طلبورجت، أكادير", "9 م²", "4 أسابيع", "السباكة والبلاط"],
    ["واجهة الفيلا", "حي تيليلا", "120 م²", "6 أسابيع", "اللياس والعزل للواجهة"],
    ["شقة كاملة", "حي المحمدي", "95 م²", "3 أشهر", "تجديد «تسليم مفتاح»"],
    ["مكتب", "وسط مدينة أكادير", "65 م²", "5 أسابيع", "الجدران الخفيفة والشبكات"],
    ["رياض تقليدي", "إليغ، أكادير", "210 م²", "5 أشهر", "الزليج والتادلاكت"],
    ["تراس", "حي الرياض سلام", "45 م²", "3 أسابيع", "العزل المائي والبلاط"],
    ["جناح رئيسي فاخر", "إليغ، أكادير", "35 م²", "6 أسابيع", "حمّام وغرفة ملابس"],
    ["محلّ تجاري", "حي سلام", "110 م²", "8 أسابيع", "التهيئة والكهرباء"]
];

var altsAr = [
    ["بعد التجديد: شرفة مجدّدة, أكادير", "قبل التجديد: شرفة تستلزم الترميم, أكادير"],
    ["بعد التجديد: صالون مغربي معاصر", "قبل التجديد: صالون يحتاج التجديد"],
    ["بعد التجديد: سلالم حديثة, أكادير", "قبل التجديد: سلالم تستلزم الترميم, أكادير"],
    ["بعد التجديد: غرفة نوم رئيسية معاصرة", "قبل التجديد: غرفة نوم تحتاج التجديد"],
    ["بعد التجديد: غرفة أطفال معاصرة, أكادير", "قبل التجديد: غرفة أطفال تحتاج التجديد, أكادير"],
    ["بعد التجديد: فيلا محدّثة", "قبل التجديد: فيلا تحتاج التجديد"],
    ["بعد التجديد: مطبخ بكسوة زليج ومعدات جديدة, أكادير", "قبل التجديد: مطبخ يحتاج الترميم"],
    ["بعد التجديد: حمّام, أكادير", "قبل التجديد: حمّام قبل الأشغال"],
    ["بعد التجديد: واجهة فيلا, أكادير", "قبل التجديد: واجهة قبل الأشغال"],
    ["بعد التجديد: شقة كاملة, أكادير", "قبل التجديد: شقة قبل الأشغال"],
    ["بعد التجديد: مكتب, أكادير", "قبل التجديد: مكتب قبل الأشغال"],
    ["بعد التجديد: رياض, أكادير", "قبل التجديد: رياض قبل الأشغال"],
    ["بعد التجديد: تراس, أكادير", "قبل التجديد: تراس قبل الأشغال"],
    ["بعد التجديد: جناح رئيسي فاخر, أكادير", "قبل التجديد: جناح قبل الأشغال"],
    ["بعد التجديد: محل تجاري, أكادير", "قبل التجديد: محل قبل الأشغال"]
];

for (var j = 0; j < projectsAr.length; j++) {
    var n2 = j + 1;
    var q = projectsAr[j];
    ar["real_p" + n2 + "_title"] = q[0];
    ar["real_p" + n2 + "_loc"] = q[1];
    ar["real_p" + n2 + "_t1"] = q[2];
    ar["real_p" + n2 + "_t2"] = q[3];
    ar["real_p" + n2 + "_t3"] = q[4];
    ar["real_p" + n2 + "_alt_a"] = altsAr[j][0];
    ar["real_p" + n2 + "_alt_b"] = altsAr[j][1];
}

function esc(s) {
    return JSON.stringify(s);
}

function objToJs(obj) {
    var keys = Object.keys(obj);
    var lines = [];
    for (var k = 0; k < keys.length; k++) {
        var key = keys[k];
        lines.push("                " + key + ": " + esc(obj[key]));
    }
    return lines.join(",\n") + "\n";
}

console.log("        realisations: {\n            fr: {\n" + objToJs(fr) + "            },\n            ar: {\n" + objToJs(ar) + "            }\n        }");
