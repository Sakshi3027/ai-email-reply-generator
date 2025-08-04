import streamlit as st
from email_reply_generator import draft_reply

st.set_page_config(page_title="AI Email Reply Generator", layout="centered")

st.title("📧 AI Email Reply Generator")
st.markdown("Generate polite, context-aware email replies using OpenAI GPT-4o")

# Input: Email text
email_text = st.text_area("✉️ Paste the incoming email:", height=200)

# Input: Tone
tone = st.selectbox("🎭 Select the reply tone:", ["professional", "casual", "friendly"])

# Submit
if st.button("Generate Reply"):
    if not email_text.strip():
        st.warning("Please paste the email content first.")
    else:
        with st.spinner("Generating reply..."):
            reply = draft_reply(email_text, tone=tone)
            st.success("Reply generated!")
            st.markdown("### 📝 Your AI-Generated Reply:")
            st.markdown(reply)
