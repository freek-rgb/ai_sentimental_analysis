import streamlit as st
import requests

st.title("🎬 Movie Review Sentiment AI")
user_input = st.text_area("Enter Your movie review here:")

if st.button("Analyze Sentiment"):
    if user_input:
        response= requests.get(f"http://127.0.0.1:8000/predict?text={user_input}")

        if response.status_code == 200:
            data = response.json()
            st.write(f"**sentiment:**{data['label']}")
            st.write(f"**Confidence Score:**{data['score']}")
        else:
            st.error("Error:Could not connect to API.")    
    else:
        st.warning("please enter some text first.")        