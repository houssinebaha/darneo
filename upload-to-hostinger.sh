#!/bin/bash

# Script d'upload automatique vers Hostinger
# Usage: ./upload-to-hostinger.sh

echo "🚀 Upload des fichiers vers Hostinger..."
echo ""

# Configuration FTP (à remplir avec vos informations Hostinger)
FTP_HOST="ftp.darneo.ma"  # ou l'IP fournie par Hostinger
FTP_USER="votre_username"  # Votre nom d'utilisateur FTP
FTP_PASS="votre_password"  # Votre mot de passe FTP
FTP_DIR="public_html"      # Dossier de destination

# Vérifier si lftp est installé
if ! command -v lftp &> /dev/null; then
    echo "❌ lftp n'est pas installé."
    echo "📦 Installation de lftp..."
    
    # Détecter le système d'exploitation
    if [[ "$OSTYPE" == "darwin"* ]]; then
        # macOS
        if command -v brew &> /dev/null; then
            brew install lftp
        else
            echo "⚠️  Veuillez installer Homebrew d'abord: https://brew.sh"
            echo "   Puis exécutez: brew install lftp"
            exit 1
        fi
    elif [[ "$OSTYPE" == "linux-gnu"* ]]; then
        # Linux
        sudo apt-get update && sudo apt-get install -y lftp
    else
        echo "❌ Système non supporté. Veuillez installer lftp manuellement."
        exit 1
    fi
fi

# Liste des fichiers à uploader
FILES=(
    "index.html"
    "a-propos.html"
    "services.html"
    "realisations.html"
    "blog.html"
    "article.html"
    "articles-data.js"
    "contact.html"
    "faq.html"
    "mentions-legales.html"
    "politique-confidentialite.html"
    ".htaccess"
    "robots.txt"
    "sitemap.xml"
    "ChatGPT Image Dec 25, 2025, 10_28_33 PM.png"
    "before.png"
    "after.png"
)

echo "📤 Upload des fichiers..."
echo ""

# Upload via lftp
lftp -c "
set ftp:ssl-allow no
open -u $FTP_USER,$FTP_PASS $FTP_HOST
cd $FTP_DIR
lcd $(pwd)
mput ${FILES[@]}
bye
"

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ Upload réussi !"
    echo "🌐 Votre site est maintenant à jour sur https://darneo.ma"
else
    echo ""
    echo "❌ Erreur lors de l'upload."
    echo "💡 Vérifiez vos identifiants FTP dans le script."
fi











