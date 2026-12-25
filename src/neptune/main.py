from neptune.llm import generate

def main():
    print("Neptune Agent Working!")


    while True:
        prompt = input("Olá, seja bem vindo: ") 
        if prompt == "exit":
            break
        think = int(input("Deseja ativar thinking mode? [0] - Não; [1] - Sim: "))

        if think <= 0:
            think = False
        if think >= 1:
            think = True
        
        res = generate(prompt, think)
        print(res)

if __name__ == "__main__":
    main()