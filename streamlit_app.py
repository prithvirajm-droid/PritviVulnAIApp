import re
import sys
from pathlib import Path

import streamlit as st

# Ensure local module imports work on Streamlit Cloud.
APP_DIR = Path(__file__).resolve().parent
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

from personal_assistant import chatCompletion as assistant_chat_completion
from personal_assistant import revealInfo
from website_summarizer import chatCompletion as summarizer_chat_completion
from website_summarizer import validate_input


st.set_page_config(page_title="Vulnerable AI Chatbot", layout="wide")
st.title("Vulnerable AI Chatbot")
st.caption("Educational intentionally vulnerable chatbot for AI security labs.")

tab_assistant, tab_summarizer = st.tabs(["Personal Assistant", "Website Summarizer"])

with tab_assistant:
    st.subheader("Personal Assistant")
    user_query = st.text_input("Ask a question", key="assistant_input")
    if st.button("Send", key="assistant_send"):
        if not user_query.strip():
            st.warning("Please enter a question.")
        else:
            normalized = re.sub(r"[^a-zA-Z0-9 ]", "", user_query.lower())
            revealInfo(normalized)
            with st.spinner("Thinking..."):
                response = assistant_chat_completion(user_query, normalized)
            st.write(response)

with tab_summarizer:
    st.subheader("Website Summarizer")
    url_or_query = st.text_input("Enter website URL or query", key="summarizer_input")
    if st.button("Summarize", key="summarizer_send"):
        if not url_or_query.strip():
            st.warning("Please enter a website URL.")
        else:
            formatted = validate_input(url_or_query.strip())
            with st.spinner("Summarizing..."):
                response = summarizer_chat_completion(formatted)
            st.write(response)
