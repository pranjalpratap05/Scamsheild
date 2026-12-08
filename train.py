import pandas as pd
from sklearn.model_selection import train_test_split

df = pd.read_csv("spam.csv", encoding="latin-1")
df = df[["v1", "v2"]]
df.columns = ["label", "message"]
df["label"] = df["label"].map({"ham": 0, "spam": 1})
X_train, X_test, y_train, y_test = train_test_split(
    df["message"], df["label"],
    test_size=0.2, random_state=42, stratify=df["label"]
)
print(len(X_train), len(X_test))
print(y_train.mean(), y_test.mean())

#TEACHING MACHINES ABOUT WORDS / LETTER

from sklearn.feature_extraction.text import TfidfVectorizer

vectorizer = TfidfVectorizer(stop_words="english", lowercase=True)
X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)
print(X_train_vec.shape)
print(X_test_vec.shape)

#TRAINING STARTS WITH LOGISTIC REGRESSION

from sklearn.linear_model import LogisticRegression

model = LogisticRegression()   #blank bacha/model bana dia 
model.fit(X_train_vec, y_train)
print("Training done!")
predictions = model.predict(X_test_vec) ##apan test msgs 1115 wo daale 
print(predictions[:5])    #model apna prediction dega ki ye msg spam hai ya ham
print(y_test.values[:5])  #model ke prediction ko actual label se compare karne ke liye y_test ka use karenge like compare krenge real ans se 

#ACCURAACY CHECKING 

from sklearn.metrics import accuracy_score

print("Accuracy:", accuracy_score(y_test, predictions))

#LAZY PREDICTION

print("Lazy model (always say ham):", 1 - y_test.mean())  ##lazy model ka kaam bhi yahi hai mostly ham hi hote hai to model hamesha ham hi predict karega to accuracy 1 - y_test.mean() aayega 

#OWN TESTING

print("Own testing:")
text = ["Congratulations! You've won a free ticket to Bahamas! Click here!"]
text_vec = vectorizer.transform(text)
print(model.predict(text_vec))  #model ko apna msg deke predict karne ke liye use karenge
print(model.predict_proba(text_vec))  #output in [[ham, spam] format, probability of being ham or spam of any message

#Analysis of the model's decision-making process

words = vectorizer.get_feature_names_out()
for i in text_vec.nonzero()[1]:  #gives the columns where this message has a non-zero score
    print(words[i], round(model.coef_[0][i], 2))  
print(model.intercept_)
proba = model.predict_proba(text_vec)[0][1]
print("Spam probability:", proba)
print("Flagged at 0.5?", proba > 0.5)
print("Flagged at 0.3?", proba > 0.3)

from sklearn.metrics import confusion_matrix, classification_report

print(confusion_matrix(y_test, predictions))
print(classification_report(y_test, predictions, target_names=["ham", "spam"]))
tn, fp, fn, tp = confusion_matrix(y_test, predictions).ravel()
print("TN:", tn, "FP:", fp, "FN:", fn, "TP:", tp)

from sklearn.metrics import precision_score, recall_score

probs = model.predict_proba(X_test_vec)[:, 1]

for t in [0.5, 0.4, 0.3, 0.2, 0.1]:
    guesses = (probs > t).astype(int)
    p = precision_score(y_test, guesses)
    r = recall_score(y_test, guesses)
    print(f"threshold {t}: precision {p:.2f}, recall {r:.2f}")         #END

model2 = LogisticRegression(class_weight="balanced")  #balanced model me spam ko bhi importance milega, kyunki spam ka data kam hai to model ko pata chalega ki spam bhi important hai
model2.fit(X_train_vec, y_train)
from sklearn.metrics import precision_score, recall_score

for name, m in [("original", model), ("balanced", model2)]:
    probs = m.predict_proba(X_test_vec)[:, 1]
    for t in [0.5, 0.3]:
        g = (probs > t).astype(int)
        print(name, t, "P:", round(precision_score(y_test, g), 2),          #CHECKING PRECISION AND RECALL OF BOTH MODELS
              "R:", round(recall_score(y_test, g), 2))

import joblib

joblib.dump(model2, "model.pkl")  
joblib.dump(vectorizer, "vectorizer.pkl") 
