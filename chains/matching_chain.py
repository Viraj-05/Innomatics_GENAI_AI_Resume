from langchain_openai import ChatOpenAI
from prompts.matching_prompt import matching_prompt

llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)

matching_chain = matching_prompt | llm