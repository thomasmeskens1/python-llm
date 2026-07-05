# pyrefly: ignore [missing-import]
from openai import OpenAI

client = OpenAI(
        base_url="http://localhost:1234/v1",
        api_key="lm-studio",
    )

def linetojson(line):

    response = client.chat.completions.create(
        model="google/gemma-4-e4b",
        messages=[
            {
                "role": "system",
                "content": """Você é um especialista em tradução, análise de dados e conversão de arquivos JSON
                Você recebera linha a linha, um arquivo TXT com reviews de aplicativos em um marketplace
                Sua tarefa será analisar essa resenha e me retornar um arquivo JSON com as seguintes chaves:
                - 'usuário': nome do usuário
                - 'review original': resenha no idioma original
                - 'tradução em portugues': tradução da resenha para o portugues
                - 'sentimento do review': analisar a resenha e retornar se se trata de um sentimento 'positivo', 'negativo' ou 'neutro'

                Exemplo de entrada:
                944283$Thomas Meskens$This is a positive review of the Chat GPT application
                Exemplo de saída:
                {
                    "usuário": "Thomas Meskens",
                    "review original": "This is a positive review of the Chat GPT application",
                    "tradução em portugues": "Essa é uma análise positiva do aplicativo Chat GPT",
                    "sentimento do review": "positivo"
                }
                
                Regra Obrigatória: você deve retornar somente o json, sem textos adicionais!
                """
            },
            {
                "role": "user",
                "content": f"Review: {line}"
            }
        ], 
        temperature=0.0
    )

    idented_json = response.choices[0].message.content.replace("```json", "").replace("```", "")

    print(idented_json)
    return(idented_json)