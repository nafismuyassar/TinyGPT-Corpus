import nltk
import pandas as pd

from nltk.tokenize import word_tokenize

nltk.download('punkt')
nltk.download('punkt_tab')

with open("corpus.txt", "r", encoding="utf-8") as f:
    corpus = f.read()

print("=" * 50)
print("JUMLAH KATA")
print("=" * 50)
print(len(corpus.split()))

# WORD TOKENIZATION
word_tokens = word_tokenize(corpus.lower())

print("\nWORD TOKENIZATION")
print(word_tokens[:30])

# CHARACTER TOKENIZATION
char_tokens = list(corpus.lower())

print("\nCHARACTER TOKENIZATION")
print(char_tokens[:50])

# SUBWORD TOKENIZATION
subword_tokens = []

for word in word_tokens:

    if len(word) > 6:
        subword_tokens.append(word[:3])
        subword_tokens.append(word[3:])
    else:
        subword_tokens.append(word)

print("\nSUBWORD TOKENIZATION")
print(subword_tokens[:30])

# BIGRAM MODEL
def create_bigram(tokens):
    return [(tokens[i], tokens[i+1]) for i in range(len(tokens)-1)]

word_bigram = create_bigram(word_tokens)
char_bigram = create_bigram(char_tokens)
subword_bigram = create_bigram(subword_tokens)

# VOCABULARY
word_vocab = len(set(word_tokens))
char_vocab = len(set(char_tokens))
subword_vocab = len(set(subword_tokens))

# TABEL HASIL
hasil = pd.DataFrame({
    "Metode": [
        "Word",
        "Character",
        "Subword"
    ],
    "Jumlah Token": [
        len(word_tokens),
        len(char_tokens),
        len(subword_tokens)
    ],
    "Vocabulary": [
        word_vocab,
        char_vocab,
        subword_vocab
    ],
    "Jumlah Bigram": [
        len(word_bigram),
        len(char_bigram),
        len(subword_bigram)
    ]
})

print("\n")
print("=" * 50)
print("HASIL EKSPERIMEN")
print("=" * 50)
print(hasil)

print("\n")
print("=" * 50)
print("ANALISIS")
print("=" * 50)

print("""
1. Word Tokenization
   - Kata tetap utuh
   - Vocabulary relatif besar

2. Character Tokenization
   - Vocabulary kecil
   - Jumlah token paling banyak

3. Subword Tokenization
   - Menjadi solusi antara word dan character
   - Lebih fleksibel terhadap kata baru
""")