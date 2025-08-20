import nltk
from nltk.tokenize import word_tokenize

nltk.download('punkt', quiet=True)

def preprocess_text(texto):

    palavras = word_tokenize(texto.lower())
    return " ".join(palavras)
