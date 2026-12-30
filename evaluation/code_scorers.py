"""Scorers de lógica programática (@scorer): deterministas y sin llamadas a LLM.

Conviven con los jueces LLM de scorers.py: puntúan lo que se puede verificar
mecánicamente (longitud, idioma, formato). Son estables commit a commit
(ideales para CI) y sirven de referencia para medir el acuerdo con los jueces LLM.
"""

import re

from mlflow.genai import scorer

MAX_PALABRAS = 80

# Palabras funcionales frecuentes del español (heurística léxica mínima).
_PALABRAS_ES = {
    "el", "la", "los", "las", "de", "que", "y", "en", "un", "una",
    "para", "con", "del", "es", "son", "no", "se", "por",
}


def _texto_de(outputs) -> str:
    """Extrae la respuesta tanto si outputs es dict como si es string."""
    if isinstance(outputs, dict):
        return str(outputs.get("response", ""))
    return str(outputs)


@scorer
def longitud_razonable(outputs) -> bool:
    """True si la respuesta existe y tiene entre 1 y MAX_PALABRAS palabras."""
    n = len(_texto_de(outputs).split())
    return 0 < n <= MAX_PALABRAS


@scorer
def respuesta_en_espanol(outputs) -> bool:
    """True si la respuesta parece estar en español (heurística léxica)."""
    texto = _texto_de(outputs).lower()
    if not texto.strip():
        return False
    if any(caracter in texto for caracter in "áéíóúñü¿¡"):
        return True
    palabras = set(re.findall(r"\w+", texto))
    return len(palabras & _PALABRAS_ES) >= 2


CODE_SCORERS = [longitud_razonable, respuesta_en_espanol]
