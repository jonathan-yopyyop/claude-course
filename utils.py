"""Helpers para gestionar el historial de mensajes y llamar a la API de Claude."""

from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv(override=True)

client = Anthropic()
MODEL = "claude-haiku-4-5"


def add_user_message(
    messages: list,
    message: str,
):
    """Append a user message dictionary to the conversation history."""
    user_message = {"role": "user", "content": message}
    messages.append(user_message)


def add_assistant_message(
    messages: list,
    message: str,
):
    """Append an assistant message dictionary to the conversation history."""
    assistant_message = {"role": "assistant", "content": message}
    messages.append(assistant_message)


def chat(
    messages: list,
    system=None,
    temperature=1.0,
    stop_sequences=None,
):
    """Send the message history to the model
    and return the assistant response"""
    params = {
        "model": MODEL,
        "messages": messages,
        "max_tokens": 1500,
        "temperature": temperature,
    }
    if system:
        params["system"] = system
    if stop_sequences:
        params["stop_sequences"] = stop_sequences
    message = client.messages.create(**params)

    return message.content[0].text


def stream_chat(
    messages: list,
    system=None,
):
    """Send the message history to the model
    and return a stream of assistant response chunks."""
    params = {
        "model": MODEL,
        "messages": messages,
        "max_tokens": 1500,
    }
    if system:
        params["system"] = system
    with client.messages.stream(
        **params,
    ) as stream:
        for text in stream.text_stream:
            print(text, end="", flush=True)
