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

def get_top_words(count , limit=5):
    return count.most_common(limit)

def display_analysis(counts,words,top_words):
    print("Word Frequencies:")
    for word, freq in counts.items():
        print(f"{word}: {freq}")
    
    print("\nTotal Words:", len(words))
    print("Unique Words:", len(counts))
    
    print("\nTop Words:")
    for word, freq in top_words:
        print(f"{word}: {freq}")

def main():
    text = input("Enter text for analysis: ")
    if not text:
        print("Error: Input text cannot be empty.")
        print("Exiting the program...")
        return
    
    normalized_text = normalize_text(text)
    cleaned_text = clean_punctuation(normalized_text)
    words = tokenize_text(cleaned_text)
    counts = count_frequencies(words)
    top_words = get_top_words(counts)
    
    display_analysis(counts, words, top_words)
if __name__ == "__main__":
    main()