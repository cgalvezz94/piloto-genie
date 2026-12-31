"""Despliegue del agente — VÍA LEGADA (Model Registry), solo referencia.

El despliegue recomendado es agentbricks deploy en el repo dedicado:
    https://github.com/cgalvezz94/agent-bricks
(Git folder del workspace: /Users/camilo.galvez@globant.com/agent-bricks).
El CLI empaqueta, provisiona los recursos declarados en agent.toml (memoria,
sesiones, trazado) y despliega al Databricks agent runtime sin pasar por
Model Registry.

Este módulo se conserva como referencia del camino clásico
(log_model -> Model Registry -> alias -> serving endpoint).

Flujo (ejecutar solo cuando el agente real esté implementado y haya pasado
el gate offline de evaluation/run_eval.py):

    piloto-genie/ (Git)
        └─ 1. log_model      -> empaqueta el código del agente (models-from-code)
        └─ 2. register_model -> crea la model version en UC Model Registry
        └─ 3. set_alias      -> promueve esa versión al alias "champion" (la que pasó el gate)
        └─ 4. deploy         -> crea/actualiza el Model Serving endpoint

Este módulo NO genera el artefacto todavía: predict_fn es un stub. Cuando el
agente real exista, completa el paso 1 y descomenta el flujo en main().
"""

import sys
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT))
sys.path.insert(0, str(REPO_ROOT / "src"))

CONFIG_PATH = REPO_ROOT / "src" / "config.yaml"


def load_config() -> dict:
    """Carga src/config.yaml (registered_model_name, agent_alias, agent_endpoint_name)."""
    with open(CONFIG_PATH, encoding="utf-8") as f:
        return yaml.safe_load(f)


# -----------------------------------------------------------------------------
# def main() -> None:
#     import mlflow
#     from mlflow import MlflowClient
#     # from databricks.agents import deploy  # paso 4; databricks-agents ya es dependencia
#
#     config = load_config()
#     model_name = config["registered_model_name"]
#
#     # 1. Empaqueta el agente (models-from-code): el artefacto referencia el
#     #    código (src/agent/) en vez de serializarlo. Requiere el agente real.
#     # info = mlflow.pyfunc.log_model(
#     #     name="agent",
#     #     python_model="src/agent/agent.py",
#     #     code_paths=["src/agent"],
#     #     pip_requirements=["mlflow", "pyyaml", "databricks-agents"],
#     # )
#
#     # 2. Registra la versión en UC Model Registry.
#     # version = mlflow.register_model(info.model_uri, model_name)
#
#     # 3. Promueve a "champion" la versión que pasó el gate.
#     # MlflowClient().set_registered_model_alias(
#     #     name=model_name, alias=config["agent_alias"], version=version.version
#     # )
#
#     # 4. Crea/actualiza el serving endpoint que traza a experiment_name_prod.
#     # deploy(model_name=model_name)
#     # print(f"Endpoint '{config['agent_endpoint_name']}' desplegado.")
#
#
# if __name__ == "__main__":
#     main()
# -----------------------------------------------------------------------------
