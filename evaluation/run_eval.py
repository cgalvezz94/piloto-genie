"""Evaluación offline del agente del piloto Genie con mlflow.genai.evaluate.

Nota: usa el dataset gestionado de MLflow (tabla UC); requiere conectividad
con Databricks (en CI son necesarios DATABRICKS_HOST/TOKEN y, si el servicio
de datasets lo pide, una sesión remota vía databricks-connect).
"""

import sys
from pathlib import Path

import mlflow
import yaml
from mlflow.genai import evaluate

# Raíz del repositorio (piloto-genie/) para poder importar src/ y evaluation/.
REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT))
sys.path.insert(0, str(REPO_ROOT / "src"))

from agent.agent import predict_fn  # noqa: E402
from evaluation.scorers import SCORERS  # noqa: E402


CONFIG_PATH = REPO_ROOT / "src" / "config.yaml"


def load_config() -> dict:
    """Carga src/config.yaml."""
    with open(CONFIG_PATH, encoding="utf-8") as f:
        return yaml.safe_load(f)


def load_eval_data(dataset_name: str) -> list:
    """Carga el dataset gestionado de MLflow (tabla UC versionada).

    El JSONL original (evaluation/datasets/eval_v1.jsonl) queda como semilla
    histórica; la fuente de verdad ahora es la tabla UC (versionada, con
    dataset_record_id por fila).
    """
    from mlflow.genai.datasets import get_dataset

    df = get_dataset(dataset_name).to_df()
    return df[["inputs", "expectations"]].to_dict(orient="records")


def main() -> None:
    config = load_config()
    data = load_eval_data(config["eval_dataset_name"])

    # El experimento se configura en src/config.yaml; el modelo juez se fija
    # por scorer en evaluation/scorers.py (MLflow 3.12 no soporta juez global).
    mlflow.set_experiment(config["experiment_name_eval"])

    results = evaluate(
        predict_fn=predict_fn,
        data=data,
        scorers=SCORERS,
    )

    print(f"run_id: {results.run_id}")
    print(f"metrics: {results.metrics}")


if __name__ == "__main__":
    main()
