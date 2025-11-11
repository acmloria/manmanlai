import streamlit as st
from ai_corrector import correct_essay, CorrectionError
import json, os

st.set_page_config(page_title="Essay Corrector", layout="centered")
st.title("Essay Corrector")

tabs = st.tabs(["Corrector", "Teacher Review"])

with tabs[0]:
    st.caption("Enter your essay on the left, view the AI-corrected version on the right.")
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("You Essay")
        essay = st.text_area(
            "Input Essay",
            height = 350,
            placeholder = "Type or paste your essay here...",
            label_visibility = "collapsed"
        )

        submit_btn = st.button("Submit", type = "primary")

    with col2:
        st.subheader("Corrected Essay")
        corrected_placeholder = st.empty

    if submit_btn:
        if not essay.strip():
            st.error("Please enter your essay first.")