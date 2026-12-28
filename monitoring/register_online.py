"""Registro de scorers en producción (monitorización online del agente).

Esqueleto comentado: registra los mismos SCORERS que usa la evaluación
offline (evaluation/scorers.py) sobre el agente desplegado, usando los
métodos .register() y .start() de la API de monitorización de Agent
Quality Monitoring de Databricks.
"""

# -----------------------------------------------------------------------------
# import sys
# from pathlib import Path
#
# REPO_ROOT = Path(__file__).resolve().parents[1]
# sys.path.insert(0, str(REPO_ROOT))
#
# from evaluation.scorers import SCORERS  # mismos scorers que en evaluación offline
#
# # 1. Registra cada scorer en producción (una vez por scorer).
# #    Reemplaza <nombre_agente> por el nombre del agente registrado en UC.
# for scorer in SCORERS:
#     scorer.register(model_name="<nombre_agente>")
#
# # 2. (Opcional) registra también el juez custom creado con make_judge:
# #    from evaluation.scorers import brevedad
# #    brevedad.register(model_name="<nombre_agente>")
#
# # 3. Arranca la monitorización online sobre el endpoint desplegado.
# #    Reemplaza <nombre_endpoint> por el Model Serving endpoint del agente.
# from databricks.rag_eval.monitoring import ManagedMonitor
#
# monitor = ManagedMonitor(
#     monitor_name="piloto-genie-monitor",
#     endpoint_name="<nombre_endpoint>",
#     experiment_name="<experimento_prod>",  # experiment_name_prod de src/config.yaml
# )
# monitor.start()
#
# print("Monitorización online iniciada con los scorers registrados.")
# -----------------------------------------------------------------------------
