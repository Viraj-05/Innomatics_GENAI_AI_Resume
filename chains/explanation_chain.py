from langchain_openai import ChatOpenAI
from prompts.explanation_prompt import explanation_prompt

llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)

explanation_chain = explanation_prompt | llm