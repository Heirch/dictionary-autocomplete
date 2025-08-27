from fastapi import FastAPI
from trie import Trie
from nltk.corpus import wordnet as wn
import nltk

# Ensure WordNet is downloaded
nltk.download('wordnet')
nltk.download('omw-1.4')

app = FastAPI()

# Build Trie with WordNet words
trie = Trie()
for word in wn.words():
    trie.insert(word.lower())

@app.get("/autocomplete/{prefix}")
def autocomplete(prefix: str):
    return {"matches": trie.starts_with(prefix.lower())[:10]}

@app.get("/health")
def health():
    return {"status": "ok"}
