import ollama

client = ollama.Client(host='http://ollama.eastus.cloudapp.azure.com:11434')

def main():
    modelo = 'phi3:mini'

    print(f"Conectado ao Ollama em Azure. Usando o modelo: '{modelo}'.")
    print("Digite sua mensagem ou 'sair' para terminar.")
    print("-------------------------------------------------")

    while True:
        try:
            prompt = input("\nVocê: ")
            if prompt.strip().lower() == 'sair':
                break

            messages = [{'role': 'user', 'content': prompt}]
            
            response_stream = client.chat(model=modelo, messages=messages, stream=True)

            print("IA: ", end='', flush=True)
            for chunk in response_stream:
                print(chunk['message']['content'], end='', flush=True)
            print()

        except Exception as e:
            print(f"\nOcorreu um erro: {e}")
            print("Verifique sua conexão com a internet e se o servidor no Azure está online.")
            break

    print("\nChat encerrado.")

if __name__ == '__main__':
    main()