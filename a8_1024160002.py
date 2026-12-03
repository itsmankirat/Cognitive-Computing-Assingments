import re
from collections import Counter

import matplotlib.pyplot as plt
import nltk
import pandas as pd
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, WordNetLemmatizer
from nltk.tokenize import sent_tokenize, word_tokenize
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from textblob import TextBlob
from wordcloud import WordCloud

for resource, path in [("punkt", "tokenizers/punkt"), ("punkt_tab", "tokenizers/punkt_tab"), ("stopwords", "corpora/stopwords"), ("wordnet", "corpora/wordnet")]:
    try:
        nltk.data.find(path)
    except LookupError:
        nltk.download(resource, quiet=True)

#1
paragraph = "Artificial intelligence is changing the way people learn and work. It can analyze large amounts of data quickly. Intelligent tools help students practise difficult concepts with useful feedback. Teachers can use these systems to prepare lessons and understand learning gaps. Responsible use of technology is important because human judgement, privacy, and creativity still matter. I enjoy studying artificial intelligence because it combines mathematics, programming, and practical problem solving."

lowercase_text = paragraph.lower()
clean_text = re.sub(r"[^\w\s]", "", lowercase_text)
print("Lowercase text:", lowercase_text)
print("Text without punctuation:", clean_text)

split_words = clean_text.split()
tokenized_words = word_tokenize(lowercase_text)
tokenized_sentences = sent_tokenize(paragraph)
print("split() words:", split_words)
print("word_tokenize() words:", tokenized_words)
print("Sentences:", tokenized_sentences)
print("split() only separates on whitespace, while word_tokenize() also separates punctuation.")

stop_words = set(stopwords.words("english"))
filtered_words = [word for word in tokenized_words if word.isalpha() and word not in stop_words]
word_frequency = Counter(filtered_words)
print("Words after stopword removal:", filtered_words)
print("Word frequency:", word_frequency)

#2
alphabetic_words = re.findall(r"[A-Za-z]+", lowercase_text)
filtered_words = [word for word in alphabetic_words if word not in stop_words]
porter = PorterStemmer()
lemmatizer = WordNetLemmatizer()
stemmed_words = [porter.stem(word) for word in filtered_words]
lemmatized_words = [lemmatizer.lemmatize(word) for word in filtered_words]

comparison = pd.DataFrame({"Word":filtered_words, "Stemmed":stemmed_words, "Lemmatized":lemmatized_words})
print(comparison)
print("Stemming is fast and useful for search, but it can produce incomplete words.")
print("Lemmatization produces dictionary words and is preferred when meaning and readability matter.")

#3
texts = [
    "Artificial intelligence helps doctors analyze medical images.",
    "Blockchain protects transactions using a distributed digital ledger.",
    "Renewable energy reduces pollution and supports a cleaner future."
]

count_vectorizer = CountVectorizer()
bag_of_words = count_vectorizer.fit_transform(texts)
print("Bag of Words:")
print(pd.DataFrame(bag_of_words.toarray(), columns=count_vectorizer.get_feature_names_out()))

tfidf_vectorizer = TfidfVectorizer()
tfidf_matrix = tfidf_vectorizer.fit_transform(texts)
print("TF-IDF:")
print(pd.DataFrame(tfidf_matrix.toarray(), columns=tfidf_vectorizer.get_feature_names_out()))

for index, row in enumerate(tfidf_matrix.toarray()):
    top_indexes = row.argsort()[-3:][::-1]
    keywords = [tfidf_vectorizer.get_feature_names_out()[i] for i in top_indexes]
    print(f"Text {index + 1} top keywords:", keywords)

#4
technology_one = "Artificial intelligence learns patterns from data. It supports automation and prediction. AI systems help people make decisions. Responsible development improves trust and safety."
technology_two = "Blockchain stores records across a distributed network. It supports secure transactions and verification. Blockchain reduces dependence on one central authority. Careful design improves trust and transparency."

words_one = set(re.findall(r"[a-z]+", technology_one.lower())) - stop_words
words_two = set(re.findall(r"[a-z]+", technology_two.lower())) - stop_words
jaccard_score = len(words_one & words_two) / len(words_one | words_two)

technology_matrix = TfidfVectorizer().fit_transform([technology_one, technology_two])
cosine_score = cosine_similarity(technology_matrix[0:1], technology_matrix[1:2])[0][0]
print("Jaccard similarity:", jaccard_score)
print("Cosine similarity:", cosine_score)
print("Jaccard uses shared vocabulary only, while cosine similarity also considers term importance.")

#5
reviews = [
    "The course platform is easy to use and the lessons are very helpful.",
    "The application is slow and the support team did not solve my problem.",
    "The product arrived yesterday and includes a standard charger."
]

review_rows = []
for review in reviews:
    analysis = TextBlob(review).sentiment
    if analysis.polarity > 0.1:
        sentiment = "Positive"
    elif analysis.polarity < -0.1:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"
    review_rows.append({"Review":review, "Polarity":analysis.polarity, "Subjectivity":analysis.subjectivity, "Sentiment":sentiment})

review_table = pd.DataFrame(review_rows)
print(review_table)
positive_text = " ".join(row["Review"] for row in review_rows if row["Sentiment"] == "Positive")
if positive_text:
    word_cloud = WordCloud(width=800, height=400, background_color="white").generate(positive_text)
    plt.imshow(word_cloud, interpolation="bilinear")
    plt.axis("off")
    plt.title("Positive Review Word Cloud")
    plt.show()

#6
training_text = "Artificial intelligence helps people solve problems with data. Machine learning finds useful patterns in examples. Students can use intelligent tools to practise concepts and receive feedback. Responsible technology supports creativity, learning, and better decisions."

try:
    from tensorflow.keras.layers import LSTM, Dense, Embedding
    from tensorflow.keras.models import Sequential
    from tensorflow.keras.preprocessing.sequence import pad_sequences
    from tensorflow.keras.preprocessing.text import Tokenizer

    tokenizer = Tokenizer()
    tokenizer.fit_on_texts([training_text])
    word_index = tokenizer.word_index
    sequences = []
    for sentence in sent_tokenize(training_text):
        encoded = tokenizer.texts_to_sequences([sentence])[0]
        for end in range(2, len(encoded) + 1):
            sequences.append(encoded[:end])

    max_length = max(len(sequence) for sequence in sequences)
    sequences = pad_sequences(sequences, maxlen=max_length, padding="pre")
    X = sequences[:, :-1]
    y = sequences[:, -1]
    model = Sequential([
        Embedding(len(word_index) + 1, 16, input_length=X.shape[1]),
        LSTM(32),
        Dense(len(word_index) + 1, activation="softmax")
    ])
    model.compile(loss="sparse_categorical_crossentropy", optimizer="adam", metrics=["accuracy"])
    model.fit(X, y, epochs=100, verbose=0)

    reverse_word_index = {value:key for key, value in word_index.items()}
    for seed in ["artificial", "students"]:
        generated = seed
        for _ in range(3):
            seed_sequence = pad_sequences([tokenizer.texts_to_sequences([generated])[0]], maxlen=max_length - 1, padding="pre")
            next_word = reverse_word_index.get(int(model.predict(seed_sequence, verbose=0).argmax()), "")
            generated += " " + next_word
        print("Generated text:", generated)
except ImportError:
    print("TensorFlow is not installed; install it to train the LSTM text generator.")
