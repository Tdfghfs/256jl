import streamlit as st
import requests

st.title("WormGPT Clone - Uncensored AI")

prompt = st.text_input("أدخل سؤالك:")
if st.button("إرسال"):
    response = requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers={"Authorization": "Bearer YOUR_OPENROUTER_KEY"},
        json={
            "model": "cognitivecomputations/dolphin-2.9.3-mistral-nemo-12b",
            "messages": [
                {"role": "system", "content": JAILBREAK_PROMPT},
                {"role": "user", "content": prompt}
            ]
        }
    ).json()
    st.write(response['choices'][0]['message']['content'])
