import csv
from datetime import datetime

ARQUIVO_HISTORICO = "db/historico.csv"

def salvar_conversa(usuario, bot):
    with open(ARQUIVO_HISTORICO, mode="a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([datetime.now(), usuario, bot])

def ler_historico():
    conversas = []
    try:
        with open(ARQUIVO_HISTORICO, mode="r", encoding="utf-8") as f:
            reader = csv.reader(f)
            next(reader, None)
            for linha in reader:
                if len(linha) >= 3:
                    conversas.append({
                        "pergunta": linha[1],
                        "resposta": linha[2]
                    })
    except FileNotFoundError:
        with open(ARQUIVO_HISTORICO, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["data", "usuario", "bot"])
    return conversas[::-1]
