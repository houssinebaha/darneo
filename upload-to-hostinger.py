#!/usr/bin/env python3
"""
Script d'upload automatique vers Hostinger via FTP
Usage: python3 upload-to-hostinger.py

Configuration FTP : fichier .env (FTP_PASSWORD, voir .env.example), ou variables
d'environnement, ou ftp_config_local.py (voir ftp_config.example.py). Aucun secret versionné.

Auteur: Assistant pour DARNÉO
Date: 2025
"""

import argparse
import ftplib
import os
import sys

from ftp_config import get_ftp_config


def verify_public_homepage(marker="processus-step-icon--lux", url="https://www.darneo.ma/"):
    """Après FTP : confirme que la home servie en HTTPS contient un fragment du dépôt actuel."""
    try:
        import urllib.request

        req = urllib.request.Request(
            url,
            headers={"User-Agent": "DARNEO-upload-verify/1.0"},
        )
        with urllib.request.urlopen(req, timeout=25) as resp:
            chunk = resp.read(350000).decode("utf-8", errors="ignore")
        if marker in chunk:
            print(f"✅ Vérification : {url} contient « {marker} » (déploiement reflété côté public).")
            return True
        print(
            f"⚠️  Vérification : {url} ne contient pas « {marker} » — "
            "cache CDN, autre domaine, ou index servi ailleurs que public_html."
        )
        return False
    except Exception as e:
        print(f"⚠️  Vérification HTTP impossible : {e}")
        return None

# Liste des fichiers à uploader
FILES_TO_UPLOAD = [
    'index.html',
    'mre.html',
    'a-propos.html',
    'services.html',
    'devis.html',
    'domotique.html',
    'domotique/index.html',
    'realisations.html',
    'blog.html',
    'article.html',
    'articles-data.js',
    'assets/projects.js',
    'components/_nav.html',
    'contact.html',
    'faq.html',
    'mentions-legales.html',
    'politique-confidentialite.html',
    '.htaccess',
    'robots.txt',
    'sitemap.xml',
    'css/mobile-base.css',
    'css/mobile-ux.css',
    'css/darneo-design-system.css',
    'css/darneo-luxury.css',
    'css/darneo-premium-landing.css',
    'css/darneo-main-nav-unified.css',
    'js/i18n-darneo.js',
    'js/darneo-nav-mobile.js',
    'js/darneo-icons.js',
    'js/mobile-cta-reveal.js',
    'assets/hero-visual-new.png',
    'assets/hero-stitch-maroc-luxe.jpg',
    'assets/hero-accueil-vision.png',
    'assets/services-living-space.png',
    'assets/blog-anza-agadir-monument-plage.png',
    # API compteur de lectures + estimation.ia
    'api/track-view.php',
    'api/get-views.php',
    'api/estimate-renovation.php',
    'api/config-estimate.example.php',
    'api/.htaccess',
    'estimation.ia/index.html',
    'js/estimateur-ia.js',
    'data/article-views.json',
    'data/.htaccess',
    'ChatGPT Image Dec 23, 2025, 10_02_51 PM.png',
    'ChatGPT Image Jan 1, 2026, 07_07_19 PM.png',
    'ChatGPT Image Jan 1, 2026, 07_25_39 PM.png',
    'ChatGPT Image Jan 1, 2026, 07_42_16 PM.png',
    'ChatGPT Image Jan 1, 2026, 08_57_27 PM.png',
    'before.png',
    'after.png',
    'logo.png',
    'logo-darneo.png',
    'favicon.png',
    # Portfolio (index.html, realisations.html)
    'projet1-avant.png',
    'projet1-apres.png',
    'projet2-avant.png',
    'projet2-apres.png',
    'projet3-avant.png',
    'projet3-apres.png',
    'projet4-avant.png',
    'projet4-apres.png',
    'projet5-avant.png',
    'projet5-apres.png',
    'projet6-avant.png',
    'projet6-apres.png',
    # Pages quartier
    'renovation-tildi-agadir.html',
    'renovation-hay-riad-salam-agadir.html',
    'renovation-founty-agadir.html',
    'renovation-talborjt-agadir.html',
    'renovation-hay-mohammadi-agadir.html',
    'renovation-cite-suisse-agadir.html',
    'renovation-hay-adrar-agadir.html',
    'renovation-ait-melloul-agadir.html',
    'renovation-dakhla-agadir.html',
    'renovation-bensergao-agadir.html',
    'generate-articles.js',
    'renovation-appartement-agadir/index.html',
    'riad-renovation-agadir/index.html',
    'estimation-travaux-agadir/index.html',
    'téléchargement.html',
    'assets/guide-renovation-appartement-2026-3d.png',
    'assets/guide-renovation-appartement-2026-3d.jpg',
    'assets/guide-renovation-appartement-2026-cover.png',
    'assets/guide-preview-intro-2026.jpg',
    'assets/guide-preview-budget-salon.jpg',
    'assets/guide-preview-sommaire.jpg',
]

# Pages blog générées (blog/<slug>/index.html)
for _root, _dirs, _files in os.walk('blog'):
    for _f in _files:
        if _f == 'index.html':
            _p = os.path.join(_root, _f).replace('\\', '/')
            if _p not in FILES_TO_UPLOAD:
                FILES_TO_UPLOAD.append(_p)

# Galerie Réalisations (assets/realisations-luxe/*.png)
for _root, _dirs, _files in os.walk('assets/realisations-luxe'):
    for _f in _files:
        if _f.lower().endswith('.png'):
            _p = os.path.join(_root, _f).replace('\\', '/')
            if _p not in FILES_TO_UPLOAD:
                FILES_TO_UPLOAD.append(_p)

def ensure_remote_dirs(ftp, remote_file):
    """Crée les dossiers parents sur le FTP (ex. blog/slug/) si besoin."""
    parts = remote_file.replace("\\", "/").split("/")
    if len(parts) <= 1:
        return
    acc = ""
    for part in parts[:-1]:
        acc = acc + "/" + part if acc else part
        try:
            ftp.mkd(acc)
        except ftplib.error_perm:
            pass


def upload_file(ftp, local_file, remote_file):
    """Upload un fichier vers le serveur FTP"""
    try:
        ensure_remote_dirs(ftp, remote_file)
        with open(local_file, 'rb') as file:
            ftp.storbinary(f'STOR {remote_file}', file)
        print(f"✅ {local_file} → uploadé")
        return True
    except Exception as e:
        print(f"❌ Erreur pour {local_file}: {e}")
        return False

def main():
    parser = argparse.ArgumentParser(description="Upload DARNÉO vers Hostinger (FTP public_html).")
    parser.add_argument(
        "--no-verify",
        action="store_true",
        help="Ne pas requêter https://www.darneo.ma/ après l'upload",
    )
    args = parser.parse_args()

    print("=" * 60)
    print("🚀 Upload des fichiers DARNÉO vers Hostinger")
    print("=" * 60)
    print("")
    print(
        "ℹ️  Mot de passe FTP : .env à la racine (FTP_PASSWORD), ou ~/.config/darneo/ftp.env, "
        "ou export FTP_PASSWORD=… — voir .env.example"
    )
    print("")
    
    # Vérifier que les fichiers existent
    missing_files = []
    for file in FILES_TO_UPLOAD:
        if not os.path.exists(file):
            missing_files.append(file)
    
    if missing_files:
        print("⚠️  Fichiers manquants (seront ignorés):")
        for file in missing_files:
            print(f"   - {file}")
        print("")
    
    try:
        cfg = get_ftp_config()
    except RuntimeError as e:
        print(f"❌ {e}")
        sys.exit(1)

    # Connexion FTP
    try:
        print(f"🔌 Connexion à {cfg['host']}...")
        print("   (Cela peut prendre quelques secondes...)")
        ftp = ftplib.FTP()
        ftp.connect(cfg["host"], 21, timeout=10)  # Timeout de 10 secondes
        ftp.login(cfg["user"], cfg["password"])
        print("✅ Connecté !")
        print("")
        
        # Changer de répertoire
        # Aller d'abord à la racine pour éviter les chemins doubles
        try:
            ftp.cwd('/')
            print(f"📁 Répertoire racine: {ftp.pwd()}")
        except Exception:
            pass
        
        # Ensuite aller dans public_html
        try:
            ftp.cwd(cfg["remote_dir"])
            print(f"📁 Répertoire final: {ftp.pwd()}")
        except Exception:
            print(f"⚠️  Le répertoire {cfg['remote_dir']} n'existe pas, création...")
            try:
                ftp.mkd(cfg["remote_dir"])
            except Exception:
                pass
            ftp.cwd(cfg["remote_dir"])
        
        # Créer les sous-dossiers api, data, css et assets
        for subdir in ('api', 'data', 'css', 'assets', 'domotique', 'ar', 'estimation.ia'):
            try:
                ftp.mkd(subdir)
                print(f"📁 Dossier {subdir}/ créé")
            except ftplib.error_perm:
                pass  # existe déjà
        
        print("")
        print("📤 Upload des fichiers...")
        print("")
        
        # Upload des fichiers
        uploaded = 0
        failed = 0
        
        for file in FILES_TO_UPLOAD:
            if os.path.exists(file):
                if upload_file(ftp, file, file):
                    uploaded += 1
                else:
                    failed += 1
            else:
                print(f"⚠️  {file} n'existe pas, ignoré")
        
        # Résumé
        print("")
        print("=" * 60)
        if uploaded > 0:
            print(f"✅ {uploaded} fichier(s) uploadé(s) avec succès !")
        if failed > 0:
            print(f"❌ {failed} fichier(s) échoué(s)")
        print("=" * 60)
        print("")
        print("🌐 Fichiers envoyés vers le serveur (https://www.darneo.ma)")
        print("💡 Videz le cache navigateur si la page ne change pas (Ctrl+Shift+R ou Cmd+Shift+R).")
        print("")

        ftp.quit()

        if uploaded > 0 and not args.no_verify:
            print("")
            verify_public_homepage()
            print("")

    except ftplib.all_errors as e:
        print(f"❌ Erreur FTP: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()

