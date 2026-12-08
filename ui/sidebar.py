"""
Barra lateral izquierda: título, botón 'Nuevo Chat' e historial (visual).
"""

from collections.abc import Callable
import customtkinter as ctk

from config import (
    COLOR_ACCENT,
    COLOR_ACCENT_HOVER,
    COLOR_SIDEBAR,
    COLOR_TEXT,
    SIDEBAR_WIDTH,
    DEFAULT_MODEL,
)


class Sidebar(ctk.CTkFrame):
    """Panel lateral con acciones de la app."""

    def __init__(
        self,
        master,
        on_new_chat: Callable[[], None],
    ) -> None:
        super().__init__(master, width=SIDEBAR_WIDTH, corner_radius=0,
                         fg_color=COLOR_SIDEBAR)
        self.grid_propagate(False)  # Ancho fijo

        self._on_new_chat = on_new_chat
        self._build()

    # ------------------------------------------------------------------
    def _build(self) -> None:
        # Título
        ctk.CTkLabel(
            self, text="💬  Mis Chats",
            font=("Segoe UI", 18, "bold"),
            text_color=COLOR_TEXT, anchor="w",
        ).pack(fill="x", padx=18, pady=(22, 12))

        # Botón Nuevo Chat
        ctk.CTkButton(
            self, text="＋  Nuevo Chat",
            fg_color=COLOR_ACCENT, hover_color=COLOR_ACCENT_HOVER,
            text_color="white", corner_radius=10, height=42,
            font=("Segoe UI", 14, "bold"),
            command=self._on_new_chat,
        ).pack(fill="x", padx=14, pady=(0, 22))

        # Encabezado historial
        ctk.CTkLabel(
            self, text="Historial",
            font=("Segoe UI", 12, "bold"),
            text_color="#888888", anchor="w",
        ).pack(fill="x", padx=20, pady=(0, 6))

        # Placeholder de conversaciones
        for i in range(1, 6):
            ctk.CTkButton(
                self, text=f"   Conversación {i}",
                fg_color="transparent", hover_color="#2a2a2a",
                text_color="#bbbbbb", anchor="w",
                corner_radius=8, height=36,
                font=("Segoe UI", 13),
            ).pack(fill="x", padx=10, pady=2)

        # Footer con el modelo activo
        ctk.CTkLabel(
            self, text=f"Modelo:\n{DEFAULT_MODEL}",
            font=("Segoe UI", 11), text_color="#777777",
            wraplength=230, justify="left",
        ).pack(side="bottom", fill="x", padx=18, pady=16)