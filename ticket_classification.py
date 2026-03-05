from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB

tickets = [
"Internet is not working",
"Refund not received",
"Unable to login",
"Payment failed"
]

labels = ["Technical","Billing","Account","Billing"]

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(tickets)

model = MultinomialNB()
model.fit(X,labels)

test = vectorizer.transform(["My internet connection failed"])

print("Predicted Category:",model.predict(test))