# Assistant Migrants - Application Professionnelle

Application professionnelle d'assistance pour les migrants et réfugiés basée sur les directives de l'Union européenne, avec analyse multicritère des performances.

## Fonctionnalités

### Assistant Migrants
- Recherche sémantique dans les documents officiels (directives UE, guide du HCR)
- Génération de réponses avec LLM (Llama 3 ou Flan-T5)
- Évaluation de la qualité des réponses (BLEU, ROUGE, similarité sémantique)
- Détection de biais et estimation énergétique

### Analyse Multicritère
- Comparaison des configurations RAG+LLM
- Méthodes d'analyse : RIM, TOPSIS, VIKOR
- Analyse de robustesse et sensibilité
- Scénarios de pondération personnalisés

## Installation

### Prérequis
- Python 3.12 ou supérieur
- pip

### Installation des dépendances

```bash
pip install -r requirements.txt
```

### Configuration

Copiez le fichier `.env.example` en `.env` et ajustez les variables selon votre environnement :

```bash
cp .env.example .env
```

## Lancement

### Application principale (Assistant Migrants)

```bash
streamlit run app.py
```

### Application unifiée

```bash
streamlit run app_principal.py
```

### Analyse multicritère

```bash
streamlit run pages/2_Analyse_Multicritere.py
```

## Structure du projet

```
.
├── app.py                      # Application Assistant Migrants
├── app_principal.py            # Application unifiée
├── config.py                   # Configuration centralisée
├── requirements.txt            # Dépendances Python
├── .env.example               # Exemple de configuration
├── corpus/                    # Documents PDF
├── index/                     # Index FAISS
├── results/                   # Résultats des analyses
├── pages/                     # Pages Streamlit supplémentaires
│   └── 2_Analyse_Multicritere.py
├── multicriteria/            # Module d'analyse multicritère
├── rag.py                     # Module RAG
├── llm.py                     # Module LLM
├── evaluation.py              # Module d'évaluation
└── ...
```

## Déploiement Cloud

### Streamlit Cloud

Cette application est prête pour le déploiement sur Streamlit Cloud.

1. **Préparer le dépôt Git**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   ```

2. **Connecter à Streamlit Cloud**
   - Créez un compte sur [streamlit.io](https://streamlit.io)
   - Connectez votre dépôt GitHub
   - Sélectionnez ce dépôt

3. **Configurer les variables d'environnement**
   Dans les paramètres de votre application sur Streamlit Cloud, ajoutez :
   - `OLLAMA_HOST` : URL du serveur Ollama (si utilisé)
   - `OLLAMA_TIMEOUT` : Timeout en secondes (défaut: 300)
   - `DEFAULT_MODEL` : Modèle par défaut (défaut: google/flan-t5-small)

4. **Déployer**
   - Cliquez sur "Deploy"
   - L'application sera automatiquement construite et déployée

### Notes de déploiement

- **Ollama** : Pour utiliser Llama 3, un serveur Ollama doit être accessible. En environnement Cloud, vous pouvez :
  - Utiliser un service Ollama distant
  - Ou utiliser le modèle Flan-T5 (plus léger, pas besoin d'Ollama)
  
- **Stockage** : Les fichiers PDF et index sont stockés localement. Pour un déploiement Cloud :
  - Les fichiers de corpus doivent être inclus dans le dépôt
  - Les index seront reconstruits au premier lancement
  - Le stockage temporaire n'est pas persistant entre les redémarrages

## Configuration

### Variables d'environnement

- `OLLAMA_HOST` : Hôte du serveur Ollama (défaut: http://localhost:11434)
- `OLLAMA_TIMEOUT` : Timeout Ollama en secondes (défaut: 300)
- `DEFAULT_MODEL` : Modèle LLM par défaut (défaut: google/flan-t5-small)
- `LLAMA_MODEL` : Modèle Llama 3 (défaut: llama3.2:3b)
- `EMBEDDING_MODEL` : Modèle d'embeddings (défaut: sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2)

## Avertissement

Cette application est fournie à titre informatif uniquement. Les réponses sont basées sur des textes officiels mais peuvent contenir des erreurs ou être obsolètes. Ceci ne constitue pas un avis juridique. Vérifiez toujours les informations auprès de l'administration ou d'une association spécialisée.

## Licence

Ce projet est destiné à un usage académique et éducatif.

## Support

Pour toute question ou problème, veuillez contacter l'équipe de développement.
