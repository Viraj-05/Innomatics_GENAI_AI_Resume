from langchain_openai import ChatOpenAI
from prompts.extraction_prompt import extraction_prompt

llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)

extraction_chain = extraction_prompt | llm