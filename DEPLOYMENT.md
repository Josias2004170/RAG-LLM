# Guide de Déploiement Cloud

## Plateforme recommandée : Streamlit Cloud

Streamlit Cloud est la plateforme la plus adaptée pour cette application car :
- Native pour les applications Streamlit
- Déploiement en un clic depuis GitHub
- Gestion automatique des dépendances
- Gratuit pour les projets personnels
- Supporte les variables d'environnement

## Étapes de déploiement

### 1. Préparer le dépôt Git

```bash
cd projet_lamrani-main
git init
git add .
git commit -m "Initial commit - Assistant Migrants application"
```

### 2. Créer un dépôt GitHub

1. Allez sur [github.com](https://github.com)
2. Créez un nouveau dépôt (ex: `assistant-migrants`)
3. Suivez les instructions pour pousser votre code :
```bash
git remote add origin https://github.com/VOTRE_USERNAME/assistant-migrants.git
git branch -M main
git push -u origin main
```

### 3. Déployer sur Streamlit Cloud

1. Créez un compte sur [share.streamlit.io](https://share.streamlit.io)
2. Cliquez sur "New app"
3. Connectez votre compte GitHub
4. Sélectionnez le dépôt `assistant-migrants`
5. Configurez :
   - **Repository** : votre dépôt
   - **Branch** : main
   - **Main file path** : app.py
6. Cliquez sur "Deploy"

### 4. Configurer les variables d'environnement

Dans les paramètres de votre application sur Streamlit Cloud (Settings > Secrets), ajoutez :

```toml
# Ollama configuration (optionnel)
OLLAMA_HOST = "http://localhost:11434"
OLLAMA_TIMEOUT = "300"

# Model configuration
DEFAULT_MODEL = "flan-t5-small"
LLAMA_MODEL = "llama3:8b"

# Embedding model (optionnel)
EMBEDDING_MODEL = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
```

**Note importante :** Pour utiliser Llama 3 en production, vous devez avoir un serveur Ollama accessible. Pour une version Cloud sans dépendance locale, utilisez le modèle `flan-t5-small` par défaut.

### 5. Gérer les fichiers de données

Les fichiers PDF et index doivent être inclus dans le dépôt pour le déploiement Cloud :

```bash
# Ajouter les fichiers PDF au dépôt
git add corpus/*.pdf
git commit -m "Add corpus documents"

# Les index seront reconstruits automatiquement au premier lancement
```

## Alternative : Autres plateformes

### Railway / Render / Hugging Face Spaces

Si vous préférez une autre plateforme, les étapes sont similaires :

1. Créez un compte sur la plateforme
2. Connectez votre dépôt GitHub
3. Configurez le build command :
   ```bash
   pip install -r requirements.txt
   ```
4. Configurez le start command :
   ```bash
   streamlit run app.py --server.port=$PORT
   ```
5. Ajoutez les variables d'environnement nécessaires

## Dépannage

### Erreur : ModuleNotFoundError

Assurez-vous que `requirements.txt` est à jour et que toutes les dépendances sont listées.

### Erreur : Ollama non disponible

En environnement Cloud, Ollama n'est généralement pas disponible. Utilisez le modèle `flan-t5-small` en définissant :
```toml
DEFAULT_MODEL = "flan-t5-small"
```

### Erreur : Fichiers manquants

Les fichiers PDF du corpus doivent être dans le dossier `corpus/` et inclus dans le dépôt Git.

### Performance lente

Les index FAISS sont reconstruits au premier lancement. Cela peut prendre plusieurs minutes. Ensuite, l'application sera plus rapide.

## Mises à jour

Pour mettre à jour l'application après modification :

```bash
git add .
git commit -m "Description des modifications"
git push
```

Streamlit Cloud détectera automatiquement les changements et redéploiera l'application.

## Surveillance

Sur Streamlit Cloud, vous pouvez :
- Voir les logs en temps réel
- Surveiller l'utilisation des ressources
- Configurer des alertes
