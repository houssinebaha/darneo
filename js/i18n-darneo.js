/**
 * DARNÉO · i18n FR uniquement (textes via data-i18n sur les pages concernées)
 * Pages: index, services, devis_ai, devis, realisations — data-i18n-page sur <body>
 */
(function () {
    var STORAGE_KEY = 'darneo-lang';

    var I18N = {
        index: {
            fr: {
                _title: "DARNÉO | Architecture & rénovation d'exception · Agadir",
                nav_accueil: "Accueil",
                nav_about: "À Propos",
                nav_services: "Services",
                nav_domotique: "Domotique",
                nav_mre: "MRE",
                nav_realisations: "Réalisations",
                nav_guide: "Guide",
                nav_conseils: "Conseils",
                nav_devis: "Étude personnalisée",
                hero_badge: "Rénovation & architecture · Sur mesure, pour vous",
                hero_premium_kicker: "L'art du détail",
                hero_h1: "Votre intérieur mérite la même exigence que votre projet de vie.",
                hero_sub:
                    "Vous imaginez un lieu beau, confortable et durable. Nous concevons, rénovons et pilotons chaque étape avec vous — le souci du détail qu'on attend ailleurs en Europe, porté par le meilleur du savoir-faire local. Une équipe, une ligne directe, une exécution nette.",
                hero_cta_devis: "Parlons de votre projet",
                home_ia_badge: "Première estimation",
                home_ia_h2: "Visualisez le budget de votre projet, sans engagement",
                home_ia_p:
                    "Surface, style de rénovation, niveau d'ambition : en quelques minutes, vous obtenez une fourchette réaliste en dirhams, calibrée sur Agadir et le Souss. Un repère utile avant notre échange — et bien avant un devis détaillé.",
                home_ia_li1: "Gratuit, sans compte à créer",
                home_ia_li2: "Résultat immédiat : vous ajustez les paramètres",
                home_ia_li3: "Et si vous le souhaitez, nous poursuivons avec une vraie étude DARNÉO",
                home_ia_cta: "Tester l'estimation en ligne",
                home_ia_cta_secondary: "Passer par le formulaire d'étude",
                home_ia_note:
                    "Il s'agit d'une indication, pas d'un devis : la visite et le métré restent indispensables. Vos informations ne servent qu'à préparer un éventuel retour de notre part.",
                accueil_h1: "Quand la matière, la lumière et le détail comptent autant que le plan.",
                accueil_p1:
                    "Vous attendez d'un projet intérieur la même exigence qu'ailleurs en Europe — tout en préservant le caractère du lieu. C'est précisément ce que nous aimons faire pour vous.",
                accueil_p2:
                    "Depuis 2015, nous accompagnons des familles et des investisseurs à Agadir. Chaque chantier est une rencontre : nous écoutons votre rythme, vos contraintes, votre idée du beau — puis nous la traduisons en plans, matériaux et gestes justes.",
                accueil_tagline_1: "Beau, durable.",
                accueil_tagline_2: "Un chantier serein, pour vous.",
                accueil_cta: "Recevoir une proposition sous 48h",
                accueil_card1_title: "Une seule équipe aux manettes",
                accueil_card1_desc:
                    "Conception, corps de métier, livraison : vous avez un interlocuteur qui relie tout. Vous gardez la vision ; nous portons la complexité du chantier.",
                accueil_card2_title: "Artisans et matériaux triés sur le volet",
                accueil_card2_desc:
                    "Nous travaillons avec des gestes précis et des matériaux nobles — du zellige au bois massif, du tadelakt au détail que l'on devine au toucher.",
                accueil_card3_title: "Budget lu ligne par ligne",
                accueil_card3_desc:
                    "Chaque poste est expliqué avant d'être validé. Vous savez où va votre investissement, du premier échange à la remise des clés.",
                accueil_card4_title: "Paiements calés sur l'avancement",
                accueil_card4_desc:
                    "Des jalons clairs protègent votre budget et le tempo du chantier, jusqu'à la dernière finition.",
                accueil_card5_title: "Réception comme nous aimerions la nôtre",
                accueil_card5_desc:
                    "Contrôles, réglages, finitions : nous livrons lorsque l'espace correspond vraiment à ce que vous aviez en tête.",
                expertise_badge: "Ce qui nous tient",
                expertise_title_before: "De l'intention ",
                expertise_title_highlight: "au geste juste",
                expertise_intro:
                    "À Agadir, une même exigence des plans au détail : vous savez où vous en êtes, sur place ou à distance.",
                expertise_c1_tag: "Clé en main",
                expertise_c1_title: "Un seul fil, toute la chaîne",
                expertise_c1_desc:
                    "Plomberie, élec, peinture, bois : nous enchaînons les métiers pour vous. Moins d'intermédiaires, une vision claire — y compris si vous suivez de loin.",
                expertise_c2_tag: "Matière & détail",
                expertise_c2_title: "Finitions visibles",
                expertise_c2_desc:
                    "Lumière, zellige, tadelakt, bois : quand le matériau compte, le millimètre est calé — pour un rendu net au quotidien.",
                expertise_c3_tag: "Pilotage",
                expertise_c3_title: "Coordination",
                expertise_c3_desc:
                    "Ordre des travaux, bons enchaînements entre métiers, nouvelles quand il faut : le chantier avance sans flou sur la qualité.",
                expertise_discover: "Voir le détail",
                trust_strip_h2: "Du premier croquis à la clé en main",
                trust_years: "Années sur le terrain",
                trust_projects: "Projets livrés avec soin",
                trust_google: "★ 4,9 / 5 Google",
                trust_whatsapp: "Réponse WhatsApp",
                prestations_h3: "Où nous donnons corps à votre projet",
                prestations_sub:
                    "Chaque métier s'inscrit dans la même exigence : matières cohérentes, gestes propres, détails discrets — pour un intérieur qui tient la route.",
                prestations_devis_note: "Recevez votre proposition sous 48h",
                prestations_link_services: "Parcourir tous les métiers",
                prestation_1_title: "Salles d'eau & confort du geste",
                prestation_1_desc:
                    "Douche, vasque, rangements : volumes clairs, robinetterie fiable, finitions soignées — le confort d'une pièce qui tient le choc.",
                prestation_2_title: "Lumière, courant & ambiance",
                prestation_2_desc:
                    "Lumière d'ambiance, prises utiles, réseau sûr : nous équipons l'espace pour qu'il vous accompagne au fil des saisons.",
                prestation_3_title: "Murs, enduits & patine",
                prestation_3_desc:
                    "Enduits, couleurs, tadelakt : murs et plafonds beaux à vivre, agréables au regard — et qui restent justes dans le temps.",
                prestation_4_title: "Sols, zellige & lignes nettes",
                prestation_4_desc:
                    "Zellige, grands carreaux, enchaînements entre pièces : alignements et joints maîtrisés pour un sol impeccable.",
                prestation_5_title: "Cuisines & boiseries sur mesure",
                prestation_5_desc:
                    "Plans de travail, caissons, portes : chaque centimètre sert vos gestes — du café du matin au rangement du soir.",
                prestation_6_title: "Enveloppe, silence & tenue",
                prestation_6_desc:
                    "Isolation, acoustique, enveloppe : un bâti traité pour moins de pertes, plus de calme — et un meilleur ressenti, ici, au Souss.",
                prestations_cta: "Demander une étude personnalisée",
                portfolio_badge: "Réalisations",
                portfolio_h2: "Là où la matière rencontre le soin du geste",
                portfolio_p:
                    "Appartements, villas, lieux de vie : autant d'histoires où la lumière, les proportions et le travail bien fait comptent.",
                portfolio_cta: "Voir le fil de nos chantiers",
                temo_h2a: "Des clients attentifs au détail",
                temo_h2b: "comme vous !",
                temo_intro:
                    "À Agadir ou à distance, ils nous confient souvent un lieu familier ou un investissement sensible. Ce qu'ils partagent : le goût du beau bien fait, et l'envie d'un chantier sans surprise.",
                google_strip: "★ 4.9 · 63 avis Google",
                temo1_initials: "YB",
                temo1_name: "Yasmine Benali",
                temo1_meta: "Appartement T3 · Hay Mohammadi · printemps 2025",
                temo1_text: "« Réfection complète du salon et des chambres : plafonds, peinture et électricité refaits dans les temps annoncés. L’équipe était joignable sur WhatsApp, photos d’avancement régulières. »",
                temo2_initials: "AE",
                temo2_name: "Amine El Ouazzani",
                temo2_meta: "Local pro · Centre-ville Agadir · hiver 2024",
                temo2_text: "« Aménagement d’un petit bureau : cloisons légères, éclairage et réseau. Devis respecté, finitions propres. Idéal pour notre activité. »",
                temo3_initials: "KH",
                temo3_name: "Khadija Hassani",
                temo3_meta: "Salle de bain · Talborjt · automne 2024",
                temo3_text: "« Douche à l’italienne, carrelage et robinetterie : le chantier était protégé (poussière limitée) et la salle livrée comme sur les plans. »",
                temo_google_link: "Lire les avis sur Google",
                footer_tagline: "Architecture d'intérieur et rénovation : nous croyons qu'un beau lieu se vit au quotidien.",
                footer_zones: "Zones : Agadir · Inzegane · Ait Melloul · Dcheira · Taroudant · Tiznit",
                footer_about: "À Propos",
                footer_mre: "MRE",
                footer_legal: "Mentions légales",
                footer_privacy: "Confidentialité",
                footer_rights: "Tous droits réservés.",
                quote_name: "Nom",
                quote_phone: "Téléphone",
                quote_city: "Ville (ex. Agadir)",
                quote_msg: "Parlez-nous de votre pièce, de vos contraintes ou du rendu que vous imaginez (facultatif)",
                quote_submit: "Envoyer mon message",
                faq_badge: "FAQ",
                faq_h2: "Questions fréquentes",
                faq_intro: "Budget, délais, présence sur chantier, zone d'intervention : vous posez les questions avant le premier geste. Nous y répondons franchement.",
                services_badge: "Ce que nous aimons faire",
                services_h2_html: "Des lieux pensés <span class=\"text-primary dark:text-secondary\">pour vous, sans compromis</span>",
                services_intro:
                    "Nous mélangeons sensibilité marocaine et rigueur dans les volumes, les matières et les finitions. Chaque pièce prolonge une intention que vous nous avez confiée.",
                trust_google_label: "Avis Google",
                trust_time_value: "2h",
                pourquoi_badge_sm: "Engagements",
                pourquoi_badge_lg: "Nos engagements",
                pourquoi_h2_brand: "DARNÉO",
                pourquoi_h2_desktop_before: "Pourquoi ",
                pourquoi_h2_desktop_after: " ?",
                pourquoi_intro: "Racines locales, niveau de finition international, et le respect du temps qu'il faut à un lieu qui vous tient à cœur.",
                eng_toggle_more: "Voir plus",
                eng_toggle_less: "Voir moins",
                eng1_title: "Une équipe de terrain",
                eng1_p: "Plus de dix ans à façonner des intérieurs à Agadir. Nous partageons la même idée de ce que signifie « bien fait » — et nous vous le montrons sur chantier.",
                eng1_li1: "Centaines de chantiers livrés",
                eng1_li2: "Résidences confidentielles",
                eng2_title: "Matériaux durables & garanties",
                eng2_p: "Nous privilégions des matériaux nobles et des contrôles réguliers. Les garanties suivent la nature réelle des travaux réalisés.",
                eng2_li1: "Zellige, tadelakt, pierre",
                eng2_li2: "Finitions exigeantes",
                eng3_title: "Transparence à chaque étape",
                eng3_p: "Devis structuré, jalons clairs, nouvelles quand il le faut : vous savez toujours où vous en êtes.",
                eng3_li1: "Lecture claire des postes",
                eng3_li2: "Périmètre convenu, tenu",
                eng4_title: "Des délais qu'on se donne",
                eng4_p: "Nous enchaînons les bons gestes au bon moment. Le calendrier annoncé guide notre coordination, jour après jour.",
                eng4_li1: "Livraison dans les temps",
                eng4_li2: "Pilotage centralisé pour vous",
                pourquoi_cta: "Échanger sur votre projet",
                proc_h2_sm: "Comment nous avançons ensemble ?",
                proc_h2_lg: "Comment nous avançons ensemble ?",
                proc_intro: "De votre première idée à la clé en main : des étapes nettes, sans perdre le fil de votre intention.",
                proc1_title: "Écoute & compréhension",
                proc1_p: "Nous prenons le temps de comprendre vos usages, vos envies et le niveau de finition qui vous ressemble.",
                proc1_li1: "Réponse rapide",
                proc1_li2: "Brief précis",
                proc2_title: "Cadrage du projet",
                proc2_p: "Matériaux, finitions, délais et validations : tout est posé par écrit avant de lancer les travaux.",
                proc2_li1: "Relevés rigoureux",
                proc2_li2: "Conseil de conception",
                proc3_title: "Dessin technique & calendrier",
                proc3_p: "Plans, détails et planning deviennent la feuille de route du chantier — lisible pour vous comme pour les artisans.",
                proc3_li1: "Modalités lisibles",
                proc3_li2: "Phasage maîtrisé",
                proc4_title: "Signature & lancement",
                proc4_p: "Périmètre, budget et responsabilités : vous signez en connaissance de cause, sans angle mort.",
                proc4_li1: "Équipes sélectionnées",
                proc4_li2: "Planning validé",
                proc5_title: "Chantier suivi de près",
                proc5_p: "Contrôles, points d'étape, ajustements : nous restons présents jusqu'à la dernière finition.",
                proc5_li1: "Reporting régulier",
                proc5_li2: "Finitions surveillées",
                proc6_title: "Remise des clés",
                proc6_p: "Nous vous livrons un lieu prêt à vivre — en accord avec ce que nous avons imaginé ensemble.",
                proc6_li1: "Réception structurée",
                proc6_li2: "Garanties & consignes d'usage",
                proc_cta: "Demander une étude personnalisée",
                contact_badge: "Un premier échange",
                contact_h2: "Parlez-nous de ce que vous imaginez",
                contact_p: "Décrivez votre pièce, votre maison ou votre future résidence. Nous revenons vers vous avec une lecture claire, et la suite possible d'une proposition détaillée.",
                contact_li1: "Chiffrage structuré, sans zone grise",
                contact_li2: "Planning et coordination pris en charge",
                contact_li3: "Un directeur de projet à vos côtés",
                contact_btn: "Ouvrir le formulaire",
                quote_opt_apt: "Rénovation appartement",
                quote_opt_house: "Rénovation maison",
                quote_opt_kitchen: "Cuisine",
                quote_opt_bath: "Salle de bain",
                quote_opt_paint: "Peinture",
                quote_opt_flooring: "Revêtement (zellige / carrelage)",
                faq_q1: "Comment sont définis les montants ?",
                faq_a1: "Tout dépend de la surface, de la complexité, des matériaux choisis et du niveau de finition souhaité. Vous recevez une proposition détaillée et lisible, en général sous 48h ouvrées.",
                faq_q2: "Les délais annoncés sont-ils tenus ?",
                faq_a2: "Nous planifions le chantier, coordonnons les corps de métier et suivons l'avancement avec vous. L'objectif : limiter les imprévus et garder le cap sur le calendrier convenu.",
                faq_q3: "À quoi ressemble le chantier au quotidien ?",
                faq_a3: "Un directeur de projet pilote l'ensemble : points d'étape, validations avant les phases sensibles, visibilité continue — y compris si vous êtes loin d'Agadir.",
                faq_q4: "Quels types de projet couvrez-vous à Agadir ?",
                faq_a4: "Rénovation d'appartements, villas et riads, cuisines et salles d'eau, réseaux, revêtements nobles, finitions sur mesure, et direction de travaux clé en main.",
                faq_q5: "Est-ce que je reçois une proposition détaillée ?",
                faq_a5: "Oui : postes, matériaux, phasage. L'idée est simple — vous décidez en voyant clair, sans jargon inutile.",
                footer_faq: "FAQ",
                footer_trust_phone_label: "Ligne directe",
                footer_trust_hours_label: "Horaires",
                footer_trust_hours: "Lun–Ven 9h–18h | Sam 08h–13h",
                footer_trust_devis_label: "Notre engagement",
                footer_trust_devis: "Proposition structurée sous 48h ouvrées",
                footer_trust_warranty_label: "Qualité",
                footer_trust_warranty: "Garantie décennale sur les travaux concernés",
                mobile_call: "Appeler",
                mobile_devis_short: "Projet",
                aria_lang: "Choisir la langue",
                aria_menu_open: "Ouvrir le menu",
                aria_menu_close: "Fermer le menu",
                aria_call_phone: "Appeler DARNÉO au téléphone",
                aria_request_devis: "Parler de mon projet avec DARNÉO",
                hero_img_alt: "Intérieur lumineux aux lignes épurées, salon chaleureux",
                logo_alt: "DARNÉO · Architecture & rénovation à Agadir",
                wa_intro: "Bonjour DARNÉO, j'aimerais échanger sur mon projet de rénovation.",
                wa_type: "Type de projet :",
                wa_name: "Nom :",
                wa_phone: "Téléphone :",
                wa_city: "Ville :",
                wa_details: "Ce que j'imagine :"
            }
        },
        services: {
            fr: {
                _title: "Services de Rénovation à Agadir | DARNÉO · Intérieur, Extérieur, Clé en Main",
                nav_accueil: "Accueil",
                nav_about: "À Propos",
                nav_services: "Services",
                nav_domotique: "Domotique",
                nav_devis_ai: "estimation.ia",
                nav_mre: "MRE",
                nav_realisations: "Réalisations",
                nav_guide: "Guide",
                nav_conseils: "Conseils",
                nav_devis: "Étude personnalisée",
                hero_h1: "Nos services de rénovation",
                hero_h1_line2: "Agadir · Inzegane · Ait Melloul · Dcheira · Taroudant · Tiznit",
                hero_sub: "De la rénovation complète à la décoration d'intérieur, DARNÉO vous accompagne dans tous vos projets de transformation d'espaces.",
                section_h2: "Nos services principaux",
                s1_title: "Rénovation intérieure",
                s1_price: "À partir de 350 DH/m²",
                s1_price_note: "selon finitions choisies",
                s1_p: "Transformez l'intérieur de votre maison, appartement ou espace commercial avec nos services de rénovation intérieure complète. Nous gérons tous les travaux : plomberie, électricité, peinture, carrelage, parquet, isolation, et finitions.",
                s2_title: "Rénovation extérieure",
                s2_price: "À partir de 280 DH/m²",
                s2_price_note: "selon finitions choisies",
                s2_p: "Donnez une nouvelle vie à la façade de votre bâtiment, créez des terrasses et jardins d'exception, ou rénovez vos espaces extérieurs avec DARNÉO.",
                s3_title: "Design & décoration intérieure",
                s3_price: "À partir de 120 DH/m² (conseil)",
                s3_price_note: "selon finitions choisies",
                s3_p: "Nos architectes d'intérieur créent des espaces uniques qui reflètent votre personnalité, alliant esthétique moderne et authenticité marocaine.",
                s4_title: "Rénovation clé en main",
                s4_price: "À partir de 450 DH/m²",
                s4_price_note: "selon finitions choisies",
                s4_p: "Confiez-nous votre projet de A à Z : de la conception à la livraison, DARNÉO s'occupe de tout. Vous n'avez qu'à emménager dans votre espace transformé.",
                cta_devis: "Demander un devis",
                cta_final_h2: "Quel service vous intéresse ?",
                cta_final_p: "Contactez-nous pour discuter de votre projet et recevoir un devis personnalisé.",
                cta_final_btn: "Demander un devis",
                footer_tagline: "Rénovation & architecture. L'art de vivre marocain, l'exigence européenne.",
                footer_zones: "Zones : Agadir · Inzegane · Ait Melloul · Dcheira · Taroudant · Tiznit",
                footer_faq: "FAQ",
                footer_rights: "Tous droits réservés.",
                footer_legal: "Mentions légales",
                footer_privacy: "Confidentialité",
                logo_alt: "DARNÉO · Rénovation et travaux",
                mobile_call: "Appeler",
                mobile_devis_short: "Devis",
                aria_call_phone: "Appeler DARNÉO au téléphone",
                aria_request_devis: "Demander un devis",
                s1_li1: "Rénovation complète d'appartements et maisons",
                s1_li2: "Création de salles de bain spa",
                s1_li3: "Aménagement de cuisines sur mesure",
                s1_li4: "Pose de Zellige et Tadelakt",
                s2_li1: "Rénovation de façades",
                s2_li2: "Création de terrasses et patios",
                s2_li3: "Aménagement de jardins et espaces verts",
                s2_li4: "Rénovation de toitures",
                s3_li1: "Conception de plans 3D",
                s3_li2: "Sélection de mobilier et décoration",
                s3_li3: "Choix des couleurs et matériaux",
                s3_li4: "Éclairage design",
                s4_li1: "Étude complète du projet",
                s4_li2: "Gestion administrative",
                s4_li3: "Coordination de tous les corps de métier",
                s4_li4: "Garantie décennale",
                aria_lang: "Choisir la langue"
            }
        },
        devis_ai: {
            fr: {
                _title: "estimation.ia · Estimation rénovation (IA) | DARNÉO Agadir",
                nav_accueil: "Accueil",
                nav_about: "À Propos",
                nav_services: "Services",
                nav_domotique: "Domotique",
                nav_devis_ai: "estimation.ia",
                nav_mre: "MRE",
                nav_realisations: "Réalisations",
                nav_guide: "Guide",
                nav_conseils: "Conseils",
                nav_devis: "Étude personnalisée",
                logo_alt: "DARNÉO · Rénovation et travaux",
                hero_badge: "Estimation en ligne",
                hero_h1: "Estimez le coût de votre projet avec l’IA",
                hero_sub:
                    "Indiquez la surface, le type de bien et les lots de travaux : vous obtenez une fourchette indicative (MAD) pour la région d’Agadir. Un devis détaillé reste indispensable pour décider.",
                form_h2: "Votre projet en quelques clics",
                ph_surface: "ex. 85",
                lbl_project_type: "Type de bien",
                opt_apartment: "Appartement",
                opt_villa: "Villa / maison",
                opt_commercial: "Local commercial",
                opt_office: "Bureau / professionnel",
                lbl_scopes: "Lots concernés (plusieurs choix possibles)",
                scope_full_reno: "Rénovation complète",
                scope_kitchen: "Cuisine",
                scope_bathroom: "Salle de bain",
                scope_flooring: "Sols / carrelage",
                scope_paint: "Peinture / enduits",
                scope_electric: "Électricité",
                scope_plumbing: "Plomberie",
                scope_facade: "Façade / extérieur",
                scope_extension: "Extension / surélévation",
                lbl_finish: "Niveau de finition visé",
                finish_standard: "Standard",
                finish_medium: "Moyen",
                finish_high: "Haut de gamme",
                lbl_city: "Ville / secteur",
                ph_city: "ex. Agadir, Inzegane…",
                lbl_notes: "Précisions (optionnel)",
                ph_notes: "État des lieux, contraintes, délais souhaités…",
                form_legal:
                    "Estimation indicative, non contractuelle. Les montants réels dépendent de la visite, des plans et du marché des fournisseurs.",
                btn_submit: "Lancer l’estimation",
                result_title: "Résultat",
                cta_whatsapp: "Discuter sur WhatsApp",
                cta_devis_page: "Demander un devis détaillé",
                cta_devis: "Demander un devis",
                footer_tagline: "Rénovation & architecture. L'art de vivre marocain, l'exigence européenne.",
                footer_zones: "Zones : Agadir · Inzegane · Ait Melloul · Dcheira · Taroudant · Tiznit",
                footer_rights: "Tous droits réservés.",
                footer_legal: "Mentions légales",
                footer_privacy: "Confidentialité",
                aria_lang: "Choisir la langue"
            }
        },
        devis: {
            fr: {
                _title: "Demander un devis | DARNÉO · Rénovation Agadir",
                nav_accueil: "Accueil",
                nav_about: "À Propos",
                nav_services: "Services",
                nav_domotique: "Domotique",
                nav_mre: "MRE",
                nav_realisations: "Réalisations",
                nav_guide: "Guide",
                nav_conseils: "Conseils",
                nav_devis: "Étude personnalisée",
                nav_devis_btn: "Demander un devis",
                hero_h1: "Demandez votre devis",
                hero_sub: "Quelques informations suffisent. Nous vous recontactons sous 48h ouvrées (Agadir et région).",
                form_section_h2: "Votre demande en bref",
                form_section_intro: "Nom, téléphone, ville et type de travaux : nous vous rappelons pour affiner le devis ensemble.",
                lbl_nom: "Nom complet *",
                ph_nom: "Votre nom",
                lbl_tel: "Téléphone *",
                ph_tel: "+212 6XX XXX XXX",
                lbl_email_opt: "Email (facultatif)",
                ph_email: "votre@email.com",
                lbl_ville: "Ville / secteur *",
                sel_ville: "Choisir",
                lbl_type_travaux: "Type de travaux *",
                sel_travaux: "Choisir",
                opt_trav_renovation: "Rénovation générale",
                opt_trav_interieur: "Travaux intérieurs (cuisine, SDB, sols…)",
                opt_trav_exterieur: "Façade, terrasse, toiture, isolation",
                opt_trav_deco: "Décoration & aménagement",
                opt_trav_domotique: "Domotique",
                opt_trav_autre: "Autre / plusieurs chantiers",
                lbl_message: "Votre projet en quelques lignes *",
                lbl_message_hint: "Ex. : appartement 80 m², refaire cuisine et peinture, début souhaité dans 2 mois.",
                ph_message: "Décrivez l’essentiel…",
                chars_count: "caractères",
                rgpd_label:
                    'J’accepte la <a href="politique-confidentialite.html" class="text-primary underline hover:no-underline">politique de confidentialité</a> et autorise DARNÉO à me recontacter pour mon projet. *',
                form_submit: "Envoyer sur WhatsApp",
                form_footer_note:
                    "Votre message s’ouvre dans WhatsApp, même numéro que sur le site. Réponse sous 48h ouvrées.",
                wa_direct_label: "Sans formulaire :",
                form_info_short:
                    "Les détails (plans, visites, chiffrage) se font lors d’un échange ou d’une visite, pas besoin de tout remplir en ligne.",
                opt_ville_agadir: "Agadir",
                opt_ville_ait_melloul: "Ait Melloul",
                opt_ville_inzegane: "Inezgane",
                opt_ville_dcheira: "Dcheira",
                opt_ville_anza: "Anza",
                opt_ville_taroudant: "Taroudant",
                opt_ville_tiznit: "Tiznit",
                opt_ville_autre: "Autre (préciser ci-dessous)",
                footer_zones: "Zones : Agadir · Inzegane · Ait Melloul · Dcheira · Taroudant · Tiznit",
                footer_tagline: "Rénovation & architecture. L'art de vivre marocain, l'exigence européenne.",
                logo_alt: "DARNÉO · Rénovation et travaux",
                footer_faq: "FAQ",
                footer_rights: "Tous droits réservés.",
                footer_legal: "Mentions légales",
                footer_privacy: "Confidentialité",
                aria_lang: "Choisir la langue",
                mobile_call: "Appeler",
                mobile_devis_short: "Devis",
                aria_call_phone: "Appeler DARNÉO au téléphone",
                aria_request_devis: "Demander un devis"
            }
        },
        realisations: {
            fr: {
                _title: "Nos Réalisations | Galerie Photos & Inspirations | DARNÉO",
                nav_accueil: "Accueil",
                nav_about: "À Propos",
                nav_services: "Services",
                nav_domotique: "Domotique",
                nav_mre: "MRE",
                nav_realisations: "Réalisations",
                nav_guide: "Guide",
                nav_conseils: "Conseils",
                nav_devis: "Étude personnalisée",
                cta_devis: "Demander un devis",
                real_hero_h1_html: "Nos Réalisations<br/>dans la Région d'Agadir",
                real_hero_sub: "Découvrez nos rénovations, de la pierre brute aux finitions d'exception. Une transformation architecturale inspirée par l'élégance marocaine.",
                real_projects_h2_html: "Galerie<span class=\"text-primary\">.</span>",
                real_projects_intro: "Une sélection d’ambiances haut de gamme. Cliquez sur une photo pour l’agrandir.",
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
                aria_lang: "Choisir la langue",
                mobile_call: "Appeler",
                mobile_devis_short: "Devis",
                aria_call_phone: "Appeler DARNÉO au téléphone",
                aria_request_devis: "Demander un devis",
                real_p1_title: "Rénovation Balcon",
                real_p1_loc: "Iligh, Agadir",
                real_p1_t1: "28 m²",
                real_p1_t2: "12 jours",
                real_p1_t3: "Carrelage & étanchéité",
                real_p1_alt_a: "Rénovation Balcon Après, balcon restauré, Agadir",
                real_p1_alt_b: "Rénovation Balcon Avant, balcon à rénover, Agadir",
                real_p2_title: "Salon Marocain",
                real_p2_loc: "Hay Mohammadi",
                real_p2_t1: "42 m²",
                real_p2_t2: "5 semaines",
                real_p2_t3: "Rénovation salon & faux plafond",
                real_p2_alt_a: "Salon marocain Après, salon moderne",
                real_p2_alt_b: "Salon marocain Avant, salon à rénover",
                real_p3_title: "Rénovation Escalier",
                real_p3_loc: "Talborjt, Agadir",
                real_p3_t1: "18 m²",
                real_p3_t2: "3 semaines",
                real_p3_t3: "Menuiserie & peinture",
                real_p3_alt_a: "Rénovation escalier Après, escalier moderne, Agadir",
                real_p3_alt_b: "Rénovation escalier Avant, escalier à rénover, Agadir",
                real_p4_title: "Rénovation Chambre Parentale",
                real_p4_loc: "Hay Riad Salam",
                real_p4_t1: "22 m²",
                real_p4_t2: "4 semaines",
                real_p4_t3: "Sol, murs & éclairage",
                real_p4_alt_a: "Chambre parentale Après, chambre moderne",
                real_p4_alt_b: "Chambre parentale Avant, chambre à rénover",
                real_p5_title: "Rénovation Chambre d'Enfants",
                real_p5_loc: "Hay Adrar, Agadir",
                real_p5_t1: "16 m²",
                real_p5_t2: "2 semaines",
                real_p5_t3: "Peinture & rangements",
                real_p5_alt_a: "Chambre d'enfants Après, chambre moderne, Agadir",
                real_p5_alt_b: "Chambre d'enfants Avant, chambre à rénover, Agadir",
                real_p6_title: "Rénovation Villa",
                real_p6_loc: "Ait Melloul",
                real_p6_t1: "180 m²",
                real_p6_t2: "4 mois",
                real_p6_t3: "Rénovation lourde & façade",
                real_p6_alt_a: "Villa Après, villa modernisée",
                real_p6_alt_b: "Villa Avant, villa à rénover",
                real_p7_title: "Cuisine Moderne",
                real_p7_loc: "Hay Adrar, Agadir",
                real_p7_t1: "14 m²",
                real_p7_t2: "3 semaines",
                real_p7_t3: "Cuisine équipée & zellige",
                real_p7_alt_a: "Cuisine rénovée, crédence en zellige et équipements neufs, Agadir",
                real_p7_alt_b: "Cuisine avant travaux, pièce à rénover",
                real_p8_title: "Salle de Bain",
                real_p8_loc: "Talborjt, Agadir",
                real_p8_t1: "9 m²",
                real_p8_t2: "4 semaines",
                real_p8_t3: "Plomberie & carrelage",
                real_p8_alt_a: "Salle de bain Après, Agadir",
                real_p8_alt_b: "Salle de bain Avant",
                real_p9_title: "Façade Villa",
                real_p9_loc: "Hay Tilila",
                real_p9_t1: "120 m²",
                real_p9_t2: "6 semaines",
                real_p9_t3: "Enduit & isolation façade",
                real_p9_alt_a: "Façade villa Après, Agadir",
                real_p9_alt_b: "Façade villa Avant",
                real_p10_title: "Appartement Complet",
                real_p10_loc: "Hay Mohammadi",
                real_p10_t1: "95 m²",
                real_p10_t2: "3 mois",
                real_p10_t3: "Rénovation clé en main",
                real_p10_alt_a: "Appartement complet Après, Agadir",
                real_p10_alt_b: "Appartement Avant",
                real_p11_title: "Bureau",
                real_p11_loc: "Centre-ville Agadir",
                real_p11_t1: "65 m²",
                real_p11_t2: "5 semaines",
                real_p11_t3: "Cloisons & réseaux",
                real_p11_alt_a: "Bureau Après, Agadir",
                real_p11_alt_b: "Bureau Avant",
                real_p12_title: "Riad Traditionnel",
                real_p12_loc: "Iligh, Agadir",
                real_p12_t1: "210 m²",
                real_p12_t2: "5 mois",
                real_p12_t3: "Zellige & tadelakt",
                real_p12_alt_a: "Riad Après, Agadir",
                real_p12_alt_b: "Riad Avant",
                real_p13_title: "Terrasse",
                real_p13_loc: "Hay Riad Salam",
                real_p13_t1: "45 m²",
                real_p13_t2: "3 semaines",
                real_p13_t3: "Étanchéité & carrelage",
                real_p13_alt_a: "Terrasse Après, Agadir",
                real_p13_alt_b: "Terrasse Avant",
                real_p14_title: "Suite Parentale Luxe",
                real_p14_loc: "Iligh, Agadir",
                real_p14_t1: "35 m²",
                real_p14_t2: "6 semaines",
                real_p14_t3: "Salle de bain & dressing",
                real_p14_alt_a: "Suite parentale luxe Après, Agadir",
                real_p14_alt_b: "Suite parentale Avant",
                real_p15_title: "Local Commercial",
                real_p15_loc: "Hay Salam",
                real_p15_t1: "110 m²",
                real_p15_t2: "8 semaines",
                real_p15_t3: "Agencement & électricité",
                real_p15_alt_a: "Local commercial Après, Agadir",
                real_p15_alt_b: "Local commercial Avant"
            }
        }
    };

    function resolveDictKey(dict, raw) {
        if (raw == null || raw === "") return null;
        if (Object.prototype.hasOwnProperty.call(dict, raw)) return raw;
        var snake = raw.replace(/([a-z\d])([A-Z])/g, "$1_$2").toLowerCase();
        if (Object.prototype.hasOwnProperty.call(dict, snake)) return snake;
        var alt = snake.replace(/([a-z])(\d)/g, "$1_$2");
        if (alt !== snake && Object.prototype.hasOwnProperty.call(dict, alt)) return alt;
        return null;
    }

    function getPage() {
        var raw = document.body.getAttribute("data-i18n-page") || "index";
        if (Object.prototype.hasOwnProperty.call(I18N, raw)) return raw;
        var snake = raw.replace(/([a-z\d])([A-Z])/g, "$1_$2").toLowerCase();
        if (Object.prototype.hasOwnProperty.call(I18N, snake)) return snake;
        return raw;
    }

    function applyLang() {
        var page = getPage();
        var pack = I18N[page];
        if (!pack) return;
        var dict = pack.fr;
        if (!dict) return;
        document.documentElement.setAttribute("lang", "fr");
        document.documentElement.setAttribute("dir", "ltr");
        document.documentElement.classList.remove("rtl");
        document.body.classList.remove("font-arabic");
        try {
            localStorage.removeItem(STORAGE_KEY);
        } catch (e) {}

        function setText(sel, key) {
            var k = resolveDictKey(dict, key);
            if (k == null || dict[k] === undefined) return;
            document.querySelectorAll(sel).forEach(function (el) {
                el.textContent = dict[k];
            });
        }

        document.querySelectorAll("[data-i18n]").forEach(function (el) {
            var raw = el.getAttribute("data-i18n");
            var k = resolveDictKey(dict, raw);
            if (k != null && dict[k] !== undefined) el.textContent = dict[k];
        });
        document.querySelectorAll("#quote-form option[data-darneo-sync-label]").forEach(function (el) {
            var raw = el.getAttribute("data-i18n");
            var k = resolveDictKey(dict, raw);
            if (k != null && dict[k] !== undefined) el.setAttribute("value", dict[k]);
        });
        document.querySelectorAll("[data-i18n-html]").forEach(function (el) {
            var raw = el.getAttribute("data-i18n-html");
            var k = resolveDictKey(dict, raw);
            if (k != null && dict[k] !== undefined) el.innerHTML = dict[k];
        });
        document.querySelectorAll("[data-i18n-placeholder]").forEach(function (el) {
            var raw = el.getAttribute("data-i18n-placeholder");
            var k = resolveDictKey(dict, raw);
            if (k != null && dict[k] !== undefined) el.setAttribute("placeholder", dict[k]);
        });
        document.querySelectorAll("[data-i18n-title]").forEach(function (el) {
            var raw = el.getAttribute("data-i18n-title");
            var k = resolveDictKey(dict, raw);
            if (k != null && dict[k] !== undefined) el.setAttribute("title", dict[k]);
        });
        document.querySelectorAll("[data-i18n-aria]").forEach(function (el) {
            var raw = el.getAttribute("data-i18n-aria");
            var k = resolveDictKey(dict, raw);
            if (k != null && dict[k] !== undefined) el.setAttribute("aria-label", dict[k]);
        });
        document.querySelectorAll("[data-i18n-alt]").forEach(function (el) {
            var raw = el.getAttribute("data-i18n-alt");
            var k = resolveDictKey(dict, raw);
            if (k != null && dict[k] !== undefined) el.setAttribute("alt", dict[k]);
        });
        if (dict._title) document.title = dict._title;

        if (typeof window.darneoSyncMenuAria === "function") window.darneoSyncMenuAria();
    }

    window.darneoSyncMenuAria = function () {
        var page = getPage();
        var pack = I18N[page];
        if (!pack) return;
        var d = pack.fr;
        var mb = document.getElementById("mobileMenuBtn");
        var mm = document.getElementById("mobileMenu");
        if (mb && d.aria_menu_open && d.aria_menu_close) {
            var open = mm && !mm.classList.contains("hidden");
            mb.setAttribute("aria-label", open ? d.aria_menu_close : d.aria_menu_open);
        }
    };

    window.darneoWaQuoteLabels = function () {
        if (getPage() !== "index") return null;
        var d = I18N.index.fr;
        return {
            intro: d.wa_intro,
            type: d.wa_type,
            name: d.wa_name,
            phone: d.wa_phone,
            city: d.wa_city,
            details: d.wa_details
        };
    };

    function init() {
        applyLang();
    }

    window.darneoReapplyI18n = function () {
        applyLang();
    };

    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
    else init();
})();
