import nltk
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize

nltk.download("punkt")
nltk.download("wordnet")
nltk.download("omw-1.4")

text = input("Enter a sentence: ")
lemmatizer = WordNetLemmatizer()
words = word_tokenize(text)
for word in words:
    print(word, ":", lemmatizer.lemmatize(word))
