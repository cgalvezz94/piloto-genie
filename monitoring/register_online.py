"""Monitorización online: registra los SCORERS de evaluación en producción.

Patrón actual de MLflow 3 (verificado en 3.12):
    scorer.register(name=..., experiment_id=...)   # asocia el scorer al experimento
    scorer.start(sampling_config=ScorerSamplingConfig(sample_rate=...))  # arranca el muestreo

Ejecutar SOLO después de desplegar el agente (monitoring/deploy.py), cuando
los traces de producción llegan a experiment_name_prod (src/config.yaml).
Límite: 20 scorers activos por experimento.
"""

import sys
from pathlib import Path

import mlflow
import yaml
from mlflow.genai.scorers import ScorerSamplingConfig

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT))
sys.path.insert(0, str(REPO_ROOT / "src"))

from evaluation.scorers import SCORERS  # noqa: E402  (los mismos del gate offline)

CONFIG_PATH = REPO_ROOT / "src" / "config.yaml"


def load_config() -> dict:
    with open(CONFIG_PATH, encoding="utf-8") as f:
        return yaml.safe_load(f)


def main() -> None:
    config = load_config()
    sample_rate = float(config.get("online_sample_rate", 0.5))
    exclude = set(config.get("online_exclude", []))

    # El agente desplegado traza a este experimento; se crea si no existe.
    experiment = mlflow.set_experiment(config["experiment_name_prod"])
    experiment_id = experiment.experiment_id

    for scorer in SCORERS:
        name = getattr(scorer, "name", None) or type(scorer).__name__
        if name in exclude:
            print(f"omitido (online_exclude): {name}")
            continue
        # 1. Asocia el scorer al experimento de producción.
        registered = scorer.register(name=name, experiment_id=experiment_id)
        # 2. Arranca la monitorización con el muestreo configurado.
        registered.start(
            name=name,
            experiment_id=experiment_id,
            sampling_config=ScorerSamplingConfig(sample_rate=sample_rate),
        )
        print(f"monitor activo: {name} (sample_rate={sample_rate})")

    print("Monitorización online iniciada.")


if __name__ == "__main__":
    main()
