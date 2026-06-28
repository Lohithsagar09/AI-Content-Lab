import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
from user_auth import (
    save_prompt_history, save_feedback_log,
    get_user_prompt_history, get_user_feedback_log,
    get_feedback_summary
)
import requests

from dotenv import load_dotenv
import os

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

def show():
    MODEL = "llama3-70b-8192"

    #  NAVBAR
    st.markdown("""
    <style>
        :root {
            --nav-bg: #1C2833;
            --border-color: #444;
            --text-color: #f1f1f1;
        }
        .stTabs [data-baseweb="tab-list"] {
            display: flex;
            justify-content: space-evenly;
            background-color: var(--nav-bg) !important;
            padding: 0.6rem 1rem;
            margin: 0 -1rem 0rem -1rem;
            border-bottom: none !important;
        }
        .stTabs button {
            font-weight: 600;
            color: var(--text-color) !important;
        }
        .stTabs button[data-selected="true"] {
            border-bottom: 3px solid #1f77b4;
            color: #1f77b4 !important;
        }
        .stTabs [data-baseweb="tab-panel"] > div {
            max-width: 850px;
            margin: auto;
            padding: 1rem;
            border-radius: 10px;
        }
        textarea, input[type="text"], .stTextInput input, .stDownloadButton button {
            background-color: var(--nav-bg) !important;
            color: var(--text-color) !important;
            border: 1px solid var(--border-color) !important;
        }
        div[data-baseweb="select"] {
            background-color: var(--nav-bg) !important;
            color: var(--text-color) !important;
            border: 1px solid var(--border-color) !important;
            border-radius: 8px !important;
        }
        div[data-baseweb="select"] * {
            background-color: var(--nav-bg) !important;
            color: var(--text-color) !important;
        }
        section[data-testid="stFileUploader"] {
            background-color: var(--nav-bg) !important;
            border: 1px dashed var(--border-color) !important;
            padding: 10px;
            border-radius: 8px;
        }
        .stButton button {
            color: var(--text-color) !important;
        }
    </style>
    """, unsafe_allow_html=True)

    # ========= Page/session setup =========
    st.title("🤖 AI Content Lab")
    if "name" in st.session_state and st.session_state["name"]:
        st.markdown(f"Hello, **{st.session_state['name']}**! 👋")

    for key in ["output", "feedback", "show_upload", "show_regen_box", "history", "prompt"]:
        if key not in st.session_state:
            st.session_state[key] = "" if key != "history" else []

    tab1, tab2, tab3, tab4 = st.tabs([" Home", " Feedback Log", " Prompt History", " Feedback Summary"])
    user_email = st.session_state.get("email", "")

    with tab1:
        st.subheader("Ask your question")
        content_type = st.selectbox("Choose Output Type", ["Story", "Poem", "Summary", "Code", "Report"])
        st.session_state.prompt = st.text_area("Enter Prompt", value=st.session_state.prompt, height=150)

        col1, col2 = st.columns([1, 1.2])
        with col1:
            if st.button("➕ Upload File"):
                st.session_state.show_upload = not st.session_state.show_upload
        with col2:
            if st.button("🎙️ Voice Input"):
                import speech_recognition as sr
                r = sr.Recognizer()
                try:
                    with sr.Microphone() as source:
                        st.info("🎤 Listening... Please speak.")
                        audio = r.listen(source, timeout=5)
                        spoken_text = r.recognize_google(audio)
                        st.session_state.prompt = spoken_text
                        st.success("Recognized: " + spoken_text)
                except Exception as e:
                    st.error(f"Mic Error: {e}")

        uploaded_file = None
        if st.session_state.show_upload:
            uploaded_file = st.file_uploader("Choose a file", type=["pdf", "txt", "docx", "xlsx", "xls", "pptx", "jpg", "jpeg", "png"])

        if st.button("Generate Content"):
            if not st.session_state.prompt.strip() and not uploaded_file:
                st.warning("Please enter a prompt.")
            else:
                try:
                    def extract_file_content(file):
                        ext = file.name.lower()
                        if ext.endswith(".pdf"):
                            import fitz
                            doc = fitz.open(stream=file.read(), filetype="pdf")
                            return "\n".join(page.get_text() for page in doc)
                        elif ext.endswith(".txt"):
                            return file.read().decode("utf-8")
                        elif ext.endswith(".docx"):
                            from docx import Document
                            doc = Document(file)
                            return "\n".join(p.text for p in doc.paragraphs if p.text.strip())
                        elif ext.endswith((".jpg", ".jpeg", ".png")):
                            return f"[Image uploaded: {file.name}]"
                        elif ext.endswith((".xlsx", ".xls")):
                            df = pd.read_excel(file)
                            return df.astype(str).to_string(index=False)
                        elif ext.endswith(".pptx"):
                            from pptx import Presentation
                            prs = Presentation(file)
                            return "\n".join(s.text for slide in prs.slides for s in slide.shapes if hasattr(s, "text"))
                        return "[Unsupported file type]"

                    file_context = extract_file_content(uploaded_file) if uploaded_file else ""
                    full_prompt = f"{file_context[:3000]}\n\n{st.session_state.prompt}" if uploaded_file \
                        else f"Generate a {content_type.lower()} based on this prompt:\n\n{st.session_state.prompt}"

                    headers = {"Authorization": f"Bearer {GROQ_API_KEY}", "Content-Type": "application/json"}
                    payload = {"model": MODEL, "messages": [{"role": "user", "content": full_prompt}]}
                    with st.spinner("Generating..."):
                        res = requests.post("https://api.groq.com/openai/v1/chat/completions", headers=headers, json=payload)
                        if res.status_code != 200:
                            raise Exception(f"API Error {res.status_code}: {res.text}")
                        output = res.json()["choices"][0]["message"]["content"]

                        st.session_state.output = output
                        st.session_state.feedback = ""
                        st.session_state.show_regen_box = False
                        st.session_state.history.append(st.session_state.prompt)

                        st.success("✅ Content Generated")
                        st.text_area("AI Output", value=output, height=300)
                        st.download_button("📥 Download Output", output, file_name="ai_output.txt")

                        # ------ SAVE TO MYSQL ------
                        save_prompt_history(user_email, st.session_state.prompt, content_type)

                except Exception as e:
                    st.error(f"❌ Error: {e}")

        # Feedback
        if st.session_state.output:
            st.markdown('<h3 style="color:#007BFF;">Feedback</h3>', unsafe_allow_html=True)
            col1, col2 = st.columns(2)
            feedback = "Good" if col1.button("👍 Good") else "Bad" if col2.button("👎 Needs Improvement") else None

            if feedback:
                st.session_state.feedback = feedback
                st.session_state.show_regen_box = True
                # ------ SAVE FEEDBACK TO MYSQL ------
                save_feedback_log(user_email, st.session_state.prompt, content_type, st.session_state.output, feedback)
                st.success("✅ Feedback saved")

        # Edit and regenerate block 
        if st.session_state.show_regen_box:
            st.markdown('<h3 style="color:#FFC107;">Edit and Regenerate Prompt</h3>', unsafe_allow_html=True)
            edited_prompt = st.text_area(
                "Edit prompt below:",
                f"{st.session_state.prompt}\n\nPlease improve based on feedback: {st.session_state.feedback}"
            )
            if st.button("🔁 Generate Improved Output"):
                with st.spinner("Improving..."):
                    try:
                        headers = {"Authorization": f"Bearer {GROQ_API_KEY}", "Content-Type": "application/json"}
                        payload = {"model": MODEL, "messages": [{"role": "user", "content": edited_prompt}]}
                        res = requests.post("https://api.groq.com/openai/v1/chat/completions", headers=headers, json=payload)
                        if res.status_code != 200:
                            raise Exception(f"API Error {res.status_code}: {res.text}")
                        improved_output = res.json()["choices"][0]["message"]["content"]
                        st.session_state.output = improved_output
                        st.text_area("🔁 Improved Output", value=improved_output, height=300)
                        st.download_button("📥 Download Improved Output", improved_output, file_name="ai_improved_output.txt")
                    except Exception as e:
                        st.error(f"❌ Error: {e}")

    # === Feedback Log Tab ===
    with tab2:
        st.subheader("Feedback Log ")
        df = get_user_feedback_log(user_email)
        st.dataframe(df)
        if not df.empty:
            st.download_button(
                "📥 Download Feedback Log",
                df.to_csv(index=False).encode('utf-8'),
                file_name="feedback_log.csv"
            )

    # === Prompt History Tab ===
    with tab3:
        st.subheader("Prompt History ")
        df = get_user_prompt_history(user_email)
        st.dataframe(df)
        if not df.empty:
            st.download_button(
                "📥 Download Prompt History",
                df.to_csv(index=False).encode('utf-8'),
                file_name="prompt_history.csv"
            )

    # === Feedback Summary Tab (All users) ===
    with tab4:
        st.subheader("📊 Feedback Summary ")
        df = get_feedback_summary()
        if df is not None and not df.empty and 'Feedback' in df.columns:
            counts = df['Feedback'].value_counts()
            fig, ax = plt.subplots()
            ax.pie(counts, labels=counts.index, autopct="%1.1f%%", startangle=90)
            ax.axis("equal")
            st.pyplot(fig)
        else:
            st.info("No feedback data available.")

