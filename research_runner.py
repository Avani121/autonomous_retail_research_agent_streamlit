from crewai import Crew
from tasks import research_task, summary_task

def run_research(topic):

    crew = Crew(
        agents=[research_task.agent, summary_task.agent],
        tasks=[research_task, summary_task],
        verbose=True
    )

    result = crew.kickoff(inputs={"topic": topic})

    with open("knowledge.txt", "a", encoding="utf-8") as file:
        file.write("\nTopic: " + topic + "\n")
        file.write(result.raw + "\n")
        file.write("\n-----------------\n")

    return result.raw