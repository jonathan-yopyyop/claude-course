from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()

client = Anthropic()
model = "claude-sonnet-4-6"

def add_user_message(messages: list, message:str):
    user_message = {
        "role": "user",
        "content": message
    }
    messages.append(user_message)

def add_assistant_message(messages: list, message:str):
    assistant_message = {
        "role": "assistant",
        "content": message
    }
    messages.append(assistant_message)

def chat(messages: list, system=None):
    params = {
        "model":model,
        "messages":messages,
        "max_tokens":1000,
    }
    if system:
        params["system"] = system
    message = client.messages.create(**params)

    return message.content[0].text

