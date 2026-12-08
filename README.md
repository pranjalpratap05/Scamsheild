        # ScamShield

Detects scam and phishing messages and links, and explains why.

## How it works
- **Message model:** TF-IDF + Logistic Regression (class-balanced), trained on the SMS Spam Collection
- **Rule checks:** phrases like OTP requests and fake-KYC wording
- **URL analysis:** red-flag rules plus lookalike-domain detection
- **Verdict:** the worst level across all checks, with reasons

## Run it
pip install pandas scikit-learn streamlit joblib
python train.py
streamlit run app.py

## Limitations
- Trained on old SMS data, so modern scams are caught mostly by rules
- Brand list and domain endings are hand-written
- A LOW result is not a guarantee of safety