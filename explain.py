import joblib

model = joblib.load("model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

def explain_message(text, top_n=5):
    vec = vectorizer.transform([text])
    words = vectorizer.get_feature_names_out()
    prob = model.predict_proba(vec)[0][1]

    contributions = []
    for i in vec.nonzero()[1]:
        score = vec[0, i] * model.coef_[0][i]    #TF-IDF score * weight of that word in the model
        contributions.append((words[i], round(float(score), 2)))

    contributions = [c for c in contributions if c[1] > 0]     #avoids giving reasons if message is ham and prob is less than 0.5.
    contributions.sort(key=lambda pair: pair[1], reverse=True)
    return prob, contributions[:top_n]
if __name__ == "__main__":    #runs the following code only if this file is run directly, not when imported as a module
    # your test lines go here, indented
    prob, reasons = explain_message("Are we meetinng for lunch tomorrow?")
    print(round(prob, 2), reasons)


