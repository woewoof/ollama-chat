"""
Configuración global de la aplicación: URL del API, modelo por defecto,
paleta de colores y textos base.
"""

# ---------------------------------------------------------------------------
# Ollama API
# ---------------------------------------------------------------------------
OLLAMA_URL: str = "http://localhost:11434/api/chat"
DEFAULT_MODEL: str = "dolphin-llama3:8b"
SYSTEM_PROMPT: str = "Eres un asistente útil, claro y conciso. Responde en español."
REQUEST_TIMEOUT: int = 300  # segundos

# ---------------------------------------------------------------------------
# Paleta (estilo ChatGPT oscuro)
# ---------------------------------------------------------------------------
COLOR_BG: str           = "#212121"
COLOR_SIDEBAR: str      = "#171717"
COLOR_BUBBLE_USER: str  = "#2563eb"
COLOR_BUBBLE_AI: str    = "#2f2f2f"
COLOR_TEXT: str         = "#ececec"
COLOR_TEXT_MUTED: str   = "#888888"
COLOR_INPUT_BG: str     = "#2f2f2f"
COLOR_ACCENT: str       = "#10a37f"
COLOR_ACCENT_HOVER: str = "#0d8a6a"

# ---------------------------------------------------------------------------
# Dimensiones de la UI
# ---------------------------------------------------------------------------
WINDOW_SIZE: str = "1100x720"
WINDOW_MIN_SIZE: tuple[int, int] = (820, 520)
SIDEBAR_WIDTH: int = 260
BUBBLE_WRAP: int = 560