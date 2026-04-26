#!/bin/bash
# Script pour configurer la sauvegarde automatique quotidienne avec cron

SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
PYTHON_SCRIPT="$SCRIPT_DIR/daily-backup.py"
CRON_COMMAND="0 2 * * * cd $SCRIPT_DIR && /usr/bin/python3 daily-backup.py"

echo "============================================================"
echo "🔧 CONFIGURATION DE LA SAUVEGARDE AUTOMATIQUE QUOTIDIENNE"
echo "============================================================"
echo ""
echo "Ce script va ajouter une tâche cron pour sauvegarder"
echo "automatiquement index.html chaque jour à 2h du matin."
echo ""

# Vérifier que le script Python existe
if [ ! -f "$PYTHON_SCRIPT" ]; then
    echo "❌ Erreur: Le fichier daily-backup.py n'existe pas"
    exit 1
fi

# Rendre le script exécutable
chmod +x "$PYTHON_SCRIPT"
echo "✅ Script daily-backup.py est exécutable"
echo ""

# Vérifier si la tâche cron existe déjà
if crontab -l 2>/dev/null | grep -q "daily-backup.py"; then
    echo "⚠️  Une tâche cron pour daily-backup.py existe déjà"
    echo ""
    read -p "Voulez-vous la remplacer ? (o/n) " -n 1 -r
    echo ""
    if [[ $REPLY =~ ^[OoYy]$ ]]; then
        # Supprimer l'ancienne tâche
        crontab -l 2>/dev/null | grep -v "daily-backup.py" | crontab -
        echo "✅ Ancienne tâche supprimée"
    else
        echo "❌ Opération annulée"
        exit 0
    fi
fi

# Ajouter la nouvelle tâche cron
(crontab -l 2>/dev/null; echo "$CRON_COMMAND") | crontab -

echo "✅ Tâche cron ajoutée avec succès"
echo ""
echo "📋 La sauvegarde s'exécutera chaque jour à 2h du matin"
echo ""
echo "Pour voir les tâches cron actives:"
echo "   crontab -l"
echo ""
echo "Pour supprimer la tâche cron:"
echo "   crontab -e"
echo "   (supprimez la ligne contenant daily-backup.py)"
echo ""
echo "Pour tester manuellement la sauvegarde:"
echo "   python3 daily-backup.py"
echo ""
echo "============================================================"

