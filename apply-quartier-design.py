#!/usr/bin/env python3
"""Applique le design Tildi (article) à toutes les pages quartier."""

import re

# Données par quartier: slug, title, description, breadcrumb, h1, subtitle, intro, services_ul, pourquoi_ul, realisations, faq (4x (q, a)), bottom_links, area_ld
QUARTIERS = {
    "talborjt": {
        "slug": "renovation-talborjt-agadir",
        "title": "Entreprise de Rénovation à Talborjt, Agadir — DARNÉO",
        "description": "Entreprise de rénovation à Talborjt, Agadir. DARNÉO depuis 2015. Devis gratuit sous 48h. Rénovation fonctionnelle, zellige, tadelakt.",
        "breadcrumb": "Talborjt",
        "h1": "Entreprise de Rénovation à Talborjt, Agadir — DARNÉO",
        "subtitle": "Devis gratuit sous 48h · Rénovation fonctionnelle, zellige, tadelakt",
        "intro": """Quartier central et animé d'Agadir, <strong>Talborjt</strong> concentre un parc immobilier varié : immeubles anciens à rénover, appartements et petits commerces. DARNÉO y intervient depuis 2015 pour une <strong>rénovation</strong> fonctionnelle et budgétée : mise aux normes électrique et plomberie, ravalement des pièces humides, carrelage et zellige, peinture. Nous adaptons nos prestations aux contraintes et budgets des propriétaires à Talborjt. <a href="devis.html" class="text-primary hover:underline font-semibold">Devis gratuit sous 48h</a>.""",
        "services_ul": """<li><strong>Rénovation complète</strong> — Remise à neuf d'appartements à Talborjt : démolition, électricité, plomberie, sols, finitions. Idéal pour location ou revente.</li>
                <li><strong>Plomberie</strong> — Remplacement sanitaires, création salles d'eau. Solutions durables adaptées aux immeubles du quartier.</li>
                <li><strong>Électricité</strong> — Mise aux normes, tableaux, éclairage. Sécurité et conformité.</li>
                <li><strong>Carrelage & Zellige</strong> — Carrelage et zellige pour salles de bain et cuisines. Le tadelakt apporte une touche marocaine soignée à Talborjt.</li>
                <li><strong>Peinture & Enduits</strong> — Peinture intérieure, enduits, tadelakt. Rendu propre et durable.</li>
                <li><strong>Menuiserie</strong> — Placards, portes. Optimisation de l'espace dans les appartements.</li>""",
        "pourquoi_ul": """<li><strong>Expérience locale</strong> — Nous connaissons Talborjt et les immeubles du quartier depuis 2015.</li>
                <li><strong>Artisans sélectionnés</strong> — Équipes qualifiées pour des chantiers soignés et budgétés.</li>
                <li><strong>Suivi WhatsApp</strong> — Suivi de chantier et réactivité au quotidien.</li>
                <li><strong>Garantie décennale</strong> — Assurance décennale sur nos travaux.</li>""",
        "realisations": """<strong>Appartement 80 m², Talborjt</strong> — Rénovation complète (salle de bain, cuisine, sols, peinture), zellige en salle d'eau. Budget indicatif : environ 85 000 DH.<br/>
                <strong>Villa 200 m², secteur Talborjt / Hay Mohammadi</strong> — Mise aux normes, deux salles de bain en tadelakt, peinture, menuiserie. Budget indicatif : environ 250 000 DH.""",
        "faq": [
            ("Quel est le délai pour rénover un appartement à Talborjt ?", "En moyenne 6 à 10 semaines pour un 80 m². Détail dans le <a href=\"devis.html\" class=\"text-primary hover:underline\">devis gratuit sous 48h</a>."),
            ("Comment obtenir un devis ?", "Formulaire en ligne ou WhatsApp. Devis gratuit sous 48h."),
            ("Travaillez-vous à Talborjt ?", "Oui. DARNÉO intervient à Talborjt, Tildi, Hay Mohammadi et dans tout Agadir."),
            ("Quels artisans interviennent ?", "Plombiers, électriciens, carreleurs, peintres, menuisiers ; zellige et tadelakt pour finitions marocaines."),
        ],
        "faq_ld": """[{"@type":"Question","name":"Quel est le délai pour rénover un appartement à Talborjt ?","acceptedAnswer":{"@type":"Answer","text":"En moyenne 6 à 10 semaines pour 80 m². Détail dans le devis."}},{"@type":"Question","name":"Comment obtenir un devis ?","acceptedAnswer":{"@type":"Answer","text":"Formulaire ou WhatsApp. Devis gratuit sous 48h."}},{"@type":"Question","name":"Travaillez-vous à Talborjt ?","acceptedAnswer":{"@type":"Answer","text":"Oui. DARNÉO intervient à Talborjt et dans tout Agadir."}},{"@type":"Question","name":"Quels artisans interviennent ?","acceptedAnswer":{"@type":"Answer","text":"Plombiers, électriciens, carreleurs, peintres, menuisiers ; zellige et tadelakt."}}]""",
        "bottom_links": '<a href="services.html" class="text-primary hover:underline">Nos services de rénovation</a> · <a href="mre.html" class="text-primary hover:underline">rénovation à distance pour les MRE</a> · <a href="devis.html" class="text-primary hover:underline">devis gratuit sous 48h</a> · <a href="blog.html" class="text-primary hover:underline">conseils rénovation</a>. Aussi : <a href="renovation-tildi-agadir.html" class="text-primary hover:underline">Tildi</a>, <a href="renovation-hay-mohammadi-agadir.html" class="text-primary hover:underline">Hay Mohammadi</a>.',
        "area_ld": "Talborjt, Agadir",
    },
    "hay-mohammadi": {
        "slug": "renovation-hay-mohammadi-agadir",
        "title": "Rénovation Maison à Hay Mohammadi, Agadir — Prix & Devis",
        "description": "Rénovation maison à Hay Mohammadi, Agadir. DARNÉO depuis 2015. Devis gratuit sous 48h. Prix transparents, zellige, tadelakt.",
        "breadcrumb": "Hay Mohammadi",
        "h1": "Rénovation Maison à Hay Mohammadi, Agadir — Prix & Devis",
        "subtitle": "Devis gratuit sous 48h · Prix transparents, zellige, tadelakt",
        "intro": """Hay Mohammadi est un quartier d'Agadir au profil mixte : maisons individuelles, petits immeubles et habitat à rénover. La <strong>rénovation</strong> à <strong>Hay Mohammadi</strong> demande un partenaire qui maîtrise à la fois les travaux fonctionnels et un budget maîtrisé. DARNÉO y intervient depuis 2015 pour des projets de rénovation de maisons et d'appartements : mise aux normes, salles de bain, cuisines, carrelage et zellige. Nous vous proposons un <a href="devis.html" class="text-primary hover:underline font-semibold">devis gratuit sous 48h</a> avec des prix clairs pour tout projet à Hay Mohammadi.""",
        "services_ul": """<li><strong>Rénovation complète</strong> — Remise à neuf de maisons et appartements à Hay Mohammadi : démolition, électricité, plomberie, sols, finitions. Idéal pour location ou revente.</li>
                <li><strong>Plomberie</strong> — Remplacement sanitaires, création salles d'eau. Solutions durables adaptées au quartier.</li>
                <li><strong>Électricité</strong> — Mise aux normes, tableaux, éclairage. Sécurité et conformité.</li>
                <li><strong>Carrelage & Zellige</strong> — Carrelage et zellige pour salles de bain et cuisines. Le tadelakt apporte une finition marocaine soignée à Hay Mohammadi.</li>
                <li><strong>Peinture & Enduits</strong> — Peinture intérieure, enduits, tadelakt. Rendu propre et durable.</li>
                <li><strong>Menuiserie</strong> — Placards, portes. Optimisation de l'espace.</li>""",
        "pourquoi_ul": """<li><strong>Expérience locale</strong> — Nous connaissons Hay Mohammadi et le parc immobilier du quartier depuis 2015.</li>
                <li><strong>Artisans sélectionnés</strong> — Équipes qualifiées pour des chantiers soignés et budgétés.</li>
                <li><strong>Suivi WhatsApp</strong> — Suivi de chantier et réactivité au quotidien.</li>
                <li><strong>Garantie décennale</strong> — Assurance décennale sur nos travaux.</li>""",
        "realisations": """<strong>Appartement 80 m², Hay Mohammadi</strong> — Rénovation salle de bain et cuisine, sols, peinture, zellige en salle d'eau. Budget indicatif : environ 72 000 DH.<br/>
                <strong>Villa 200 m², Hay Mohammadi</strong> — Rénovation complète : électricité, plomberie, deux salles de bain en tadelakt, peinture, menuiserie. Budget indicatif : environ 240 000 DH.""",
        "faq": [
            ("Quel est le délai pour rénover un appartement à Hay Mohammadi ?", "En moyenne 6 à 10 semaines pour un 80 m². Détail dans le <a href=\"devis.html\" class=\"text-primary hover:underline\">devis gratuit sous 48h</a>."),
            ("Comment obtenir un devis ?", "Formulaire en ligne ou WhatsApp. Devis gratuit sous 48h."),
            ("Travaillez-vous à Hay Mohammadi ?", "Oui. DARNÉO intervient à Hay Mohammadi, Talborjt, Hay Riad Salam et dans tout Agadir."),
            ("Quels artisans interviennent ?", "Plombiers, électriciens, carreleurs, peintres, menuisiers ; zellige et tadelakt pour finitions marocaines."),
        ],
        "faq_ld": """[{"@type":"Question","name":"Quel est le délai pour rénover un appartement à Hay Mohammadi ?","acceptedAnswer":{"@type":"Answer","text":"En moyenne 6 à 10 semaines pour 80 m². Détail dans le devis."}},{"@type":"Question","name":"Comment obtenir un devis ?","acceptedAnswer":{"@type":"Answer","text":"Formulaire ou WhatsApp. Devis gratuit sous 48h."}},{"@type":"Question","name":"Travaillez-vous à Hay Mohammadi ?","acceptedAnswer":{"@type":"Answer","text":"Oui. DARNÉO intervient à Hay Mohammadi et dans tout Agadir."}},{"@type":"Question","name":"Quels artisans interviennent ?","acceptedAnswer":{"@type":"Answer","text":"Plombiers, électriciens, carreleurs, peintres, menuisiers ; zellige et tadelakt."}}]""",
        "bottom_links": '<a href="services.html" class="text-primary hover:underline">Nos services de rénovation</a> · <a href="mre.html" class="text-primary hover:underline">rénovation à distance pour les MRE</a> · <a href="devis.html" class="text-primary hover:underline">devis gratuit sous 48h</a> · <a href="blog.html" class="text-primary hover:underline">conseils rénovation</a>. Aussi : <a href="renovation-talborjt-agadir.html" class="text-primary hover:underline">Talborjt</a>, <a href="renovation-hay-riad-salam-agadir.html" class="text-primary hover:underline">Hay Riad Salam</a>.',
        "area_ld": "Hay Mohammadi, Agadir",
    },
    "cite-suisse": {
        "slug": "renovation-cite-suisse-agadir",
        "title": "Rénovation et Travaux à Cité Suisse, Agadir — DARNÉO",
        "description": "Rénovation et travaux à Cité Suisse, Agadir. DARNÉO depuis 2015. Devis gratuit sous 48h. Finitions haut de gamme, zellige.",
        "breadcrumb": "Cité Suisse",
        "h1": "Rénovation et Travaux à Cité Suisse, Agadir — DARNÉO",
        "subtitle": "Devis gratuit sous 48h · Finitions haut de gamme, zellige",
        "intro": """<strong>Cité Suisse</strong> est un quartier résidentiel d'Agadir apprécié pour son cadre et sa clientèle exigeante. La <strong>rénovation</strong> à Cité Suisse passe souvent par des finitions soignées : zellige, tadelakt, carrelage de qualité. DARNÉO y intervient depuis 2015 pour des projets d'appartements et de villas : rénovation complète, salles de bain et cuisines haut de gamme, mise aux normes. Nous proposons un <a href="devis.html" class="text-primary hover:underline font-semibold">devis gratuit sous 48h</a> pour tout projet à Cité Suisse.""",
        "services_ul": """<li><strong>Rénovation complète</strong> — Prise en charge d'appartements et villas à Cité Suisse : démolition, électricité, plomberie, sols, finitions haut de gamme. Idéal pour valorisation du bien.</li>
                <li><strong>Plomberie</strong> — Sanitaires et salles d'eau soignées. Solutions durables adaptées au standing du quartier.</li>
                <li><strong>Électricité</strong> — Mise aux normes, tableaux, éclairage. Conformité et sécurité.</li>
                <li><strong>Carrelage & Zellige</strong> — Carrelage grand format et zellige pour salles de bain et cuisines. Le tadelakt pour une finition marocaine haut de gamme à Cité Suisse.</li>
                <li><strong>Peinture & Enduits</strong> — Peinture intérieure, enduits, tadelakt. Rendu propre et durable.</li>
                <li><strong>Menuiserie</strong> — Placards, portes. Optimisation de l'espace dans les appartements.</li>""",
        "pourquoi_ul": """<li><strong>Expérience locale</strong> — Nous connaissons Cité Suisse et les attentes du quartier depuis 2015.</li>
                <li><strong>Artisans sélectionnés</strong> — Équipes qualifiées pour des chantiers soignés et budgétés.</li>
                <li><strong>Suivi WhatsApp</strong> — Suivi de chantier et réactivité au quotidien.</li>
                <li><strong>Garantie décennale</strong> — Assurance décennale sur nos travaux.</li>""",
        "realisations": """<strong>Appartement 80 m², Cité Suisse</strong> — Rénovation complète avec zellige et tadelakt en salle d'eau, carrelage grand format. Budget indicatif : environ 98 000 DH.<br/>
                <strong>Villa 200 m², Cité Suisse</strong> — Mise aux normes, deux salles de bain spa en tadelakt et zellige, peinture, menuiserie. Budget indicatif : environ 290 000 DH.""",
        "faq": [
            ("Quel est le délai pour rénover un appartement à Cité Suisse ?", "En moyenne 6 à 10 semaines pour un 80 m². Détail dans le <a href=\"devis.html\" class=\"text-primary hover:underline\">devis gratuit sous 48h</a>."),
            ("Comment obtenir un devis ?", "Formulaire en ligne ou WhatsApp. Devis gratuit sous 48h."),
            ("Travaillez-vous à Cité Suisse ?", "Oui. DARNÉO intervient à Cité Suisse, Founty, Hay Riad Salam et dans tout Agadir."),
            ("Quels artisans interviennent ?", "Plombiers, électriciens, carreleurs, peintres, menuisiers ; zellige et tadelakt pour finitions marocaines."),
        ],
        "faq_ld": """[{"@type":"Question","name":"Quel est le délai pour rénover un appartement à Cité Suisse ?","acceptedAnswer":{"@type":"Answer","text":"En moyenne 6 à 10 semaines pour 80 m². Détail dans le devis."}},{"@type":"Question","name":"Comment obtenir un devis ?","acceptedAnswer":{"@type":"Answer","text":"Formulaire ou WhatsApp. Devis gratuit sous 48h."}},{"@type":"Question","name":"Travaillez-vous à Cité Suisse ?","acceptedAnswer":{"@type":"Answer","text":"Oui. DARNÉO intervient à Cité Suisse et dans tout Agadir."}},{"@type":"Question","name":"Quels artisans interviennent ?","acceptedAnswer":{"@type":"Answer","text":"Plombiers, électriciens, carreleurs, peintres, menuisiers ; zellige et tadelakt."}}]""",
        "bottom_links": '<a href="services.html" class="text-primary hover:underline">Nos services de rénovation</a> · <a href="mre.html" class="text-primary hover:underline">rénovation à distance pour les MRE</a> · <a href="devis.html" class="text-primary hover:underline">devis gratuit sous 48h</a> · <a href="blog.html" class="text-primary hover:underline">conseils rénovation</a>. Aussi : <a href="renovation-founty-agadir.html" class="text-primary hover:underline">Founty</a>, <a href="renovation-hay-riad-salam-agadir.html" class="text-primary hover:underline">Hay Riad Salam</a>.',
        "area_ld": "Cité Suisse, Agadir",
    },
    "hay-adrar": {
        "slug": "renovation-hay-adrar-agadir",
        "title": "Rénovation Intérieure à Hay Adrar, Agadir — Devis en 48h",
        "description": "Rénovation intérieure à Hay Adrar, Agadir. DARNÉO, devis en 48h. Depuis 2015. Zellige, tadelakt.",
        "breadcrumb": "Hay Adrar",
        "h1": "Rénovation Intérieure à Hay Adrar, Agadir — Devis en 48h",
        "subtitle": "Devis gratuit sous 48h · Zellige, tadelakt",
        "intro": """Quartier résidentiel d'Agadir, <strong>Hay Adrar</strong> compte de nombreux logements où la <strong>rénovation</strong> intérieure est fréquente : ravalement de salles de bain, cuisines, sols et peinture. DARNÉO y intervient depuis 2015 pour des projets partiels ou complets. Nous privilégions un <a href="devis.html" class="text-primary hover:underline font-semibold">devis gratuit sous 48h</a> pour que les propriétaires à Hay Adrar puissent budgéter sereinement leur projet.""",
        "services_ul": """<li><strong>Rénovation complète</strong> — Rénovation intérieure à Hay Adrar : démolition, électricité, plomberie, sols, finitions. Idéal pour location ou revente.</li>
                <li><strong>Plomberie</strong> — Remplacement sanitaires, création salles d'eau. Solutions durables adaptées aux immeubles du quartier.</li>
                <li><strong>Électricité</strong> — Mise aux normes, tableaux, éclairage. Sécurité et conformité.</li>
                <li><strong>Carrelage & Zellige</strong> — Carrelage et zellige pour salles de bain et cuisines. Le tadelakt apporte une touche marocaine soignée à Hay Adrar.</li>
                <li><strong>Peinture & Enduits</strong> — Peinture intérieure, enduits, tadelakt. Rendu propre et durable.</li>
                <li><strong>Menuiserie</strong> — Placards, portes. Optimisation de l'espace dans les appartements.</li>""",
        "pourquoi_ul": """<li><strong>Expérience locale</strong> — Nous connaissons Hay Adrar et le quartier depuis 2015.</li>
                <li><strong>Artisans sélectionnés</strong> — Équipes qualifiées pour des chantiers soignés et budgétés.</li>
                <li><strong>Suivi WhatsApp</strong> — Suivi de chantier et réactivité au quotidien.</li>
                <li><strong>Garantie décennale</strong> — Assurance décennale sur nos travaux.</li>""",
        "realisations": """<strong>Appartement 80 m², Hay Adrar</strong> — Rénovation intérieure : salle de bain (zellige, tadelakt), cuisine, sols, peinture. Budget indicatif : environ 70 000 DH.<br/>
                <strong>Villa 200 m², Hay Adrar</strong> — Rénovation complète intérieure, deux salles de bain, peinture, menuiserie. Budget indicatif : environ 255 000 DH.""",
        "faq": [
            ("Quel est le délai pour rénover un appartement à Hay Adrar ?", "En moyenne 6 à 10 semaines pour un 80 m². Détail dans le <a href=\"devis.html\" class=\"text-primary hover:underline\">devis gratuit sous 48h</a>."),
            ("Comment obtenir un devis ?", "Formulaire en ligne ou WhatsApp. Devis gratuit sous 48h."),
            ("Travaillez-vous à Hay Adrar ?", "Oui. DARNÉO intervient à Hay Adrar, Hay Riad Salam, Dakhla et dans tout Agadir."),
            ("Quels artisans interviennent ?", "Plombiers, électriciens, carreleurs, peintres, menuisiers ; zellige et tadelakt pour finitions marocaines."),
        ],
        "faq_ld": """[{"@type":"Question","name":"Quel est le délai pour rénover un appartement à Hay Adrar ?","acceptedAnswer":{"@type":"Answer","text":"En moyenne 6 à 10 semaines pour 80 m². Détail dans le devis."}},{"@type":"Question","name":"Comment obtenir un devis ?","acceptedAnswer":{"@type":"Answer","text":"Formulaire ou WhatsApp. Devis gratuit sous 48h."}},{"@type":"Question","name":"Travaillez-vous à Hay Adrar ?","acceptedAnswer":{"@type":"Answer","text":"Oui. DARNÉO intervient à Hay Adrar et dans tout Agadir."}},{"@type":"Question","name":"Quels artisans interviennent ?","acceptedAnswer":{"@type":"Answer","text":"Plombiers, électriciens, carreleurs, peintres, menuisiers ; zellige et tadelakt."}}]""",
        "bottom_links": '<a href="services.html" class="text-primary hover:underline">Nos services de rénovation</a> · <a href="mre.html" class="text-primary hover:underline">rénovation à distance pour les MRE</a> · <a href="devis.html" class="text-primary hover:underline">devis gratuit sous 48h</a> · <a href="blog.html" class="text-primary hover:underline">conseils rénovation</a>. Aussi : <a href="renovation-hay-riad-salam-agadir.html" class="text-primary hover:underline">Hay Riad Salam</a>, <a href="renovation-dakhla-agadir.html" class="text-primary hover:underline">Dakhla</a>.',
        "area_ld": "Hay Adrar, Agadir",
    },
    "ait-melloul": {
        "slug": "renovation-ait-melloul-agadir",
        "title": "Rénovation Villa à Ait Melloul — Entreprise DARNÉO Agadir",
        "description": "Rénovation villa à Ait Melloul. Entreprise DARNÉO Agadir depuis 2015. Devis gratuit sous 48h. Grands chantiers, zellige, tadelakt.",
        "breadcrumb": "Ait Melloul",
        "h1": "Rénovation Villa à Ait Melloul — Entreprise DARNÉO Agadir",
        "subtitle": "Devis gratuit sous 48h · Grands chantiers, zellige, tadelakt",
        "intro": """<strong>Ait Melloul</strong>, commune de l'agglomération d'Agadir, est marquée par un habitat pavillonnaire et de nombreuses villas. La <strong>rénovation</strong> de villa à Ait Melloul représente des chantiers d'envergure : mise aux normes, salles de bain, cuisines, finitions en zellige et tadelakt. DARNÉO, entreprise basée à Agadir, y intervient depuis 2015 et propose un <a href="devis.html" class="text-primary hover:underline font-semibold">devis gratuit sous 48h</a> pour tout projet à Ait Melloul.""",
        "services_ul": """<li><strong>Rénovation complète</strong> — Prise en charge de villas à Ait Melloul : démolition, électricité, plomberie, sols, finitions. Idéal pour location ou revente.</li>
                <li><strong>Plomberie</strong> — Remplacement sanitaires, création salles d'eau. Solutions durables adaptées aux immeubles du quartier.</li>
                <li><strong>Électricité</strong> — Mise aux normes, tableaux, éclairage. Sécurité et conformité.</li>
                <li><strong>Carrelage & Zellige</strong> — Carrelage et zellige pour salles de bain et cuisines. Le tadelakt apporte une touche marocaine soignée à Ait Melloul.</li>
                <li><strong>Peinture & Enduits</strong> — Peinture intérieure, enduits, tadelakt. Rendu propre et durable.</li>
                <li><strong>Menuiserie</strong> — Placards, portes. Optimisation de l'espace dans les appartements.</li>""",
        "pourquoi_ul": """<li><strong>Expérience locale</strong> — Nous connaissons Ait Melloul et les villas du secteur depuis 2015.</li>
                <li><strong>Artisans sélectionnés</strong> — Équipes qualifiées pour des chantiers soignés et budgétés.</li>
                <li><strong>Suivi WhatsApp</strong> — Suivi de chantier et réactivité au quotidien.</li>
                <li><strong>Garantie décennale</strong> — Assurance décennale sur nos travaux.</li>""",
        "realisations": """<strong>Appartement 80 m², Ait Melloul</strong> — Rénovation complète, zellige en salle d'eau. Budget indicatif : environ 76 000 DH.<br/>
                <strong>Villa 200 m², Ait Melloul</strong> — Rénovation complète : électricité, plomberie, trois salles de bain en tadelakt et zellige, peinture, menuiserie. Budget indicatif : environ 320 000 DH.""",
        "faq": [
            ("Quel est le délai pour rénover un appartement à Ait Melloul ?", "En moyenne 6 à 10 semaines pour un 80 m². Détail dans le <a href=\"devis.html\" class=\"text-primary hover:underline\">devis gratuit sous 48h</a>."),
            ("Comment obtenir un devis ?", "Formulaire en ligne ou WhatsApp. Devis gratuit sous 48h."),
            ("Travaillez-vous à Ait Melloul ?", "Oui. DARNÉO intervient à Ait Melloul, Bensergao, Dakhla et dans tout l'agglomération d'Agadir."),
            ("Quels artisans interviennent ?", "Plombiers, électriciens, carreleurs, peintres, menuisiers ; zellige et tadelakt pour finitions marocaines."),
        ],
        "faq_ld": """[{"@type":"Question","name":"Quel est le délai pour rénover un appartement à Ait Melloul ?","acceptedAnswer":{"@type":"Answer","text":"En moyenne 6 à 10 semaines pour 80 m². Détail dans le devis."}},{"@type":"Question","name":"Comment obtenir un devis ?","acceptedAnswer":{"@type":"Answer","text":"Formulaire ou WhatsApp. Devis gratuit sous 48h."}},{"@type":"Question","name":"Travaillez-vous à Ait Melloul ?","acceptedAnswer":{"@type":"Answer","text":"Oui. DARNÉO intervient à Ait Melloul et dans tout Agadir."}},{"@type":"Question","name":"Quels artisans interviennent ?","acceptedAnswer":{"@type":"Answer","text":"Plombiers, électriciens, carreleurs, peintres, menuisiers ; zellige et tadelakt."}}]""",
        "bottom_links": '<a href="services.html" class="text-primary hover:underline">Nos services de rénovation</a> · <a href="mre.html" class="text-primary hover:underline">rénovation à distance pour les MRE</a> · <a href="devis.html" class="text-primary hover:underline">devis gratuit sous 48h</a> · <a href="blog.html" class="text-primary hover:underline">conseils rénovation</a>. Aussi : <a href="renovation-bensergao-agadir.html" class="text-primary hover:underline">Bensergao</a>, <a href="renovation-dakhla-agadir.html" class="text-primary hover:underline">Dakhla</a>.',
        "area_ld": "Ait Melloul, Agadir",
    },
    "dakhla": {
        "slug": "renovation-dakhla-agadir",
        "title": "Travaux de Rénovation à Dakhla, Agadir — DARNÉO",
        "description": "Travaux de rénovation à Dakhla, Agadir. DARNÉO depuis 2015. Devis gratuit sous 48h. Zellige, tadelakt.",
        "breadcrumb": "Dakhla",
        "h1": "Travaux de Rénovation à Dakhla, Agadir — DARNÉO",
        "subtitle": "Devis gratuit sous 48h · Zellige, tadelakt",
        "intro": """Le quartier <strong>Dakhla</strong> à Agadir regroupe des logements et maisons où les <strong>travaux de rénovation</strong> sont réguliers. DARNÉO y intervient depuis 2015 pour des projets de rénovation complète ou ciblée : plomberie, électricité, carrelage et zellige, peinture, menuiserie. Nous nous déplaçons à Dakhla pour une visite et un <a href="devis.html" class="text-primary hover:underline font-semibold">devis gratuit sous 48h</a>.""",
        "services_ul": """<li><strong>Rénovation complète</strong> — Remise à neuf d'appartements à Dakhla : démolition, électricité, plomberie, sols, finitions. Idéal pour location ou revente.</li>
                <li><strong>Plomberie</strong> — Remplacement sanitaires, création salles d'eau. Solutions durables adaptées aux immeubles du quartier.</li>
                <li><strong>Électricité</strong> — Mise aux normes, tableaux, éclairage. Sécurité et conformité.</li>
                <li><strong>Carrelage & Zellige</strong> — Carrelage et zellige pour salles de bain et cuisines. Le tadelakt apporte une touche marocaine soignée à Dakhla.</li>
                <li><strong>Peinture & Enduits</strong> — Peinture intérieure, enduits, tadelakt. Rendu propre et durable.</li>
                <li><strong>Menuiserie</strong> — Placards, portes. Optimisation de l'espace dans les appartements.</li>""",
        "pourquoi_ul": """<li><strong>Expérience locale</strong> — Nous connaissons Dakhla et les immeubles du quartier depuis 2015.</li>
                <li><strong>Artisans sélectionnés</strong> — Équipes qualifiées pour des chantiers soignés et budgétés.</li>
                <li><strong>Suivi WhatsApp</strong> — Suivi de chantier et réactivité au quotidien.</li>
                <li><strong>Garantie décennale</strong> — Assurance décennale sur nos travaux.</li>""",
        "realisations": """<strong>Appartement 80 m², Dakhla</strong> — Rénovation salle de bain et cuisine, sols, peinture, zellige. Budget indicatif : environ 74 000 DH.<br/>
                <strong>Villa 200 m², Dakhla</strong> — Rénovation complète, deux salles de bain en tadelakt, peinture, menuiserie. Budget indicatif : environ 270 000 DH.""",
        "faq": [
            ("Quel est le délai pour rénover un appartement à Dakhla ?", "En moyenne 6 à 10 semaines pour un 80 m². Détail dans le <a href=\"devis.html\" class=\"text-primary hover:underline\">devis gratuit sous 48h</a>."),
            ("Comment obtenir un devis ?", "Formulaire en ligne ou WhatsApp. Devis gratuit sous 48h."),
            ("Travaillez-vous à Dakhla ?", "Oui. DARNÉO intervient à Dakhla, Hay Adrar, Ait Melloul et dans tout Agadir."),
            ("Quels artisans interviennent ?", "Plombiers, électriciens, carreleurs, peintres, menuisiers ; zellige et tadelakt pour finitions marocaines."),
        ],
        "faq_ld": """[{"@type":"Question","name":"Quel est le délai pour rénover un appartement à Dakhla ?","acceptedAnswer":{"@type":"Answer","text":"En moyenne 6 à 10 semaines pour 80 m². Détail dans le devis."}},{"@type":"Question","name":"Comment obtenir un devis ?","acceptedAnswer":{"@type":"Answer","text":"Formulaire ou WhatsApp. Devis gratuit sous 48h."}},{"@type":"Question","name":"Travaillez-vous à Dakhla ?","acceptedAnswer":{"@type":"Answer","text":"Oui. DARNÉO intervient à Dakhla et dans tout Agadir."}},{"@type":"Question","name":"Quels artisans interviennent ?","acceptedAnswer":{"@type":"Answer","text":"Plombiers, électriciens, carreleurs, peintres, menuisiers ; zellige et tadelakt."}}]""",
        "bottom_links": '<a href="services.html" class="text-primary hover:underline">Nos services de rénovation</a> · <a href="mre.html" class="text-primary hover:underline">rénovation à distance pour les MRE</a> · <a href="devis.html" class="text-primary hover:underline">devis gratuit sous 48h</a> · <a href="blog.html" class="text-primary hover:underline">conseils rénovation</a>. Aussi : <a href="renovation-hay-adrar-agadir.html" class="text-primary hover:underline">Hay Adrar</a>, <a href="renovation-ait-melloul-agadir.html" class="text-primary hover:underline">Ait Melloul</a>.',
        "area_ld": "Dakhla, Agadir",
    },
    "bensergao": {
        "slug": "renovation-bensergao-agadir",
        "title": "Entreprise de Rénovation à Bensergao, Agadir — DARNÉO",
        "description": "Entreprise de rénovation à Bensergao, Agadir. DARNÉO depuis 2015. Devis gratuit sous 48h. Rénovation fonctionnelle, zellige, tadelakt.",
        "breadcrumb": "Bensergao",
        "h1": "Rénovation Maison à Bensergao, Agadir — DARNÉO Clé en Main",
        "subtitle": "Devis gratuit sous 48h · Rénovation clé en main, zellige, tadelakt",
        "intro": """<strong>Bensergao</strong>, dans l'agglomération d'Agadir, compte de nombreuses maisons et villas. La <strong>rénovation</strong> à Bensergao est souvent menée en formule clé en main pour simplifier la vie des propriétaires. DARNÉO y intervient depuis 2015 : rénovation complète, mise aux normes, salles de bain et cuisines, zellige et tadelakt. Nous vous proposons un <a href="devis.html" class="text-primary hover:underline font-semibold">devis gratuit sous 48h</a> pour tout projet à Bensergao.""",
        "services_ul": """<li><strong>Rénovation complète</strong> — Prise en charge de maisons et villas à Bensergao : démolition, électricité, plomberie, sols, finitions. Idéal pour location ou revente.</li>
                <li><strong>Plomberie</strong> — Remplacement sanitaires, création salles d'eau. Solutions durables adaptées aux immeubles du quartier.</li>
                <li><strong>Électricité</strong> — Mise aux normes, tableaux, éclairage. Sécurité et conformité.</li>
                <li><strong>Carrelage & Zellige</strong> — Carrelage et zellige pour salles de bain et cuisines. Le tadelakt apporte une touche marocaine soignée à Bensergao.</li>
                <li><strong>Peinture & Enduits</strong> — Peinture intérieure, enduits, tadelakt. Rendu propre et durable.</li>
                <li><strong>Menuiserie</strong> — Placards, portes. Optimisation de l'espace dans les appartements.</li>""",
        "pourquoi_ul": """<li><strong>Expérience locale</strong> — Nous connaissons Bensergao et les maisons du secteur depuis 2015.</li>
                <li><strong>Artisans sélectionnés</strong> — Équipes qualifiées pour des chantiers soignés et budgétés.</li>
                <li><strong>Suivi WhatsApp</strong> — Suivi de chantier et réactivité au quotidien.</li>
                <li><strong>Garantie décennale</strong> — Assurance décennale sur nos travaux.</li>""",
        "realisations": """<strong>Appartement 80 m², Bensergao</strong> — Rénovation complète, zellige en salle d'eau. Budget indicatif : environ 80 000 DH.<br/>
                <strong>Villa 200 m², Bensergao</strong> — Rénovation clé en main : électricité, plomberie, deux salles de bain en tadelakt et zellige, peinture, menuiserie. Budget indicatif : environ 310 000 DH.""",
        "faq": [
            ("Quel est le délai pour rénover un appartement à Bensergao ?", "En moyenne 6 à 10 semaines pour un 80 m². Détail dans le <a href=\"devis.html\" class=\"text-primary hover:underline\">devis gratuit sous 48h</a>."),
            ("Comment obtenir un devis ?", "Formulaire en ligne ou WhatsApp. Devis gratuit sous 48h."),
            ("Travaillez-vous à Bensergao ?", "Oui. DARNÉO intervient à Bensergao, Ait Melloul, Dakhla et dans tout l'agglomération d'Agadir."),
            ("Quels artisans interviennent ?", "Plombiers, électriciens, carreleurs, peintres, menuisiers ; zellige et tadelakt pour finitions marocaines."),
        ],
        "faq_ld": """[{"@type":"Question","name":"Quel est le délai pour rénover un appartement à Bensergao ?","acceptedAnswer":{"@type":"Answer","text":"En moyenne 6 à 10 semaines pour 80 m². Détail dans le devis."}},{"@type":"Question","name":"Comment obtenir un devis ?","acceptedAnswer":{"@type":"Answer","text":"Formulaire ou WhatsApp. Devis gratuit sous 48h."}},{"@type":"Question","name":"Travaillez-vous à Bensergao ?","acceptedAnswer":{"@type":"Answer","text":"Oui. DARNÉO intervient à Bensergao et dans tout Agadir."}},{"@type":"Question","name":"Quels artisans interviennent ?","acceptedAnswer":{"@type":"Answer","text":"Plombiers, électriciens, carreleurs, peintres, menuisiers ; zellige et tadelakt."}}]""",
        "bottom_links": '<a href="services.html" class="text-primary hover:underline">Nos services de rénovation</a> · <a href="mre.html" class="text-primary hover:underline">rénovation à distance pour les MRE</a> · <a href="devis.html" class="text-primary hover:underline">devis gratuit sous 48h</a> · <a href="blog.html" class="text-primary hover:underline">conseils rénovation</a>. Aussi : <a href="renovation-ait-melloul-agadir.html" class="text-primary hover:underline">Ait Melloul</a>, <a href="renovation-dakhla-agadir.html" class="text-primary hover:underline">Dakhla</a>.',
        "area_ld": "Bensergao, Agadir",
    },
}

# Template commun (head jusqu'à breadcrumb inclus, puis header, puis main content placeholder, puis footer)
with open("renovation-tildi-agadir.html", "r", encoding="utf-8") as f:
    TILDI_FULL = f.read()

# Extraire les blocs du Tildi pour réutilisation
HEAD_END = "</head>"
NAV_START = "<!-- Navigation"
BREAD_START = "<!-- Breadcrumb -->"
HEADER_START = "<!-- Header (bandeau vert"
MAIN_START = "<!-- Contenu (carte blanche"
FOOTER_START = "<!-- Footer (design article"
SCRIPT_END = "</script>\n</body>\n</html>"

def build_faq_cards(faq_list):
    out = []
    for q, a in faq_list:
        out.append(f'''                <div class="p-6 bg-primary/5 dark:bg-primary/10 rounded-xl border border-primary/20">
                    <h3 class="font-semibold text-lg mb-2 text-text-main-light dark:text-text-main-dark">{q}</h3>
                    <p class="text-gray-700 dark:text-gray-300">{a}</p>
                </div>''')
    return "\n".join(out)

def build_page(qkey, data):
    # On construit la page en prenant le Tildi et en remplaçant les parties variables
    area = data["area_ld"]
    s = TILDI_FULL

    # Remplacements dans <head>
    s = re.sub(r"<title>.*?</title>", f"<title>{data['title']}</title>", s, count=1)
    s = re.sub(r'<meta name="description" content="[^"]*"/>', f'<meta name="description" content="{data["description"]}"/>', s, count=1)
    s = re.sub(r'<link rel="canonical" href="[^"]*"/>', f'<link rel="canonical" href="https://www.darneo.ma/{data["slug"]}.html"/>', s, count=1)
    s = re.sub(r'<meta name="geo\.placename" content="[^"]*"/>', f'<meta name="geo.placename" content="Agadir, {data["breadcrumb"]}"/>', s, count=1)
    s = re.sub(r'"name":"Tildi, Agadir"', f'"name":"{area}"', s)
    s = s.replace('"name":"Tildi, Agadir"', f'"name":"{area}"')  # au cas où 2 occurrences

    # Breadcrumb
    s = s.replace(">Tildi</span>", f">{data['breadcrumb']}</span>")

    # Header
    s = re.sub(r"<h1 class=\"font-display[^\"]*\">[^<]*</h1>", f"<h1 class=\"font-display text-4xl md:text-5xl lg:text-6xl font-bold text-white mb-6 leading-tight\">{data['h1']}</h1>", s, count=1)
    s = re.sub(r"<p class=\"text-white/90 text-sm\">Devis gratuit[^<]*</p>", f"<p class=\"text-white/90 text-sm\">{data['subtitle']}</p>", s, count=1)

    # Contenu article: intro
    s = re.sub(
        r"<p class=\"text-text-main-light dark:text-gray-300 leading-relaxed mb-6\">\s*La <strong>rénovation</strong>.*?</p>",
        f"<p class=\"text-text-main-light dark:text-gray-300 leading-relaxed mb-6\">\n                {data['intro']}\n            </p>",
        s,
        count=1,
        flags=re.DOTALL,
    )

    # Titre H2 services (garder le même pattern, remplacer "Tildi" par le quartier)
    quartier_name = data["breadcrumb"]
    s = re.sub(r"Nos services de rénovation à Tildi", f"Nos services de rénovation à {quartier_name}", s)
    # Contenu ul services: remplacer tout le bloc ul des services
    old_services = r"<ul class=\"space-y-4 text-text-main-light dark:text-gray-300 mb-8\">\s*<li><strong>Rénovation complète</strong> — Prise en charge de votre villa à Tildi.*?</ul>"
    new_services = f"<ul class=\"space-y-4 text-text-main-light dark:text-gray-300 mb-8\">\n                {data['services_ul']}\n            </ul>"
    s = re.sub(old_services, new_services, s, count=1, flags=re.DOTALL)

    # Pourquoi choisir
    s = re.sub(r"Pourquoi choisir DARNÉO à Tildi \?", f"Pourquoi choisir DARNÉO à {quartier_name} ?", s)
    old_pourquoi = r"<ul class=\"space-y-3 text-text-main-light dark:text-gray-300 mb-8\">\s*<li><strong>Expérience locale</strong> — Présents à Tildi.*?</ul>"
    new_pourquoi = f"<ul class=\"space-y-3 text-text-main-light dark:text-gray-300 mb-8\">\n                {data['pourquoi_ul']}\n            </ul>"
    s = re.sub(old_pourquoi, new_pourquoi, s, count=1, flags=re.DOTALL)

    # Réalisations
    s = re.sub(r"Nos réalisations près de Tildi", f"Nos réalisations près de {quartier_name}", s)
    old_real = r"<p class=\"text-text-main-light dark:text-gray-300 mb-4\">\s*<strong>Appartement 80 m², Tildi</strong>.*?</p>"
    new_real = f"<p class=\"text-text-main-light dark:text-gray-300 mb-4\">\n                {data['realisations']}\n            </p>"
    s = re.sub(old_real, new_real, s, count=1, flags=re.DOTALL)

    # Prix et budget
    s = re.sub(r"Prix et budget rénovation à Tildi, Agadir", f"Prix et budget rénovation à {quartier_name}, Agadir", s)

    # FAQ titre
    s = re.sub(r"FAQ — Rénovation à Tildi", f"FAQ — Rénovation à {quartier_name}", s)
    # FAQ cards: remplacer les 4 divs
    old_faq_block = r"<div class=\"mt-6 space-y-6 mb-10\">\s*<div class=\"p-6 bg-primary/5[^\"]*\"[^>]*>.*?Quels artisans interviennent \?.*?</div>\s*</div>"
    new_faq_block = "<div class=\"mt-6 space-y-6 mb-10\">\n" + build_faq_cards(data["faq"]) + "\n            </div>"
    s = re.sub(old_faq_block, new_faq_block, s, count=1, flags=re.DOTALL)

    # FAQ ld+json
    s = re.sub(r'\{"@context":"https://schema.org","@type":"FAQPage","mainEntity":\[.*?\]\}', '{"@context":"https://schema.org","@type":"FAQPage","mainEntity":' + data["faq_ld"] + "}", s, count=1, flags=re.DOTALL)

    # Bottom links
    s = re.sub(
        r"<a href=\"services\.html\"[^>]*>Nos services de rénovation</a> · <a href=\"mre\.html\"[^>]*>rénovation à distance pour les MRE</a> · <a href=\"devis\.html\"[^>]*>devis gratuit sous 48h</a> · <a href=\"blog\.html\"[^>]*>conseils rénovation</a>\.[^<]*</p>",
        f"<a href=\"services.html\" class=\"text-primary hover:underline\">Nos services de rénovation</a> · <a href=\"mre.html\" class=\"text-primary hover:underline\">rénovation à distance pour les MRE</a> · <a href=\"devis.html\" class=\"text-primary hover:underline\">devis gratuit sous 48h</a> · <a href=\"blog.html\" class=\"text-primary hover:underline\">conseils rénovation</a>. {data['bottom_links'].split('. ', 1)[1]}</p>",
        s,
        count=1,
    )
    # Fix: bottom_links contient déjà tout le paragraphe
    s = re.sub(
        r'<p class="text-sm text-text-main-light/70 dark:text-gray-500 mt-8">\s*<a href="services\.html"[^<]*</a> · <a href="mre\.html"[^<]*</a> · <a href="devis\.html"[^<]*</a> · <a href="blog\.html"[^<]*</a>\. Aussi : <a href="renovation-founty-agadir\.html"[^<]*</a>, <a href="renovation-talborjt-agadir\.html"[^<]*</a>\.\s*</p>',
        f'<p class="text-sm text-text-main-light/70 dark:text-gray-500 mt-8">\n                {data["bottom_links"]}\n            </p>',
        s,
        count=1,
    )

    return s

if __name__ == "__main__":
    for qkey, data in QUARTIERS.items():
        out = build_page(qkey, data)
        filename = data["slug"] + ".html"
        with open(filename, "w", encoding="utf-8") as f:
            f.write(out)
        print(f"Written {filename}")
