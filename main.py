import string
from collections import Counter

def normalize_text(text):
    text = text.strip().lower()
    return text

def clean_punctuation(text):
    translator = str.maketrans('', '', string.punctuation)
    return text.translate(translator)

def tokenize_text(text):
    return text.split()

def count_frequencies(words):
    return Counter(words)

