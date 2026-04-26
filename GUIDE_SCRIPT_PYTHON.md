# 🐍 Guide : Utiliser le Script Python pour Uploader

## 📋 Prérequis

### 1. Vérifier que Python est installé

**Sur Mac :**
```bash
python3 --version
```

**Sur Windows :**
```bash
python --version
```

Si Python n'est pas installé :
- **Mac :** Télécharger depuis https://www.python.org/downloads/
- **Windows :** Télécharger depuis https://www.python.org/downloads/

---

## 🔧 Configuration Initiale (Une seule fois)

### Étape 1 : Ouvrir le script

Ouvrir le fichier `upload-to-hostinger.py` avec un éditeur de texte (TextEdit, Notepad, VS Code, etc.)

### Étape 2 : Remplir vos identifiants FTP

Trouver cette section (lignes 12-16) :

```python
FTP_CONFIG = {
    'host': 'ftp.darneo.ma',  # ou l'IP fournie par Hostinger
    'user': 'votre_username',  # Votre nom d'utilisateur FTP
    'password': 'votre_password',  # Votre mot de passe FTP
    'remote_dir': 'public_html',  # Dossier de destination
}
```

**Remplacer par vos vraies informations :**

1. **`host`** : Votre host FTP Hostinger
   - Trouvable dans hPanel > FTP Accounts
   - Généralement : `ftp.darneo.ma` ou une IP
   
2. **`user`** : Votre nom d'utilisateur FTP
   - Trouvable dans hPanel > FTP Accounts
   
3. **`password`** : Votre mot de passe FTP
   - Le même que votre compte Hostinger ou un mot de passe FTP spécifique

4. **`remote_dir`** : Laisser `'public_html'` (c'est le bon dossier)

**Exemple :**
```python
FTP_CONFIG = {
    'host': 'ftp.darneo.ma',
    'user': 'u123456789',
    'password': 'MonMotDePasse123',
    'remote_dir': 'public_html',
}
```

### Étape 3 : Sauvegarder le fichier

Sauvegarder `upload-to-hostinger.py` avec vos identifiants.

---

## 🚀 Utilisation

### Après chaque modification que je fais :

1. **Ouvrir le Terminal** (Mac) ou **Invite de commande** (Windows)

2. **Aller dans le dossier du site :**
   ```bash
   cd "/Users/macgr/Desktop/DAR NEO"
   ```
   (Sur Windows, adapter le chemin)

3. **Exécuter le script :**
   ```bash
   python3 upload-to-hostinger.py
   ```
   (Sur Windows, utiliser `python` au lieu de `python3`)

4. **Le script va :**
   - Se connecter à votre serveur FTP
   - Uploader tous les fichiers modifiés
   - Vous dire quels fichiers ont été uploadés

5. **C'est fait !** Votre site est mis à jour sur `https://darneo.ma`

---

## 📝 Exemple Complet

**Scénario :** Je modifie `index.html` et `services.html`

1. **Moi :** "✅ J'ai modifié `index.html` et `services.html`"

2. **Vous :** Ouvrir le terminal et exécuter :
   ```bash
   cd "/Users/macgr/Desktop/DAR NEO"
   python3 upload-to-hostinger.py
   ```

3. **Le script affiche :**
   ```
   🚀 Upload des fichiers vers Hostinger...
   🔌 Connexion à ftp.darneo.ma...
   ✅ Connecté !
   📁 Répertoire: public_html
   📤 Upload des fichiers...
   ✅ index.html → uploadé
   ✅ services.html → uploadé
   ✅ a-propos.html → uploadé
   ...
   ==================================================
   ✅ 15 fichier(s) uploadé(s)
   ==================================================
   🌐 Votre site: https://darneo.ma
   ```

4. **Vous :** Tester sur `https://darneo.ma`

5. **✅ C'est fait !**

---

## 🔍 Trouver vos identifiants FTP dans hPanel

### Méthode 1 : Via FTP Accounts

1. Se connecter à hPanel
2. Chercher "FTP Accounts" ou "Comptes FTP"
3. Vous verrez :
   - **Host :** `ftp.darneo.ma` (ou une IP)
   - **Username :** Votre nom d'utilisateur
   - **Password :** (cliquer sur "Change Password" pour voir/modifier)

### Méthode 2 : Via File Manager

1. Dans hPanel, ouvrir "File Manager"
2. En haut, vous verrez parfois les informations FTP

### Méthode 3 : Email Hostinger

Hostinger vous a peut-être envoyé un email avec vos identifiants FTP lors de l'inscription.

---

## ⚙️ Options Avancées

### Upload uniquement certains fichiers

Si vous voulez modifier le script pour uploader uniquement certains fichiers, modifier la liste `FILES_TO_UPLOAD` dans le script.

### Mode interactif (sans configurer d'avance)

Le script peut aussi vous demander les identifiants à chaque fois si vous ne les configurez pas. Il vous posera les questions automatiquement.

---

## 🐛 Résolution de Problèmes

### Erreur : "python3: command not found"

**Solution :**
- Sur Mac : Utiliser `python3`
- Sur Windows : Utiliser `python` (sans le 3)
- Vérifier que Python est installé : `python --version`

### Erreur : "Connection refused" ou "Timeout"

**Solutions :**
1. Vérifier que le `host` est correct
2. Vérifier votre connexion internet
3. Vérifier que le port 21 n'est pas bloqué par un firewall

### Erreur : "Login incorrect"

**Solutions :**
1. Vérifier le `user` et `password` dans le script
2. Essayer de vous connecter via hPanel File Manager pour vérifier que les identifiants fonctionnent
3. Réinitialiser le mot de passe FTP dans hPanel si nécessaire

### Erreur : "Permission denied"

**Solutions :**
1. Vérifier que le dossier `public_html` existe
2. Vérifier les permissions dans hPanel
3. Contacter le support Hostinger si le problème persiste

---

## 💡 Astuces

1. **Créer un alias** pour exécuter le script plus rapidement :
   ```bash
   alias upload-darneo='cd "/Users/macgr/Desktop/DAR NEO" && python3 upload-to-hostinger.py'
   ```
   Ensuite, juste taper `upload-darneo` dans le terminal !

2. **Sauvegarder le script** dans un endroit facile d'accès

3. **Tester d'abord** avec un seul fichier pour vérifier que ça fonctionne

---

## ✅ Checklist de Configuration

- [ ] Python est installé (`python3 --version` fonctionne)
- [ ] Le script `upload-to-hostinger.py` est dans le dossier "DAR NEO"
- [ ] Les identifiants FTP sont remplis dans le script
- [ ] Le script a été testé une première fois
- [ ] La connexion FTP fonctionne

---

## 🎯 Workflow Final

**À chaque modification :**

1. **Vous :** "Change X par Y"
2. **Moi :** Je modifie les fichiers localement
3. **Moi :** "✅ Modifié dans `index.html`"
4. **Vous :** 
   ```bash
   cd "/Users/macgr/Desktop/DAR NEO"
   python3 upload-to-hostinger.py
   ```
5. **✅ Le site est mis à jour !**

---

**Besoin d'aide pour configurer le script ? Dites-moi où vous en êtes !**











