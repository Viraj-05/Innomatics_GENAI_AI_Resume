from langchain_core.prompts import PromptTemplate

explanation_prompt = PromptTemplate(
    input_variables=["resume_data", "matching_data", "score"],
    template="""
Explain why this score was assigned.

Resume:
{resume_data}

Matching:
{matching_data}

Score:
{score}

Give a clear explanation in 3-5 lines.
"""
)