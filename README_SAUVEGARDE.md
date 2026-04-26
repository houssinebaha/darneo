# 💾 Système de Sauvegarde Automatique Quotidienne

## 📋 Description

Script automatique qui sauvegarde `index.html` chaque jour et conserve uniquement la sauvegarde la plus récente.

## 🚀 Installation

### Option 1 : Installation Automatique (Recommandé)

```bash
./setup-daily-backup.sh
```

Ce script configure automatiquement la sauvegarde quotidienne à 2h du matin.

### Option 2 : Installation Manuelle

1. Rendre le script exécutable :
```bash
chmod +x daily-backup.py
```

2. Ajouter à cron :
```bash
crontab -e
```

3. Ajouter cette ligne (sauvegarde à 2h du matin) :
```
0 2 * * * cd /Users/macgr/Desktop/DAR\ NEO && /usr/bin/python3 daily-backup.py
```

## 🔧 Configuration

Vous pouvez modifier ces paramètres dans `daily-backup.py` :

- `KEEP_BACKUPS = 1` : Nombre de sauvegardes à conserver (1 = garder seulement la plus récente)
- `BACKUP_PREFIX = "index.html.backup"` : Préfixe des fichiers de sauvegarde

## 📝 Utilisation

### Sauvegarde Manuelle

Pour créer une sauvegarde manuellement :

```bash
python3 daily-backup.py
```

### Voir les Sauvegardes Existantes

```bash
ls -lth index.html.backup-*
```

### Restaurer une Sauvegarde

```bash
cp index.html.backup-YYYYMMDD-HHMMSS index.html
python3 upload-to-hostinger.py index.html
```

## 📊 Fonctionnement

1. **Création de la sauvegarde** : Le script copie `index.html` avec un timestamp
2. **Suppression des anciennes** : Garde uniquement la sauvegarde la plus récente (configurable)
3. **Logs** : Affiche les opérations effectuées

## 🔍 Vérification

Pour vérifier que la tâche cron est bien configurée :

```bash
crontab -l
```

Vous devriez voir une ligne contenant `daily-backup.py`.

## 🛠️ Dépannage

### Le script ne s'exécute pas automatiquement

1. Vérifiez que cron est actif sur votre système
2. Vérifiez les permissions : `chmod +x daily-backup.py`
3. Testez manuellement : `python3 daily-backup.py`
4. Vérifiez les logs système pour les erreurs cron

### Supprimer la tâche cron

```bash
crontab -e
# Supprimez la ligne contenant daily-backup.py
```

### Changer l'heure de sauvegarde

Modifiez `0 2 * * *` dans cron :
- `0 2 * * *` = 2h du matin
- `0 0 * * *` = Minuit
- `0 12 * * *` = Midi
- `30 3 * * *` = 3h30 du matin

Format : `minute heure jour mois jour-semaine`

## 📁 Structure des Fichiers

```
DAR NEO/
├── daily-backup.py          # Script de sauvegarde principal
├── setup-daily-backup.sh    # Script d'installation
├── index.html               # Fichier source
└── index.html.backup-*      # Sauvegardes (une seule conservée)
```

## ⚙️ Personnalisation Avancée

### Garder Plusieurs Sauvegardes

Modifiez `KEEP_BACKUPS` dans `daily-backup.py` :
```python
KEEP_BACKUPS = 7  # Garde les 7 dernières sauvegardes
```

### Sauvegarder Plusieurs Fichiers

Modifiez le script pour sauvegarder d'autres fichiers :
```python
FILES_TO_BACKUP = ["index.html", "articles-data.js", "sitemap.xml"]
```

## 🔒 Sécurité

- Les sauvegardes sont stockées localement dans le même répertoire
- Seule la sauvegarde la plus récente est conservée par défaut
- Le script ne modifie pas les fichiers originaux

## 📞 Support

Pour toute question ou problème, vérifiez :
1. Les permissions du script
2. Les logs d'exécution manuelle
3. La configuration cron avec `crontab -l`

