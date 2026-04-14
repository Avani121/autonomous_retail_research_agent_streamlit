import os
from dotenv import load_dotenv
from crewai import Agent, LLM
from tools import search_tool

load_dotenv()

llm = LLM(
    model="groq/llama-3.3-70b-versatile",
    temperature=0.2
)

research_agent = Agent(
    role="Retail Market Researcher",
    goal="Search the internet for retail industry insights",
    backstory="Expert in retail market trends",
    tools=[search_tool],
    llm=llm,
    verbose=True
)

summary_agent = Agent(
    role="Retail Analyst",
    goal="Summarize research findings",
    backstory="Business analyst specializing in retail insights",
    llm=llm,
    verbose=True
)