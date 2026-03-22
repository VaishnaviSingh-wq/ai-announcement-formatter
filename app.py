import streamlit as st
from google import genai

# -----------------------
# LOAD CSS
# -----------------------
def load_css():
    with open("assets/style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# -----------------------
# PAGE CONFIG
# -----------------------
st.set_page_config(
    page_title="AI Announcement Formatter",
    page_icon="📢",
    layout="centered"
)

load_css()

# -----------------------
# TITLE
# -----------------------
st.title("📢 AI Announcement Formatter")
st.markdown("Convert your message into **Notice, Email & WhatsApp formats** instantly.")

# -----------------------
# INPUT SECTION
# -----------------------
st.subheader("✍️ Enter Details")

api_key = st.text_input("Gemini API Key", type="password")

message = st.text_area("Enter your announcement")

audience = st.text_input("Target Audience")

tone = st.selectbox(
    "Select Tone",
    ["Formal", "Professional", "Friendly", "Concise"]
)

# -----------------------
# GENERATE BUTTON
# -----------------------
if st.button("✨ Generate"):
    if not api_key or not message:
        st.error("Please fill all required fields!")
    else:
        client = genai.Client(api_key=api_key)

        prompt = f"""
You are an academic communication assistant.

Convert the given message into:

1. NOTICE (formal structured)
2. EMAIL (with subject and body)
3. WHATSAPP MESSAGE (short and clear)

Message:
{message}

Audience:
{audience}

Tone:
{tone}

Rules:
- Keep it professional
- Proper formatting
- No unnecessary content
"""

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        output = response.text

        # -----------------------
        # OUTPUT SECTION
        # -----------------------
        st.subheader("📄 Generated Output")

        st.text_area("Result", output, height=300)

        st.download_button(
            "⬇️ Download Output",
            output,
            file_name="announcement.txt"
        )