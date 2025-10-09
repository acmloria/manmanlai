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
│
├── app.py # Main Streamlit interface (two tabs: Corrector + Teacher Review)
├── ai_corrector.py # Handles OpenAI calls and saves results to JSONL
├── prompts.py # Stores prompt templates for system and user
├── openai_config.py # OpenAI API setup (reads key from .env or environment)
├── teacher_review.py # Loads correction logs and saves teacher reviews
├── requirements.txt # Python dependencies
└── results/
├── corrections.jsonl # AI correction logs
└── teacher_reviews.jsonl # Teacher review logs
```

Make sure you have your OpenAI API key before running!

Run with:
```bash
streamlit run app.py
```