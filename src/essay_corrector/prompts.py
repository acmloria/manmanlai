SYSTEM_PROMPT = (
    "You are a precise essay corrector."
    "You improve grammar, clarity, and tone while preserving meaning."
    "Always return valid JSON only."
)

USER_PROMPT_TEMPLATE = """
Rewrite and improve the learner's essay. Keep meaning, fix grammar, and remove redundancies.

Return ONLY a JSON object with this exact schema:

{{
    'corrected': 'string (the fully corrected essay)',
    'feedback': ['3-5 short bullet points with actionable advice'],
    'changes': [
    {{'from': 'original phrase/sentence', 'to': 'improved version'}}
    ]
}}

Learner essay: {text}
"""