"""
Widget reutilizable: una burbuja de chat individual.

Encapsula el frame + label y sabe pintarse como "usuario" (derecha, azul)
o "asistente" (izquierda, gris).
"""

from collections.abc import Callable
import customtkinter as ctk

from config import (
    COLOR_BUBBLE_AI,
    COLOR_BUBBLE_USER,
    COLOR_TEXT,
    BUBBLE_WRAP,
)


class MessageBubble:
    """Burbuja de chat que se auto-coloca en un frame padre."""

    def __init__(
        self,
        parent: ctk.CTkFrame,
        text: str,
        role: str,
        on_update: Callable[[], None] | None = None,
    ) -> None:
        """
        Args:
            parent:     Frame contenedor (normalmente el chat scrollable).
            text:       Texto inicial de la burbuja.
            role:       "user" o "assistant".
            on_update:  Callback opcional que se dispara cada vez que el
                        texto se actualiza (útil para auto-scroll).
        """
        self._on_update = on_update

        # Fila contenedora que ocupa todo el ancho
        row = ctk.CTkFrame(parent, fg_color="transparent")
        row.pack(fill="x", padx=20, pady=8)

        # Elegir lado + color según el rol
        if role == "user":
            bubble_color = COLOR_BUBBLE_USER
            text_color = "white"
            side = "right"
            anchor = "e"
        else:
            bubble_color = COLOR_BUBBLE_AI
            text_color = COLOR_TEXT
            side = "left"
            anchor = "w"

        bubble = ctk.CTkFrame(row, fg_color=bubble_color, corner_radius=16)
        bubble.pack(side=side, anchor=anchor)

        self.label = ctk.CTkLabel(
            bubble,
            text=text,
            wraplength=BUBBLE_WRAP,
            justify="left",
            text_color=text_color,
            font=("Segoe UI", 14),
        )
        self.label.pack(padx=14, pady=10)

    # ------------------------------------------------------------------
    def set_text(self, text: str) -> None:
        """Actualiza el texto (usado durante el streaming)."""
        self.label.configure(text=text)
        if self._on_update:
            self._on_update()