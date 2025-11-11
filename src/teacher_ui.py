import json
import streamlit as st
from essay_corrector.models import CorrectionRecord

def render(svc):
    st.caption("Browse AI suggestions, edit the corrected text, and save teacher reviews.")
    corrections = svc.list_corrections()

    if not corrections:
        st.info("No corrections found yet. Run a correction in the Learner tab.")
        return

    def label(r: CorrectionRecord):
        snippet = r.input.replace("\n", " ")
        if len(snippet) > 60:
            snippet = snippet[:60] + "…"
        return f"[{r.timestamp}] {snippet} ({r.id})"

    selected = st.selectbox(
        "Pick a record to review",
        options=corrections,
        format_func=label,
        index=len(corrections) - 1,
    )

    left, right = st.columns(2)
    with left:
        st.subheader("👩‍🎓 Learner Essay (read-only)")
        st.text_area("Learner", selected.input, height=260, label_visibility="collapsed", disabled=True)
        st.subheader("📝 AI Feedback")
        for fb in selected.result.feedback:
            st.markdown(f"- {fb}")

    with right:
        st.subheader("🤖 AI-Corrected (read-only)")
        st.text_area("AI", selected.result.corrected, height=260, label_visibility="collapsed", disabled=True)
        st.subheader("✏️ Teacher-Edited (editable)")
        teacher_text = st.text_area("Edit", selected.result.corrected, height=260, label_visibility="collapsed")

    st.divider()
    c1, c2, c3 = st.columns([1, 1, 2])
    with c1:
        verdict = st.selectbox("Verdict", ["approved", "needs_work"])
    with c2:
        teacher_name = st.text_input("Teacher name", "")
    with c3:
        notes = st.text_input("Notes", "")

    if st.button("💾 Save Teacher Review", type="primary"):
        if not teacher_text.strip():
            st.error("Teacher-edited text is empty.")
        else:
            try:
                rv = svc.save_review(
                    selected,
                    teacher_text,
                    verdict=verdict,
                    teacher_name=teacher_name,
                    notes=notes,
                )
            except Exception as e:
                st.error("Failed to save review.")
                st.exception(e)
            else:
                st.success("Review saved.")
                st.json(rv.model_dump())
                st.download_button(
                    "⬇️ Download this review JSON",
                    data=json.dumps(rv.model_dump(), ensure_ascii=False, indent=2),
                    file_name=f"teacher_review_{rv.review_id}.json",
                    mime="application/json",
                )
