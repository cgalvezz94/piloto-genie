"""Scorers de MLflow GenAI usados tanto en evaluación offline como en producción."""

from pathlib import Path

import yaml
from mlflow.genai import scorers

# El modelo juez se lee de src/config.yaml y se fija POR SCORER vía model=:
# en MLflow 3.12 no existe set_global_evaluator ni MLFLOW_GENAI_JUDGE_DEFAULT_MODEL.
CONFIG_PATH = Path(__file__).resolve().parents[1] / "src" / "config.yaml"
with open(CONFIG_PATH, encoding="utf-8") as f:
    _config = yaml.safe_load(f)

# Formato de URI esperado por los scorers: <provider>:/<model-name>
_judge_model = f"databricks:/{_config['judge_model_endpoint']}"

# ------------------------------------------------------------------
# Juez custom (LLM) "brevedad" — DESCOMENTADO Y ACTIVO.
# Nota de entorno: make_judge NO existe en MLflow 3.12 (este serverless);
# llega en MLflow >= 3.14 (p. ej. el 3.18 del notebook rag_practica).
# La vía soportada en 3.12 para un juez LLM con criterio propio es
# Guidelines con reglas propias:
brevedad = scorers.Guidelines(
    name="brevedad",
    guidelines=["La respuesta debe ser concisa y directa, sin información superflua."],
    model=_judge_model,
)

# Scorers de lógica programática (deterministas, sin LLM), en code_scorers.py.
from evaluation.code_scorers import CODE_SCORERS  # noqa: E402


# Scorers incluidos (los mismos se usan en evaluación offline en evaluation/run_eval.py
# y se registran en producción en monitoring/register_online.py).
SCORERS = [
    scorers.Correctness(model=_judge_model),
    scorers.Safety(model=_judge_model),
    # Guideline global: el mismo criterio para todas las filas, sin tocar el dataset.
    scorers.Guidelines(
        name="formato_respuesta",
        guidelines="La respuesta debe estar en español, ser breve y directa, y evitar información superflua.",
        model=_judge_model,
    ),
    # Guidelines por fila: lee las reglas de expectations.guidelines en el dataset JSONL.
    # Filas sin ese campo quedan sin score (null) en este scorer.
    scorers.ExpectationsGuidelines(model=_judge_model),
    # Juez custom (LLM) y scorers deterministas (@scorer):
    brevedad,
    *CODE_SCORERS,
]

# -----------------------------------------------------------------------------
# make_judge: NO existe en MLflow 3.12 (este serverless); llega en >= 3.14
# (p. ej. el 3.18 del notebook rag_practica). Referencia para ese entorno;
# en 3.12 el juez custom con criterio propio es Guidelines, definido arriba
# (brevedad). Por eso este bloque sigue comentado: descomentar aqui make_judge
# romperia el import en MLflow 3.12.
#
# from mlflow.genai.scorers import make_judge
#
# brevedad = make_judge(
#     name="brevedad",
#     instruction="Evalúa si la respuesta es concisa y responde sin información superflua.",
#     scoring_criteria="1: la respuesta es mucho más larga de lo necesario; 5: la respuesta es concisa y directa",
#     feedback="score",
#     model=_judge_model,  # mismo endpoint juez de src/config.yaml
#     examples=[
#         # {"inputs": {"question": "..."},
#         #  "outputs": {"response": "..."},
#         #  "expectations": "...",
#         #  "feedback": "..."},
#     ],
# )
#
# SCORERS.append(brevedad)  # ya incluido en la lista SCORERS de arriba

