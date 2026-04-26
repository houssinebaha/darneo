# 🆓 Alternatives Gratuites pour Uploader vos Fichiers

## ✅ Option 1 : FileZilla Client (GRATUIT)

**FileZilla Client est 100% gratuit !**

Il y a deux versions :
- **FileZilla Client** → **GRATUIT** ✅ (c'est celle qu'on utilise)
- **FileZilla Pro** → Payant (ne pas utiliser)

**Téléchargement :**
- Site officiel : https://filezilla-project.org/download.php?type=client
- Choisir "Download FileZilla Client" (pas Pro)
- C'est gratuit et open source

---

## ✅ Option 2 : hPanel File Manager (GRATUIT - Déjà inclus)

**C'est la méthode la plus simple et elle est déjà incluse dans votre hébergement Hostinger !**

### Comment faire :

1. **Se connecter à hPanel** (https://www.hostinger.com)
2. **Ouvrir "File Manager"** ou "Gestionnaire de fichiers"
3. **Aller dans `public_html`**
4. **Cliquer sur "Upload"** ou "Télécharger"
5. **Glisser-déposer les fichiers modifiés**
6. **C'est fait !**

**Avantages :**
- ✅ Gratuit (inclus dans votre hébergement)
- ✅ Pas besoin d'installer quoi que ce soit
- ✅ Interface simple
- ✅ Fonctionne depuis n'importe quel ordinateur

**Inconvénient :**
- ⚠️ Upload un fichier à la fois (ou plusieurs mais moins pratique)

---

## ✅ Option 3 : Script Python (GRATUIT)

**J'ai créé un script Python qui upload automatiquement tous les fichiers !**

### Installation (une seule fois) :

1. **Vérifier que Python est installé :**
   ```bash
   python3 --version
   ```
   Si Python n'est pas installé :
   - Mac : `brew install python3` (ou télécharger depuis python.org)
   - Windows : Télécharger depuis python.org

2. **Ouvrir le fichier `upload-to-hostinger.py`**
3. **Remplir vos identifiants FTP** (lignes 12-16)
4. **Sauvegarder**

### Utilisation :

```bash
python3 upload-to-hostinger.py
```

**C'est tout !** Tous les fichiers sont uploadés automatiquement.

**Avantages :**
- ✅ Gratuit
- ✅ Automatique
- ✅ Upload tous les fichiers en une commande

---

## ✅ Option 4 : Cyberduck (GRATUIT)

**Alternative gratuite à FileZilla**

**Téléchargement :**
- Site : https://cyberduck.io
- 100% gratuit
- Interface simple et moderne

**Configuration :**
1. Ouvrir Cyberduck
2. Nouvelle connexion FTP
3. Remplir :
   - **Serveur :** `ftp.darneo.ma`
   - **Port :** 21
   - **Utilisateur :** Votre username FTP
   - **Mot de passe :** Votre mot de passe FTP
4. Se connecter
5. Glisser-déposer les fichiers

---

## ✅ Option 5 : WinSCP (GRATUIT - Windows)

**Pour Windows uniquement**

**Téléchargement :**
- Site : https://winscp.net
- 100% gratuit
- Interface graphique simple

---

## 🎯 Recommandation : hPanel File Manager

**Pour vous, je recommande hPanel File Manager car :**
- ✅ Déjà inclus dans votre hébergement
- ✅ Pas besoin d'installer quoi que ce soit
- ✅ Fonctionne depuis n'importe quel ordinateur
- ✅ Interface simple
- ✅ Gratuit

**Processus :**
1. Je modifie les fichiers localement
2. Je vous dis quels fichiers ont été modifiés
3. Vous allez dans hPanel > File Manager
4. Vous uploadez les fichiers modifiés
5. C'est fait !

---

## 📋 Comparaison Rapide

| Méthode | Gratuit | Installation | Facilité | Recommandé |
|---------|---------|--------------|----------|------------|
| **hPanel File Manager** | ✅ Oui | ❌ Non | ⭐⭐⭐⭐⭐ | ✅ OUI |
| **FileZilla Client** | ✅ Oui | ✅ Oui | ⭐⭐⭐⭐ | ✅ Oui |
| **Script Python** | ✅ Oui | ✅ Oui | ⭐⭐⭐ | Si vous aimez la ligne de commande |
| **Cyberduck** | ✅ Oui | ✅ Oui | ⭐⭐⭐⭐ | Alternative à FileZilla |
| **WinSCP** | ✅ Oui | ✅ Oui | ⭐⭐⭐⭐ | Windows uniquement |

---

## 💡 Ma Recommandation Finale

**Utilisez hPanel File Manager** - C'est le plus simple et vous l'avez déjà !

**Workflow :**
1. Vous me demandez une modification
2. Je modifie les fichiers localement
3. Je vous dis : "✅ Modifié dans `index.html` et `services.html`"
4. Vous allez dans hPanel > File Manager > `public_html`
5. Vous cliquez sur "Upload" et glissez-déposez les 2 fichiers
6. **C'est fait !** Le site est mis à jour

**C'est aussi simple que ça !** 🚀

---

**Besoin d'aide pour configurer une de ces méthodes ? Dites-moi laquelle vous préférez !**











