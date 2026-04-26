#!/usr/bin/env python3
"""
Script de test de connexion FTP pour vérifier la configuration
Usage: python3 test-connection.py
"""

import ftplib
import sys

from ftp_config import FTP_CONFIG


def test_connection():
    print("=" * 60)
    print("🔍 Test de connexion FTP vers Hostinger")
    print("=" * 60)
    print("")
    
    try:
        print(f"🔌 Tentative de connexion à {FTP_CONFIG['host']}...")
        print("   (Cela peut prendre quelques secondes...)")
        ftp = ftplib.FTP()
        ftp.connect(FTP_CONFIG['host'], 21, timeout=10)  # Timeout de 10 secondes
        print("✅ Connexion au serveur établie")
        
        print(f"🔐 Authentification avec {FTP_CONFIG['user']}...")
        ftp.login(FTP_CONFIG['user'], FTP_CONFIG['password'])
        print("✅ Authentification réussie !")
        print("")
        
        # Vérifier le répertoire
        try:
            ftp.cwd(FTP_CONFIG['remote_dir'])
            print(f"✅ Répertoire {FTP_CONFIG['remote_dir']} accessible")
            
            # Lister quelques fichiers
            print("")
            print("📁 Fichiers présents sur le serveur :")
            files = ftp.nlst()
            for file in files[:10]:  # Afficher les 10 premiers
                print(f"   - {file}")
            if len(files) > 10:
                print(f"   ... et {len(files) - 10} autres fichiers")
            
        except Exception as e:
            print(f"⚠️  Le répertoire {FTP_CONFIG['remote_dir']} n'existe pas ou n'est pas accessible")
            print(f"   Erreur: {e}")
            print("")
            print("💡 Le script créera automatiquement le répertoire lors de l'upload")
        
        ftp.quit()
        print("")
        print("=" * 60)
        print("✅ Test de connexion réussi !")
        print("✅ Votre configuration FTP est correcte")
        print("=" * 60)
        print("")
        print("🚀 Vous pouvez maintenant utiliser upload-to-hostinger.py")
        return True
        
    except ftplib.error_perm as e:
        print(f"❌ Erreur d'authentification: {e}")
        print("")
        print("💡 Vérifiez :")
        print("   - Le nom d'utilisateur est correct")
        print("   - Le mot de passe est correct")
        print("   - Les identifiants FTP dans hPanel")
        return False
        
    except ftplib.error_temp as e:
        print(f"❌ Erreur temporaire: {e}")
        print("")
        print("💡 Réessayez dans quelques instants")
        return False
        
    except Exception as e:
        print(f"❌ Erreur: {e}")
        print("")
        print("💡 Vérifiez :")
        print("   - Votre connexion internet")
        print("   - Le host FTP est correct")
        print("   - Le port 21 n'est pas bloqué")
        return False

if __name__ == '__main__':
    success = test_connection()
    sys.exit(0 if success else 1)

