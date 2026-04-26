#!/usr/bin/env python3
"""
Vérifier les fichiers de sauvegarde sur le serveur FTP
Utilise les mêmes identifiants que upload-to-hostinger.py
"""
import ftplib
import sys

from ftp_config import FTP_CONFIG


def check_server_backups():
    """Vérifier s'il existe des fichiers de sauvegarde sur le serveur"""
    try:
        print("=" * 70)
        print("🔍 VÉRIFICATION DES FICHIERS SUR LE SERVEUR")
        print("=" * 70)
        print()
        
        print(f"📡 Connexion à {FTP_CONFIG['host']}...")
        ftp = ftplib.FTP()
        ftp.connect(FTP_CONFIG['host'], 21, timeout=30)
        ftp.login(FTP_CONFIG['user'], FTP_CONFIG['password'])
        print("✅ Connecté au serveur FTP")
        print()
        
        print(f"📁 Navigation vers {FTP_CONFIG['remote_dir']}...")
        try:
            ftp.cwd('/')
            ftp.cwd(FTP_CONFIG['remote_dir'])
            print(f"✅ Dossier {FTP_CONFIG['remote_dir']} accessible")
        except:
            print(f"⚠️  Le dossier {FTP_CONFIG['remote_dir']} n'existe pas")
            return
        
        print()
        print("🔍 Analyse des fichiers...")
        print()
        
        # Lister tous les fichiers
        files = []
        ftp.retrlines('LIST', files.append)
        
        # Analyser les fichiers
        html_files = []
        backup_files = []
        other_files = []
        
        backup_keywords = [
            'backup', 'temp', '_old', '_bak', 'index1', 
            'index_backup', 'index_from_server', 'index_upgraded_temp',
            'save', 'copy', '_copy'
        ]
        
        for line in files:
            parts = line.split()
            if len(parts) >= 9:
                filename = ' '.join(parts[8:])
                filename_lower = filename.lower()
                
                # Vérifier si c'est une sauvegarde
                is_backup = any(keyword in filename_lower for keyword in backup_keywords)
                
                if filename.endswith('.html'):
                    if is_backup:
                        backup_files.append((filename, line))
                    else:
                        html_files.append((filename, line))
                elif is_backup:
                    backup_files.append((filename, line))
                elif not filename.startswith('.') and filename not in ['images', 'css', 'js', 'fonts']:
                    # Ignorer les dossiers standards
                    if '.' in filename or not any(c.isupper() for c in filename):
                        other_files.append((filename, line))
        
        print("=" * 70)
        print("📊 RÉSULTAT DE LA VÉRIFICATION")
        print("=" * 70)
        print()
        
        print(f"✅ Fichiers HTML actuels ({len(html_files)}):")
        print("-" * 70)
        for filename, info in sorted(html_files):
            print(f"  ✓ {filename}")
        
        if backup_files:
            print()
            print(f"⚠️  FICHIERS DE SAUVEGARDE TROUVÉS ({len(backup_files)}):")
            print("-" * 70)
            for filename, info in sorted(backup_files):
                print(f"  🗑️  {filename}")
            print()
            print("💡 Ces fichiers peuvent être supprimés du serveur")
            print("   pour ne garder que la version la plus récente")
        else:
            print()
            print("✅ Aucun fichier de sauvegarde trouvé sur le serveur")
            print("   Le serveur ne contient que les fichiers actuels")
        
        if other_files and len(other_files) <= 20:
            print()
            print(f"📁 Autres fichiers ({len(other_files)}):")
            for filename, info in sorted(other_files)[:20]:
                print(f"  • {filename}")
        
        ftp.quit()
        print()
        print("=" * 70)
        print("✅ Vérification terminée")
        print("=" * 70)
        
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
    check_server_backups()
