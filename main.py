"""
Punto de entrada de la aplicación.

Uso:
    python main.py
"""

from ui.app import ChatApp


def main() -> None:
    app = ChatApp()
    app.mainloop()


if __name__ == "__main__":
    main()