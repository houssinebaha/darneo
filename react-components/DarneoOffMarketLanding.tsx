import React, { useId, useMemo, useRef, useState } from "react";
import { AnimatePresence, motion, useReducedMotion } from "framer-motion";

type Role = "buyer" | "seller" | null;

type BuyerFormState = {
  fullName: string;
  phone: string;
  email: string;
  budgetDhs: string;
  propertyType: "Appartement" | "Villa" | "Maison" | "Terrain" | "";
  location: string;
  message: string;
};

type SellerFormState = {
  fullName: string;
  phone: string;
  email: string;
  propertyType: string;
  location: string;
  desiredPriceDhs: string;
  ownershipCertificate?: File | null;
  photos: File[];
  message: string;
};

function cx(...classes: Array<string | false | null | undefined>) {
  return classes.filter(Boolean).join(" ");
}

function formatFileSize(bytes: number) {
  if (!Number.isFinite(bytes)) return "";
  const units = ["B", "KB", "MB", "GB"];
  let size = bytes;
  let idx = 0;
  while (size >= 1024 && idx < units.length - 1) {
    size /= 1024;
    idx += 1;
  }
  return `${size.toFixed(idx === 0 ? 0 : 1)} ${units[idx]}`;
}

function sanitizeBudget(value: string) {
  return value.replace(/[^\d]/g, "").slice(0, 10);
}

function InputLabel({
  htmlFor,
  children,
  optional,
}: {
  htmlFor: string;
  children: React.ReactNode;
  optional?: boolean;
}) {
  return (
    <label htmlFor={htmlFor} className="block text-sm font-medium text-white/80">
      {children}{" "}
      {optional ? <span className="text-white/40 font-normal">(optionnel)</span> : null}
    </label>
  );
}

function FieldHint({ children }: { children: React.ReactNode }) {
  return <p className="mt-1 text-xs text-white/50">{children}</p>;
}

function TextInput(props: React.InputHTMLAttributes<HTMLInputElement>) {
  return (
    <input
      {...props}
      className={cx(
        "mt-2 w-full rounded-xl border border-white/10 bg-white/[0.06] px-4 py-3",
        "text-white placeholder:text-white/30 outline-none transition",
        "focus:border-[#C6A96B]/60 focus:ring-2 focus:ring-[#C6A96B]/20",
        "disabled:opacity-60",
        props.className
      )}
    />
  );
}

function Select(props: React.SelectHTMLAttributes<HTMLSelectElement>) {
  return (
    <select
      {...props}
      className={cx(
        "mt-2 w-full rounded-xl border border-white/10 bg-white/[0.06] px-4 py-3",
        "text-white outline-none transition",
        "focus:border-[#C6A96B]/60 focus:ring-2 focus:ring-[#C6A96B]/20",
        "disabled:opacity-60",
        props.className
      )}
    />
  );
}

function TextArea(props: React.TextareaHTMLAttributes<HTMLTextAreaElement>) {
  return (
    <textarea
      {...props}
      className={cx(
        "mt-2 w-full rounded-xl border border-white/10 bg-white/[0.06] px-4 py-3",
        "text-white placeholder:text-white/30 outline-none transition",
        "focus:border-[#C6A96B]/60 focus:ring-2 focus:ring-[#C6A96B]/20",
        "disabled:opacity-60",
        props.className
      )}
    />
  );
}

function PrimaryButton(
  props: React.ButtonHTMLAttributes<HTMLButtonElement> & { loading?: boolean }
) {
  const { loading, ...rest } = props;
  return (
    <button
      {...rest}
      className={cx(
        "inline-flex items-center justify-center gap-2 rounded-xl px-5 py-3 font-semibold",
        "bg-[#C6A96B] text-black shadow-[0_18px_50px_rgba(198,169,107,0.25)]",
        "transition hover:brightness-105 active:brightness-95",
        "disabled:cursor-not-allowed disabled:opacity-60",
        props.className
      )}
    >
      {loading ? (
        <span className="inline-flex items-center gap-2">
          <span className="h-4 w-4 animate-spin rounded-full border-2 border-black/20 border-t-black" />
          Traitement…
        </span>
      ) : (
        props.children
      )}
    </button>
  );
}

function GhostButton(props: React.ButtonHTMLAttributes<HTMLButtonElement>) {
  return (
    <button
      {...props}
      className={cx(
        "inline-flex items-center justify-center gap-2 rounded-xl px-5 py-3 font-semibold",
        "border border-white/15 bg-white/[0.04] text-white",
        "transition hover:bg-white/[0.07] active:bg-white/[0.03]",
        "disabled:cursor-not-allowed disabled:opacity-60",
        props.className
      )}
    />
  );
}

function SectionTitle({
  eyebrow,
  title,
  subtitle,
  align = "center",
}: {
  eyebrow?: string;
  title: string;
  subtitle?: string;
  align?: "center" | "left";
}) {
  return (
    <div className={cx("max-w-3xl", align === "center" ? "mx-auto text-center" : "text-left")}>
      {eyebrow ? (
        <p className="text-xs tracking-[0.32em] uppercase text-white/50">{eyebrow}</p>
      ) : null}
      <h2 className="mt-4 font-serif text-3xl md:text-4xl text-white leading-tight">{title}</h2>
      {subtitle ? <p className="mt-4 text-white/70 leading-relaxed">{subtitle}</p> : null}
    </div>
  );
}

function Card({
  children,
  className,
}: {
  children: React.ReactNode;
  className?: string;
}) {
  return (
    <div
      className={cx(
        "rounded-2xl border border-white/10 bg-white/[0.04]",
        "shadow-[0_20px_70px_rgba(0,0,0,0.45)]",
        className
      )}
    >
      {children}
    </div>
  );
}

function FeatureRow({ title, desc }: { title: string; desc: string }) {
  return (
    <div className="flex gap-4">
      <div className="mt-1 h-2.5 w-2.5 rounded-full bg-[#C6A96B] shadow-[0_0_0_6px_rgba(198,169,107,0.12)]" />
      <div>
        <h3 className="text-white font-semibold">{title}</h3>
        <p className="mt-1 text-white/65 leading-relaxed">{desc}</p>
      </div>
    </div>
  );
}

function DropZone({
  label,
  accept,
  multiple,
  files,
  onFiles,
  helper,
  maxFiles,
}: {
  label: string;
  accept?: string;
  multiple?: boolean;
  files: File[];
  onFiles: (files: File[]) => void;
  helper?: string;
  maxFiles?: number;
}) {
  const inputId = useId();
  const inputRef = useRef<HTMLInputElement | null>(null);
  const [isDragging, setIsDragging] = useState(false);

  const summary = useMemo(() => {
    if (!files.length) return "Glissez-déposez ici, ou cliquez pour sélectionner";
    if (files.length === 1) return `${files[0].name} · ${formatFileSize(files[0].size)}`;
    const total = files.reduce((acc, f) => acc + (f?.size ?? 0), 0);
    return `${files.length} fichiers · ${formatFileSize(total)}`;
  }, [files]);

  return (
    <div>
      <InputLabel htmlFor={inputId} optional={false}>
        {label}
      </InputLabel>

      <button
        type="button"
        onClick={() => inputRef.current?.click()}
        onDragEnter={(e) => {
          e.preventDefault();
          e.stopPropagation();
          setIsDragging(true);
        }}
        onDragOver={(e) => {
          e.preventDefault();
          e.stopPropagation();
          setIsDragging(true);
        }}
        onDragLeave={(e) => {
          e.preventDefault();
          e.stopPropagation();
          setIsDragging(false);
        }}
        onDrop={(e) => {
          e.preventDefault();
          e.stopPropagation();
          setIsDragging(false);
          const dropped = Array.from(e.dataTransfer.files || []);
          const next = multiple ? dropped : dropped.slice(0, 1);
          const capped =
            typeof maxFiles === "number" ? next.slice(0, Math.max(1, maxFiles)) : next;
          if (capped.length) onFiles(capped);
        }}
        className={cx(
          "mt-2 w-full rounded-2xl border px-4 py-5 text-left transition",
          "bg-white/[0.04] border-white/10 hover:bg-white/[0.06]",
          "focus:outline-none focus:ring-2 focus:ring-[#C6A96B]/25",
          isDragging && "border-[#C6A96B]/60 bg-[#C6A96B]/[0.06]"
        )}
      >
        <div className="flex items-start justify-between gap-4">
          <div>
            <p className="text-sm font-semibold text-white">Déposer des fichiers</p>
            <p className="mt-1 text-sm text-white/60">{summary}</p>
          </div>
          <div className="shrink-0 rounded-xl border border-white/10 bg-white/[0.03] px-3 py-2 text-xs text-white/70">
            Sélectionner
          </div>
        </div>
      </button>

      <input
        id={inputId}
        ref={inputRef}
        type="file"
        accept={accept}
        multiple={multiple}
        className="hidden"
        onChange={(e) => {
          const picked = Array.from(e.target.files || []);
          const next = multiple ? picked : picked.slice(0, 1);
          const capped =
            typeof maxFiles === "number" ? next.slice(0, Math.max(1, maxFiles)) : next;
          if (capped.length) onFiles(capped);
        }}
      />

      {helper ? <FieldHint>{helper}</FieldHint> : null}

      {files.length ? (
        <div className="mt-3 space-y-2">
          {files.map((f) => (
            <div
              key={`${f.name}-${f.size}-${f.lastModified}`}
              className="flex items-center justify-between rounded-xl border border-white/10 bg-white/[0.03] px-3 py-2"
            >
              <div className="min-w-0">
                <p className="truncate text-sm text-white/85">{f.name}</p>
                <p className="text-xs text-white/45">{formatFileSize(f.size)}</p>
              </div>
              <button
                type="button"
                className="ml-3 text-xs font-semibold text-[#C6A96B] hover:brightness-110"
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

export default function DarneoOffMarketLanding() {
  const reduceMotion = useReducedMotion();
  const [role, setRole] = useState<Role>(null);
  const [buyer, setBuyer] = useState<BuyerFormState>({
    fullName: "",
    phone: "",
    email: "",
    budgetDhs: "",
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
    desiredPriceDhs: "",
    ownershipCertificate: null,
    photos: [],
    message: "",
  });

  const [isSubmitting, setIsSubmitting] = useState(false);
  const [submitted, setSubmitted] = useState<null | { kind: "buyer" | "seller" }>(null);

  const enter = useMemo(
    () => ({
      initial: { opacity: 0, y: reduceMotion ? 0 : 10 },
      animate: { opacity: 1, y: 0 },
      exit: { opacity: 0, y: reduceMotion ? 0 : 10 },
      transition: { duration: reduceMotion ? 0 : 0.35, ease: [0.22, 1, 0.36, 1] as const },
    }),
    [reduceMotion]
  );

  async function fakeSubmit(kind: "buyer" | "seller") {
    setIsSubmitting(true);
    setSubmitted(null);
    await new Promise((r) => setTimeout(r, 1100));
    setIsSubmitting(false);
    setSubmitted({ kind });
  }

  return (
    <div className="min-h-screen bg-[#050505] text-white">
      {/* Background */}
      <div className="pointer-events-none fixed inset-0 -z-10">
        <div
          className="absolute inset-0 bg-cover bg-center"
          style={{
            backgroundImage:
              "url('https://images.unsplash.com/photo-1505693416388-ac5ce068fe85?auto=format&fit=crop&w=2400&q=80')",
          }}
        />
        <div className="absolute inset-0 bg-gradient-to-b from-black/75 via-black/65 to-[#050505]" />
        <div className="absolute inset-0 opacity-[0.08] [background:radial-gradient(circle_at_20%_10%,#C6A96B,transparent_45%),radial-gradient(circle_at_80%_30%,#ffffff,transparent_45%)]" />
      </div>

      {/* Top bar */}
      <header className="sticky top-0 z-20 border-b border-white/10 bg-black/30 backdrop-blur-xl">
        <div className="mx-auto flex max-w-6xl items-center justify-between px-4 py-4 md:px-8">
          <div className="flex items-center gap-3">
            <div className="h-10 w-10 rounded-xl border border-white/10 bg-white/[0.04] grid place-items-center">
              <span className="font-serif text-lg tracking-wide">D</span>
            </div>
            <div>
              <p className="font-serif text-lg leading-none">Darneo</p>
              <p className="text-xs text-white/50 tracking-[0.24em] uppercase">Off-Market</p>
            </div>
          </div>

          <div className="hidden items-center gap-3 md:flex">
            <button
              type="button"
              onClick={() => setRole(null)}
              className="text-sm text-white/60 hover:text-white transition"
            >
              Concept
            </button>
            <button
              type="button"
              onClick={() => setRole("buyer")}
              className="text-sm text-white/60 hover:text-white transition"
            >
              Acheteur
            </button>
            <button
              type="button"
              onClick={() => setRole("seller")}
              className="text-sm text-white/60 hover:text-white transition"
            >
              Vendeur
            </button>
            <a
              href="https://darneo.ma/contact.html"
              className="inline-flex items-center justify-center rounded-xl border border-white/15 bg-white/[0.04] px-4 py-2 text-sm font-semibold text-white hover:bg-white/[0.07] transition"
              rel="noreferrer"
              target="_blank"
            >
              Contact
            </a>
          </div>
        </div>
      </header>

      <main className="mx-auto max-w-6xl px-4 pb-20 pt-10 md:px-8 md:pt-16">
        {/* HERO */}
        <section className="min-h-[78vh] md:min-h-[72vh] flex items-center">
          <div className="w-full">
            <motion.div {...enter}>
              <p className="text-xs tracking-[0.32em] uppercase text-white/55">
                Accès privé • Confidentialité totale
              </p>
              <h1 className="mt-6 font-serif text-4xl leading-[1.05] md:text-6xl">
                Accédez à l’immobilier off-market à Agadir
              </h1>
              <p className="mt-6 max-w-2xl text-lg text-white/70 leading-relaxed">
                Des biens exclusifs, réservés à une clientèle qualifiée. Ici, rien n’est public —
                l’accès se mérite, et la confidentialité est non négociable.
              </p>

              <div className="mt-10 flex flex-col gap-3 sm:flex-row sm:items-center">
                <PrimaryButton onClick={() => setRole(null)}>
                  Accéder à l’espace privé
                </PrimaryButton>
                <GhostButton onClick={() => setRole("buyer")}>Je suis acheteur</GhostButton>
                <GhostButton onClick={() => setRole("seller")}>Je suis vendeur</GhostButton>
              </div>

              <div className="mt-10 grid grid-cols-1 gap-3 sm:grid-cols-3">
                {[
                  { k: "Biens non publics", v: "Sélection invisible au grand public" },
                  { k: "Filtrage", v: "Uniquement des profils sérieux" },
                  { k: "Confiance", v: "Process discret, sécurisé, encadré" },
                ].map((x) => (
                  <div
                    key={x.k}
                    className="rounded-2xl border border-white/10 bg-white/[0.03] px-5 py-4"
                  >
                    <p className="text-sm font-semibold text-white">{x.k}</p>
                    <p className="mt-1 text-sm text-white/55">{x.v}</p>
                  </div>
                ))}
              </div>
            </motion.div>
          </div>
        </section>

        {/* CONCEPT */}
        <section className="mt-12 md:mt-20">
          <SectionTitle
            eyebrow="Le modèle"
            title="Une sélection privée. Une exécution impeccable."
            subtitle="Darneo opère comme un service de conciergerie patrimoniale : nous protégeons la discrétion des vendeurs, et nous n’ouvrons l’accès qu’aux acheteurs réellement qualifiés."
          />

          <div className="mt-10 grid grid-cols-1 gap-6 md:grid-cols-2">
            <Card className="p-8">
              <div className="space-y-6">
                <FeatureRow
                  title="Biens non publics"
                  desc="Pas de vitrines, pas d’annonces. Les dossiers ne circulent pas."
                />
                <FeatureRow
                  title="Sélection exclusive"
                  desc="Accès sur critères : budget, intention, calendrier, cohérence."
                />
                <FeatureRow
                  title="Accompagnement personnalisé"
                  desc="Un interlocuteur unique, une exécution maîtrisée, sans friction."
                />
                <FeatureRow
                  title="Confidentialité totale"
                  desc="Process, documents et échanges traités avec rigueur."
                />
              </div>
            </Card>

            <Card className="p-8">
              <div className="rounded-2xl border border-[#C6A96B]/25 bg-[#C6A96B]/[0.06] p-6">
                <p className="text-xs tracking-[0.32em] uppercase text-[#C6A96B]">
                  Message clé
                </p>
                <p className="mt-4 font-serif text-2xl leading-tight">
                  Les biens ne sont communiqués qu’aux clients sérieux et qualifiés.
                </p>
                <p className="mt-4 text-white/65 leading-relaxed">
                  Si vous cherchez un “catalogue”, ce n’est pas le bon endroit. Ici, l’accès est
                  intentionnel — pour protéger l’intérêt des deux parties.
                </p>
              </div>

              <div className="mt-6 grid grid-cols-2 gap-3">
                {[
                  { k: "Dossiers", v: "Filtrés & complets" },
                  { k: "Temps", v: "Réponses rapides" },
                  { k: "Risque", v: "Réduit" },
                  { k: "Discrétion", v: "Maximale" },
                ].map((x) => (
                  <div
                    key={x.k}
                    className="rounded-2xl border border-white/10 bg-white/[0.03] px-4 py-3"
                  >
                    <p className="text-xs text-white/50 uppercase tracking-[0.22em]">{x.k}</p>
                    <p className="mt-1 text-sm font-semibold text-white">{x.v}</p>
                  </div>
                ))}
              </div>
            </Card>
          </div>
        </section>

        {/* SPLIT CHOICE */}
        <section className="mt-14 md:mt-24">
          <SectionTitle
            eyebrow="Accès"
            title="Choisissez votre parcours"
            subtitle="Deux portes. Un même niveau d’exigence."
          />

          <div className="mt-10 grid grid-cols-1 gap-6 md:grid-cols-2">
            <motion.button
              type="button"
              onClick={() => setRole("buyer")}
              whileHover={reduceMotion ? undefined : { y: -4 }}
              whileTap={reduceMotion ? undefined : { scale: 0.99 }}
              className={cx(
                "group text-left rounded-3xl border border-[#C6A96B]/20 bg-gradient-to-b",
                "from-white/[0.06] to-white/[0.02] p-8 transition",
                "hover:border-[#C6A96B]/50 hover:shadow-[0_30px_90px_rgba(198,169,107,0.16)]"
              )}
            >
              <p className="text-xs tracking-[0.32em] uppercase text-[#C6A96B]">Acheteur</p>
              <h3 className="mt-4 font-serif text-3xl">Je suis acheteur</h3>
              <p className="mt-3 text-white/70 leading-relaxed">
                Accédez à des biens exclusifs correspondant à vos critères, avec un niveau de
                confidentialité irréprochable.
              </p>
              <div className="mt-8 inline-flex items-center gap-2 text-sm font-semibold text-[#C6A96B]">
                Continuer <span className="transition group-hover:translate-x-0.5">→</span>
              </div>
            </motion.button>

            <motion.button
              type="button"
              onClick={() => setRole("seller")}
              whileHover={reduceMotion ? undefined : { y: -4 }}
              whileTap={reduceMotion ? undefined : { scale: 0.99 }}
              className={cx(
                "group text-left rounded-3xl border border-white/12 bg-gradient-to-b",
                "from-black/50 to-black/20 p-8 transition",
                "hover:border-white/25 hover:shadow-[0_30px_90px_rgba(0,0,0,0.55)]"
              )}
            >
              <p className="text-xs tracking-[0.32em] uppercase text-white/55">Vendeur</p>
              <h3 className="mt-4 font-serif text-3xl">Je suis vendeur</h3>
              <p className="mt-3 text-white/70 leading-relaxed">
                Confiez-nous votre bien en toute confidentialité. Exposition limitée, uniquement
                auprès d’acheteurs qualifiés.
              </p>
              <div className="mt-8 inline-flex items-center gap-2 text-sm font-semibold text-white">
                Déposer mon bien <span className="transition group-hover:translate-x-0.5">→</span>
              </div>
            </motion.button>
          </div>
        </section>

        {/* FORMS */}
        <section className="mt-10 md:mt-16">
          <AnimatePresence mode="wait">
            {role === "buyer" ? (
              <motion.div key="buyer" {...enter}>
                <Card className="p-6 md:p-10">
                  <div className="flex flex-col gap-6 md:flex-row md:items-end md:justify-between">
                    <div>
                      <p className="text-xs tracking-[0.32em] uppercase text-[#C6A96B]">
                        Parcours acheteur
                      </p>
                      <h3 className="mt-4 font-serif text-3xl">Demande d’accès</h3>
                      <p className="mt-3 text-white/65 max-w-2xl">
                        Nous partageons notre portefeuille uniquement après validation de votre
                        profil. Réponse rapide, sans échanges inutiles.
                      </p>
                    </div>
                    <GhostButton onClick={() => setRole(null)} className="self-start md:self-auto">
                      Revenir
                    </GhostButton>
                  </div>

                  <div className="mt-8 grid grid-cols-1 gap-6 md:grid-cols-2">
                    <div>
                      <InputLabel htmlFor="buyer-fullName">Nom complet</InputLabel>
                      <TextInput
                        id="buyer-fullName"
                        value={buyer.fullName}
                        onChange={(e) => setBuyer((s) => ({ ...s, fullName: e.target.value }))}
                        placeholder="Ex. Samir El…"
                        autoComplete="name"
                        disabled={isSubmitting}
                      />
                    </div>
                    <div>
                      <InputLabel htmlFor="buyer-phone">Téléphone</InputLabel>
                      <TextInput
                        id="buyer-phone"
                        value={buyer.phone}
                        onChange={(e) => setBuyer((s) => ({ ...s, phone: e.target.value }))}
                        placeholder="+33… / +212…"
                        autoComplete="tel"
                        disabled={isSubmitting}
                      />
                    </div>
                    <div>
                      <InputLabel htmlFor="buyer-email">Email</InputLabel>
                      <TextInput
                        id="buyer-email"
                        type="email"
                        value={buyer.email}
                        onChange={(e) => setBuyer((s) => ({ ...s, email: e.target.value }))}
                        placeholder="vous@exemple.com"
                        autoComplete="email"
                        disabled={isSubmitting}
                      />
                    </div>
                    <div>
                      <InputLabel htmlFor="buyer-budget">Budget (DHS)</InputLabel>
                      <TextInput
                        id="buyer-budget"
                        inputMode="numeric"
                        value={buyer.budgetDhs}
                        onChange={(e) =>
                          setBuyer((s) => ({ ...s, budgetDhs: sanitizeBudget(e.target.value) }))
                        }
                        placeholder="Ex. 2500000"
                        disabled={isSubmitting}
                      />
                      <FieldHint>Montant indicatif. Nous affinons ensuite.</FieldHint>
                    </div>
                    <div>
                      <InputLabel htmlFor="buyer-type">Type de bien</InputLabel>
                      <Select
                        id="buyer-type"
                        value={buyer.propertyType}
                        onChange={(e) =>
                          setBuyer((s) => ({ ...s, propertyType: e.target.value as any }))
                        }
                        disabled={isSubmitting}
                      >
                        <option value="">Sélectionner…</option>
                        <option value="Appartement">Appartement</option>
                        <option value="Villa">Villa</option>
                        <option value="Maison">Maison</option>
                        <option value="Terrain">Terrain</option>
                      </Select>
                    </div>
                    <div>
                      <InputLabel htmlFor="buyer-location">Localisation souhaitée</InputLabel>
                      <TextInput
                        id="buyer-location"
                        value={buyer.location}
                        onChange={(e) => setBuyer((s) => ({ ...s, location: e.target.value }))}
                        placeholder="Agadir • Founty • Marina…"
                        disabled={isSubmitting}
                      />
                    </div>
                    <div className="md:col-span-2">
                      <InputLabel htmlFor="buyer-message" optional>
                        Message
                      </InputLabel>
                      <TextArea
                        id="buyer-message"
                        rows={4}
                        value={buyer.message}
                        onChange={(e) => setBuyer((s) => ({ ...s, message: e.target.value }))}
                        placeholder="Votre horizon d’achat, contraintes, préférences…"
                        disabled={isSubmitting}
                      />
                    </div>
                  </div>

                  <div className="mt-8 rounded-2xl border border-[#C6A96B]/25 bg-[#C6A96B]/[0.06] p-6">
                    <p className="text-sm font-semibold text-[#C6A96B]">Notice importante</p>
                    <p className="mt-2 text-white/70 leading-relaxed">
                      Un frais d’intermédiation de{" "}
                      <span className="font-semibold text-white">5000 DHS</span> est requis pour
                      accéder à notre portefeuille de biens exclusifs.
                      <br />
                      <span className="font-semibold text-white">2500 DHS</span> seront restitués si
                      la transaction n’aboutit pas.
                    </p>
                  </div>

                  <div className="mt-8 flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between">
                    <div className="text-sm text-white/55">
                      En soumettant, vous acceptez d’être recontacté par un conseiller Darneo.
                    </div>
                    <PrimaryButton
                      loading={isSubmitting}
                      disabled={isSubmitting}
                      onClick={() => fakeSubmit("buyer")}
                    >
                      Soumettre ma demande
                    </PrimaryButton>
                  </div>

                  <AnimatePresence>
                    {submitted?.kind === "buyer" ? (
                      <motion.div
                        initial={{ opacity: 0, y: reduceMotion ? 0 : 8 }}
                        animate={{ opacity: 1, y: 0 }}
                        exit={{ opacity: 0, y: reduceMotion ? 0 : 8 }}
                        transition={{ duration: reduceMotion ? 0 : 0.3 }}
                        className="mt-6 rounded-2xl border border-white/10 bg-white/[0.03] p-5"
                      >
                        <p className="text-sm font-semibold text-white">Demande envoyée.</p>
                        <p className="mt-1 text-sm text-white/65">
                          Votre profil passe en validation. Si vous êtes qualifié, nous vous
                          ouvrons l’accès et partageons les premiers dossiers.
                        </p>
                      </motion.div>
                    ) : null}
                  </AnimatePresence>
                </Card>
              </motion.div>
            ) : null}

            {role === "seller" ? (
              <motion.div key="seller" {...enter}>
                <Card className="p-6 md:p-10">
                  <div className="flex flex-col gap-6 md:flex-row md:items-end md:justify-between">
                    <div>
                      <p className="text-xs tracking-[0.32em] uppercase text-white/55">
                        Parcours vendeur
                      </p>
                      <h3 className="mt-4 font-serif text-3xl">Dépôt sécurisé</h3>
                      <p className="mt-3 text-white/65 max-w-2xl">
                        Votre bien sera proposé uniquement à des acheteurs qualifiés. Pas d’annonce
                        publique. Pas de diffusion incontrôlée.
                      </p>
                    </div>
                    <GhostButton onClick={() => setRole(null)} className="self-start md:self-auto">
                      Revenir
                    </GhostButton>
                  </div>

                  <div className="mt-8 grid grid-cols-1 gap-6 md:grid-cols-2">
                    <div>
                      <InputLabel htmlFor="seller-fullName">Nom complet</InputLabel>
                      <TextInput
                        id="seller-fullName"
                        value={seller.fullName}
                        onChange={(e) => setSeller((s) => ({ ...s, fullName: e.target.value }))}
                        placeholder="Ex. Nadia B…"
                        autoComplete="name"
                        disabled={isSubmitting}
                      />
                    </div>
                    <div>
                      <InputLabel htmlFor="seller-phone">Téléphone</InputLabel>
                      <TextInput
                        id="seller-phone"
                        value={seller.phone}
                        onChange={(e) => setSeller((s) => ({ ...s, phone: e.target.value }))}
                        placeholder="+33… / +212…"
                        autoComplete="tel"
                        disabled={isSubmitting}
                      />
                    </div>
                    <div>
                      <InputLabel htmlFor="seller-email">Email</InputLabel>
                      <TextInput
                        id="seller-email"
                        type="email"
                        value={seller.email}
                        onChange={(e) => setSeller((s) => ({ ...s, email: e.target.value }))}
                        placeholder="vous@exemple.com"
                        autoComplete="email"
                        disabled={isSubmitting}
                      />
                    </div>
                    <div>
                      <InputLabel htmlFor="seller-type">Type de bien</InputLabel>
                      <TextInput
                        id="seller-type"
                        value={seller.propertyType}
                        onChange={(e) => setSeller((s) => ({ ...s, propertyType: e.target.value }))}
                        placeholder="Villa • Appartement • Terrain…"
                        disabled={isSubmitting}
                      />
                    </div>
                    <div>
                      <InputLabel htmlFor="seller-location">Localisation</InputLabel>
                      <TextInput
                        id="seller-location"
                        value={seller.location}
                        onChange={(e) => setSeller((s) => ({ ...s, location: e.target.value }))}
                        placeholder="Quartier, ville, repères…"
                        disabled={isSubmitting}
                      />
                    </div>
                    <div>
                      <InputLabel htmlFor="seller-price">Prix souhaité (DHS)</InputLabel>
                      <TextInput
                        id="seller-price"
                        inputMode="numeric"
                        value={seller.desiredPriceDhs}
                        onChange={(e) =>
                          setSeller((s) => ({
                            ...s,
                            desiredPriceDhs: sanitizeBudget(e.target.value),
                          }))
                        }
                        placeholder="Ex. 3200000"
                        disabled={isSubmitting}
                      />
                    </div>

                    <div className="md:col-span-2">
                      <DropZone
                        label="Certificat de propriété"
                        accept=".pdf,image/*"
                        multiple={false}
                        files={seller.ownershipCertificate ? [seller.ownershipCertificate] : []}
                        onFiles={(files) =>
                          setSeller((s) => ({ ...s, ownershipCertificate: files[0] ?? null }))
                        }
                        helper="PDF ou image. Document traité de manière strictement confidentielle."
                        maxFiles={1}
                      />
                    </div>

                    <div className="md:col-span-2">
                      <DropZone
                        label="Photos du bien"
                        accept="image/*"
                        multiple
                        files={seller.photos}
                        onFiles={(files) => setSeller((s) => ({ ...s, photos: files }))}
                        helper="Vous pouvez déposer plusieurs images. (Sélection limitée à 12 fichiers pour l’UX.)"
                        maxFiles={12}
                      />
                    </div>

                    <div className="md:col-span-2">
                      <InputLabel htmlFor="seller-message" optional>
                        Message
                      </InputLabel>
                      <TextArea
                        id="seller-message"
                        rows={4}
                        value={seller.message}
                        onChange={(e) => setSeller((s) => ({ ...s, message: e.target.value }))}
                        placeholder="Contexte, urgence, contraintes de visite, informations utiles…"
                        disabled={isSubmitting}
                      />
                      <FieldHint>Votre bien sera proposé uniquement à des acheteurs qualifiés.</FieldHint>
                    </div>
                  </div>

                  <div className="mt-8 flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between">
                    <div className="text-sm text-white/55">
                      Vous recevrez un retour sous 24–48h ouvrées pour cadrer la mise en marché
                      privée.
                    </div>
                    <PrimaryButton
                      loading={isSubmitting}
                      disabled={isSubmitting}
                      onClick={() => fakeSubmit("seller")}
                    >
                      Soumettre mon bien
                    </PrimaryButton>
                  </div>

                  <AnimatePresence>
                    {submitted?.kind === "seller" ? (
                      <motion.div
                        initial={{ opacity: 0, y: reduceMotion ? 0 : 8 }}
                        animate={{ opacity: 1, y: 0 }}
                        exit={{ opacity: 0, y: reduceMotion ? 0 : 8 }}
                        transition={{ duration: reduceMotion ? 0 : 0.3 }}
                        className="mt-6 rounded-2xl border border-white/10 bg-white/[0.03] p-5"
                      >
                        <p className="text-sm font-semibold text-white">Dossier reçu.</p>
                        <p className="mt-1 text-sm text-white/65">
                          Nous analysons vos éléments et revenons vers vous pour valider la stratégie
                          off-market (confidentialité et ciblage inclus).
                        </p>
                      </motion.div>
                    ) : null}
                  </AnimatePresence>
                </Card>
              </motion.div>
            ) : null}

            {role === null ? (
              <motion.div key="neutral" {...enter}>
                <Card className="p-6 md:p-10">
                  <SectionTitle
                    align="left"
                    eyebrow="Espace privé"
                    title="Une expérience volontairement sélective"
                    subtitle="Ce parcours est conçu pour filtrer. Si vous souhaitez simplement “voir des biens”, ce modèle n’est pas le vôtre. Si vous cherchez une transaction sérieuse, discrète et encadrée : bienvenue."
                  />
                  <div className="mt-8 flex flex-col gap-3 sm:flex-row">
                    <PrimaryButton onClick={() => setRole("buyer")}>Continuer (Acheteur)</PrimaryButton>
                    <GhostButton onClick={() => setRole("seller")}>Déposer mon bien (Vendeur)</GhostButton>
                  </div>
                </Card>
              </motion.div>
            ) : null}
          </AnimatePresence>
        </section>

        {/* TRUST */}
        <section className="mt-14 md:mt-24">
          <SectionTitle
            eyebrow="Positionnement"
            title="Confiance, rareté, discrétion"
            subtitle="Le luxe, ici, n’est pas une promesse marketing — c’est un standard opérationnel."
          />

          <div className="mt-10 grid grid-cols-1 gap-6 md:grid-cols-3">
            {[
              {
                t: "Confidentialité garantie",
                d: "Informations et documents traités avec une rigueur comparable aux services patrimoniaux.",
              },
              {
                t: "Sélection rigoureuse",
                d: "Nous réduisons le bruit : profils qualifiés, dossiers cohérents, échanges efficaces.",
              },
              {
                t: "Accompagnement premium",
                d: "Un conseiller dédié, une communication claire, des décisions rapides, sans exposition inutile.",
              },
            ].map((x) => (
              <Card key={x.t} className="p-7">
                <p className="text-xs tracking-[0.32em] uppercase text-white/45">Standard</p>
                <h3 className="mt-4 font-serif text-2xl">{x.t}</h3>
                <p className="mt-3 text-white/65 leading-relaxed">{x.d}</p>
              </Card>
            ))}
          </div>
        </section>

        {/* FINAL CTA */}
        <section className="mt-14 md:mt-24">
          <div className="rounded-3xl border border-white/10 bg-gradient-to-r from-white/[0.06] via-white/[0.03] to-transparent p-8 md:p-12">
            <p className="text-xs tracking-[0.32em] uppercase text-[#C6A96B]">
              Darneo — L’immobilier autrement
            </p>
            <h3 className="mt-5 font-serif text-3xl md:text-4xl">
              Une porte privée. Un niveau d’exigence élevé.
            </h3>
            <p className="mt-4 max-w-2xl text-white/65 leading-relaxed">
              Pour démarrer, choisissez votre parcours (acheteur/vendeur). Si votre profil est
              qualifié, nous avançons rapidement — avec discrétion.
            </p>
            <div className="mt-8 flex flex-col gap-3 sm:flex-row sm:items-center">
              <PrimaryButton
                onClick={() => {
                  window.open("https://darneo.ma/contact.html", "_blank", "noopener,noreferrer");
                }}
              >
                Nous contacter
              </PrimaryButton>
              <div className="text-sm text-white/45">
                darneo.ma • Agadir • Off-market confidentiel
              </div>
            </div>
          </div>
        </section>
      </main>

      <footer className="border-t border-white/10 bg-black/20">
        <div className="mx-auto max-w-6xl px-4 py-10 md:px-8">
          <div className="flex flex-col gap-3 md:flex-row md:items-center md:justify-between">
            <div className="text-sm text-white/50">
              © {new Date().getFullYear()} Darneo. Off-market, sur qualification.
            </div>
            <div className="flex items-center gap-4 text-sm text-white/55">
              <a className="hover:text-white transition" href="https://darneo.ma/" target="_blank" rel="noreferrer">
                darneo.ma
              </a>
              <a
                className="hover:text-white transition"
                href="https://darneo.ma/politique-confidentialite.html"
                target="_blank"
                rel="noreferrer"
              >
                Confidentialité
              </a>
            </div>
          </div>
        </div>
      </footer>
    </div>
  );
}

