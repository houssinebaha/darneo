# Site Web DARNÉO - Guide de Déploiement

Site web professionnel pour DARNÉO - Rénovation dans la région d'Agadir.

## 📁 Structure du site

```
DAR NEO/
├── index.html                    # Page d'accueil
├── a-propos.html                 # À propos
├── services.html                 # Services
├── realisations.html             # Réalisations
├── blog.html                     # Blog
├── article.html                  # Template article de blog
├── articles-data.js              # Données des articles
├── contact.html                  # Contact
├── faq.html                      # FAQ
├── mentions-legales.html         # Mentions légales
├── politique-confidentialite.html # Politique de confidentialité
├── .htaccess                     # Configuration Apache
├── robots.txt                    # Robots.txt pour SEO
├── sitemap.xml                   # Sitemap pour SEO
└── images/                       # Dossier images (à créer)
    ├── hero-interior-marocain.jpg
    ├── before.png
    ├── after.png
    └── ...
```

## 🚀 Déploiement rapide

### Option 1 : Netlify (Recommandé pour débuter)

1. Aller sur https://www.netlify.com
2. Créer un compte gratuit
3. Glisser-déposer le dossier du site
4. Votre site est en ligne !

### Option 2 : Hébergement classique (cPanel)

1. Se connecter à cPanel
2. Ouvrir File Manager
3. Aller dans `public_html`
4. Uploader tous les fichiers
5. Activer SSL/HTTPS

**Voir GUIDE_HEBERGEMENT.md pour les instructions détaillées.**

## 📋 Checklist avant déploiement

- [ ] Vérifier que toutes les images sont présentes
- [ ] Tester tous les liens (WhatsApp, navigation)
- [ ] Vérifier le responsive (mobile)
- [ ] Tester le formulaire de contact
- [ ] Vérifier les métadonnées SEO

## 🔧 Configuration

### Domaine
- Domaine principal : `darneo.ma`
- Assurez-vous que le domaine pointe vers votre hébergement

### SSL/HTTPS
- Activer SSL (Let's Encrypt gratuit)
- Forcer HTTPS dans `.htaccess`

### SEO
- Sitemap : `https://darneo.ma/sitemap.xml`
- Robots.txt : `https://darneo.ma/robots.txt`
- Soumettre à Google Search Console

## 📞 Contact

- WhatsApp : +212664341918
- Email : contact@darneo.ma
- Adresse : I603 Avenue El Aaz, Tilila Agadir

---

**Développé avec ❤️ pour DARNÉO**











