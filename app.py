import streamlit as st
from 

st.title("Essay Corrector")

essay_text = st.text_area("Enter your essay here:", height = 250)

if st.button("Submit Essay"):
    st.write("Essay submitted successfully!")
    st.write(essay_text)