"""Configuration centralisée de l'application.

Ce fichier centralise tous les paramètres de configuration pour faciliter
le déploiement et la maintenance. Les variables d'environnement sont prioritaires
sur les valeurs par défaut.
"""

import os
from pathlib import Path
from typing import List

# Chemins de base
BASE_DIR = Path(__file__).resolve().parent
CORPUS_DIR = BASE_DIR / "corpus"
INDEX_ROOT = BASE_DIR / "index"
RESULTS_DIR = BASE_DIR / "results"
DATA_DIR = BASE_DIR / "data"

# Configuration RAG
EMBEDDING_MODEL = os.getenv(
    "EMBEDDING_MODEL",
    "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
)
CHUNK_SIZES: List[int] = [50, 100, 300, 500, 1000]
TOP_K_VALUES: List[int] = [1, 2, 5, 8, 10]
DEFAULT_CHUNK_SIZE = 300
DEFAULT_TOP_K = 2
OVERLAP_RATIO = 0.2
MIN_CHUNK_WORDS = 25
SIMILARITY_THRESHOLD = 0.40
NO_INFO_ANSWER = "L'information n'est pas disponible dans les documents."

# Configuration LLM
FLAN_MODEL = "google/flan-t5-small"
LLAMA_MODEL = os.getenv("LLAMA_MODEL", "llama3.2:3b")
LLAMA_LIGHT_MODEL = os.getenv("LLAMA_LIGHT_MODEL", LLAMA_MODEL)
DEFAULT_MODEL = os.getenv("DEFAULT_MODEL", FLAN_MODEL)
MODELS = list(dict.fromkeys([FLAN_MODEL, LLAMA_MODEL, LLAMA_LIGHT_MODEL]))

MAX_INPUT_TOKENS = 512
MAX_NEW_TOKENS = 150
SEED = 42
OLLAMA_KEEP_ALIVE = "30m"
OLLAMA_TIMEOUT = int(os.getenv("OLLAMA_TIMEOUT", "300"))
OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")

# Configuration evaluation
TEST_SET_PATH = BASE_DIR / "test_set.csv"
RESULTATS_POUR_D_PATH = RESULTS_DIR / "resultats_pour_D.csv"

# Configuration analyse multicritère
SCENARIOS = ["uniforme", "qualite", "rapidite", "equite_env", "personnalise"]
DEFAULT_VIKOR_V = 0.5

# Configuration application
APP_TITLE = "Assistant Migrants - Directives UE"
APP_DESCRIPTION = "Assistant intelligent pour les migrants et réfugiés basé sur les directives de l'Union européenne"

# Création des répertoires nécessaires
for directory in [CORPUS_DIR, INDEX_ROOT, RESULTS_DIR, DATA_DIR]:
    directory.mkdir(exist_ok=True)
