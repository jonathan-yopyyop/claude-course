"""Ejemplo de uso de un streaming response para mostrar la respuesta del asistente a medida que se genera."""

from utils import add_user_message, stream_chat

messages = []

add_user_message(
    messages=messages,
    message="Escribe una idea corta para una serie de television sobre un detective que resuelve crímenes usando inteligencia artificial.",
)
stream_chat(messages=messages)
