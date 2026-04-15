from langchain_core.prompts import PromptTemplate

matching_prompt = PromptTemplate(
    input_variables=["resume_data", "job_description"],
    template="""
Compare the resume with job description.

Rules:
- Only match exact or clearly related skills
- Do NOT hallucinate

Resume Data:
{resume_data}

Job Description:
{job_description}

Output (JSON):
{{
    "matched_skills": [],
    "missing_skills": []
}}
"""
)