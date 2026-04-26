/**
 * Schéma JSON-LD global DARNÉO (HomeAndConstructionBusiness).
 * Référence unique pour scripts Node ou copier-coller dans le <head> des pages HTML.
 * Ne pas dupliquer plusieurs fois le même @id sur une même page.
 */
"use strict";

const localBusinessJsonLd = {
  "@context": "https://schema.org",
  "@type": "HomeAndConstructionBusiness",
  "@id": "https://www.darneo.ma/#business",
  name: "DARNÉO",
  alternateName: "Darneo Rénovation Agadir",
  url: "https://www.darneo.ma",
  logo: "https://www.darneo.ma/logo.png",
  image: "https://www.darneo.ma/assets/hero-visual-new.png",
  description:
    "Entreprise de rénovation clé en main à Agadir depuis 2015. Appartements, villas, cuisines, salles de bain. Zellige, tadelakt, finitions haut de gamme.",
  foundingDate: "2015",
  telephone: "+212642599470",
  email: "contact@darneo.ma",
  address: {
    "@type": "PostalAddress",
    streetAddress: "I603 Avenue El Aaz, Tilila",
    addressLocality: "Agadir",
    addressRegion: "Souss-Massa",
    postalCode: "80000",
    addressCountry: "MA",
  },
  geo: {
    "@type": "GeoCoordinates",
    latitude: 30.4278,
    longitude: -9.5981,
  },
  openingHoursSpecification: [
    {
      "@type": "OpeningHoursSpecification",
      dayOfWeek: ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
      opens: "09:00",
      closes: "18:00",
    },
  ],
  areaServed: [
    { "@type": "City", name: "Agadir" },
    { "@type": "City", name: "Inzegane" },
    { "@type": "City", name: "Ait Melloul" },
    { "@type": "City", name: "Dcheira" },
    { "@type": "City", name: "Taroudant" },
    { "@type": "City", name: "Tiznit" },
  ],
  hasOfferCatalog: {
    "@type": "OfferCatalog",
    name: "Services de rénovation",
    itemListElement: [
      { "@type": "Offer", itemOffered: { "@type": "Service", name: "Rénovation intérieure appartement" } },
      { "@type": "Offer", itemOffered: { "@type": "Service", name: "Rénovation villa clé en main" } },
      { "@type": "Offer", itemOffered: { "@type": "Service", name: "Rénovation cuisine sur mesure" } },
      { "@type": "Offer", itemOffered: { "@type": "Service", name: "Rénovation salle de bain" } },
      { "@type": "Offer", itemOffered: { "@type": "Service", name: "Pose zellige et tadelakt" } },
      { "@type": "Offer", itemOffered: { "@type": "Service", name: "Coordination chantier clé en main" } },
    ],
  },
  aggregateRating: {
    "@type": "AggregateRating",
    ratingValue: "4.9",
    reviewCount: "63",
    bestRating: "5",
  },
  sameAs: ["https://share.google/UPbd75kRyFejwV4AM"],
};

module.exports = { localBusinessJsonLd };
