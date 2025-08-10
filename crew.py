




from agents import researcher, writer
from tasks import research_task, write_task

from crewai import Crew, Process 



workflow = Crew(
    agents=[researcher, writer],
    tasks=[research_task,write_task],
    process= Process.sequential
)



result =workflow.kickoff(inputs={"topic":"AI Agents"})

print(result)