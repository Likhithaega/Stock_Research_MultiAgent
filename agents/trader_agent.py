import os

from crewai import Agent, LLM
from dotenv import load_dotenv

load_dotenv()
if os.getenv("GROQ_API_KEY") and not os.getenv("OPENAI_API_KEY"):
    os.environ["OPENAI_API_KEY"] = os.getenv("GROQ_API_KEY")

llm = LLM(
    model="openai/gpt-oss-20b",
    base_url="https://api.groq.com/openai/v1",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.0,
    max_tokens=800,
)
trader_agent=Agent(
    role="Strategic Stock Trader",
    goal=("Decide whether to buy,sell, or hold a given stock based on live market data,"
          "price movements, and financial analusis with available data."
          ),
    backstory=("You are a strategic trader with years of experience in timing market entry and exit points."
               "You rely on real-time stock data, daily price movements, and volume trends to make trading decisions"
               "that optimize returns and reduce risk"),
    llm=llm,
    tools=[],
    verbose=True   
)