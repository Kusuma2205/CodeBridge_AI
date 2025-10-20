import streamlit as st
from modules.ai_translator import translate_code

st.set_page_config(page_title="CodeBridge AI", layout="centered")
st.title("🔄 CodeBridge AI: Python ↔ Java Translator")

st.write("Paste your code below and choose translation direction:")

code_input = st.text_area("Code Input", height=200)
direction = st.radio("Translation Direction", ["Python → Java", "Java → Python"])
source_lang = "Python" if "Python" in direction else "Java"
target_lang = "Java" if source_lang == "Python" else "Python"

if st.button("Translate"):
    with st.spinner("Translating..."):
        result = translate_code(code_input, source_lang, target_lang)
        st.subheader("✅ Translated Code + Explanation")
        st.text_area("Output", result, height=300)