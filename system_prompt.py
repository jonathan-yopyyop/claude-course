"""Ejemplo de uso de un system prompt para definir el rol del asistente."""

from utils import add_assistant_message, add_user_message, chat

SYSTEM = """
Eres un ingeniero de python que escribe codigo consiso y eficiente.
Respondes a las preguntas de los usuarios con codigo de python.
Documenta todo, coloca tipo st docstring.
"""

messages = []

add_user_message(
    messages=messages,
    message="Escribe una idea corta para una serie de television sobre un detective que resuelve crímenes usando inteligencia artificial.",
)
add_assistant_message(
    messages=messages,
    message=chat(
        messages=messages,
        # system=SYSTEM,
        temperature=1.0,
    ),
)
print(messages[-1]["content"])
