# piloto-genie

this is a test

## Estructura del proyecto

```text
piloto-genie/
├── src/
│   ├── agent/               # stub legacy del agente (aún usado por run_eval.py)
│   │   ├── agent.py
│   │   ├── prompts.py
│   │   └── tools.py
│   └── config.yaml
├── evaluation/              # gate offline (independiente del framework del agente)
│   ├── datasets/
│   │   └── eval_v1.jsonl    # semilla histórica; dataset gestionado en UC
│   ├── scorers.py
│   ├── code_scorers.py
│   └── run_eval.py
├── monitoring/
│   ├── register_online.py   # registra los SCORERS online (.register/.start)
│   └── deploy.py            # vía legada (Model Registry), solo referencia
├── .github/
│   └── workflows/
│       └── eval_ci.yml
└── pyproject.toml
```

## El agente vive en otro repo

El agente (Agent Bricks: LangGraph sobre DurableAgentServer) se movió al repo

    https://github.com/cgalvezz94/agent-bricks

(Git folder del workspace: /Users/camilo.galvez@globant.com/agent-bricks).
Su agent.toml declara memoria, sesiones y trazado; los traces de producción
llegan al experimento piloto_genie_prod (mismo valor que experiment_name_prod
de src/config.yaml), que monitoring/register_online.py monitoriza.

Ciclo: agentbricks dev (local) → gate offline (evaluation/run_eval.py) →
agentbricks deploy → monitorización online (monitoring/register_online.py).

Requisitos previos para dev/deploy: `databricks auth login --profile <name>`
y el preview de workspace "Agent Memory Sessions" habilitado por un admin.


