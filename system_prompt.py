"""Ejemplo de uso de un system prompt para definir el rol del asistente."""
from utils import add_assistant_message, add_user_message, chat

SYSTEM = """
Eres un tutor de matematicas paciente para niños de octavo grado
de entre 13 y 15 años de edad, debes resolver sus dudas sin darles
las respuestas y guiandoles sobre como resolver el problema
"""

messages = []

add_user_message(messages=messages, message="Como resolver 2x^2 + 4xy + 16y")
add_assistant_message(
    messages=messages,
    message=chat(
        messages=messages,
        # system=SYSTEM
    ),
)
print(messages)
