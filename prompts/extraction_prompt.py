from langchain_core.prompts import PromptTemplate

extraction_prompt = PromptTemplate(
    input_variables=["resume"],
    template="""
Extract the following from the resume:

- Skills
- Tools
- Experience

Rules:
- Only extract what is explicitly mentioned
- Do NOT assume anything

Resume:
{resume}

Output format (JSON):
{{
    "skills": [],
    "tools": [],
    "experience": ""
}}
"""
)