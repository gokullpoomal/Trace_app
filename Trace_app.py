
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# Load API key
load_dotenv()

# Initialize OpenAI model
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.7
)

# Define prompts
prompts = [
    "Explain Artificial Intelligence in simple words.",
    "What is LangChain?",
    "Give me 5 AI freelancing business ideas."
]

# Execute prompts
for i, p in enumerate(prompts, start=1):
    print(f"\n--- Response {i} ---")

    response = llm.invoke(p)

    print(response.content)
