"""Evaluación offline del agente del piloto Genie con mlflow.genai.evaluate."""

import json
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
EVAL_DATA_PATH = REPO_ROOT / "evaluation" / "datasets" / "eval_v1.jsonl"


def load_config() -> dict:
    """Carga src/config.yaml."""
    with open(CONFIG_PATH, encoding="utf-8") as f:
        return yaml.safe_load(f)


def load_eval_data() -> list:
    """Lee el dataset JSONL de evaluación (una entrada por línea)."""
    data = []
    with open(EVAL_DATA_PATH, encoding="utf-8") as f:
        for line in f:
            if line.strip():
                data.append(json.loads(line))
    return data


def main() -> None:
    config = load_config()
    data = load_eval_data()

    # El experimento de evaluación y el juez se configuran en src/config.yaml.
    mlflow.set_experiment(config["experiment_name_eval"])
    if config.get("judge_model_endpoint"):
        mlflow.set_global_evaluator(config["judge_model_endpoint"])

    results = evaluate(
        predict_fn=predict_fn,
        data=data,
        scorers=SCORERS,
    )

    print(f"run_id: {results.run_id}")
    print(f"metrics: {results.metrics}")


if __name__ == "__main__":
    main()
