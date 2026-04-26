"""Helpers para gestionar el historial de mensajes y llamar a la API de Claude."""
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()

client = Anthropic()
MODEL = "claude-sonnet-4-6"


def add_user_message(messages: list, message: str):
    """Append a user message dictionary to the conversation history."""
    user_message = {"role": "user", "content": message}
    messages.append(user_message)


def add_assistant_message(messages: list, message: str):
    """Append an assistant message dictionary to the conversation history."""
    assistant_message = {"role": "assistant", "content": message}
    messages.append(assistant_message)


def chat(messages: list, system=None):
    """Send the message history to the model
    and return the assistant response"""
    params = {
        "model": MODEL,
        "messages": messages,
        "max_tokens": 1500,
    }
    if system:
        params["system"] = system
    message = client.messages.create(**params)

    return message.content[0].text
