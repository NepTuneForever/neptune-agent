from neptune.llm import generate

def main():
    print("Neptune Agent Working!")

    prompt = input("Olá, seja bem vindo: ")
    
    res = generate(prompt)
    print(res)

if __name__ == "__main__":
    main()