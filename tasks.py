



from crewai import Task
from tools import tool

from agents import researcher,writer


research_task = Task(
    description=(
        "Identify the next big trend in {topic}."
        "Focus on identifying pros and cons and the overall narrative."
        "Your final report should clearly articulate the key points,"
        "its market opportunities and potential risks"

    ),

    expected_output="A comphrehensive 5 paragraphs long report on {topic}.",
    tools = [tool],
    agent= researcher

)


write_task = Task(

    description=(
        "Compose an insightful article of 5000 Lines on {topic}."
        "Focus on latest trends and how it's impacting the industry."
        "This article should be easy to understand, engaging and informative."
        

    ),

    expected_output="A 5 paragraph article on {topic} advancements formatted as markdown.",
    tools = [tool],
    agent= writer,

    async_execution=False,

    output_file='blog.md'

)
