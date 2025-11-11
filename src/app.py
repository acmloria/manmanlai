# src/app.py
import streamlit as st
from essay_corrector.app_bootstrap import build_service

# Import the two UIs, each exposes render(svc)
import learner_ui
import teacher_ui

st.set_page_config(page_title="Essay Corrector", page_icon="✏️", layout="wide")
st.title("✏️ Essay Corrector Suite")

svc = build_service()  # shared services (LLM + storage)

tab_learner, tab_teacher = st.tabs(["👩‍🎓 Learner", "🧑‍🏫 Teacher Review"])

with tab_learner:
    learner_ui.render(svc)

with tab_teacher:
    # Optional gate for teacher tab
    teacher_pw = st.secrets.get("TEACHER_PASSWORD", "")
    if teacher_pw:
        entered = st.text_input("Teacher password", type="password", placeholder="Enter password")
        if not entered:
            st.info("Enter password to access the Teacher Review tab.")
            st.stop()
        if entered != teacher_pw:
            st.error("Incorrect password.")
            st.stop()
    teacher_ui.render(svc)
