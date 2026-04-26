#!/usr/bin/env python3
"""
Script de sauvegarde automatique quotidienne de index.html
Garde uniquement la sauvegarde la plus récente et supprime les anciennes

Usage:
    python3 daily-backup.py
    
Pour automatisation quotidienne (cron):
    0 2 * * * cd /Users/macgr/Desktop/DAR\\ NEO && /usr/bin/python3 daily-backup.py
    (s'exécute chaque jour à 2h du matin)
"""

import os
import shutil
import glob
from datetime import datetime
from pathlib import Path

# Configuration
BACKUP_DIR = Path(__file__).parent  # Même répertoire que le script
SOURCE_FILE = "index.html"
BACKUP_PREFIX = "index.html.backup"
KEEP_BACKUPS = 1  # Nombre de sauvegardes à conserver (1 = garder seulement la plus récente)

def get_backup_filename():
    """Génère un nom de fichier de sauvegarde avec timestamp"""
    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    return f"{BACKUP_PREFIX}-{timestamp}"

def get_existing_backups():
    """Récupère la liste des fichiers de sauvegarde existants, triés par date"""
    pattern = str(BACKUP_DIR / f"{BACKUP_PREFIX}-*")
    backups = glob.glob(pattern)
    # Trier par date de modification (plus récent en premier)
    backups.sort(key=os.path.getmtime, reverse=True)
    return backups

def create_backup():
    """Crée une nouvelle sauvegarde et supprime les anciennes"""
    source_path = BACKUP_DIR / SOURCE_FILE
    
    # Vérifier que le fichier source existe
    if not source_path.exists():
        print(f"❌ Erreur: Le fichier {SOURCE_FILE} n'existe pas")
        return False
    
    # Générer le nom de la nouvelle sauvegarde
    backup_filename = get_backup_filename()
    backup_path = BACKUP_DIR / backup_filename
    
    try:
        # Créer la sauvegarde
        print(f"📋 Création de la sauvegarde: {backup_filename}")
        shutil.copy2(source_path, backup_path)
        print(f"✅ Sauvegarde créée avec succès: {backup_filename}")
        
        # Récupérer toutes les sauvegardes (y compris celle qu'on vient de créer)
        all_backups = get_existing_backups()
        
        # Garder seulement les KEEP_BACKUPS plus récentes
        if len(all_backups) > KEEP_BACKUPS:
            backups_to_delete = all_backups[KEEP_BACKUPS:]
            print(f"\n🗑️  Suppression des anciennes sauvegardes ({len(backups_to_delete)} fichier(s))...")
            for backup in backups_to_delete:
                try:
                    os.remove(backup)
                    backup_name = os.path.basename(backup)
                    print(f"   ✓ Supprimé: {backup_name}")
                except Exception as e:
                    print(f"   ⚠️  Erreur lors de la suppression de {os.path.basename(backup)}: {e}")
        
        # Afficher le résumé
        remaining_backups = get_existing_backups()
        print(f"\n📊 Sauvegardes conservées: {len(remaining_backups)}")
        for backup in remaining_backups[:5]:  # Afficher max 5
            backup_name = os.path.basename(backup)
            mod_time = datetime.fromtimestamp(os.path.getmtime(backup))
            print(f"   • {backup_name} ({mod_time.strftime('%Y-%m-%d %H:%M:%S')})")
        
        if len(remaining_backups) > 5:
            print(f"   ... et {len(remaining_backups) - 5} autre(s)")
        
        return True
        
    except Exception as e:
        print(f"❌ Erreur lors de la création de la sauvegarde: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Fonction principale"""
    print("=" * 70)
    print("💾 SAUVEGARDE AUTOMATIQUE QUOTIDIENNE - index.html")
    print("=" * 70)
    print()
    print(f"📁 Répertoire: {BACKUP_DIR}")
    print(f"📄 Fichier source: {SOURCE_FILE}")
    print(f"🔢 Sauvegardes à conserver: {KEEP_BACKUPS}")
    print()
    
    success = create_backup()
    
    print()
    print("=" * 70)
    if success:
        print("✅ Sauvegarde terminée avec succès")
    else:
        print("❌ Échec de la sauvegarde")
    print("=" * 70)
    print()
    
    return 0 if success else 1

if __name__ == "__main__":
    exit(main())

