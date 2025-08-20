from api_client import get_ai_response
from nlp_utils import preprocess_text, buscar_atividade_por_nome

def iniciar_chatbot():
    print("=== Bem-vindo ao Chatbot Inteligente ===")
    while True:
        entrada = input("Você: ")
        if entrada.lower() in ["sair", "exit"]:
            print("Encerrando o chatbot...")
            break

        if "atividade de" in entrada.lower():
            nome = entrada.lower().replace("atividade de", "").strip()
            resultado = buscar_atividade_por_nome(nome)
            print("Bot:", resultado)
            continue

        texto_processado = preprocess_text(entrada)
        resposta = get_ai_response(texto_processado)
        print("Bot:", resposta)

if __name__ == "__main__":
    iniciar_chatbot()
