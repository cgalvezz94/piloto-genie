"""Esqueleto mínimo del agente del piloto Genie."""

import mlflow


@mlflow.trace
def predict_fn(inputs: dict) -> dict:
    """Punto de entrada del agente (compatible con mlflow.genai.evaluate).

    Args:
        inputs: diccionario con la solicitud, p. ej. {"question": "..."}.

    Returns:
        Diccionario serializable en JSON con la respuesta, p. ej. {"response": "..."}.
    """
    # TODO: construir el prompt (src/agent/prompts.py), invocar herramientas
    # (src/agent/tools.py) y llamar al LLM configurado en src/config.yaml.
    question = inputs.get("question", "")
    return {"response": f"TODO: implementar respuesta del agente para: {question}"}
