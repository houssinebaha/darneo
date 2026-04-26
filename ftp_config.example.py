"""
Option B : mot de passe dans un module local (copier ce fichier vers ftp_config_local.py).

    cp ftp_config.example.py ftp_config_local.py
    # éditer le mot de passe dans LOCAL

Préférez un fichier .env (voir .env.example) pour ne pas stocker le secret dans un .py.
"""

LOCAL = {
    "host": "",  # laisser vide pour utiliser le défaut Hostinger DARNÉO
    "user": "",
    "password": "",
    "remote_dir": "public_html",
}
