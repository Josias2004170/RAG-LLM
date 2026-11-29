"""Module de génération de réponses avec LLM.

Supporte deux modèles :
- flan-t5-small : modèle léger Hugging Face pour tests rapides
- llama3:8b : modèle Llama 3 via Ollama pour les réponses de production
"""

from functools import lru_cache

import ollama
import torch
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer

from config import (
    FLAN_MODEL,
    LLAMA_MODEL,
    MODELS,
    MAX_INPUT_TOKENS,
    MAX_NEW_TOKENS,
    SEED,
    OLLAMA_KEEP_ALIVE,
    OLLAMA_TIMEOUT,
    OLLAMA_HOST,
)

_ollama = ollama.Client(host=OLLAMA_HOST, timeout=OLLAMA_TIMEOUT)


def build_prompt(question, context):
    return f"""You help migrants and refugees understand their rights and procedures
in the European Union.
IMPORTANT: Write the entire answer in French (français) only. Never answer in English.
Use only the context below. If it does not contain the answer, say:
"L'information n'est pas disponible dans les documents."
Use simple, respectful French and explain legal terms. Do not make assumptions
about the person's nationality, religion, or origin.

Context: {context}

Question: {question}

Answer in French:"""


@lru_cache(maxsize=1)
def load_flan():
    name = "google/flan-t5-small"
    tokenizer = AutoTokenizer.from_pretrained(name)
    model = AutoModelForSeq2SeqLM.from_pretrained(name)
    model.eval()
    return tokenizer, model


def _generate_flan(prompt, temperature):
    tokenizer, model = load_flan()
    inputs = tokenizer(
        prompt,
        return_tensors="pt",
        truncation=True,
        max_length=MAX_INPUT_TOKENS,
    )

    # Température 0 = décodage glouton (déterministe).
    if temperature > 0:
        torch.manual_seed(SEED)
        sampling = {"do_sample": True, "temperature": temperature}
    else:
        sampling = {"do_sample": False}

    with torch.inference_mode():
        outputs = model.generate(
            **inputs, max_new_tokens=MAX_NEW_TOKENS, **sampling
        )
    return tokenizer.decode(outputs[0], skip_special_tokens=True)


def _generate_llama(prompt, temperature):
    result = _ollama.generate(
        model=LLAMA_MODEL,
        prompt=prompt,
        keep_alive=OLLAMA_KEEP_ALIVE,
        options={
            "temperature": temperature,
            "seed": SEED,
            "num_predict": MAX_NEW_TOKENS,
        },
    )
    return result["response"].strip()


def generate_response(question, context="", model=FLAN_MODEL, temperature=0.0):
    """Génère une réponse. Lève ConnectionError si Ollama ne tourne pas."""
    prompt = build_prompt(question, context)
    if model == LLAMA_MODEL:
        return _generate_llama(prompt, temperature)
    if model == FLAN_MODEL:
        return _generate_flan(prompt, temperature)
    raise ValueError(f"Unknown model: {model}")
