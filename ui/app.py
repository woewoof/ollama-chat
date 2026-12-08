"""
Ventana principal: une el sidebar con el área de chat y orquesta la
lógica de conversación (envío, streaming en hilo, historial).
"""

import threading
import customtkinter as ctk

from config import (
    COLOR_BG,
    DEFAULT_MODEL,
    SYSTEM_PROMPT,
    WINDOW_MIN_SIZE,
    WINDOW_SIZE,
)
from core.api_client import OllamaError, stream_chat
from ui.chat_area import ChatArea
from ui.sidebar import Sidebar

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")


class ChatApp(ctk.CTk):
    """Aplicación principal."""

    def __init__(self) -> None:
        super().__init__()

        self.title("Ollama Chat — Local AI")
        self.geometry(WINDOW_SIZE)
        self.minsize(*WINDOW_MIN_SIZE)
        self.configure(fg_color=COLOR_BG)

        # Estado de la conversación
        self.messages: list[dict] = [
            {"role": "system", "content": SYSTEM_PROMPT}
        ]
        self.is_generating: bool = False

        # Layout
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.sidebar = Sidebar(self, on_new_chat=self.new_chat)
        self.sidebar.grid(row=0, column=0, sticky="nsw")

        self.chat_area = ChatArea(self, on_send=self.handle_send)
        self.chat_area.grid(row=0, column=1, sticky="nsew")

        # Bienvenida
        self.chat_area.add_bubble(
            f"¡Hola! 👋 Soy tu asistente local corriendo «{DEFAULT_MODEL}».\n"
            "Escríbeme lo que necesites.",
            role="assistant",
        )

    # ------------------------------------------------------------------
    # Envío de mensajes
    # ------------------------------------------------------------------
    def handle_send(self, text: str) -> None:
        """Pinta el mensaje del usuario y lanza el streaming en un hilo."""
        if self.is_generating:
            return

        self.chat_area.add_bubble(text, role="user")
        self.messages.append({"role": "user", "content": text})

        # Burbuja vacía de la IA (se rellena con el streaming)
        ai_bubble = self.chat_area.add_bubble("▋", role="assistant")

        self.is_generating = True
        self.chat_area.set_busy(True)

        threading.Thread(
            target=self._stream_worker,
            args=(ai_bubble,),
            daemon=True,
        ).start()

    # ------------------------------------------------------------------
    # Worker (hilo secundario) — NO toca widgets directamente
    # ------------------------------------------------------------------
    def _stream_worker(self, ai_bubble) -> None:
        """Consume el stream del API y actualiza la UI vía `self.after`."""
        full_text = ""
        try:
            for chunk in stream_chat(DEFAULT_MODEL, self.messages):
                full_text += chunk
                # Saltar al hilo principal para tocar el widget
                self.after(0, ai_bubble.set_text, full_text)

            self.messages.append({"role": "assistant", "content": full_text})

        except OllamaError as exc:
            self.after(0, ai_bubble.set_text, f"⚠️  {exc}")
        except Exception as exc:  # noqa: BLE001
            self.after(0, ai_bubble.set_text, f"⚠️  Error inesperado: {exc}")
        finally:
            self.after(0, self._on_done)

    def _on_done(self) -> None:
        self.is_generating = False
        self.chat_area.set_busy(False)

    # ------------------------------------------------------------------
    def new_chat(self) -> None:
        """Reinicia el estado y limpia la pantalla."""
        if self.is_generating:
            return
        self.chat_area.clear()
        self.messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        self.chat_area.add_bubble(
            "🆕  Nuevo chat iniciado. ¿En qué te ayudo?",
            role="assistant",
        )