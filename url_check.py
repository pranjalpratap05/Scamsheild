from urllib.parse import urlparse
from difflib import SequenceMatcher
import re

brands = {"paypal": "paypal.com", "google": "google.com",
          "amazon": "amazon.com", "microsoft": "microsoft.com",
          "hdfcbank": "hdfcbank.com", "sbi": "sbi.co.in"}

def check_lookalike(host):
    reasons = []
    labels = host.split(":")[0].split(".")   #labels variable me domain ka saare parts store kiye gaye hain
    name = labels[-2] if len(labels) >= 2 else host  #name variable me domain ka second last part store kiya hai, agar domain me kam se kam 2 parts ho to, otherwise poora host name store hoga
    for brand, real in brands.items():
        if host == real or host.endswith("." + real):
            continue
        if brand in host:
            reasons.append(f"Mentions '{brand}' but is not the real {real}")    #not equal to real brand name
        elif SequenceMatcher(None, name, brand).ratio() >= 0.8:     
            reasons.append(f"'{name}' looks like '{brand}' (possible lookalike)")    #lookalike ke liye SequenceMatcher ka use kiya hai jo do strings ke beech similarity ratio calculate karta hai
    return reasons  

#CREATING FUNCTION TO ANALYSE URLS AND GIVE REASONS FOR SCAM DETECTION 
def analyse_url(url):
    typed_http = url.startswith("http://")   # Check if the URL starts with "http://"
    if not url.startswith(("http://", "https://")):  # If the URL doesn't start with "http://" or "https://", prepend "https://"
        url = "https://" + url

    parsed = urlparse(url)   # Parse the URL into its components (scheme, netloc, path, etc.)
    host = parsed.netloc.lower()
    score, reasons = 0, []

    if typed_http:
        score += 1
        reasons.append("Does not use HTTPS")
    if "@" in url:
        score += 3
        reasons.append("Contains '@', which can hide the real destination")
    if re.fullmatch(r"\d{1,3}(\.\d{1,3}){3}(:\d+)?", host):
        score += 3
        reasons.append("Uses a raw IP address instead of a domain name")
    if host.count(".") >= 3:     #counts the number of dots in domain , if > 3 subdommain 
        score += 2  
        reasons.append("Has many subdomains, which can disguise the real site")
    if len(url) > 75:
        score += 1
        reasons.append("Unusually long URL")
    if host.endswith((".xyz", ".top", ".tk", ".click", ".icu")):
        score += 2
        reasons.append("Uses a domain ending common in scams")
    if "-" in host:     #hyphens in domain names are often used in phishing sites to mimic legitimate domains
        score += 1
        reasons.append("Hyphens in the domain, a common trick in fake sites")

    keywords = ["login", "verify", "secure", "account", "update", "confirm"]
    found = [k for k in keywords if k in url.lower()]  #Check if any of the keywords are present in the URL and lower case the URL for case-insensitive matching
    if found:
        score += 2
        reasons.append("Contains pressure words: " + ", ".join(found))


    look = check_lookalike(host)
    if look:
        score += 3
        reasons.extend(look)

    return score, reasons
    #FUNCTION CREATEDDD

def risk_level(score):
    if score >= 4:
        return "HIGH"
    if score >= 2:
        return "MEDIUM"
    return "LOW"

for u in ["http://paypa1-login.xyz"]:
    if __name__ == "__main__":
    # your test lines go here, indented
        s, r = analyse_url(u)
        print(u, "->", s, risk_level(s), r)
