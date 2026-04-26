/* global window */
// DARNÉO — Galerie “Réalisations”
// 10 visuels : /assets/realisations-luxe/luxe-01.png → luxe-10.png
// copy des photos existantes + texte éditorial (fictif mais cohérent) — à remplacer par le contenu final.

const PROJECTS = [
  {
    id: 1,
    image: "/assets/realisations-luxe/luxe-01.png",
    alt: "Salon contemporain, baie vitrée et lumière naturelle — Agadir",
    titre: "Villa R+1 · Lisière d’Agadir",
    type: "Villa",
    categorie: "Villa",
    surface: "320 m²",
    duree: "4 mois",
    annee: "2024",
    prestations: ["Rénovation complète", "Éclairage cocon", "Finitions hautes"],
    temoignage: {
      texte:
        "Nous voulions un salon à la fois généreux et posé. Le volume respire, les finitions sont justes, et le chantier a été piloté sans surprise — même depuis l’étranger.",
      auteur: "M. A., propriétaire (MRE)",
    },
  },
  {
    id: 2,
    image: "/assets/realisations-luxe/luxe-02.png",
    alt: "Cuisine en L blanche et bois, crédence zellige — Agadir",
    titre: "Cuisine sur mesure · Haut Founty",
    type: "Cuisine",
    categorie: "Cuisine & SDB",
    surface: "19 m²",
    duree: "4 semaines",
    annee: "2025",
    prestations: ["Cuisine sur mesure", "Zellige", "Éclairage indirect"],
    temoignage: {
      texte:
        "Alignements impeccables, rangements vraiment pensés, et le zellige donne le cachet marocain sans crier. C’est le niveau qu’on attend d’un vrai haut de gamme.",
      auteur: "Mme K., Founty",
    },
  },
  {
    id: 3,
    image: "/assets/realisations-luxe/luxe-03.png",
    alt: "Salon avec panneau bois vertical et miroirs, ambiance hôtel particulier — Agadir",
    titre: "Appartement T4 · Anza (vue dégagée)",
    type: "Appartement",
    categorie: "Appartement",
    surface: "118 m²",
    duree: "10 semaines",
    annee: "2024",
    prestations: ["Boiseries & miroirs", "Finitions murales", "Coordination des corps d’état"],
    temoignage: {
      texte:
        "L’enjeu, c’était le rythme : moderniser sans aseptiser. Le bois, la lumière, les proportions : tout est devenu plus haut de gamme.",
      auteur: "M. S., Anza",
    },
  },
  {
    id: 4,
    image: "/assets/realisations-luxe/luxe-04.png",
    alt: "Salle de bain ardoise avec douche à l’italienne, Agadir",
    titre: "Salle d’eau hôtel particulier · Tanger / Agadir",
    type: "Salle de bain",
    categorie: "Cuisine & SDB",
    surface: "7 m²",
    duree: "3 semaines",
    annee: "2023",
    prestations: ["Douche à l’italienne", "Pierre/ardoise", "Mise en œuvre premium"],
    temoignage: {
      texte:
        "Peu de m², beaucoup d’exigence. Étanchéité, joints, robinetterie : on sent l’expertise dès l’usage.",
      auteur: "M. H., investisseur MRE",
    },
  },
  {
    id: 5,
    image: "/assets/realisations-luxe/luxe-05.png",
    alt: "Salon TV et bibliothèque miroir, laine et bois chauds — Agadir",
    titre: "Villa familiale · Agadir (partie jour)",
    type: "Villa",
    categorie: "Villa",
    surface: "380 m²",
    duree: "5 mois",
    annee: "2022",
    prestations: ["Boiseries TV", "Habillages miroir", "Éclairage scénographique"],
    temoignage: {
      texte:
        "L’esprit ‘salon d’hôtel’ : confort, silence visuel, et le détail qui tient. Une pièce devenue vraiment signature.",
      auteur: "Mme B., Agadir",
    },
  },
  {
    id: 6,
    image: "/assets/realisations-luxe/luxe-06.png",
    alt: "Salon avec mur bibliothèque et fauteuils, tons chauds — Agadir",
    titre: "Duplex · Bay View (bibliothèque intégrée)",
    type: "Appartement",
    categorie: "Appartement",
    surface: "145 m²",
    duree: "3 mois",
    annee: "2025",
    prestations: ["Bibliothèque sur mesure", "Éclairage d’ambiance", "Peinture & sols"],
    temoignage: {
      texte:
        "J’étais à l’étranger : le chantier a été documenté, les choix cadrés, et le rendu final vaut l’attente.",
      auteur: "Client MRE, Lyon",
    },
  },
  {
    id: 7,
    image: "/assets/realisations-luxe/luxe-07.png",
    alt: "Cuisine linéaire premium, éclairage d’appoint et prises intégrées — Agadir",
    titre: "Cuisine I-line · Founty (lotissement)",
    type: "Cuisine",
    categorie: "Cuisine & SDB",
    surface: "16 m²",
    duree: "5 semaines",
    annee: "2023",
    prestations: ["Plan de travail", "Cuisine équipée", "Raccordement appareillé"],
    temoignage: {
      texte:
        "La cuisine est propre, lisible, luxueuse sans en faire trop. C’est le genre de rendu qu’on montre sans hésiter.",
      auteur: "M. E., Founty",
    },
  },
  {
    id: 8,
    image: "/assets/realisations-luxe/luxe-08.png",
    alt: "Salon moderne, gris anthracite et murs texturés — Agadir",
    titre: "Pied-à-terre · Marina (mise en valeur d’un bien)",
    type: "Appartement",
    categorie: "Appartement",
    surface: "92 m²",
    duree: "8 semaines",
    annee: "2024",
    prestations: ["Finitions murs", "Définition d’atmosphère", "Optimisation d’image"],
    temoignage: {
      texte:
        "Objectif investisseur : rehausser l’intention du bien. Le choix des matières a rendu l’espace beaucoup plus haut de gamme au premier regard.",
      auteur: "Investisseur, MRE (Benelux)",
    },
  },
  {
    id: 9,
    image: "/assets/realisations-luxe/luxe-09.png",
    alt: "Rooftop terrasse, pergola, vue mer, mobilier d’extérieur — côte",
    titre: "Showroom d’inspiration · Littoral (usage pro)",
    type: "Local pro",
    categorie: "Local pro",
    surface: "85 m²",
    duree: "2 mois",
    annee: "2023",
    prestations: ["Espace d’exposition", "Eclairage extérieur", "Finitions météo & drainage"],
    temoignage: {
      texte:
        "Un espace conçu pour rassurer : beau, rigoureux, prêt à recevoir. C’est le bon niveau pour notre cible premium.",
      auteur: "Dirigeant, partenaire local",
    },
  },
  {
    id: 10,
    image: "/assets/realisations-luxe/luxe-10.png",
    alt: "Salle de bain mosaïque et baignoire îlot, tons gris-bleu et or — style riad",
    titre: "Riad revisité · Talborjt (prestige)",
    type: "Riad",
    categorie: "Riad",
    surface: "210 m²",
    duree: "4 mois",
    annee: "2022",
    prestations: ["Mosaïque & zellige", "Salle d’eau hôtel", "Détails robinetterie haut de gamme"],
    temoignage: {
      texte:
        "Entre héritage et contemporain, le rendu est noble. C’est le genre de lieu où l’on sent la maîtrise, pas le bling.",
      auteur: "Mme I., collectionneuse d’art (Paris)",
    },
  },
];

// Compat: si `categorie` n’est pas fourni, on retombe sur `type`
PROJECTS.forEach(p => {
  if (!p.categorie) p.categorie = p.type;
});

// Export (site statique, sans bundler)
window.PROJECTS = PROJECTS;
if (typeof module !== "undefined" && module.exports) {
  module.exports = { PROJECTS };
}

