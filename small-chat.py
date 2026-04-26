from utils import add_assistant_message, add_user_message, chat

messages = []

while True:
    print(">>>>>>: ")
    pregunta = str(input())

    add_user_message(
        messages=messages,
        message=pregunta
    )
    add_assistant_message(
        messages=messages, 
        message=chat(messages=messages)
    )
    print(messages[-1]["content"])