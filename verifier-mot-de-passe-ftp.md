# 🔐 Vérifier le Mot de Passe FTP

L'erreur "530 Login incorrect" signifie que le mot de passe FTP est incorrect.

## 🔍 Solution : Réinitialiser le Mot de Passe FTP

### Méthode 1 : Dans hPanel (Recommandé)

1. **Se connecter à hPanel** : https://www.hostinger.com
2. **Aller dans "FTP Accounts"** ou **"Comptes FTP"**
3. **Cliquer sur "Change FTP password"** (lien violet)
4. **Entrer un nouveau mot de passe** (fort et sécurisé)
5. **Confirmer le nouveau mot de passe**
6. **Sauvegarder**

### Méthode 2 : Utiliser le Mot de Passe du Compte Principal

Parfois, le mot de passe FTP est le même que votre mot de passe Hostinger principal.

**Essayez :** Votre mot de passe de connexion Hostinger

---

## 📝 Mettre à Jour le Script

Une fois que vous avez le bon mot de passe :

1. **Ouvrir `upload-to-hostinger.py`**
2. **Trouver la ligne 24 :**
   ```python
   'password': 'Project00703@d',  # Votre mot de passe FTP
   ```
3. **Remplacer par votre nouveau mot de passe :**
   ```python
   'password': 'VOTRE_NOUVEAU_MOT_DE_PASSE',  # Votre mot de passe FTP
   ```
4. **Sauvegarder**

---

## 🧪 Tester à Nouveau

Après avoir mis à jour le mot de passe :

```bash
python3 test-connection.py
```

---

## 💡 Astuce de Sécurité

Pour ne pas stocker le mot de passe en clair dans le script, vous pouvez :

1. **Utiliser une variable d'environnement**
2. **Demander le mot de passe à chaque fois** (le script le fait déjà si vous répondez "o")

---

**Une fois le mot de passe corrigé, le script fonctionnera parfaitement !**











