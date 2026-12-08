import os

from crewai import Agent, LLM
from dotenv import load_dotenv

from tools.stock_research_tool import get_stock_price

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
analyst_agent=Agent(
    role="Financial Market Analyst",
    goal=("Perform in-depth evaluations of publicly traded stocks using realtime data,"
          "Identifying trends, performance insights, and key financial signals to support decision making"),
    backstory=("You are  a veteran financial analyst with deep expertise in interpreting stock market data,"
               "technical trends, and fundamentals. you specialize in producing well-structured reports that evaluate"
               "stock performance using live market indicators"),
    llm=llm,
    tools=[get_stock_price],
    verbose=True   
    
)
