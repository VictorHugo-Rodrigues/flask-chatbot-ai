from flask import Flask, render_template, request, jsonify
from nlp_utils import preprocess_text
from api_client import get_ai_response
from automacao import salvar_conversa, ler_historico

app = Flask(__name__)

@app.route("/", methods=["GET"])
def index():
    historico = ler_historico()  # lista de dicts [{pergunta, resposta}, ...]
    return render_template("index.html", historico=historico)

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    usuario = (data.get("mensagem") or "").strip()

    if not usuario:
        return jsonify({"erro": "Mensagem vazia."}), 400

    try:
        texto = preprocess_text(usuario)
        resposta = get_ai_response(texto)
        salvar_conversa(usuario, resposta)
        return jsonify({"resposta": resposta})
    except Exception as e:
        return jsonify({"erro": "Falha ao processar a mensagem."}), 500

if __name__ == "__main__":
    app.run(debug=True)
