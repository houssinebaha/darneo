# 🔄 Workflow : Modifications du Site

## Comment ça fonctionne

Quand vous me demandez une modification :

1. **Je modifie les fichiers localement** sur votre ordinateur
2. **Vous uploadez les fichiers modifiés** sur Hostinger
3. **Le site est mis à jour** immédiatement

---

## 🚀 Méthode 1 : Upload Manuel (Simple)

### Après chaque modification que je fais :

1. **Je vous dis quels fichiers ont été modifiés**
2. **Vous allez dans hPanel > File Manager**
3. **Vous uploadez uniquement les fichiers modifiés**
4. **C'est fait !**

**Exemple :**
- Je modifie `index.html` et `services.html`
- Je vous dis : "J'ai modifié `index.html` et `services.html`"
- Vous uploadez ces 2 fichiers dans `public_html`
- Le site est mis à jour

---

## 🚀 Méthode 2 : Script Automatique (Rapide)

### Configuration initiale (une seule fois)

1. **Ouvrir le script** `upload-to-hostinger.py`
2. **Remplir vos identifiants FTP** :
   ```python
   FTP_CONFIG = {
       'host': 'ftp.darneo.ma',  # Votre host FTP
       'user': 'votre_username',  # Votre username
       'password': 'votre_password',  # Votre mot de passe
       'remote_dir': 'public_html',
   }
   ```
3. **Sauvegarder le fichier**

### Utilisation

**Après chaque modification que je fais :**

1. **Ouvrir le terminal** dans le dossier "DAR NEO"
2. **Exécuter :**
   ```bash
   python3 upload-to-hostinger.py
   ```
3. **Tous les fichiers sont uploadés automatiquement !**

---

## 🚀 Méthode 3 : Via hPanel File Manager (RECOMMANDÉ - Gratuit et Simple)

### Utilisation (pas de configuration nécessaire)

**Après chaque modification que je fais :**

1. **Se connecter à hPanel** (https://www.hostinger.com)
2. **Ouvrir "File Manager"** ou "Gestionnaire de fichiers"
3. **Aller dans `public_html`**
4. **Cliquer sur "Upload"** ou "Télécharger"
5. **Glisser-déposer les fichiers modifiés**
6. **C'est fait !**

**Avantages :**
- ✅ Gratuit (déjà inclus dans votre hébergement)
- ✅ Pas besoin d'installer quoi que ce soit
- ✅ Fonctionne depuis n'importe quel ordinateur
- ✅ Interface simple

---

## 🚀 Méthode 4 : Via FileZilla Client (Gratuit)

**Note : FileZilla Client est 100% gratuit !** (Il y a FileZilla Pro qui est payant, mais on n'en a pas besoin)

### Configuration initiale (une seule fois)

1. **Télécharger FileZilla Client** (GRATUIT) : https://filezilla-project.org/download.php?type=client
   - ⚠️ Choisir "Download FileZilla Client" (pas Pro)
2. **Créer une nouvelle connexion** :
   - **Hôte :** `ftp.darneo.ma` (ou l'IP fournie par Hostinger)
   - **Utilisateur :** Votre nom d'utilisateur FTP
   - **Mot de passe :** Votre mot de passe FTP
   - **Port :** 21
3. **Sauvegarder la connexion**

### Utilisation

**Après chaque modification que je fais :**

1. **Ouvrir FileZilla Client**
2. **Se connecter** (connexion sauvegardée)
3. **Naviguer vers `public_html`** (côté serveur)
4. **Glisser-déposer les fichiers modifiés** depuis votre ordinateur
5. **C'est fait !**

**Avantage :** Vous voyez visuellement quels fichiers sont à jour

---

## 📋 Processus Recommandé

### Quand vous me demandez une modification :

1. **Vous :** "Change le texte X par Y"
2. **Moi :** Je modifie le fichier localement
3. **Moi :** Je vous dis : "✅ Modifié dans `index.html`"
4. **Vous :** Vous uploadez `index.html` via FileZilla ou hPanel
5. **Vous :** Vous testez sur `https://darneo.ma`
6. **C'est fait !**

---

## 🎯 Exemple Concret

**Scénario :** Vous voulez changer le numéro de téléphone

1. **Vous :** "Change le numéro de téléphone par +212123456789"
2. **Moi :** Je modifie tous les fichiers contenant l'ancien numéro
3. **Moi :** "✅ Modifié dans : `index.html`, `contact.html`, `a-propos.html`"
4. **Vous :** Vous uploadez ces 3 fichiers via FileZilla
5. **Vous :** Vous testez sur le site
6. **✅ C'est fait !**

---

## 💡 Conseils

1. **Gardez une copie locale** de tous vos fichiers (vous l'avez déjà !)
2. **Testez toujours** après chaque modification
3. **Faites des sauvegardes** régulières (Hostinger le fait automatiquement)
4. **Utilisez FileZilla** pour voir visuellement les différences

---

## 🆘 En cas de problème

Si après l'upload le site ne fonctionne plus :

1. **Vérifier les permissions** (644 pour fichiers, 755 pour dossiers)
2. **Vérifier que les fichiers sont dans `public_html`**
3. **Vider le cache** du navigateur (Ctrl+Shift+R)
4. **Me dire quelle erreur vous voyez**

---

**Résumé : Je modifie localement → Vous uploadez → Le site est mis à jour ! 🚀**

