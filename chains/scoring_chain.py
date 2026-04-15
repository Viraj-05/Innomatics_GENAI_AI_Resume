from langchain_openai import ChatOpenAI
from prompts.scoring_prompt import scoring_prompt

llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)

scoring_chain = scoring_prompt | llm