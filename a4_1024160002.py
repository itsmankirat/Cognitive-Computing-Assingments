import re
import pandas as pd

# 1.1
roll_no = "1024160002"
digits = [int(x) for x in roll_no[-2:]]

# 1.2
categories = ["billing", "account", "general"]

fixed_entries = [
    {"question":"what is the annual fee", "answer":"The annual fee is Rs. 500.", "keywords":"annual fee, fee cost price charge", "category":"billing"},
    {"question":"how to reset password", "answer":"Go to Settings > Reset Password.", "keywords":"password reset login", "category":"account"},
    {"question":"what are your working hours", "answer":"We are open 9 AM to 5 PM.", "keywords":"hours timing open time", "category":"general"},
    {"question":"how can i pay the fee", "answer":"You can pay via UPI, card, or net banking.", "keywords":"pay payment upi fee", "category":"billing"}
]

# 1.3
for digit in digits:
    category = categories[digit % 3]
    if category == "billing":
        question = "how can I pay my college fee"
        answer = "You can pay your college fee through the available payment methods."
        keywords = "college fee, payment, billing"
    elif category == "account":
        question = "how do I update my account"
        answer = "You can update your account through the account settings."
        keywords = "account, update, settings"
    else:
        question = "what are the general college guidelines"
        answer = "The college guidelines provide information about general academic procedures."
        keywords = "guidelines, college, general"
    fixed_entries.append({"question":question, "answer":answer, "keywords":keywords, "category":category})

# 1.4
df = pd.DataFrame(fixed_entries)
print(df)


# 2.1
def score_query(query, df):
    words = set(re.findall(r'\b\w+\b', query.lower()))
    results = []
    for _, row in df.iterrows():
        text = f"{row['question']} {row['answer']} {row['keywords']}".lower()
        score = sum(word in text for word in words)
        if score > 0:
            results.append((row.to_dict(), score))
    return sorted(results, key=lambda x: x[1], reverse=True)

# 2.2
query = "how to reset password"
print(score_query(query, df))

# 3.1
def same_category(category_name, df):
    return df[df["category"] == category_name]

category = df.iloc[-1]["category"]
print(same_category(category, df))


# 4.1
index = 0

# 4.2
keyword = "urgent"
df.loc[index, "keywords"] += ", " + keyword

# 4.3
df.to_csv(f"{roll_no}_faq_data.csv", index=False)


# 5.1
print(df.groupby("category").size())


# 6.1
query = "how can i pay the fee"
results = score_query(query, df)

# 6.2
if results:
    highest = max(score for _, score in results)

# 6.3
    for result, score in results:
        if score == highest:
            print(result, "Score:", score)
else:
    print("No matching entries")
