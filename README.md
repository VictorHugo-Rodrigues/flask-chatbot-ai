# 🤖 Flask Chatbot AI

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-2.x-black?logo=flask)
![JavaScript](https://img.shields.io/badge/JavaScript-ES6-yellow?logo=javascript)
![HTML](https://img.shields.io/badge/HTML-5-orange?logo=html5)
![CSS](https://img.shields.io/badge/CSS-3-blue?logo=css3)
![OpenAI](https://img.shields.io/badge/OpenAI-API-green?logo=openai)

Projeto de **chatbot interativo** desenvolvido em **Python (Flask)** com integração à **API da OpenAI**.  
Permite interação em linguagem natural através de uma interface web simples.

---

## 📂 Estrutura do Projeto
```
chatbot_project/
├── db/                  # Arquivos de histórico e dados
│   ├── dados.csv
│   └── historico.csv
│
├── prompts/             # Prompts personalizados para a IA
│   └── default_prompt.txt
│
├── static/              # Arquivos estáticos (frontend)
│   ├── script.js
│   └── style.css
│
├── templates/           # Templates HTML
│   └── index.html
│
├── .env                 # Variáveis de ambiente (chave da API)
├── .gitignore
├── requirements.txt     # Dependências do projeto
├── README.md
├── app.py               # Inicialização Flask
├── main.py              # Entrada principal
├── api_client.py        # Conexão com a API da OpenAI
├── automacao.py         # Funções extras e persistência
└── nlp_utils.py         # Utilitários de NLP
```
---
## ⚙️ Instalação

Clone o repositório e instale as dependências:

```bash
git clone https://github.com/SEU_USUARIO/flask-chatbot-ai.git
cd flask-chatbot-ai
pip install -r requirements.txt
```
## 🔑 Configuração
Crie um arquivo .env na raiz do projeto com sua chave da API da OpenAI:
```
OPENAI_API_KEY=sk-sua-chave-aqui
```
## ▶️ Como Executar
```
python app.py
Abra no navegador: http://127.0.0.1:5000
```
## 💻 Tecnologias Utilizadas

* ![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
* ![Flask](https://img.shields.io/badge/Flask-2.x-black?logo=flask)
* ![JavaScript](https://img.shields.io/badge/JavaScript-ES6-yellow?logo=javascript)
* ![HTML](https://img.shields.io/badge/HTML-5-orange?logo=html5)
* ![CSS](https://img.shields.io/badge/CSS-3-blue?logo=css3)
* ![OpenAI](https://img.shields.io/badge/OpenAI-API-green?logo=openai)

## 📊 Funcionalidades

✅ Chat interativo com IA

✅ Histórico salvo em CSV

✅ Frontend com HTML, CSS e JS

✅ Configuração de prompt customizável

## 🚀 Futuras Melhorias

* Deploy na nuvem (Render/Heroku/AWS)

* Interface mais avançada com React ou Vue

* Suporte a múltiplos usuários
---

## Autor
<img src="https://github.com/VictorHugo-Rodrigues.png" width="80" style="border-radius:50%;" align="left" />

***Victor Hugo Rodrigues***

[![LinkedIn](https://custom-icon-badges.demolab.com/badge/LinkedIn-0A66C2?logo=linkedin-white&logoColor=fff)](https://www.linkedin.com/in/victor-hugo-rodrigues-9100b2263) [![GitHub](https://img.shields.io/badge/GitHub-%23121011.svg?logo=github&logoColor=white)](https://www.github.com/VictorHugo-Rodrigues)