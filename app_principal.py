"""Application unifiée - Assistant Migrants et Analyse Multicritère.

Cette application centralisée permet d'accéder à deux fonctionnalités principales :
1. Assistant Migrants : Posez des questions sur les directives UE
2. Analyse Multicritère : Comparez les configurations RAG+LLM

Lancement :
    streamlit run app_principal.py
"""

import streamlit as st
from pathlib import Path

# Configuration de la page
st.set_page_config(
    page_title="Assistant Migrants - Application Unifiée",
    layout="wide",
)

# Navigation principale
st.title("Assistant Migrants - Application Unifiée")
st.caption("Plateforme d'assistance pour les migrants et analyse de performance")

st.markdown("""
## Fonctionnalités disponibles

### 1. Assistant Migrants
Recherche documentaire et génération de réponses basées sur les directives de l'Union européenne.

**Pour lancer l'application :**
```bash
streamlit run app.py
```

**Fonctionnalités :**
- Recherche sémantique dans les documents officiels
- Génération de réponses avec LLM (Llama 3 ou Flan-T5)
- Évaluation de la qualité des réponses (BLEU, ROUGE, similarité sémantique)
- Gestion des documents et construction d'index

---

### 2. Analyse Multicritère
Comparaison des configurations RAG+LLM selon plusieurs critères de performance.

**Pour lancer l'application :**
```bash
streamlit run pages/2_Analyse_Multicritere.py
```

**Fonctionnalités :**
- Classement avec RIM, TOPSIS, VIKOR
- Analyse de la matrice de décision
- Comparaison des méthodes
- Analyse de robustesse (Monte-Carlo)
- Scénarios de pondération personnalisés

---

## Structure du projet

```
.
├── app.py                      # Application Assistant Migrants
├── config.py                   # Configuration centralisée
├── requirements.txt            # Dépendances Python
├── pages/
│   └── 2_Analyse_Multicritere.py  # Application Analyse Multicritère
├── multicriteria/            # Module d'analyse multicritère
├── corpus/                    # Documents PDF
├── index/                     # Index FAISS
├── results/                   # Résultats des analyses
├── rag.py                     # Module RAG
├── llm.py                     # Module LLM
└── evaluation.py              # Module d'évaluation
```

## Configuration

Le fichier `config.py` centralise tous les paramètres de configuration. Vous pouvez personnaliser les variables d'environnement dans un fichier `.env` :

```bash
cp .env.example .env
```

## Avertissement

Cette application est fournie à titre informatif uniquement. Les réponses sont basées sur des textes officiels mais peuvent contenir des erreurs ou être obsolètes. Ceci ne constitue pas un avis juridique. Vérifiez toujours les informations auprès de l'administration ou d'une association spécialisée.
""")

st.divider()
st.caption(
    "Application professionnelle pour l'assistance aux migrants. "
    "Pour plus d'informations, consultez le fichier README.md."
)
