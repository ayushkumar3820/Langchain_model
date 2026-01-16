from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

llm=ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.3

)

result = llm.invoke("What is my name ")
print(result.content)