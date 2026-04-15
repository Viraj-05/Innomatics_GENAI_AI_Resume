from langchain_core.prompts import PromptTemplate

scoring_prompt = PromptTemplate(
    input_variables=["matching_data"],
    template="""
Assign a score from 0 to 100 based on skill match.

Rules:
- More matches = higher score
- Missing critical skills = lower score

Matching Data:
{matching_data}

Output:
Score: <number>
"""
)