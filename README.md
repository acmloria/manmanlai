# Essay Corrector & Teacher Review App

A Streamlit-based web app that uses OpenAI’s GPT models to automatically correct learner essays, provide feedback, and allow teachers to review and revise AI suggestions.

---

## Features

- **Essay Correction (AI Mode)**  
  Learners or teachers can input essays, and the app sends them to the OpenAI API for grammar and clarity corrections.  
  The corrected essay, feedback, and sample change explanations are displayed side by side.

- **Automatic Logging**  
  All corrections are appended to a JSONL file (`results/corrections.jsonl`) for easy record-keeping.

- **Teacher Review Interface**  
  Teachers can browse AI suggestions, view the original and corrected essays, edit the AI result, and save their reviewed version into a separate file (`results/teacher_reviews.jsonl`).

---

## Project Structure
```
essay_corrector/
├─ pyproject.toml
├─ requirements.txt
├─ .env.example
├─ Makefile
├─ .pre-commit-config.yaml
├─ src/
│  ├─ app.py
│  ├─ essay_corrector/
│  │  ├─ __init__.py
│  │  ├─ config.py
│  │  ├─ logging_setup.py
│  │  ├─ prompts.py
│  │  ├─ models.py
│  │  ├─ services/
│  │  │  ├─ correction_service.py
│  │  │  └─ llm.py
│  │  └─ storage/
│  │     ├─ base.py
│  │     └─ jsonl.py
└─ tests/
   ├─ test_models.py
   └─ test_storage_jsonl.py

```

Make sure you have your OpenAI API key before running!

Run with:
```bash
streamlit run app.py
```