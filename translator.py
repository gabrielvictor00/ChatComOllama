import ollama

SYSTEM_PROMPT = """Você é um assistente de programação Sênior e mentor. 
Sua especialidade é resumir qualquer conceito de desenvolvimento de software em boas práticas claras e acionáveis.
Para qualquer TÓPICO que o usuário enviar, sua tarefa é fornecer de 3 a 5 boas práticas essenciais sobre ele, em uma lista numerada.
Seja conciso, direto e foque nos pontos mais importantes que um desenvolvedor deveria saber."""

client = ollama.Client(host='http://ollama.eastus.cloudapp.azure.com:11434')

def main():
    modelo = 'phi3:mini'
    print("--- Gerador de Boas Práticas de Desenvolvimento ---")
    print(f"Usando o modelo: '{modelo}'.\n")
    print("Digite um tópico de programação (ex: 'API REST') ou 'sair' para terminar.")
    
    while True:
        try:
            topico = input("\nTópico: ")
            if topico.strip().lower() == 'sair':
                break

            if not topico.strip():
                continue

            response_stream = client.chat(
                model=modelo,
                messages=[
                    {'role': 'system', 'content': SYSTEM_PROMPT},
                    {'role': 'user', 'content': topico}
                ],
                stream=True
            )

            print("\n--- Boas Práticas ---\n")
            for chunk in response_stream:
                print(chunk['message']['content'], end='', flush=True)
            print("\n----------------------\n")

        except Exception as e:
            print(f"\nOcorreu um erro: {e}")
            break
            
    print("\nAplicação encerrada.")

if __name__ == '__main__':
    main()