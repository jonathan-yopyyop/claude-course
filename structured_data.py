"""Sctructured data example"""

from utils import add_assistant_message, add_user_message, chat

PROMPT = """
Eres un experto en administrador de serividores de AWS  y necestias
generar 3 comandos de AWS CLI mas importantes para adminsitrar
instancias EC2. Devuelve solo los comandos sin explicacion
y en una sola respuesta.
"""
messages = []
add_user_message(
    messages=messages,
    message=PROMPT,
)
add_assistant_message(
    messages=messages,
    message="```bash",
)

text = chat(
    messages=messages,
    temperature=0.0,
    stop_sequences=["```"],
)
print(text)
