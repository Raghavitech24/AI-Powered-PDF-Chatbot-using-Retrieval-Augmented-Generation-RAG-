import os
import uuid
import requests
import streamlit as st
# -----------------------------
# FastAPI Backend URL
# -----------------------------
API_URL = os.getenv("API_URL", "http://127.0.0.1:8000")
st.set_page_config(
    page_title="PDF RAG Chatbot",
    page_icon="📚",
    layout="centered"
)
st.title("📚 PDF RAG Chatbot")
# -----------------------------
# Session State
# -----------------------------
if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "previous_question" not in st.session_state:
    st.session_state.previous_question = ""

if "pdf_uploaded" not in st.session_state:
    st.session_state.pdf_uploaded = False
# -----------------------------
# Upload PDF
# -----------------------------
uploaded_file = st.file_uploader(
    "Upload a PDF",
    type=["pdf"]
)
if uploaded_file is not None:
    with st.spinner("Uploading PDF..."):
        try:
            response = requests.post(
                f"{API_URL}/upload",
                files={
                    "file": (
                            uploaded_file.name,
                            uploaded_file.getvalue(),
                            "application/pdf"
                            )
                     },
    headers={
        "X-Session-ID": st.session_state.session_id
    }
)
            if response.status_code == 200:
                result = response.json()
                status = result.get("status")
                if status in ("success", "duplicate"):
                    st.success(result.get("message", "File uploaded."))
                    st.session_state.pdf_uploaded = True
                    st.session_state.chat_history = []
                    st.session_state.previous_question = ""
                else:
                    st.error(result)
            else:
                try:
                    st.error(response.json())
                except Exception:
                    st.error(response.text)
        except Exception as e:
            st.error(
                f"Unable to connect to API.\n\n{e}"
            )
# -----------------------------
# Chat Input
# -----------------------------
question = st.chat_input(
    "Ask a question about your PDF"
)
if question:
    # Make sure a PDF has been uploaded
    if not st.session_state.pdf_uploaded:
        st.warning("⚠️ Please upload a PDF first.")
        st.stop()
    # Prevent duplicate question
    if (
        st.session_state.previous_question
        and
        question.strip().lower()
        ==
        st.session_state.previous_question.strip().lower()
    ):
        st.warning(
            "⚠️ You already asked this question."
        )
        st.stop()
    payload = {
    "question": question
    }
    with st.spinner("Generating answer..."):
        try:
            response = requests.post(
                f"{API_URL}/ask",
                json=payload,
                headers={
                    "X-Session-ID": st.session_state.session_id
                }
            )
            if response.status_code == 200:
                answer = response.json()["answer"]
                st.session_state.chat_history.append(
                    {
                        "question": question,
                        "answer": answer
                    }
                )
                st.session_state.previous_question = question
            else:
                try:
                    st.error(response.json())
                except:
                    st.error(response.text)
        except Exception as e:
            st.error(
                f"Unable to connect to API.\n\n{e}"
            )
# -----------------------------
# Display Chat History
# -----------------------------
if st.session_state.chat_history:
    st.markdown("---")
    st.subheader("💬 Chat")
    for chat in st.session_state.chat_history:
        with st.chat_message("user"):
            st.write(chat["question"])
        with st.chat_message("assistant"):
            st.write(chat["answer"])
# -----------------------------
# Clear Chat
# -----------------------------
st.markdown("---")
if st.button("🗑️ Clear Chat"):
    st.session_state.chat_history = []
    st.session_state.previous_question = ""
    st.session_state.pdf_uploaded = False
    st.rerun()