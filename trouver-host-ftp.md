# 🔍 Comment Trouver le Bon Host FTP

L'erreur indique que `ftp.darneo.ma` n'est pas résolu. Le host FTP Hostinger est généralement différent.

## 📋 Méthode 1 : Dans hPanel (Le plus simple)

1. **Se connecter à hPanel** : https://www.hostinger.com
2. **Chercher "FTP Accounts"** ou **"Comptes FTP"**
3. **Vous verrez le host FTP**, généralement :
   - Une **IP** (ex: `185.230.63.107`)
   - Un **host** (ex: `files.hostinger.com` ou similaire)
   - Parfois : `ftp.hosting.reg.ru` ou autre

## 📋 Méthode 2 : Dans File Manager

1. Dans hPanel, ouvrir **"File Manager"**
2. En haut, vous verrez parfois les informations FTP affichées

## 📋 Méthode 3 : Email Hostinger

Chercher dans vos emails Hostinger (email de bienvenue) - ils contiennent souvent les informations FTP.

## 📋 Méthode 4 : Support Hostinger

Contacter le support Hostinger et demander :
- "Quel est mon host FTP ?"
- "Quelle est mon adresse IP FTP ?"

---

## 💡 Hosts FTP courants chez Hostinger

- `files.hostinger.com`
- Une **IP directe** (ex: `185.230.63.107`)
- `ftp.hosting.reg.ru`
- Ou un host personnalisé selon votre plan

---

**Une fois que vous avez le bon host, modifiez la ligne 22 dans `upload-to-hostinger.py` :**

```python
'host': 'VOTRE_HOST_ICI',  # Remplacer par le vrai host
```











