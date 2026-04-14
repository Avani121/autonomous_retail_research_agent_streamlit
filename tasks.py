from crewai import Task
from agents import research_agent, summary_agent

research_task = Task(
    description="Research the topic: {topic} using the internet",
    agent=research_agent,
    expected_output="Detailed research findings"
)

summary_task = Task(
    description="Summarize the research findings into key points",
    agent=summary_agent,
    expected_output="Clear summary of insights"
)