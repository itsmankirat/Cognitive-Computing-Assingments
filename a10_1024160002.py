import re

import matplotlib.pyplot as plt
import seaborn as sns
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split

# Diabetes Care Information Assistant
# Install: pip install pandas scikit-learn nltk matplotlib seaborn

try:
    stop_words = set(stopwords.words("english"))
except LookupError:
    import nltk
    nltk.download("stopwords", quiet=True)
    stop_words = set(stopwords.words("english"))

try:
    lemmatizer = WordNetLemmatizer()
except LookupError:
    import nltk
    nltk.download("wordnet", quiet=True)
    lemmatizer = WordNetLemmatizer()

#1
corpus = [
    ("What is diabetes", "general_information"),
    ("Tell me about type 1 diabetes", "general_information"),
    ("What does blood sugar mean", "general_information"),
    ("Why does diabetes happen", "general_information"),
    ("Can diabetes be controlled", "general_information"),
    ("What are common diabetes symptoms", "symptoms"),
    ("Why am I thirsty all the time", "symptoms"),
    ("Is frequent urination a diabetes symptom", "symptoms"),
    ("I feel tired and my vision is blurry", "symptoms"),
    ("What signs should I watch for", "symptoms"),
    ("What food is good for diabetes", "diet"),
    ("Can I eat fruit with diabetes", "diet"),
    ("Suggest a healthy diabetic breakfast", "diet"),
    ("Should I avoid sugary drinks", "diet"),
    ("How many carbohydrates should I eat", "diet"),
    ("How often should I exercise", "exercise"),
    ("Is walking good for blood sugar", "exercise"),
    ("Can I lift weights with diabetes", "exercise"),
    ("What workout is safe for me", "exercise"),
    ("Should I check glucose before exercise", "exercise"),
    ("How do I check my blood glucose", "monitoring"),
    ("When should I measure my sugar", "monitoring"),
    ("What glucose level is normal", "monitoring"),
    ("How do I use a glucose meter", "monitoring"),
    ("How can I record my readings", "monitoring"),
    ("What does insulin do", "medication"),
    ("How should insulin be stored", "medication"),
    ("I forgot my diabetes medicine", "medication"),
    ("What are side effects of metformin", "medication"),
    ("Can I change my medicine dose", "medication"),
    ("My blood sugar is very low and I am confused", "emergency"),
    ("I am unconscious and may have low sugar", "emergency"),
    ("I have trouble breathing and feel very sick", "emergency"),
    ("My glucose reading is extremely high", "emergency"),
    ("What should I do during a diabetic emergency", "emergency"),
    ("How can I prevent diabetes complications", "prevention"),
    ("What is a healthy target weight", "prevention"),
    ("How often should I visit my doctor", "prevention"),
    ("Does sleep affect diabetes", "prevention"),
    ("How can I protect my feet", "prevention")
]

questions = [question for question, _ in corpus]
labels = [label for _, label in corpus]

#2
# Major categories: Basics, Lifestyle, Treatment, Monitoring, Safety.
taxonomy = {
    "Basics":{"general_information":["types", "causes"], "symptoms":["warning signs", "diagnosis"]},
    "Lifestyle":{"diet":["food choices", "meal planning"], "exercise":["aerobic activity", "strength training"]},
    "Treatment":{"medication":["insulin", "oral medicine"], "prevention":["checkups", "complication prevention"]},
    "Monitoring":{"monitoring":["glucose testing", "record keeping"], "targets":["low glucose", "high glucose"]},
    "Safety":{"emergency":["hypoglycemia", "severe hyperglycemia"], "support":["caregiver help", "medical escalation"]}
}
print("Taxonomy:", taxonomy)

#3
concepts = ["diabetes", "glucose", "insulin", "food", "exercise", "medicine", "symptom", "complication", "glucose meter", "doctor"]
relationships = [
    ("diabetes", "causes", "high glucose"),
    ("insulin", "controls", "glucose"),
    ("food", "changes", "glucose"),
    ("exercise", "can lower", "glucose"),
    ("medicine", "treats", "diabetes"),
    ("glucose meter", "measures", "glucose"),
    ("high glucose", "increases risk of", "complication"),
    ("symptom", "can indicate", "diabetes"),
    ("doctor", "monitors", "complication"),
    ("patient", "records", "glucose"),
    ("insulin", "is prescribed by", "doctor")
]
print("Domain concepts:", concepts)
print("Relationships:", relationships)

#4
def preprocess(text):
    tokens = re.findall(r"[a-z]+", text.lower())
    return " ".join(lemmatizer.lemmatize(token) for token in tokens if token not in stop_words)

processed_questions = [preprocess(question) for question in questions]
print("Processed sample:", processed_questions[0])

#5 and #6
vectorizer = TfidfVectorizer()
features = vectorizer.fit_transform(processed_questions)
X_train, X_test, y_train, y_test = train_test_split(features, labels, test_size=0.25, random_state=42, stratify=labels)
classifier = LogisticRegression(max_iter=1000)
classifier.fit(X_train, y_train)
predictions = classifier.predict(X_test)

print("Accuracy:", accuracy_score(y_test, predictions))
print(classification_report(y_test, predictions, zero_division=0))
confusion = confusion_matrix(y_test, predictions, labels=classifier.classes_)
print("Confusion matrix:\n", confusion)
sns.heatmap(confusion, annot=True, fmt="d", xticklabels=classifier.classes_, yticklabels=classifier.classes_)
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.title("Diabetes Intent Confusion Matrix")
plt.tight_layout()
plt.show()

#7
knowledge_base = {
    "general_information":"Diabetes is a condition in which blood glucose remains higher than the healthy range. A healthcare professional should confirm diagnosis.",
    "symptoms":"Possible symptoms include increased thirst, frequent urination, tiredness, unexplained weight change, and blurred vision.",
    "diet":"Choose balanced meals with vegetables, fibre, lean protein, and suitable portions. A registered dietitian can personalize advice.",
    "exercise":"Regular activity such as walking can help many people, but exercise plans should consider medication and current health.",
    "monitoring":"Use the glucose meter as instructed, record readings, and discuss unusual patterns with a healthcare professional.",
    "medication":"Take prescribed medicine only as directed. Do not change a dose or stop treatment without contacting the prescriber.",
    "prevention":"Regular checkups, foot care, healthy habits, sleep, and monitoring can help reduce complication risk.",
    "emergency":"Call local emergency services immediately for unconsciousness, severe confusion, breathing difficulty, or a life-threatening glucose reading."
}

#8 and #9
def classify_query(query):
    processed_query = preprocess(query)
    query_features = vectorizer.transform([processed_query])
    probabilities = classifier.predict_proba(query_features)[0]
    index = probabilities.argmax()
    intent = classifier.classes_[index]
    confidence = probabilities[index]

    emergency_words = {"unconscious", "breathing", "seizure", "confused", "emergency", "fainted"}
    query_words = set(re.findall(r"[a-z]+", query.lower()))
    if query_words & emergency_words:
        return "emergency", 1.0
    if confidence < 0.25:
        return "unsupported", confidence
    return intent, confidence


def answer_query(query):
    if not query.strip():
        return "Please enter a healthcare question."
    intent, confidence = classify_query(query)
    if intent == "unsupported":
        return "I am designed for diabetes care questions. Please ask about symptoms, diet, exercise, medicine, monitoring, or prevention."
    response = knowledge_base[intent]
    if intent == "emergency":
        response = "Emergency escalation: " + response
    return f"Intent: {intent} | Confidence: {confidence:.2f}\n{response}\nThis information does not replace medical advice."

#10
# Test: one query for each intent, paraphrase, unsupported, low-confidence, and emergency.
test_queries = [
    "What is diabetes?",
    "My mouth is always dry and I urinate often.",
    "Are vegetables useful in a diabetes meal?",
    "Can a daily walk help me?",
    "How can I test my sugar at home?",
    "I missed my insulin dose.",
    "How do I avoid future complications?",
    "Tell me about diabetes in another way.",
    "What is the weather today?",
    "xyz abc qqq",
    "I am unconscious and having trouble breathing."
]

for query in test_queries:
    print("\nUser:", query)
    print(answer_query(query))

# Interactive interface for Google Colab or a terminal.
while False:
    query = input("Ask a diabetes question (or type quit): ")
    if query.lower() == "quit":
        break
    print(answer_query(query))
