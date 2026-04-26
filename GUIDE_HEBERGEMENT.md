# Guide d'Hébergement - Site DARNÉO

Ce guide vous explique comment héberger votre site web DARNÉO sur différents services.

## 📋 Préparation avant l'hébergement

### 1. Vérifier les fichiers nécessaires
Assurez-vous d'avoir tous ces fichiers :
- ✅ `index.html` (page d'accueil)
- ✅ `a-propos.html`, `services.html`, `realisations.html`, `blog.html`, `contact.html`, `faq.html`
- ✅ `mentions-legales.html`, `politique-confidentialite.html`
- ✅ `article.html` et `articles-data.js` (pour le blog)
- ✅ Toutes les images (`.png`, `.jpg`, etc.)
- ✅ `.htaccess` (configuration Apache)
- ✅ `robots.txt` et `sitemap.xml` (SEO)

### 2. Optimiser les images
- Compressez les images avant l'upload (utilisez TinyPNG ou ImageOptim)
- Vérifiez que toutes les images sont bien référencées dans le code

---

## 🌐 Options d'hébergement

### Option 1 : Hébergement Web Classique (Recommandé pour darneo.ma)

#### A. Hébergeurs Marocains
**Avantages :** Support en français, proximité géographique, bon pour le SEO local

**Hébergeurs recommandés :**
1. **OVH Maroc** (https://www.ovh.com/ma/)
   - À partir de 2,99€/mois
   - Support en français
   - SSL gratuit
   - Email inclus

2. **Hostinger Maroc** (https://www.hostinger.ma/)
   - À partir de 1,99€/mois
   - Interface simple
   - SSL gratuit

3. **Ikoula Maroc** (https://www.ikoula.com/)
   - Hébergement professionnel
   - Support technique excellent

#### Étapes pour héberger :
1. **Acheter un hébergement** et le domaine `darneo.ma`
2. **Se connecter via FTP** (FileZilla) ou **cPanel** (interface web)
3. **Uploader tous les fichiers** dans le dossier `public_html` ou `www`
4. **Configurer le domaine** pour pointer vers votre hébergement
5. **Activer SSL/HTTPS** (certificat Let's Encrypt gratuit)

---

### Option 2 : Netlify (Gratuit et Simple) ⭐

**Avantages :** Gratuit, très simple, HTTPS automatique, déploiement en 2 minutes

**Étapes :**
1. Aller sur https://www.netlify.com
2. Créer un compte gratuit
3. Glisser-déposer le dossier de votre site
4. Votre site est en ligne ! (URL : `votre-site.netlify.app`)
5. **Optionnel :** Connecter votre domaine `darneo.ma`

**Limitations :** 
- URL par défaut : `votre-site.netlify.app`
- Pour un domaine personnalisé, il faut le configurer

---

### Option 3 : Vercel (Gratuit)

**Avantages :** Gratuit, très rapide, HTTPS automatique

**Étapes :**
1. Aller sur https://vercel.com
2. Créer un compte
3. Importer votre projet (glisser-déposer)
4. Votre site est en ligne !

---

### Option 4 : GitHub Pages (Gratuit)

**Avantages :** Gratuit, intégration Git, HTTPS automatique

**Étapes :**
1. Créer un compte sur https://github.com
2. Créer un nouveau repository (ex: `darneo-website`)
3. Uploader tous vos fichiers
4. Aller dans Settings > Pages
5. Activer GitHub Pages
6. Votre site est en ligne ! (URL : `votre-username.github.io/darneo-website`)

**Note :** Pour un domaine personnalisé, il faut le configurer dans les paramètres.

---

### Option 5 : Firebase Hosting (Gratuit)

**Avantages :** Gratuit, rapide, HTTPS automatique, CDN global

**Étapes :**
1. Installer Node.js (https://nodejs.org)
2. Installer Firebase CLI : `npm install -g firebase-tools`
3. Se connecter : `firebase login`
4. Initialiser : `firebase init hosting`
5. Déployer : `firebase deploy`

---

## 🚀 Guide détaillé : Hébergement avec cPanel (Hébergeur classique)

### Étape 1 : Se connecter à cPanel
1. Ouvrir l'URL fournie par votre hébergeur (ex: `https://darneo.ma:2083`)
2. Entrer vos identifiants

### Étape 2 : Uploader les fichiers
**Méthode 1 : Via File Manager (cPanel)**
1. Aller dans "File Manager"
2. Ouvrir le dossier `public_html` ou `www`
3. Supprimer le fichier `index.html` par défaut (si présent)
4. Uploader tous vos fichiers HTML
5. Uploader toutes vos images dans un dossier `images/` (optionnel)

**Méthode 2 : Via FTP (FileZilla)**
1. Télécharger FileZilla (https://filezilla-project.org)
2. Se connecter avec :
   - **Hôte :** `ftp.darneo.ma` (ou l'IP fournie)
   - **Utilisateur :** Votre nom d'utilisateur FTP
   - **Mot de passe :** Votre mot de passe FTP
   - **Port :** 21
3. Naviguer vers `public_html` ou `www`
4. Glisser-déposer tous vos fichiers

### Étape 3 : Configurer le domaine
1. Dans cPanel, aller dans "Domaines" ou "Domain Manager"
2. Vérifier que `darneo.ma` pointe vers le bon dossier
3. Ajouter `www.darneo.ma` si nécessaire

### Étape 4 : Activer SSL/HTTPS
1. Dans cPanel, aller dans "SSL/TLS Status"
2. Activer "Let's Encrypt" (gratuit)
3. Sélectionner votre domaine
4. Installer le certificat
5. Forcer HTTPS (redirection automatique)

### Étape 5 : Vérifier le site
1. Ouvrir `https://darneo.ma` dans votre navigateur
2. Vérifier que toutes les pages fonctionnent
3. Tester les liens WhatsApp
4. Vérifier que les images s'affichent

---

## 📝 Checklist avant la mise en ligne

- [ ] Tous les fichiers HTML sont uploadés
- [ ] Toutes les images sont uploadées et accessibles
- [ ] Le fichier `.htaccess` est présent (pour Apache)
- [ ] Le fichier `robots.txt` est présent
- [ ] Le fichier `sitemap.xml` est présent
- [ ] SSL/HTTPS est activé
- [ ] Le domaine `darneo.ma` pointe vers le bon dossier
- [ ] Tous les liens internes fonctionnent
- [ ] Le formulaire de contact fonctionne (si applicable)
- [ ] Les liens WhatsApp fonctionnent
- [ ] Le site est responsive (mobile)

---

## 🔧 Configuration post-hébergement

### 1. Mettre à jour les URLs dans le code
Si votre site est maintenant sur `https://darneo.ma`, vérifiez que :
- Les liens internes utilisent des chemins relatifs (ex: `href="services.html"` ✅)
- Les URLs absolues pointent vers `https://darneo.ma` (dans `sitemap.xml`, `robots.txt`)

### 2. Soumettre le site à Google
1. Aller sur https://search.google.com/search-console
2. Ajouter votre propriété `darneo.ma`
3. Vérifier la propriété (via DNS ou fichier HTML)
4. Soumettre le sitemap : `https://darneo.ma/sitemap.xml`

### 3. Configurer Google Analytics (Optionnel)
1. Créer un compte Google Analytics
2. Obtenir le code de suivi
3. L'ajouter dans le `<head>` de `index.html`

---

## 🆘 Problèmes courants et solutions

### Problème : Les images ne s'affichent pas
**Solution :** Vérifier que les chemins des images sont corrects (relatifs ou absolus)

### Problème : Le site affiche une erreur 404
**Solution :** Vérifier que `index.html` est dans le bon dossier (`public_html` ou `www`)

### Problème : Le HTTPS ne fonctionne pas
**Solution :** Activer SSL dans cPanel et forcer HTTPS dans `.htaccess`

### Problème : Les pages ne se chargent pas
**Solution :** Vérifier les permissions des fichiers (644 pour les fichiers, 755 pour les dossiers)

---

## 💡 Recommandations

**Pour un site professionnel comme DARNÉO, je recommande :**

1. **Hébergement classique** (OVH, Hostinger, Ikoula) avec :
   - Domaine `darneo.ma`
   - SSL/HTTPS activé
   - Email professionnel (`contact@darneo.ma`)
   - Support technique en français

2. **Backup régulier** de votre site
3. **Monitoring** de la disponibilité (UptimeRobot gratuit)
4. **Optimisation SEO** continue

---

## 📞 Besoin d'aide ?

Si vous avez des questions sur l'hébergement, n'hésitez pas à :
- Contacter le support de votre hébergeur
- Consulter la documentation de votre plateforme d'hébergement
- Vérifier que tous les fichiers sont bien uploadés

---

**Bon courage pour la mise en ligne de votre site DARNÉO ! 🚀**











