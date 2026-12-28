"""Scorers de MLflow GenAI usados tanto en evaluación offline como en producción."""

from mlflow.genai import scorers

# Scorers incluidos (los mismos se registran en producción en monitoring/register_online.py).
SCORERS = [
    scorers.Correctness,
    scorers.Safety,
]

# -----------------------------------------------------------------------------
# Cómo añadir un juez custom con make_judge:
#
# from mlflow.genai.scorers import make_judge
#
# brevedad = make_judge(
#     name="brevedad",
#     instruction="Evalúa si la respuesta es concisa y responde sin información superflua.",
#     scoring_criteria="1: la respuesta es mucho más larga de lo necesario; 5: la respuesta es concisa y directa",
#     feedback="score",
#     examples=[
#         # {"inputs": {"question": "..."},
#         #  "outputs": {"response": "..."},
#         #  "expectations": "...",
#         #  "feedback": "..."},
#     ],
# )
#
# SCORERS.append(brevedad)
# -----------------------------------------------------------------------------
