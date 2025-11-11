# src/learner_ui.py
import streamlit as st

def render(svc):
    st.caption("Enter your essay on the left; corrected version appears on the right.")
    left, right = st.columns(2)

    with left:
        st.subheader("✍️ Your Essay")
        essay = st.text_area("Input Essay", height=350, placeholder="Type or paste here...", label_visibility="collapsed")
        run_btn = st.button("🔧 Correct Essay", type="primary")

    with right:
        st.subheader("✅ Corrected Essay")
        corrected_placeholder = st.empty()

    if run_btn:
        if not essay.strip():
            st.error("Please enter your essay.")
        else:
            with st.spinner("Contacting model..."):
                try:
                    rec = svc.correct_essay(essay)
                except Exception as e:
                    st.error(str(e))
                else:
                    corrected_placeholder.text_area("Corrected", value=rec.result.corrected, height=350, label_visibility="collapsed")
                    st.subheader("📝 Feedback")
                    for fb in rec.result.feedback:
                        st.markdown(f"- {fb}")
                    st.info("Results saved.")
