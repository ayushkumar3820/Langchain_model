from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()


model=ChatGoogleGenerativeAI(
    model="gemini-1.5-pro",
    temperature=0.3

)

result = model.invoke("Explain the theory of relativity in simple terms.")
print(result.content)