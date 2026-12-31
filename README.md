# piloto-genie

this is a test

## Estructura del proyecto

```text
piloto-genie/
├── agent-bricks/            # Agente en Agent Bricks (despliegue recomendado)
│   ├── agent.toml           #   recursos declarativos (memoria, sesiones, trazado)
│   ├── agent/               #   agente LangGraph + tools + MCP
│   ├── runtime/             #   DurableAgentServer (invoke/recover/UI)
│   ├── tests/
│   └── ui/                  #   chat app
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
│   └── deploy.py            # vía legada (Model Registry); superada por agentbricks deploy
├── .github/
│   └── workflows/
│       └── eval_ci.yml
└── pyproject.toml
```

## Agente y despliegue (Agent Bricks)

El agente vive en `agent-bricks/` (LangGraph sobre el runtime durable de
Agent Bricks). Ciclo: `agentbricks dev` (local) → gate offline
(`evaluation/run_eval.py`) → `agentbricks deploy` → monitorización online
(`monitoring/register_online.py`). Los traces de producción llegan al
experimento `piloto_genie_prod` (ver `[tracing]` en `agent-bricks/agent.toml`).

Requisitos previos para dev/deploy: `databricks auth login --profile <name>`
y el preview de workspace "Agent Memory Sessions" habilitado por un admin.


