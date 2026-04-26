/* eslint-disable @next/next/no-img-element */
"use client";

import React, { useEffect, useId, useMemo, useRef, useState } from "react";
import { AnimatePresence, motion, useReducedMotion } from "framer-motion";

type Role = "buyer" | "seller" | null;

type BuyerFormState = {
  fullName: string;
  phone: string;
  email: string;
  budgetRange: string;
  propertyType: string;
  location: string;
  message: string;
};

type SellerFormState = {
  fullName: string;
  phone: string;
  email: string;
  propertyType: string;
  location: string;
  desiredPrice: string;
  photos: File[];
  message: string;
};

function cx(...classes: Array<string | false | null | undefined>) {
  return classes.filter(Boolean).join(" ");
}

function formatFileSize(bytes: number) {
  const units = ["B", "KB", "MB", "GB"];
  let size = bytes;
  let idx = 0;
  while (size >= 1024 && idx < units.length - 1) {
    size /= 1024;
    idx += 1;
  }
  return `${size.toFixed(idx === 0 ? 0 : 1)} ${units[idx]}`;
}

function scrollToId(id: string, behavior: ScrollBehavior) {
  const el = document.getElementById(id);
  if (!el) return;
  // offset for fixed nav
  const y = el.getBoundingClientRect().top + window.scrollY - 96;
  window.scrollTo({ top: y, behavior });
}

function UnderlineField({
  label,
  children,
}: {
  label: string;
  children: React.ReactNode;
}) {
  return (
    <div className="space-y-4">
      <label className="font-['Cormorant_Garamond'] text-[10px] uppercase tracking-widest text-[#4d4540]">
        {label}
      </label>
      {children}
    </div>
  );
}

function InputBase(
  props: React.InputHTMLAttributes<HTMLInputElement> & { invalid?: boolean }
) {
  const { invalid, className, ...rest } = props;
  return (
    <input
      {...rest}
      className={cx(
        "w-full bg-transparent border-0 border-b border-[#d0c4be] focus:ring-0 transition-all py-4",
        "placeholder:text-[#7f7570]/40",
        invalid ? "border-red-400 focus:border-red-500" : "focus:border-[#775a19]",
        className
      )}
    />
  );
}

function SelectBase(
  props: React.SelectHTMLAttributes<HTMLSelectElement> & { invalid?: boolean }
) {
  const { invalid, className, ...rest } = props;
  return (
    <select
      {...rest}
      className={cx(
        "w-full bg-transparent border-0 border-b border-[#d0c4be] focus:ring-0 transition-all py-4",
        invalid ? "border-red-400 focus:border-red-500" : "focus:border-[#775a19]",
        className
      )}
    >
      {props.children}
    </select>
  );
}

function TextAreaBase(
  props: React.TextareaHTMLAttributes<HTMLTextAreaElement> & { invalid?: boolean }
) {
  const { invalid, className, ...rest } = props;
  return (
    <textarea
      {...rest}
      className={cx(
        "w-full bg-transparent border-0 border-b border-[#d0c4be] focus:ring-0 transition-all py-4",
        "placeholder:text-[#7f7570]/40",
        invalid ? "border-red-400 focus:border-red-500" : "focus:border-[#775a19]",
        className
      )}
    />
  );
}

function DropZone({
  label,
  accept,
  files,
  onFiles,
  maxFiles = 12,
}: {
  label: string;
  accept?: string;
  files: File[];
  onFiles: (files: File[]) => void;
  maxFiles?: number;
}) {
  const inputId = useId();
  const inputRef = useRef<HTMLInputElement | null>(null);
  const [drag, setDrag] = useState(false);

  const summary = useMemo(() => {
    if (!files.length) return "Glissez-déposez ici, ou cliquez pour sélectionner";
    if (files.length === 1) return `${files[0].name} · ${formatFileSize(files[0].size)}`;
    const total = files.reduce((acc, f) => acc + (f?.size ?? 0), 0);
    return `${files.length} fichiers · ${formatFileSize(total)}`;
  }, [files]);

  function addFiles(next: File[]) {
    const merged = [...files, ...next].slice(0, Math.max(1, maxFiles));
    onFiles(merged);
  }

  return (
    <div className="space-y-4">
      <label htmlFor={inputId} className="font-['Cormorant_Garamond'] text-[10px] uppercase tracking-widest text-[#4d4540]">
        {label}
      </label>

      <button
        type="button"
        onClick={() => inputRef.current?.click()}
        onDragEnter={(e) => {
          e.preventDefault();
          e.stopPropagation();
          setDrag(true);
        }}
        onDragOver={(e) => {
          e.preventDefault();
          e.stopPropagation();
          setDrag(true);
        }}
        onDragLeave={(e) => {
          e.preventDefault();
          e.stopPropagation();
          setDrag(false);
        }}
        onDrop={(e) => {
          e.preventDefault();
          e.stopPropagation();
          setDrag(false);
          const dropped = Array.from(e.dataTransfer.files || []).filter(Boolean);
          if (dropped.length) addFiles(dropped);
        }}
        className={cx(
          "w-full rounded-2xl border px-5 py-5 text-left transition-all",
          "border-[#d0c4be] bg-transparent hover:border-[#775a19]",
          drag && "border-[#775a19] bg-[#C5A059]/5"
        )}
      >
        <div className="flex items-start justify-between gap-4">
          <div className="min-w-0">
            <p className="text-sm font-semibold text-[#1d1b16]">Déposer des photos</p>
            <p className="mt-1 truncate text-sm text-[#4d4540]">{summary}</p>
          </div>
          <div className="shrink-0 border border-black/10 bg-black/[0.02] px-3 py-2 text-[10px] tracking-widest uppercase font-semibold">
            Sélectionner
          </div>
        </div>
      </button>

      <input
        id={inputId}
        ref={inputRef}
        type="file"
        accept={accept}
        multiple
        className="hidden"
        onChange={(e) => {
          const picked = Array.from(e.target.files || []).filter(Boolean);
          if (picked.length) addFiles(picked);
        }}
      />

      {files.length ? (
        <div className="space-y-2">
          {files.map((f) => (
            <div
              key={`${f.name}-${f.size}-${f.lastModified}`}
              className="flex items-center justify-between rounded-xl border border-black/10 bg-black/[0.02] px-3 py-2"
            >
              <div className="min-w-0">
                <p className="truncate text-sm text-[#1d1b16]">{f.name}</p>
                <p className="text-xs text-[#4d4540]">{formatFileSize(f.size)}</p>
              </div>
              <button
                type="button"
                className="ml-3 text-[10px] tracking-widest uppercase font-semibold text-[#775a19] hover:text-black"
                onClick={() => onFiles(files.filter((x) => x !== f))}
              >
                Retirer
              </button>
            </div>
          ))}
        </div>
      ) : null}
    </div>
  );
}

export default function OffMarketLanding() {
  const reduceMotion = useReducedMotion();
  const [role, setRole] = useState<Role>(null);
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [submitted, setSubmitted] = useState<null | { kind: "buyer" | "seller" }>(null);

  const [buyer, setBuyer] = useState<BuyerFormState>({
    fullName: "",
    phone: "",
    email: "",
    budgetRange: "500.000 MAD - 1.000.000 MAD",
    propertyType: "",
    location: "",
    message: "",
  });

  const [seller, setSeller] = useState<SellerFormState>({
    fullName: "",
    phone: "",
    email: "",
    propertyType: "",
    location: "",
    desiredPrice: "",
    photos: [],
    message: "",
  });

  const [touched, setTouched] = useState<Record<string, boolean>>({});

  useEffect(() => {
    // Always start at top for a landing page
    window.scrollTo({ top: 0, left: 0, behavior: "auto" });
  }, []);

  function openFlow(nextRole: Exclude<Role, null>) {
    setRole(nextRole);
    setSubmitted(null);
    window.setTimeout(() => {
      scrollToId("inquiry", reduceMotion ? "auto" : "smooth");
    }, 0);
  }

  function markTouched(keys: string[]) {
    setTouched((t) => {
      const next = { ...t };
      for (const k of keys) next[k] = true;
      return next;
    });
  }

  const buyerErrors = useMemo(() => {
    const e: Record<string, string> = {};
    if (!buyer.fullName.trim()) e.buyer_fullName = "Nom requis";
    if (!buyer.phone.trim()) e.buyer_phone = "Téléphone requis";
    if (!buyer.email.trim() || !buyer.email.includes("@")) e.buyer_email = "Email requis";
    if (!buyer.propertyType.trim()) e.buyer_propertyType = "Type requis";
    if (!buyer.location.trim()) e.buyer_location = "Localisation requise";
    return e;
  }, [buyer]);

  const sellerErrors = useMemo(() => {
    const e: Record<string, string> = {};
    if (!seller.fullName.trim()) e.seller_fullName = "Nom requis";
    if (!seller.phone.trim()) e.seller_phone = "Téléphone requis";
    if (!seller.email.trim() || !seller.email.includes("@")) e.seller_email = "Email requis";
    if (!seller.propertyType.trim()) e.seller_propertyType = "Type requis";
    if (!seller.location.trim()) e.seller_location = "Localisation requise";
    if (!seller.desiredPrice.trim()) e.seller_desiredPrice = "Prix souhaité requis";
    return e;
  }, [seller]);

  async function submit(kind: "buyer" | "seller") {
    setSubmitted(null);
    if (kind === "buyer") {
      markTouched([
        "buyer_fullName",
        "buyer_phone",
        "buyer_email",
        "buyer_propertyType",
        "buyer_location",
      ]);
      if (Object.keys(buyerErrors).length) return;
    } else {
      markTouched([
        "seller_fullName",
        "seller_phone",
        "seller_email",
        "seller_propertyType",
        "seller_location",
        "seller_desiredPrice",
      ]);
      if (Object.keys(sellerErrors).length) return;
    }

    setIsSubmitting(true);
    await new Promise((r) => setTimeout(r, 900));
    setIsSubmitting(false);
    setSubmitted({ kind });
  }

  const contentAnim = useMemo(
    () => ({
      initial: { opacity: 0, y: reduceMotion ? 0 : 10 },
      animate: { opacity: 1, y: 0 },
      exit: { opacity: 0, y: reduceMotion ? 0 : 10 },
      transition: { duration: reduceMotion ? 0 : 0.35, ease: [0.22, 1, 0.36, 1] as const },
    }),
    [reduceMotion]
  );

  return (
    <main className="bg-[#fff9ef] text-[#1d1b16] overflow-x-hidden">
      {/* TopNavBar */}
      <nav className="fixed top-0 z-50 w-full border-b border-[#1F1A17]/10 bg-white/5 backdrop-blur-xl">
        <div className="mx-auto flex w-full max-w-[1440px] items-center justify-between px-6 py-6 md:px-12 md:py-8">
          <a href="/" className="flex items-center gap-3" aria-label="Darneo">
            <img
              src="/assets/darneo-logo-transparent-trim.png"
              alt="Darneo Real Estate"
              className="h-9 w-auto md:h-11"
              loading="eager"
              decoding="async"
            />
            <span className="sr-only">Darneo</span>
          </a>

          <div className="hidden md:flex space-x-12 font-['Cormorant_Garamond'] tracking-[0.2em] uppercase text-[11px] font-light">
            {[
              { id: "concept", label: "Concept" },
              { id: "choice", label: "Private Listings" },
              { id: "trust", label: "Confidentiality" },
              { id: "inquiry", label: "Inquiry" },
            ].map((l) => (
              <button
                key={l.id}
                type="button"
                onClick={() => scrollToId(l.id, reduceMotion ? "auto" : "smooth")}
                className={cx(
                  "opacity-60 hover:text-[#C5A059] transition-all duration-500 ease-in-out",
                  l.id === "choice" && "text-[#C5A059] opacity-100 border-b border-[#C5A059] pb-1"
                )}
              >
                {l.label}
              </button>
            ))}
          </div>

          <button
            type="button"
            onClick={() => openFlow("buyer")}
            className="bg-black text-white px-6 py-3 md:px-10 md:py-4 text-[10px] tracking-widest uppercase font-semibold hover:bg-[#775a19] transition-all active:scale-95"
          >
            Access Portal
          </button>
        </div>
      </nav>

      {/* Hero Section */}
      <section className="relative h-screen w-full flex items-center justify-center overflow-hidden">
        <div className="absolute inset-0 z-0">
          <img
            className="w-full h-full object-cover"
            alt="Villa de luxe moderne à Agadir, piscine à débordement au coucher du soleil"
            src="https://lh3.googleusercontent.com/aida-public/AB6AXuDiI-7jXvTUXgguBAcexV65FUzcSnIUp2f5fYJtWUYwbqx026JiEGOSYc5kG5U9KtNG4sSwOt80-FkiyUpUm4aJJNzSlCykm0sCc3APw8QHHH2GxdzuVAS8T5w6BkyYfnBT1gJfPtPnnOmv2PNBz9FLYHuyeW7vYpSnwZsstIVcdWpxwzV4lSR_p6oyHavhH6MOwV1u-mV5b30TT5MMtYLP_7u2_1p4obKOQCuEZx3JL_Y0OZ3LMsthdDuxxYZSkn0fVtmcmTYE_cvA"
          />
          <div className="absolute inset-0 bg-gradient-to-b from-black/60 via-black/30 to-black/80" />
        </div>

        <div className="relative z-10 text-center px-6 max-w-5xl">
          <h1 className="font-['Cormorant_Garamond'] text-4xl md:text-6xl text-white mb-8 tracking-tight leading-tight">
            Accédez à l’immobilier <br />{" "}
            <span className="italic font-light opacity-90">off-market</span> à Agadir
          </h1>
          <p className="font-['Cormorant_Garamond'] text-white/80 mb-12 max-w-2xl mx-auto tracking-wide font-light">
            Des biens exclusifs, réservés à une clientèle qualifiée. Découvrez une sélection invisible
            sur le marché public.
          </p>
          <div className="flex flex-col md:flex-row items-center justify-center gap-6">
            <button
              type="button"
              onClick={() => openFlow("buyer")}
              className="bg-[#C5A059] text-white px-12 py-5 tracking-widest uppercase text-[10px] font-bold hover:bg-[#B48F48] transition-all"
            >
              Accéder à l’espace privé
            </button>
            <button
              type="button"
              onClick={() => scrollToId("concept", reduceMotion ? "auto" : "smooth")}
              className="border border-white/30 text-white px-12 py-5 tracking-widest uppercase text-[10px] font-bold hover:bg-white/10 transition-all backdrop-blur-sm"
            >
              Découvrir le concept
            </button>
          </div>
        </div>
      </section>

      {/* Concept Section */}
      <section
        id="concept"
        className="py-[120px] md:py-[160px] px-6 md:px-12 max-w-[1440px] mx-auto scroll-mt-32"
      >
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-12">
          {[
            {
              icon: "visibility_off",
              title: "Biens non publics",
              desc: "Accédez à des propriétés dont la vente est confidentielle, évitant l'exposition publique pour préserver la valeur.",
            },
            {
              icon: "verified",
              title: "Sélection exclusive",
              desc: "Chaque villa et appartement est rigoureusement audité pour répondre aux standards du luxe international.",
            },
            {
              icon: "person_pin",
              title: "Accompagnement",
              desc: "Un concierge immobilier dédié suit chaque étape de votre acquisition, de la recherche à la signature finale.",
            },
            {
              icon: "lock",
              title: "Confidentialité",
              desc: "Vos données et vos intentions d'achat sont protégées par un accord de confidentialité strict (NDA).",
            },
          ].map((item) => (
            <div
              key={item.title}
              className="space-y-6 group text-center rounded-3xl border border-[#775a19]/25 bg-white/40 p-8"
            >
              <div className="w-12 h-12 flex items-center justify-center mb-10 mx-auto">
                <span className="material-symbols-outlined text-[#775a19] text-4xl">
                  {item.icon}
                </span>
              </div>
              <h3 className="font-['Cormorant_Garamond'] text-xl uppercase tracking-widest">
                {item.title}
              </h3>
              <p className="text-[#4d4540] font-light leading-relaxed">{item.desc}</p>
            </div>
          ))}
        </div>
      </section>

      {/* How it works */}
      <section
        id="how"
        className="pb-[120px] md:pb-[160px] px-6 md:px-12 max-w-[1440px] mx-auto scroll-mt-32"
      >
        <div className="text-center mb-16 md:mb-20">
          <p className="font-['Cormorant_Garamond'] text-[#775a19] tracking-[0.32em] uppercase text-[10px] md:text-xs">
            Comment ça marche
          </p>
          <h2 className="mt-6 font-['Cormorant_Garamond'] text-3xl md:text-4xl tracking-tight">
            Un accès privé. Un process clair. Zéro bruit.
          </h2>
          <div className="mt-8 w-24 h-px bg-[#775a19] mx-auto" />
          <p className="mt-8 max-w-3xl mx-auto text-[#4d4540] font-light leading-relaxed">
            Notre off-market n’est pas un “catalogue”. C’est une mise en relation confidentielle, basée sur
            des critères, une vérification, et une exécution soignée - pour protéger la valeur du bien et le
            temps des parties.
          </p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-8 lg:gap-12">
          {[
            {
              icon: "tune",
              title: "Cadrage",
              desc: "Nous définissons vos critères (budget, zones, délais) et le niveau de confidentialité souhaité.",
            },
            {
              icon: "verified_user",
              title: "Qualification",
              desc: "Nous filtrons. Profil sérieux, capacité et intentions claires - pour éviter les visites inutiles.",
            },
            {
              icon: "handshake",
              title: "Mise en relation",
              desc: "Les dossiers sont partagés uniquement au bon moment, aux bonnes personnes, avec un interlocuteur dédié.",
            },
          ].map((step) => (
            <div
              key={step.title}
              className="rounded-3xl border border-black/10 bg-white/70 p-8 md:p-10 text-center"
            >
              <div className="mx-auto mb-8 h-14 w-14 rounded-2xl border border-[#775a19]/20 bg-[#C5A059]/5 flex items-center justify-center">
                <span className="material-symbols-outlined text-[#775a19] text-3xl">
                  {step.icon}
                </span>
              </div>
              <h3 className="font-['Cormorant_Garamond'] text-xl uppercase tracking-widest">{step.title}</h3>
              <p className="mt-4 text-[#4d4540] font-light leading-relaxed">{step.desc}</p>
            </div>
          ))}
        </div>

        <div className="mt-14 flex justify-center">
          <button
            type="button"
            onClick={() => scrollToId("inquiry", reduceMotion ? "auto" : "smooth")}
            className="bg-black text-white px-10 py-5 md:px-14 uppercase text-[10px] tracking-[0.3em] font-bold hover:bg-[#775a19] transition-all active:scale-95"
          >
            Demander l’accès
          </button>
        </div>
      </section>

      {/* Split Choice Section */}
      <section id="choice" className="bg-[#dfd9d1] py-24 scroll-mt-32">
        <div className="max-w-[1440px] mx-auto px-6 md:px-12 grid grid-cols-1 md:grid-cols-2 gap-12">
          <button
            type="button"
            onClick={() => openFlow("buyer")}
            className="relative group cursor-pointer bg-white p-10 md:p-16 border border-black/5 hover:border-[#775a19] transition-all duration-700 text-left"
          >
            <div className="absolute inset-0 opacity-0 group-hover:opacity-10 pointer-events-none transition-opacity duration-700">
              <img
                className="w-full h-full object-cover"
                alt="Penthouse de luxe à Agadir, grandes baies vitrées"
                src="https://lh3.googleusercontent.com/aida-public/AB6AXuD5TZdnRXUj5V4OKaZljmmuVMjfVpXRQ4ThxgW-B8lr5j6uQZUZHR4s8p-ZmRn1xcWdBdp7t5TG7AW9pSuw3HOYTgMjnCE87zBABH7O6dKDw2C7iD1Vlu4jxPNpxC7i-4AKBaIcLPrcII5R3Ol-kS93AQ0LcJ7r36f0maEwOwVHpyHOOVHupmU5za18mAX00EnRzBj7UR2ZRwYN-51nSxuady_hj1Rxz59LdqCS7mR-_EygozSFf17zNnOzByDI9LZjUet2rIEHFxCg"
              />
            </div>
            <div className="relative z-10 text-center">
              <span className="font-['Cormorant_Garamond'] text-[#775a19] tracking-[0.3em] uppercase mb-6 block text-xs">
                Investissement
              </span>
              <h2 className="font-['Cormorant_Garamond'] text-4xl mb-8">Je suis Acheteur</h2>
              <p className="mb-12 text-[#4d4540] font-light max-w-sm mx-auto">
                Recherchez parmi notre collection privée et recevez des alertes sur les nouveaux biens
                off-market.
              </p>
              <span className="inline-flex items-center justify-center border border-black px-12 py-4 uppercase text-[10px] tracking-widest font-bold hover:bg-black hover:text-white transition-all">
                Explorer le catalogue
              </span>
            </div>
          </button>

          <button
            type="button"
            onClick={() => openFlow("seller")}
            className="relative group cursor-pointer bg-white p-10 md:p-16 border border-black/5 hover:border-[#775a19] transition-all duration-700 text-left"
          >
            <div className="absolute inset-0 opacity-0 group-hover:opacity-10 pointer-events-none transition-opacity duration-700">
              <img
                className="w-full h-full object-cover"
                alt="Villa minimaliste blanche, architecture géométrique, piscine"
                src="https://lh3.googleusercontent.com/aida-public/AB6AXuDhtHsJK5R6YDrTaqe6j1zqlkSXbCMoFPyBpfg2B_MyLxFI6_WNB0fD-evDYpQ5DigxaFpsE3qnm5Ca5fXERUiqvibbd9HPN1y24TtVQHf6IBdjnbE-V1GbY-Aw6wu6zMrovZSbVziz41pf6qbnwXdzjalfy2sMfgDsxIxkq2ocsZQcLf2H1ENsC7v7KOSHaJy-xlU_LaoaYw_nzBnlsq802JTndNCvQkrLEcZUmA9pkQszPDLG22aSJQri-6hiRw8TA1VhTSQR1baI"
              />
            </div>
            <div className="relative z-10 text-center">
              <span className="font-['Cormorant_Garamond'] text-[#775a19] tracking-[0.3em] uppercase mb-6 block text-xs">
                Patrimoine
              </span>
              <h2 className="font-['Cormorant_Garamond'] text-4xl mb-8">Je suis Vendeur</h2>
              <p className="mb-12 text-[#4d4540] font-light max-w-sm mx-auto">
                Confiez-nous votre bien pour une transaction discrète auprès d&apos;un réseau
                d&apos;acheteurs qualifiés.
              </p>
              <span className="inline-flex items-center justify-center border border-black px-12 py-4 uppercase text-[10px] tracking-widest font-bold hover:bg-black hover:text-white transition-all">
                Vendre mon bien
              </span>
            </div>
          </button>
        </div>
      </section>

      {/* Form Section (interactive) */}
      <section
        id="inquiry"
        className="py-[120px] md:py-[160px] px-6 md:px-12 max-w-[1000px] mx-auto scroll-mt-32"
      >
        <div className="text-center mb-20 md:mb-24">
          <h2 className="font-['Cormorant_Garamond'] text-4xl mb-6 uppercase tracking-tight">
            Candidature à l&apos;Espace Privé
          </h2>
          <div className="w-24 h-px bg-[#775a19] mx-auto" />
        </div>

        <div className="mb-10 flex flex-col items-center justify-center gap-4 sm:flex-row">
          <button
            type="button"
            onClick={() => openFlow("buyer")}
            className={cx(
              "px-8 py-4 uppercase text-[10px] tracking-widest font-bold transition-all border",
              role === "buyer"
                ? "bg-black text-white border-black"
                : "bg-transparent text-black border-black/30 hover:border-black"
            )}
          >
            Je suis acheteur
          </button>
          <button
            type="button"
            onClick={() => openFlow("seller")}
            className={cx(
              "px-8 py-4 uppercase text-[10px] tracking-widest font-bold transition-all border",
              role === "seller"
                ? "bg-black text-white border-black"
                : "bg-transparent text-black border-black/30 hover:border-black"
            )}
          >
            Je suis vendeur
          </button>
        </div>

        <AnimatePresence mode="wait">
          {role ? (
            <motion.form
              key={role}
              {...contentAnim}
              className="space-y-16"
              onSubmit={(e) => {
                e.preventDefault();
                submit(role);
              }}
            >
              <div className="grid grid-cols-1 md:grid-cols-2 gap-12">
                {role === "buyer" ? (
                  <>
                    <UnderlineField label="Nom Complet">
                      <InputBase
                        placeholder="JEAN DUPONT"
                        value={buyer.fullName}
                        onChange={(e) => setBuyer((s) => ({ ...s, fullName: e.target.value }))}
                        onBlur={() => setTouched((t) => ({ ...t, buyer_fullName: true }))}
                        disabled={isSubmitting}
                        invalid={!!buyerErrors.buyer_fullName && !!touched.buyer_fullName}
                        autoComplete="name"
                      />
                    </UnderlineField>
                    <UnderlineField label="Téléphone">
                      <InputBase
                        placeholder="+212 6 00 00 00 00"
                        value={buyer.phone}
                        onChange={(e) => setBuyer((s) => ({ ...s, phone: e.target.value }))}
                        onBlur={() => setTouched((t) => ({ ...t, buyer_phone: true }))}
                        disabled={isSubmitting}
                        invalid={!!buyerErrors.buyer_phone && !!touched.buyer_phone}
                        autoComplete="tel"
                      />
                    </UnderlineField>
                    <UnderlineField label="Email">
                      <InputBase
                        placeholder="CONTACT@PREMIUM.COM"
                        type="email"
                        value={buyer.email}
                        onChange={(e) => setBuyer((s) => ({ ...s, email: e.target.value }))}
                        onBlur={() => setTouched((t) => ({ ...t, buyer_email: true }))}
                        disabled={isSubmitting}
                        invalid={!!buyerErrors.buyer_email && !!touched.buyer_email}
                        autoComplete="email"
                      />
                    </UnderlineField>
                    <UnderlineField label="Budget Estimé">
                      <SelectBase
                        value={buyer.budgetRange}
                        onChange={(e) => setBuyer((s) => ({ ...s, budgetRange: e.target.value }))}
                        disabled={isSubmitting}
                      >
                        <option>500.000 MAD - 1.000.000 MAD</option>
                        <option>1.000.000 MAD - 2.000.000 MAD</option>
                        <option>2.000.000 MAD - 5.000.000 MAD</option>
                        <option>5.000.000 MAD +</option>
                      </SelectBase>
                    </UnderlineField>
                    <UnderlineField label="Type de bien">
                      <InputBase
                        placeholder="Villa, Penthouse, Terrain..."
                        value={buyer.propertyType}
                        onChange={(e) => setBuyer((s) => ({ ...s, propertyType: e.target.value }))}
                        onBlur={() => setTouched((t) => ({ ...t, buyer_propertyType: true }))}
                        disabled={isSubmitting}
                        invalid={!!buyerErrors.buyer_propertyType && !!touched.buyer_propertyType}
                      />
                    </UnderlineField>
                    <UnderlineField label="Localisation souhaitée">
                      <InputBase
                        placeholder="Agadir Bay, Taghazout..."
                        value={buyer.location}
                        onChange={(e) => setBuyer((s) => ({ ...s, location: e.target.value }))}
                        onBlur={() => setTouched((t) => ({ ...t, buyer_location: true }))}
                        disabled={isSubmitting}
                        invalid={!!buyerErrors.buyer_location && !!touched.buyer_location}
                      />
                    </UnderlineField>
                  </>
                ) : (
                  <>
                    <UnderlineField label="Nom Complet">
                      <InputBase
                        placeholder="JEAN DUPONT"
                        value={seller.fullName}
                        onChange={(e) => setSeller((s) => ({ ...s, fullName: e.target.value }))}
                        onBlur={() => setTouched((t) => ({ ...t, seller_fullName: true }))}
                        disabled={isSubmitting}
                        invalid={!!sellerErrors.seller_fullName && !!touched.seller_fullName}
                        autoComplete="name"
                      />
                    </UnderlineField>
                    <UnderlineField label="Téléphone">
                      <InputBase
                        placeholder="+212 6 00 00 00 00"
                        value={seller.phone}
                        onChange={(e) => setSeller((s) => ({ ...s, phone: e.target.value }))}
                        onBlur={() => setTouched((t) => ({ ...t, seller_phone: true }))}
                        disabled={isSubmitting}
                        invalid={!!sellerErrors.seller_phone && !!touched.seller_phone}
                        autoComplete="tel"
                      />
                    </UnderlineField>
                    <UnderlineField label="Email">
                      <InputBase
                        placeholder="CONTACT@PREMIUM.COM"
                        type="email"
                        value={seller.email}
                        onChange={(e) => setSeller((s) => ({ ...s, email: e.target.value }))}
                        onBlur={() => setTouched((t) => ({ ...t, seller_email: true }))}
                        disabled={isSubmitting}
                        invalid={!!sellerErrors.seller_email && !!touched.seller_email}
                        autoComplete="email"
                      />
                    </UnderlineField>
                    <UnderlineField label="Prix souhaité">
                      <InputBase
                        placeholder="ex. 12.500.000 DHS"
                        value={seller.desiredPrice}
                        onChange={(e) => setSeller((s) => ({ ...s, desiredPrice: e.target.value }))}
                        onBlur={() => setTouched((t) => ({ ...t, seller_desiredPrice: true }))}
                        disabled={isSubmitting}
                        invalid={!!sellerErrors.seller_desiredPrice && !!touched.seller_desiredPrice}
                      />
                    </UnderlineField>
                    <UnderlineField label="Type de bien">
                      <InputBase
                        placeholder="Villa, Appartement, Terrain..."
                        value={seller.propertyType}
                        onChange={(e) => setSeller((s) => ({ ...s, propertyType: e.target.value }))}
                        onBlur={() => setTouched((t) => ({ ...t, seller_propertyType: true }))}
                        disabled={isSubmitting}
                        invalid={!!sellerErrors.seller_propertyType && !!touched.seller_propertyType}
                      />
                    </UnderlineField>
                    <UnderlineField label="Localisation">
                      <InputBase
                        placeholder="Quartier, résidence, ville..."
                        value={seller.location}
                        onChange={(e) => setSeller((s) => ({ ...s, location: e.target.value }))}
                        onBlur={() => setTouched((t) => ({ ...t, seller_location: true }))}
                        disabled={isSubmitting}
                        invalid={!!sellerErrors.seller_location && !!touched.seller_location}
                      />
                    </UnderlineField>
                  </>
                )}
              </div>

              <UnderlineField label="Message / Précisions">
                <TextAreaBase
                  placeholder="VOTRE MESSAGE..."
                  rows={4}
                  value={role === "buyer" ? buyer.message : seller.message}
                  onChange={(e) =>
                    role === "buyer"
                      ? setBuyer((s) => ({ ...s, message: e.target.value }))
                      : setSeller((s) => ({ ...s, message: e.target.value }))
                  }
                  disabled={isSubmitting}
                />
              </UnderlineField>

              {role === "seller" ? (
                <DropZone
                  label="Photos (optionnel)"
                  accept="image/*"
                  files={seller.photos}
                  onFiles={(files) => setSeller((s) => ({ ...s, photos: files }))}
                />
              ) : null}

              <div className="p-8 border border-[#C5A059]/30 bg-[#C5A059]/5 space-y-4">
                <div className="flex items-center space-x-4 text-[#775a19]">
                  <span className="material-symbols-outlined">info</span>
                  <span className="font-['Cormorant_Garamond'] uppercase tracking-widest text-xs">
                    Note d&apos;honoraires
                  </span>
                </div>
                <p className="text-sm font-light leading-relaxed">
                  Veuillez noter que DARNEO applique des frais d&apos;intermédiation fixes de{" "}
                  <span className="font-bold">5 000 DHS</span>{" "}
                  pour l&apos;accès privilégié et la mise en
                  relation exclusive. Ce montant est déductible de la commission finale lors de
                  l&apos;acquisition.
                </p>
              </div>

              <div className="text-center pt-8">
                <button
                  type="submit"
                  disabled={isSubmitting}
                  className={cx(
                    "bg-black text-white px-12 md:px-24 py-6 uppercase text-xs tracking-[0.3em] font-bold transition-all shadow-xl",
                    "hover:bg-[#775a19] active:scale-95 disabled:opacity-60 disabled:cursor-not-allowed"
                  )}
                >
                  {isSubmitting ? "Envoi..." : "Soumettre ma demande"}
                </button>
              </div>

              <AnimatePresence>
                {submitted?.kind === role ? (
                  <motion.div
                    initial={{ opacity: 0, y: reduceMotion ? 0 : 8 }}
                    animate={{ opacity: 1, y: 0 }}
                    exit={{ opacity: 0, y: reduceMotion ? 0 : 8 }}
                    transition={{ duration: reduceMotion ? 0 : 0.3 }}
                    className="rounded-2xl border border-black/10 bg-black/[0.02] p-6 text-center"
                  >
                    <p className="font-['Cormorant_Garamond'] uppercase tracking-widest text-[10px] text-[#775a19]">
                      Demande envoyée
                    </p>
                    <p className="mt-4 font-['Cormorant_Garamond'] text-2xl">
                      Votre accès est en cours de validation.
                    </p>
                    <p className="mt-3 text-[#4d4540] font-light leading-relaxed">
                      Nous revenons vers vous rapidement si le profil correspond aux critères
                      d’accès. (Démo : aucune donnée n’est encore transmise côté serveur.)
                    </p>
                    <div className="mt-6">
                      <button
                        type="button"
                        onClick={() => setRole(null)}
                        className="border border-black px-10 py-4 uppercase text-[10px] tracking-widest font-bold hover:bg-black hover:text-white transition-all"
                      >
                        Revenir
                      </button>
                    </div>
                  </motion.div>
                ) : null}
              </AnimatePresence>
            </motion.form>
          ) : (
            <motion.div key="empty" {...contentAnim} className="text-center">
              <p className="font-['Cormorant_Garamond'] text-[#4d4540] font-light leading-relaxed">
                Sélectionnez « Acheteur » ou « Vendeur » pour afficher le formulaire adapté.
              </p>
            </motion.div>
          )}
        </AnimatePresence>
      </section>

      {/* Trust Section */}
      <section id="trust" className="bg-black text-white py-24 md:py-32 px-6 md:px-12 scroll-mt-32">
        <div className="max-w-[1440px] mx-auto grid grid-cols-1 md:grid-cols-3 gap-16 md:gap-24 text-center">
          {[
            {
              icon: "security",
              title: "Confidentialité garantie",
              desc: "Aucune donnée n'est partagée sans votre consentement explicite.",
            },
            {
              icon: "new_releases",
              title: "Sélection rigoureuse",
              desc: "Seulement 5% des biens soumis sont retenus dans notre catalogue.",
            },
            {
              icon: "diamond",
              title: "Accompagnement premium",
              desc: "Un service de conciergerie disponible 7j/7 pour vos projets.",
            },
          ].map((t) => (
            <div key={t.title} className="flex flex-col items-center space-y-6">
              <span
                className="material-symbols-outlined text-[#775a19] text-5xl"
                style={{ fontVariationSettings: "'FILL' 1" }}
              >
                {t.icon}
              </span>
              <h4 className="font-['Cormorant_Garamond'] uppercase tracking-[0.2em] text-sm">{t.title}</h4>
              <p className="text-white/40 font-light text-sm">{t.desc}</p>
            </div>
          ))}
        </div>
      </section>

      {/* Final CTA */}
      <section className="py-[120px] md:py-[160px] text-center bg-[#fff9ef]">
        <div className="max-w-4xl mx-auto px-6">
          <h2 className="font-['Cormorant_Garamond'] text-4xl md:text-6xl mb-12 tracking-tighter">
            Darneo - L’immobilier autrement
          </h2>
          <p className="font-['Cormorant_Garamond'] text-[#4d4540] mb-16 max-w-xl mx-auto leading-loose font-light">
            Rejoignez le cercle restreint des investisseurs et propriétaires les plus exigeants
            d&apos;Agadir.
          </p>
          <button
            type="button"
            onClick={() => scrollToId("inquiry", reduceMotion ? "auto" : "smooth")}
            className="border-b-2 border-[#775a19] pb-4 text-[#775a19] font-['Cormorant_Garamond'] text-2xl tracking-widest hover:text-black transition-colors"
          >
            Nous contacter
          </button>
        </div>
      </section>

      {/* Footer */}
      <footer className="w-full py-20 md:py-24 px-6 md:px-12 bg-[#F9F7F2] border-t border-[#1F1A17]/5 flex flex-col items-center space-y-12">
        <div className="text-xl font-semibold tracking-widest text-[#1F1A17] uppercase">DARNEO</div>
        <div className="flex flex-wrap justify-center gap-10 md:gap-12 font-['Cormorant_Garamond'] tracking-widest text-[10px] uppercase font-light">
          {["Privacy Policy", "Terms of Service", "Fee Schedule", "Contact"].map((l) => (
            <button
              key={l}
              className="text-[#1F1A17]/40 hover:text-[#C5A059] transition-colors duration-300"
              type="button"
              onClick={() => scrollToId("trust", reduceMotion ? "auto" : "smooth")}
            >
              {l}
            </button>
          ))}
        </div>
        <div className="text-[10px] tracking-widest text-[#1F1A17]/40 font-light mt-12 text-center">
          © 2026 DARNEO. EXCLUSIVE PRIVATE REAL ESTATE. ALL RIGHTS RESERVED.
        </div>
      </footer>
    </main>
  );
}

