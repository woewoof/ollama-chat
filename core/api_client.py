"""
Cliente HTTP para comunicarse con el API local de Ollama.

Expone una función generadora `stream_chat()` que va entregando los tokens
de la respuesta conforme llegan (NDJSON línea por línea).
"""

from collections.abc import Iterator
import json
import requests

from config import OLLAMA_URL, REQUEST_TIMEOUT


class OllamaError(Exception):
    """Error genérico al hablar con Ollama."""


def stream_chat(
    model: str,
    messages: list[dict],
    temperature: float = 0.7,
) -> Iterator[str]:
    """
    Realiza una petición POST a Ollama con stream=True y devuelve los
    fragmentos de texto conforme llegan.

    Args:
        model:        Nombre del modelo (ej. "unclemusclez/llama3.2-uncensored").
        messages:     Historial completo en formato [{"role": ..., "content": ...}].
        temperature:  Creatividad del modelo (0.0 - 1.0).

    Yields:
        Cada chunk de texto (str) generado por el modelo.

    Raises:
        OllamaError: si hay un problema de conexión o el servidor responde mal.
    """
    payload = {
        "model": model,
        "messages": messages,
        "stream": True,
        "options": {"temperature": temperature},
    }

    try:
        with requests.post(
            OLLAMA_URL, json=payload, stream=True, timeout=REQUEST_TIMEOUT
        ) as response:
            response.raise_for_status()

            # Ollama devuelve NDJSON: un JSON por línea
            for raw_line in response.iter_lines(decode_unicode=True):
                if not raw_line:
                    continue

                try:
                    data = json.loads(raw_line)
                except json.JSONDecodeError:
                    continue  # Ignora líneas corruptas

                chunk = data.get("message", {}).get("content", "")
                if chunk:
                    yield chunk

                if data.get("done"):
                    break

    except requests.exceptions.ConnectionError as exc:
        raise OllamaError(
            "No se pudo conectar con Ollama.\n"
            "Verifica que esté corriendo con `ollama serve` en "
            "http://localhost:11434"
        ) from exc
    except requests.exceptions.RequestException as exc:
        raise OllamaError(f"Error de red: {exc}") from exc