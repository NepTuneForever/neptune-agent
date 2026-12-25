from neptune.llm import generate
from neptune.memory import init_db, create_conversation, save_message, load_messages
from neptune.SYSTEM_PROMPT import SYSTEM_PROMPT

def main():
    init_db()

    print("Neptune Agent Working!")

    conversa = input("ID da conversa (Enter para nova): ")

    if conversa:
        conversation_id = int(conversa)
        messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        messages.extend(load_messages(conversation_id))
    else:
        conversation_id = create_conversation("Nova conversa")
        messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    print("Conversa:", conversation_id)

    while True:
        prompt = input("Olá, seja bem vindo: ")

        if prompt == "exit":
            break

        think = int(input("Deseja ativar thinking mode? [0] - Não; [1] - Sim: "))

        if think <= 0:
            think = False
        if think >= 1:
            think = True

        messages.append({
            "role": "user",
            "content": prompt
        })

        inicio = len(messages) - 1

        res = generate(messages, think)

        for message in messages[inicio:]:
            save_message(conversation_id, message)

        print(res)


if __name__ == "__main__":
    main()