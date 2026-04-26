# 🔍 Guide : Configurer Google Search Console pour DARNÉO

## ✅ Vérification : Votre Site est Prêt pour Google Search Console

J'ai vérifié votre site et **tous les éléments nécessaires sont en place** :

### ✅ Éléments Présents

1. **robots.txt** ✅
   - Accessible à : `https://darneo.ma/robots.txt`
   - Contient la référence au sitemap
   - Autorise l'indexation

2. **sitemap.xml** ✅
   - Accessible à : `https://darneo.ma/sitemap.xml`
   - Contient toutes les pages du site
   - Format correct

3. **Métadonnées SEO** ✅
   - Title et Description sur toutes les pages
   - URLs canoniques
   - Open Graph (Facebook)
   - Twitter Cards

4. **Structure HTML** ✅
   - Balises sémantiques (H1, H2, H3)
   - Langue définie (lang="fr")
   - Structure claire

---

## 🚀 Configuration Google Search Console

### Étape 1 : Créer un Compte Google Search Console

1. **Aller sur** : https://search.google.com/search-console
2. **Se connecter** avec votre compte Google
3. **Cliquer sur** "Ajouter une propriété"

### Étape 2 : Ajouter Votre Site

**Option A : Ajouter par préfixe d'URL (Recommandé)**

1. **Choisir** "Préfixe d'URL"
2. **Entrer** : `https://darneo.ma` (ou `https://www.darneo.ma` si vous utilisez www)
3. **Cliquer sur** "Continuer"

**Option B : Ajouter par domaine**

1. **Choisir** "Domaine"
2. **Entrer** : `darneo.ma`
3. **Cliquer sur** "Continuer"

### Étape 3 : Vérifier la Propriété

Google vous demandera de vérifier que vous êtes le propriétaire du site.

**Méthode 1 : Fichier HTML (Recommandé)**

1. **Télécharger le fichier HTML** fourni par Google
2. **Uploader ce fichier** dans le dossier `public_html` de votre site (via hPanel ou le script Python)
3. **Vérifier** que le fichier est accessible à : `https://darneo.ma/googleXXXXX.html`
4. **Cliquer sur** "Vérifier" dans Google Search Console

**Méthode 2 : Balise HTML**

1. **Copier la balise meta** fournie par Google
2. **L'ajouter dans le `<head>` de `index.html`**
3. **Uploader `index.html`** sur le serveur
4. **Cliquer sur** "Vérifier" dans Google Search Console

**Méthode 3 : DNS (Si vous avez accès aux DNS)**

1. **Ajouter un enregistrement TXT** dans vos DNS
2. **Attendre la propagation** (peut prendre quelques heures)
3. **Cliquer sur** "Vérifier" dans Google Search Console

### Étape 4 : Soumettre le Sitemap

Une fois la propriété vérifiée :

1. **Aller dans** "Sitemaps" (dans le menu de gauche)
2. **Entrer** : `sitemap.xml`
3. **Cliquer sur** "Envoyer"
4. **Attendre** que Google indexe votre site (peut prendre quelques jours)

---

## 📋 Checklist de Configuration

- [ ] Compte Google Search Console créé
- [ ] Propriété `darneo.ma` ajoutée
- [ ] Propriété vérifiée (via fichier HTML, balise meta, ou DNS)
- [ ] Sitemap `sitemap.xml` soumis
- [ ] `robots.txt` accessible (vérifier : `https://darneo.ma/robots.txt`)
- [ ] `sitemap.xml` accessible (vérifier : `https://darneo.ma/sitemap.xml`)

---

## 🔍 Vérifications Post-Configuration

### Vérifier que robots.txt est accessible

1. **Ouvrir** : `https://darneo.ma/robots.txt`
2. **Vérifier** que le fichier s'affiche correctement
3. **Vérifier** que la ligne `Sitemap: https://www.darneo.ma/sitemap.xml` est présente

### Vérifier que sitemap.xml est accessible

1. **Ouvrir** : `https://darneo.ma/sitemap.xml`
2. **Vérifier** que le fichier XML s'affiche correctement
3. **Vérifier** que toutes vos pages sont listées

### Vérifier l'Indexation

1. **Dans Google Search Console**, aller dans "Couverture"
2. **Vérifier** que Google découvre vos pages
3. **Attendre** quelques jours pour voir les pages indexées

---

## 🎯 Actions Recommandées

### 1. Soumettre le Sitemap Immédiatement

Dès que la propriété est vérifiée, soumettez le sitemap :
- URL : `sitemap.xml` (ou `https://darneo.ma/sitemap.xml`)

### 2. Demander l'Indexation des Pages Principales

1. **Aller dans** "Inspection d'URL"
2. **Entrer** l'URL d'une page (ex: `https://darneo.ma/`)
3. **Cliquer sur** "Demander l'indexation"
4. **Répéter** pour les pages principales :
   - `https://darneo.ma/`
   - `https://darneo.ma/services.html`
   - `https://darneo.ma/realisations.html`
   - `https://darneo.ma/contact.html`

### 3. Configurer les Paramètres

1. **Aller dans** "Paramètres" > "Préférences"
2. **Configurer** :
   - Pays cible : **Maroc**
   - Version préférée : **www** ou **non-www** (selon votre choix)
   - Fréquence de crawl : **Standard**

---

## 📊 Suivi et Monitoring

### Métriques à Surveiller

1. **Couverture** : Nombre de pages indexées
2. **Performances** : Impressions, clics, CTR, position moyenne
3. **Problèmes** : Erreurs d'indexation, pages exclues

### Actions Régulières

- **Vérifier** les erreurs d'indexation chaque semaine
- **Soumettre** de nouvelles pages après chaque ajout
- **Surveiller** les performances dans "Performances"

---

## 🆘 Problèmes Courants

### Problème : "Sitemap ne peut pas être lu"

**Solutions :**
1. Vérifier que `sitemap.xml` est accessible : `https://darneo.ma/sitemap.xml`
2. Vérifier le format XML (doit être valide)
3. Vérifier les permissions du fichier (644)

### Problème : "robots.txt bloque l'accès"

**Solutions :**
1. Vérifier que `robots.txt` autorise l'indexation : `Allow: /`
2. Vérifier que le sitemap n'est pas bloqué

### Problème : "Pages non indexées"

**Solutions :**
1. Vérifier que les pages sont accessibles publiquement
2. Vérifier qu'elles ne sont pas bloquées par `robots.txt`
3. Demander l'indexation manuellement via "Inspection d'URL"

---

## ✅ Résumé

Votre site est **prêt pour Google Search Console** :

- ✅ `robots.txt` configuré
- ✅ `sitemap.xml` présent avec toutes les pages
- ✅ Métadonnées SEO sur toutes les pages
- ✅ Structure HTML sémantique
- ✅ URLs canoniques
- ✅ Open Graph et Twitter Cards

**Prochaines étapes :**
1. Créer un compte Google Search Console
2. Ajouter la propriété `darneo.ma`
3. Vérifier la propriété
4. Soumettre le sitemap
5. Attendre l'indexation (2-7 jours)

---

**Besoin d'aide pour configurer Google Search Console ? Dites-moi où vous en êtes !**











