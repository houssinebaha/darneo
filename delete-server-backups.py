#!/usr/bin/env python3
"""
Supprimer les fichiers de sauvegarde du serveur FTP
Utilise les mêmes identifiants que upload-to-hostinger.py
"""
import ftplib
import sys

from ftp_config import FTP_CONFIG


def delete_server_backups():
    """Supprimer les fichiers de sauvegarde du serveur"""
    try:
        print("=" * 70)
        print("🗑️  SUPPRESSION DES FICHIERS DE SAUVEGARDE DU SERVEUR")
        print("=" * 70)
        print()
        
        print(f"📡 Connexion à {FTP_CONFIG['host']}...")
        ftp = ftplib.FTP()
        ftp.connect(FTP_CONFIG['host'], 21, timeout=30)
        ftp.login(FTP_CONFIG['user'], FTP_CONFIG['password'])
        print("✅ Connecté au serveur FTP")
        print()
        
        print(f"📁 Navigation vers {FTP_CONFIG['remote_dir']}...")
        ftp.cwd('/')
        ftp.cwd(FTP_CONFIG['remote_dir'])
        print(f"✅ Dossier {FTP_CONFIG['remote_dir']} accessible")
        print()
        
        # Liste des fichiers de sauvegarde à supprimer
        backup_files = [
            'index1.html',
            'index_backup.html',
            'index_upgraded_temp.html',
        ]
        
        print("🔍 Recherche des fichiers de sauvegarde...")
        print()
        
        # Vérifier quels fichiers existent
        existing_files = ftp.nlst()
        files_to_delete = []
        
        for backup_file in backup_files:
            if backup_file in existing_files:
                files_to_delete.append(backup_file)
                print(f"  ✓ {backup_file} (trouvé)")
            else:
                print(f"  ⚠️  {backup_file} (non trouvé, sera ignoré)")
        
        if not files_to_delete:
            print()
            print("✅ Aucun fichier de sauvegarde à supprimer")
            ftp.quit()
            return
        
        print()
        print(f"📊 {len(files_to_delete)} fichier(s) à supprimer")
        print()
        print("🗑️  Suppression en cours...")
        print()
        
        deleted_count = 0
        for filename in files_to_delete:
            try:
                ftp.delete(filename)
                print(f"✅ {filename} supprimé")
                deleted_count += 1
            except Exception as e:
                print(f"❌ Erreur pour {filename}: {e}")
        
        ftp.quit()
        print()
        print("=" * 70)
        print(f"✅ Suppression terminée: {deleted_count} fichier(s) supprimé(s)")
        print("=" * 70)
        print()
        print("💡 Le serveur ne contient maintenant que les fichiers actuels")
        
    except ftplib.error_perm as e:
        print(f"❌ Erreur d'authentification FTP: {e}")
        print("💡 Vérifiez vos identifiants FTP dans le script")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Erreur: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    delete_server_backups()




