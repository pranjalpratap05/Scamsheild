import re
from explain import explain_message
from url_check import analyse_url, risk_level

TLDS = "com|net|org|xyz|top|tk|click|icu|info|io|in|co|me|site|online|live|shop"

URL_PATTERN = (r"(?:https?://|www\.)\S+"
               r"|(?<![\w@.-])(?:[a-z0-9-]+\.)+(?:" + TLDS + r")\b(?:/\S*)?")

def find_urls(text):
    urls = re.findall(URL_PATTERN, text, flags=re.IGNORECASE)
    return [u.rstrip(".,!?)") for u in urls]

LEVELS = {"LOW": 0, "MEDIUM": 1, "HIGH": 2}

def message_level(prob):
    if prob >= 0.5:
        return "HIGH"
    if prob >= 0.3:
        return "MEDIUM"
    return "LOW"

def scan(text):      #A FUNCTIION FOR BOTH MSG AND URL TO RUN 
    prob, msg_reasons = explain_message(text)
    overall = message_level(prob)

    url_results = []
    for u in find_urls(text):
        score, url_reasons = analyse_url(u)
        level = risk_level(score)
        url_results.append({"url": u, "level": level, "reasons": url_reasons})
        if LEVELS[level] > LEVELS[overall]:
            overall = level

    return {"level": overall, "probability": prob,
            "message_reasons": msg_reasons, "urls": url_results}

if __name__ == "__main__":
    tests = [
        "Are we still on for lunch tomorrow?",
        "I want to gift you something my love! Claim at http://paypa1-login.xyz/verify now!",
    ]
    for t in tests:
        r = scan(t)
        print(r["level"], round(r["probability"], 2), len(r["urls"]), "link(s)  ")    #output -> LOW , 0.08 , 0 , link(s)
