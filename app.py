from dotenv import load_dotenv
load_dotenv()

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

prompt = ChatPromptTemplate.from_template(
"Explain {topic} in simple words."
)

chain = prompt | llm

result = chain.invoke({"topic": "LangChain"})
print(result.content)
