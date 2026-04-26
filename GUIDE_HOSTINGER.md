# Guide Complet : Héberger DARNÉO sur Hostinger

Ce guide vous accompagne étape par étape pour héberger votre site DARNÉO sur Hostinger.

---

## 📋 Étape 1 : Acheter l'hébergement et le domaine

### 1.1 Créer un compte Hostinger
1. Aller sur **https://www.hostinger.ma**
2. Cliquer sur **"S'inscrire"** ou **"Commencer"**
3. Choisir un plan d'hébergement :
   - **Premium** (recommandé) : ~3,99€/mois
   - **Business** : ~4,99€/mois (plus de ressources)
4. Ajouter le domaine **`darneo.ma`** lors de la commande
   - Si le domaine n'est pas disponible, Hostinger vous proposera des alternatives
5. Compléter la commande et le paiement

### 1.2 Vérifier votre email
- Hostinger vous enverra un email de confirmation
- Cliquer sur le lien pour activer votre compte

---

## 📋 Étape 2 : Accéder à hPanel (Panneau de contrôle Hostinger)

1. Aller sur **https://www.hostinger.com**
2. Cliquer sur **"Se connecter"**
3. Entrer votre email et mot de passe
4. Vous serez redirigé vers **hPanel** (le panneau de contrôle Hostinger)

---

## 📋 Étape 3 : Préparer vos fichiers

### 3.1 Organiser vos fichiers
Avant d'uploader, assurez-vous d'avoir tous ces fichiers :

**Fichiers HTML :**
- ✅ `index.html`
- ✅ `a-propos.html`
- ✅ `services.html`
- ✅ `realisations.html`
- ✅ `blog.html`
- ✅ `article.html`
- ✅ `contact.html`
- ✅ `faq.html`
- ✅ `mentions-legales.html`
- ✅ `politique-confidentialite.html`

**Fichiers JavaScript :**
- ✅ `articles-data.js`

**Fichiers de configuration :**
- ✅ `.htaccess`
- ✅ `robots.txt`
- ✅ `sitemap.xml`

**Images :**
- ✅ `ChatGPT Image Dec 25, 2025, 10_28_33 PM.png` (image hero)
- ✅ `before.png`
- ✅ `after.png`
- ✅ Toutes les autres images

### 3.2 Créer un dossier pour les images (optionnel mais recommandé)
Vous pouvez créer un dossier `images/` et y mettre toutes vos images, puis mettre à jour les chemins dans le code HTML.

---

## 📋 Étape 4 : Uploader les fichiers via File Manager

### 4.1 Accéder au File Manager
1. Dans **hPanel**, chercher **"File Manager"** ou **"Gestionnaire de fichiers"**
2. Cliquer dessus
3. Vous verrez la structure de votre site

### 4.2 Naviguer vers le bon dossier
1. Ouvrir le dossier **`public_html`** (c'est le dossier racine de votre site)
2. **Supprimer** le fichier `index.html` par défaut (si présent)
3. **Supprimer** le dossier `cgi-bin` (si présent et vide)

### 4.3 Uploader vos fichiers HTML
**Méthode 1 : Upload multiple (recommandé)**
1. Cliquer sur **"Upload"** ou **"Télécharger"**
2. Sélectionner tous vos fichiers HTML
3. Attendre que l'upload soit terminé

**Méthode 2 : Upload un par un**
1. Cliquer sur **"Upload"**
2. Glisser-déposer vos fichiers un par un

### 4.4 Uploader les autres fichiers
1. Uploader `articles-data.js`
2. Uploader `.htaccess`
3. Uploader `robots.txt`
4. Uploader `sitemap.xml`
5. Uploader toutes vos images

**Note importante :** Le fichier `.htaccess` doit être uploadé tel quel (avec le point au début).

---

## 📋 Étape 5 : Vérifier la structure

Votre dossier `public_html` devrait ressembler à ceci :

```
public_html/
├── index.html
├── a-propos.html
├── services.html
├── realisations.html
├── blog.html
├── article.html
├── articles-data.js
├── contact.html
├── faq.html
├── mentions-legales.html
├── politique-confidentialite.html
├── .htaccess
├── robots.txt
├── sitemap.xml
├── ChatGPT Image Dec 25, 2025, 10_28_33 PM.png
├── before.png
├── after.png
└── ... (autres images)
```

---

## 📋 Étape 6 : Configurer le domaine

### 6.1 Vérifier le domaine
1. Dans **hPanel**, aller dans **"Domaines"** ou **"Domain Manager"**
2. Vérifier que `darneo.ma` est bien configuré
3. Vérifier que `www.darneo.ma` pointe aussi vers votre site

### 6.2 Configurer les DNS (si nécessaire)
Si vous avez acheté le domaine ailleurs :
1. Dans hPanel, aller dans **"DNS"** ou **"Zone DNS"**
2. Configurer les enregistrements A et CNAME selon les instructions Hostinger

---

## 📋 Étape 7 : Activer SSL/HTTPS (Très Important !)

### 7.1 Activer SSL gratuit
1. Dans **hPanel**, chercher **"SSL"** ou **"Certificats SSL"**
2. Cliquer sur **"Gérer les certificats SSL"**
3. Sélectionner **"Let's Encrypt"** (gratuit)
4. Sélectionner votre domaine `darneo.ma`
5. Cliquer sur **"Installer"** ou **"Activer"**
6. Attendre quelques minutes que le certificat soit installé

### 7.2 Forcer HTTPS
Le fichier `.htaccess` que vous avez uploadé devrait déjà forcer HTTPS, mais vérifiez qu'il contient bien cette ligne (décommentée) :

```apache
Header set Strict-Transport-Security "max-age=31536000; includeSubDomains; preload"
```

---

## 📋 Étape 8 : Tester votre site

### 8.1 Tester l'accès
1. Ouvrir votre navigateur
2. Aller sur **`https://darneo.ma`** (ou `http://darneo.ma` si SSL n'est pas encore actif)
3. Vérifier que la page d'accueil s'affiche correctement

### 8.2 Tester toutes les pages
Vérifier que ces pages fonctionnent :
- ✅ `https://darneo.ma/` (accueil)
- ✅ `https://darneo.ma/a-propos.html`
- ✅ `https://darneo.ma/services.html`
- ✅ `https://darneo.ma/realisations.html`
- ✅ `https://darneo.ma/blog.html`
- ✅ `https://darneo.ma/contact.html`
- ✅ `https://darneo.ma/faq.html`

### 8.3 Tester les fonctionnalités
- ✅ Navigation entre les pages
- ✅ Liens WhatsApp (doivent ouvrir WhatsApp)
- ✅ Formulaire de contact
- ✅ Affichage des images
- ✅ Responsive (mobile)

---

## 📋 Étape 9 : Configurer l'email professionnel (Optionnel mais recommandé)

### 9.1 Créer une adresse email
1. Dans **hPanel**, aller dans **"Email"** ou **"Comptes Email"**
2. Cliquer sur **"Créer un compte email"**
3. Créer `contact@darneo.ma`
4. Définir un mot de passe fort
5. Cliquer sur **"Créer"**

### 9.2 Accéder à votre email
1. Aller sur **https://webmail.hostinger.com**
2. Se connecter avec `contact@darneo.ma` et votre mot de passe
3. Vous pouvez aussi configurer Outlook ou Gmail pour recevoir ces emails

---

## 📋 Étape 10 : Optimisation SEO

### 10.1 Soumettre le sitemap à Google
1. Aller sur **https://search.google.com/search-console**
2. Ajouter votre propriété `darneo.ma`
3. Vérifier la propriété (via DNS ou fichier HTML)
4. Aller dans **"Sitemaps"**
5. Ajouter : `https://darneo.ma/sitemap.xml`
6. Cliquer sur **"Envoyer"**

### 10.2 Vérifier robots.txt
1. Aller sur `https://darneo.ma/robots.txt`
2. Vérifier qu'il s'affiche correctement

### 10.3 Vérifier sitemap.xml
1. Aller sur `https://darneo.ma/sitemap.xml`
2. Vérifier qu'il s'affiche correctement

---

## 🔧 Problèmes courants et solutions

### Problème : Les images ne s'affichent pas
**Solution :**
1. Vérifier que les images sont bien uploadées
2. Vérifier les chemins dans le code HTML (relatifs ou absolus)
3. Vérifier les permissions des fichiers (644 pour les fichiers)

### Problème : Erreur 404 sur certaines pages
**Solution :**
1. Vérifier que tous les fichiers HTML sont dans `public_html`
2. Vérifier que les noms de fichiers sont corrects (sans espaces, minuscules)
3. Vérifier les liens dans la navigation

### Problème : Le HTTPS ne fonctionne pas
**Solution :**
1. Attendre 10-15 minutes après l'activation du SSL
2. Vider le cache de votre navigateur
3. Vérifier que le certificat SSL est bien installé dans hPanel

### Problème : Le site affiche une page blanche
**Solution :**
1. Vérifier les erreurs dans les logs (hPanel > Logs)
2. Vérifier que `index.html` est bien dans `public_html`
3. Vérifier les permissions des fichiers

### Problème : Les liens WhatsApp ne fonctionnent pas
**Solution :**
1. Vérifier que les liens sont bien `https://wa.me/212664341918`
2. Tester sur mobile (WhatsApp fonctionne mieux sur mobile)

---

## 📝 Checklist finale

Avant de considérer le site comme prêt :

- [ ] Tous les fichiers sont uploadés dans `public_html`
- [ ] Le domaine `darneo.ma` fonctionne
- [ ] SSL/HTTPS est activé et fonctionne
- [ ] Toutes les pages s'affichent correctement
- [ ] Les images s'affichent
- [ ] La navigation fonctionne
- [ ] Les liens WhatsApp fonctionnent
- [ ] Le formulaire de contact fonctionne (si applicable)
- [ ] Le site est responsive (mobile)
- [ ] Le sitemap est soumis à Google
- [ ] L'email professionnel est configuré (optionnel)

---

## 🆘 Support Hostinger

Si vous avez des problèmes :

1. **Centre d'aide Hostinger :** https://www.hostinger.com/tutorials
2. **Support en direct :** Disponible dans hPanel (icône chat)
3. **Email support :** support@hostinger.com
4. **Support téléphone :** Disponible selon votre plan

---

## 💡 Conseils supplémentaires

1. **Sauvegardes régulières :** Hostinger fait des sauvegardes automatiques, mais vous pouvez aussi faire des sauvegardes manuelles via File Manager

2. **Performance :** 
   - Compressez vos images avant l'upload
   - Utilisez le CDN Hostinger (si disponible dans votre plan)

3. **Sécurité :**
   - Gardez vos mots de passe forts
   - Activez l'authentification à deux facteurs dans hPanel

4. **Monitoring :**
   - Utilisez Google Analytics pour suivre les visiteurs
   - Configurez UptimeRobot (gratuit) pour surveiller la disponibilité

---

## 🎉 Félicitations !

Votre site DARNÉO est maintenant en ligne sur Hostinger !

**URL de votre site :** `https://darneo.ma`

N'hésitez pas à partager votre site avec vos clients et à commencer à recevoir des demandes de devis via WhatsApp !

---

**Besoin d'aide ?** Consultez le support Hostinger ou contactez-moi si vous avez des questions spécifiques sur le code du site.











