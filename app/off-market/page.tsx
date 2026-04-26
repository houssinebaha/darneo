import type { Metadata } from "next";
import OffMarketLanding from "./_components/OffMarketLanding";

export const metadata: Metadata = {
  metadataBase: new URL("https://www.darneo.ma"),
  title: "Immobilier Off‑Market à Agadir | Darneo",
  description:
    "Accédez à une sélection immobilière off‑market à Agadir. Aucun bien n’est affiché publiquement : accès réservé aux clients qualifiés (acheteurs et vendeurs).",
  alternates: { canonical: "/off-market" },
  robots: { index: true, follow: true },
  keywords: [
    "immobilier off-market Agadir",
    "biens non publics Agadir",
    "vente confidentielle Agadir",
    "acquéreur qualifié",
    "conciergerie immobilière",
    "Darneo",
  ],
  openGraph: {
    type: "website",
    title: "Accédez à l’immobilier off‑market à Agadir",
    description:
      "Des biens non publics, réservés à une clientèle qualifiée. Darneo — confidentialité totale, sélection rigoureuse, accompagnement premium.",
    url: "/off-market",
    siteName: "Darneo",
    locale: "fr_MA",
  },
  twitter: {
    card: "summary_large_image",
    title: "Accédez à l’immobilier off‑market à Agadir",
    description:
      "Des biens exclusifs, réservés à une clientèle qualifiée. Aucun listing public.",
  },
};

export default function OffMarketPage() {
  return <OffMarketLanding />;
}

