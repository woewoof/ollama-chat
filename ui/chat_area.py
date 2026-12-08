"""
Área principal: lista scrollable de mensajes + caja de input inferior.
"""

from collections.abc import Callable
import customtkinter as ctk

from config import (
    COLOR_ACCENT,
    COLOR_ACCENT_HOVER,
    COLOR_BG,
    COLOR_INPUT_BG,
    COLOR_TEXT,
)
from ui.message_bubble import MessageBubble


class ChatArea(ctk.CTkFrame):
    """Contenedor de mensajes y input inferior."""

    def __init__(
        self,
        master,
        on_send: Callable[[str], None],
    ) -> None:
        super().__init__(master, fg_color=COLOR_BG, corner_radius=0)
        self._on_send = on_send

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self._build_messages_view()
        self._build_input_bar()

    # ------------------------------------------------------------------
    def _build_messages_view(self) -> None:
        self.chat_frame = ctk.CTkScrollableFrame(
            self, fg_color=COLOR_BG, corner_radius=0,
        )
        self.chat_frame.grid(row=0, column=0, sticky="nsew")

    def _build_input_bar(self) -> None:
        container = ctk.CTkFrame(self, fg_color="transparent")
        container.grid(row=1, column=0, sticky="ew", padx=24, pady=(6, 20))
        container.grid_columnconfigure(0, weight=1)

        self.input_entry = ctk.CTkEntry(
            container,
            placeholder_text="Escribe un mensaje…",
            height=48, corner_radius=24,
            fg_color=COLOR_INPUT_BG, border_width=0,
            text_color=COLOR_TEXT, font=("Segoe UI", 14),
        )
        self.input_entry.grid(row=0, column=0, sticky="ew", padx=(0, 10))
        self.input_entry.bind("<Return>", lambda _e: self._emit_send())
        self.input_entry.focus_set()

        self.send_button = ctk.CTkButton(
            container, text="➤", width=48, height=48,
            corner_radius=24, fg_color=COLOR_ACCENT,
            hover_color=COLOR_ACCENT_HOVER,
            font=("Segoe UI", 18, "bold"),
            command=self._emit_send,
        )
        self.send_button.grid(row=0, column=1)

    # ------------------------------------------------------------------
    # API pública
    # ------------------------------------------------------------------
    def add_bubble(self, text: str, role: str) -> MessageBubble:
        """Añade una nueva burbuja al final de la conversación."""
        bubble = MessageBubble(
            self.chat_frame, text, role, on_update=self.scroll_to_bottom
        )
        self.scroll_to_bottom()
        return bubble

    def clear(self) -> None:
        """Elimina todas las burbujas."""
        for widget in self.chat_frame.winfo_children():
            widget.destroy()

    def get_input(self) -> str:
        """Devuelve y limpia el contenido del input."""
        text = self.input_entry.get().strip()
        self.input_entry.delete(0, "end")
        return text

    def set_busy(self, busy: bool) -> None:
        """Bloquea/desbloquea el input mientras la IA responde."""
        if busy:
            self.send_button.configure(state="disabled", text="…")
        else:
            self.send_button.configure(state="normal", text="➤")
            self.input_entry.focus_set()

    def scroll_to_bottom(self) -> None:
        """Fuerza el scroll al final."""
        self.chat_frame.update_idletasks()
        try:
            self.chat_frame._parent_canvas.yview_moveto(1.0)
        except AttributeError:
            pass

    # ------------------------------------------------------------------
    def _emit_send(self) -> None:
        text = self.get_input()
        if text:
            self._on_send(text)