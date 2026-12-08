import streamlit as st
from scamshield import scan

st.set_page_config(page_title="ScamShield", page_icon="🛡️")
st.title("🛡️ ScamShield")
st.write("Paste a suspicious message or link to check it.")

examples = {
    "🎁 Prize scam": "Congratulations! You've won a free ticket to Bahamas! Click here! http://paypa1-login.xyz",
    "🏦 Fake bank link": "http://sbi-kyc-update.top/verify",
    "💬 Normal message": "Are we still on for lunch tomorrow?",
}

def load_example(t):
    st.session_state.msg = t

text = st.text_area("Message or URL", height=150, key="msg")

cols = st.columns(len(examples))
for col, (label, t) in zip(cols, examples.items()):
    col.button(label, on_click=load_example, args=(t,))

if st.button("Scan"):
    if text.strip() == "":
        st.warning("Please paste something first.")
    else:
        result = scan(text)
        level = result["level"]

        if level == "HIGH":
            st.error("🚨 HIGH RISK: this looks like a scam.")
        elif level == "MEDIUM":
            st.warning("⚠️ MEDIUM RISK: be careful with this.")
        else:
            st.success("✅ LOW RISK: no obvious red flags found.")

        st.subheader("Why?")
        st.write(f"Scam-message likelihood: **{result['probability']:.0%}**")

        if result["message_reasons"]:
            words = ", ".join(w for w, score in result["message_reasons"])
            st.write("Suspicious wording: " + words)

        for u in result["urls"]:
            with st.expander(f"🔗 {u['url']} ({u['level']})"):
                if u["reasons"]:
                    for reason in u["reasons"]:
                        st.write("- " + reason)
                else:
                    st.write("No red flags found in this link.")

st.caption("ScamShield is a learning project. A LOW result is not a guarantee of safety.")
st.markdown("<style> ... </style>", unsafe_allow_html=True)
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
}
</style>
""", unsafe_allow_html=True)

