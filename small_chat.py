"""Chat interactivo en bucle con Claude por consola."""
from utils import add_assistant_message, add_user_message, chat

messages = []

while True:
    print(">>>>>>: ")
    QUESTION = str(input())

    add_user_message(messages=messages, message=QUESTION)
    add_assistant_message(messages=messages, message=chat(messages=messages))
    print(messages[-1]["content"])
