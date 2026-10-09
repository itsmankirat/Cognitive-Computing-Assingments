import re
import string
from collections import Counter

import matplotlib.pyplot as plt
import nltk
import pandas as pd
from nltk import pos_tag, sent_tokenize, word_tokenize
from nltk.corpus import stopwords, wordnet
from nltk.stem import LancasterStemmer, PorterStemmer, RegexpStemmer, WordNetLemmatizer
from nltk.tokenize import RegexpTokenizer

for resource, path in [("punkt", "tokenizers/punkt"), ("punkt_tab", "tokenizers/punkt_tab"), ("stopwords", "corpora/stopwords"), ("wordnet", "corpora/wordnet"), ("averaged_perceptron_tagger_eng", "taggers/averaged_perceptron_tagger_eng")]:
    try:
        nltk.data.find(path)
    except LookupError:
        nltk.download(resource, quiet=True)


#1
roll_no = "1024160002"


def generate_dataset(roll_no):
    ticket_templates = [
        "My Wi-Fi isn't connecting after the 2.0.1 update. Please help!",
        "The VPN shows error 95.5 when I work from home. Visit https://support.example.com/vpn.",
        "I cannot reset my password; email the steps to student01@example.edu.",
        "Printer HP-420 is offline, although its cable is connected.",
        "Please install state-of-the-art antivirus on my Windows laptop.",
        "My account was locked after three failed logins. Call 987-654-3210.",
        "The server response is slow and application version 3.14.2 keeps restarting.",
        "Microsoft Teams is not opening; the meeting starts at 10:30 AM.",
        "I need access to the shared Finance folder before Friday.",
        "The monitor displays a blue screen after the latest driver update.",
        "Can IT recover deleted files from my USB drive?",
        "My keyboard's Enter key is broken and Wi-Fi disconnects frequently.",
        "The database backup completed at 95.5 percent, then failed.",
        "Please configure email on my new Android phone immediately.",
        "Chrome cannot open https://portal.example.edu because the certificate expired.",
        "The lab computer has no sound during online lectures."
    ]
    count = 12 + int(roll_no[-1]) % 5
    start = sum(int(digit) for digit in roll_no) % len(ticket_templates)
    return [ticket_templates[(start + i) % len(ticket_templates)] for i in range(count)]


def process_ticket(ticket):
    tokens = word_tokenize(ticket)
    punctuation_tokens = [token for token in tokens if token in string.punctuation]
    stop_words = set(stopwords.words("english"))
    ticket_stopwords = [token for token in tokens if token.lower() in stop_words]
    final_tokens = [token.lower() for token in tokens if token.lower() not in stop_words and token not in string.punctuation]
    return tokens, punctuation_tokens, ticket_stopwords, final_tokens


tickets = generate_dataset(roll_no)
processed_tickets = [process_ticket(ticket) for ticket in tickets]

rows = []
for i, (ticket, processed) in enumerate(zip(tickets, processed_tickets), start=1):
    tokens, punctuation_tokens, ticket_stopwords, final_tokens = processed
    rows.append({
        "Ticket":i,
        "Sentences":len(sent_tokenize(ticket)),
        "Tokens":len(tokens),
        "Punctuation Tokens":len(punctuation_tokens),
        "Stopwords":len(ticket_stopwords),
        "Unique Tokens":len(set(tokens)),
        "Final Tokens":len(final_tokens)
    })

ticket_table = pd.DataFrame(rows)
total_row: dict[str, object] = {"Ticket":"Total"}
for column in ticket_table.columns[1:]:
    total_row[column] = ticket_table[column].sum()
ticket_table = pd.concat([ticket_table, pd.DataFrame([total_row])], ignore_index=True)
print(ticket_table)

selected_ticket = 0
tokens, punctuation_tokens, ticket_stopwords, final_tokens = processed_tickets[selected_ticket]
print("\nSelected ticket:", tickets[selected_ticket])
print("Tokens:", tokens)
print("Punctuation tokens:", punctuation_tokens)
print("Stopwords:", ticket_stopwords)
print("Final tokens:", final_tokens)


#2
TEST_LINES = [
    "Email alice.smith@example.com or visit https://example.com/help?ticket=2.0.1.",
    "Call +91-987-654-3210: Wi-Fi costs 95.5 dollars, and isn't optional.",
    "Update Version 2.0.1 for Apple devices at www.example.org/support."
]

raw_text = "\n".join(tickets + TEST_LINES)
print("\nWords longer than 5 letters:", re.findall(r"\b[A-Za-z]{6,}\b", raw_text))
print("Numbers:", re.findall(r"\b\d+(?:\.\d+)+\b|\b\d+\.\d+\b|\b\d+\b", raw_text))
print("Capitalized words:", re.findall(r"\b[A-Z][a-zA-Z]*\b", raw_text))
print("Words beginning with a vowel:", re.findall(r"\b[AEIOUaeiou][A-Za-z]*\b", raw_text))

email_pattern = r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"
url_pattern = r"\b(?:https?://|www\.)[^\s]+"
phone_pattern = r"(?<!\w)(?:\+\d{1,3}[- ]?)?\d{3}[- ]\d{3}[- ]\d{4}(?!\w)"
for line in TEST_LINES:
    line = re.sub(email_pattern, "<EMAIL>", line)
    line = re.sub(url_pattern, "<URL>", line)
    print(re.sub(phone_pattern, "<PHONE>", line))


#3
token_pattern = r"https?://[^\s]+|www\.[^\s]+|[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}|(?:\+\d{1,3}[- ]?)?\d{3}[- ]\d{3}[- ]\d{4}|\d+(?:\.\d+)+|[A-Za-z]+(?:'[A-Za-z]+)?(?:-[A-Za-z]+(?:'[A-Za-z]+)?)*|[^\w\s]"
custom_tokenizer = RegexpTokenizer(token_pattern)


def my_tokenize(text):
    return custom_tokenizer.tokenize(text)


for line in TEST_LINES:
    print("\nText:", line)
    print("word_tokenize:", word_tokenize(line))
    print("my_tokenize:", my_tokenize(line))

print("\nTokenizer differences:")
print("1. my_tokenize keeps email addresses as one token; word_tokenize splits their punctuation.")
print("2. my_tokenize keeps URLs as one token; word_tokenize separates URL punctuation.")
print("3. my_tokenize keeps phone numbers as one token; word_tokenize separates hyphens.")


#4
unique_final_tokens = sorted({token for _, _, _, final in processed_tickets for token in final})
porter = PorterStemmer()
lancaster = LancasterStemmer()
regexp = RegexpStemmer(r"(ing|ed|s)$")
lemmatizer = WordNetLemmatizer()


def wordnet_pos(tag):
    if tag.startswith("J"):
        return wordnet.ADJ
    if tag.startswith("V"):
        return wordnet.VERB
    if tag.startswith("R"):
        return wordnet.ADV
    return wordnet.NOUN


stem_rows = []
for word, tag in pos_tag(unique_final_tokens):
    stem_rows.append({
        "Word":word,
        "Porter":porter.stem(word),
        "Lancaster":lancaster.stem(word),
        "Regexp":regexp.stem(word),
        "POS Lemma":lemmatizer.lemmatize(word, wordnet_pos(tag))
    })
stem_table = pd.DataFrame(stem_rows)
different_stems = stem_table[stem_table.nunique(axis=1) > 1]
print("\nRegexp suffix (ing|ed|s)$ is chosen because the dataset includes 'restarting' and 'connected'.")
print(different_stems)


#5
s1 = [token for tokens, _, _, _ in processed_tickets for token in tokens]
s2 = [token for token in s1 if token not in string.punctuation]
s3 = [token for _, _, _, final in processed_tickets for token in final]
s4 = [porter.stem(token) for token in s3]

corpora = {"S1":s1, "S2":s2, "S3":s3, "S4":s4}
stats = []
for name, corpus in corpora.items():
    total = len(corpus)
    unique = len(set(corpus))
    stats.append({"Corpus":name, "Total Tokens":total, "Unique Tokens":unique, "TTR":unique / total})
print("\nCorpus statistics:")
print(pd.DataFrame(stats))

print("\nTop 10 S1 words:", Counter(s1).most_common(10))
print("Top 10 S3 words:", Counter(s3).most_common(10))

s3_frequencies = [frequency for _, frequency in Counter(s3).most_common()]
ranks = range(1, len(s3_frequencies) + 1)
plt.plot(ranks, s3_frequencies, marker="o")
plt.xscale("log")
plt.yscale("log")
plt.xlabel("log(rank)")
plt.ylabel("log(frequency)")
plt.title("Zipf plot for S3")
plt.grid(True)
plt.show()

print("\nTop 5 S1 bigrams:", Counter(zip(s1, s1[1:])).most_common(5))
print("Top 5 S3 bigrams:", Counter(zip(s3, s3[1:])).most_common(5))


#6
print("\n(a) TTR changes because punctuation and stopwords are removed from S1 to S3, while Porter stemming merges related word forms in S4.")
print("(b) For '987-654-3210', word_tokenize separates hyphens, but my_tokenize preserves the phone number as one token.")
print("(c) Lancaster stemming reduces 'connecting' to 'connect', but it can over-stem words such as 'immediately' to an unclear root.")
print("(d) POS-aware lemmatization changes 'completed' tagged as a verb to 'complete', preserving its verb meaning better than a mechanical stem.")
