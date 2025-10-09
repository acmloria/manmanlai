import streamlit as st
from ai_corrector import correct_essay, CorrectionError
import json, os

st.set_page_config(page_title="Essay Corrector", layout="centered")
st.title("Essay Corrector")
st.caption("Each correction is appended to a JSONL file for history tracking.")

essay_text = st.text_area("Enter your essay here:", height = 100, placeholder="Paste or type your essay here...")
submit_btn = st.button("Correct Essay", type = "primary")

if submit_btn:
    if not essay_text.strip():
        st.error("Please enter an essay first.")
    else:
        with st.spinner("Talking to AI..."):
            try:
                result = correct_essay(essay_text)
            except CorrectionError as e:
                st.error(str(e))
            else:
                st.success("Correction complete!")
                st.text_area("Corrected essay", result["corrected"], height=100)
                st.subheader("Feedback")
                for f in result["feedback"]:
                    st.markdown(f" - {f}")
                st.info(f"Result saved.")

            