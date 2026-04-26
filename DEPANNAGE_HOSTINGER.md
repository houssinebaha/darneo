# 🔧 Dépannage - Site ne fonctionne pas sur Hostinger

## Questions de diagnostic

Répondez à ces questions pour identifier le problème :

1. **Quelle erreur voyez-vous ?**
   - [ ] Page blanche
   - [ ] Erreur 404 (Page non trouvée)
   - [ ] Erreur 500 (Erreur serveur)
   - [ ] Le site charge mais les images ne s'affichent pas
   - [ ] Les pages ne se chargent pas
   - [ ] Autre : _______________

2. **Où avez-vous uploadé les fichiers ?**
   - [ ] Dans `public_html`
   - [ ] Dans un sous-dossier
   - [ ] Je ne sais pas

3. **Quelle URL utilisez-vous pour accéder au site ?**
   - `http://darneo.ma`
   - `https://darneo.ma`
   - `http://www.darneo.ma`
   - Autre : _______________

---

## Solutions selon le problème

### ❌ Problème 1 : Page blanche ou erreur 500

**Causes possibles :**
- Fichier `.htaccess` mal configuré
- Permissions de fichiers incorrectes
- Erreur dans le code HTML

**Solutions :**

1. **Vérifier les permissions des fichiers**
   - Dans File Manager (hPanel), cliquer droit sur les fichiers
   - Permissions : **644** pour les fichiers, **755** pour les dossiers

2. **Désactiver temporairement .htaccess**
   - Renommer `.htaccess` en `.htaccess.bak`
   - Tester si le site fonctionne
   - Si oui, le problème vient de `.htaccess`

3. **Vérifier les logs d'erreur**
   - Dans hPanel, aller dans "Logs" ou "Error Logs"
   - Voir les erreurs récentes

---

### ❌ Problème 2 : Erreur 404 (Page non trouvée)

**Causes possibles :**
- Fichiers dans le mauvais dossier
- Nom de fichier incorrect
- `index.html` manquant

**Solutions :**

1. **Vérifier l'emplacement des fichiers**
   - Les fichiers DOIVENT être dans `public_html` (pas dans un sous-dossier)
   - Structure correcte :
     ```
     public_html/
     ├── index.html
     ├── a-propos.html
     ├── services.html
     └── ...
     ```

2. **Vérifier que index.html existe**
   - Dans File Manager, vérifier que `index.html` est bien dans `public_html`
   - Vérifier qu'il n'y a pas d'espace dans le nom (ex: `index .html` ❌)

3. **Vérifier les noms de fichiers**
   - Pas d'espaces dans les noms
   - Utiliser des minuscules (recommandé)
   - Pas de caractères spéciaux

---

### ❌ Problème 3 : Les images ne s'affichent pas

**Causes possibles :**
- Images non uploadées
- Mauvais chemin dans le code
- Permissions incorrectes

**Solutions :**

1. **Vérifier que les images sont uploadées**
   - Dans File Manager, vérifier que toutes les images sont présentes
   - Vérifier notamment : `ChatGPT Image Dec 25, 2025, 10_28_33 PM.png`

2. **Vérifier les chemins dans le code**
   - Les chemins doivent être relatifs : `src="image.png"` ✅
   - Pas absolus : `src="/Users/macgr/..."` ❌

3. **Vérifier les permissions**
   - Images : permissions **644**

---

### ❌ Problème 4 : Le site charge mais les pages ne fonctionnent pas

**Causes possibles :**
- Liens incorrects dans la navigation
- Fichiers manquants

**Solutions :**

1. **Vérifier tous les fichiers sont uploadés**
   - `index.html`
   - `a-propos.html`
   - `services.html`
   - `realisations.html`
   - `blog.html`
   - `contact.html`
   - `faq.html`
   - `article.html`
   - `articles-data.js`

2. **Tester chaque page directement**
   - `https://darneo.ma/index.html`
   - `https://darneo.ma/services.html`
   - `https://darneo.ma/blog.html`
   - etc.

---

### ❌ Problème 5 : Le HTTPS ne fonctionne pas

**Solutions :**

1. **Activer SSL dans hPanel**
   - Aller dans "SSL" ou "Certificats SSL"
   - Activer "Let's Encrypt"
   - Attendre 10-15 minutes

2. **Forcer HTTPS**
   - Vérifier que `.htaccess` contient la redirection HTTPS

---

## ✅ Checklist de vérification rapide

Utilisez cette checklist pour vérifier tout :

- [ ] Tous les fichiers HTML sont dans `public_html` (pas dans un sous-dossier)
- [ ] Le fichier `index.html` existe et est dans `public_html`
- [ ] Toutes les images sont uploadées
- [ ] Le fichier `.htaccess` est uploadé (avec le point au début)
- [ ] Les permissions sont correctes (644 pour fichiers, 755 pour dossiers)
- [ ] SSL/HTTPS est activé dans hPanel
- [ ] Le domaine `darneo.ma` pointe vers le bon dossier
- [ ] Vous utilisez `https://darneo.ma` (pas `http://`)

---

## 🔍 Vérifications à faire dans hPanel

### 1. Vérifier la structure des fichiers
1. Ouvrir File Manager dans hPanel
2. Aller dans `public_html`
3. Vérifier que vous voyez :
   - `index.html`
   - `a-propos.html`
   - `services.html`
   - etc.

### 2. Vérifier les permissions
1. Dans File Manager, cliquer droit sur `index.html`
2. Cliquer sur "Permissions" ou "Chmod"
3. Vérifier que c'est **644**
4. Répéter pour tous les fichiers

### 3. Vérifier les logs d'erreur
1. Dans hPanel, chercher "Error Logs" ou "Logs"
2. Ouvrir les logs récents
3. Chercher les erreurs (en rouge)
4. Noter les erreurs pour les corriger

### 4. Vérifier le domaine
1. Dans hPanel, aller dans "Domaines" ou "Domain Manager"
2. Vérifier que `darneo.ma` pointe vers `public_html`
3. Vérifier que `www.darneo.ma` est aussi configuré

---

## 🆘 Actions immédiates

Si le site ne fonctionne toujours pas, essayez dans cet ordre :

1. **Renommer `.htaccess` temporairement**
   - Renommer en `.htaccess.bak`
   - Tester le site
   - Si ça marche, le problème vient de `.htaccess`

2. **Vérifier que index.html est bien nommé**
   - Pas de majuscules : `Index.html` ❌
   - Pas d'espaces : `index .html` ❌
   - Correct : `index.html` ✅

3. **Vider le cache du navigateur**
   - Appuyer sur `Ctrl + Shift + R` (Windows) ou `Cmd + Shift + R` (Mac)
   - Ou utiliser le mode navigation privée

4. **Tester avec une URL directe**
   - `https://darneo.ma/index.html`
   - Si ça marche, le problème vient de la configuration du domaine

---

## 📞 Informations à me donner

Pour que je puisse mieux vous aider, donnez-moi :

1. **L'URL exacte** que vous utilisez
2. **Le message d'erreur exact** (s'il y en a un)
3. **Une capture d'écran** de File Manager montrant les fichiers dans `public_html`
4. **Les logs d'erreur** (si disponibles)

---

## 💡 Solution rapide : Ré-upload propre

Si rien ne fonctionne, essayez cette méthode :

1. **Supprimer tous les fichiers** dans `public_html` (sauf `.htaccess` si vous voulez le garder)
2. **Re-uploader les fichiers un par un** dans cet ordre :
   - D'abord `index.html`
   - Tester : `https://darneo.ma`
   - Si ça marche, uploader les autres fichiers
   - Puis les images
   - Puis `.htaccess`, `robots.txt`, `sitemap.xml`

---

**Dites-moi quelle erreur vous voyez exactement et je vous aiderai à la résoudre !**











