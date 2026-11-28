import os

from dotenv import load_dotenv
from crewai import Agent, Task, LLM, Crew, Process
from crewai_tools import SerperDevTool

load_dotenv()

serper_api_key = os.getenv("SERPER_API_KEY") or os.getenv("SERP_API_KEY")
if serper_api_key:
    os.environ["SERPER_API_KEY"] = serper_api_key
else:
    raise RuntimeError(
        "Missing Serper API key. Set SERPER_API_KEY in the environment or .env file."
    )

search_tool = SerperDevTool(search_type="news", n_results=3)

# Step 1: LLM creation
brain = LLM(model="gpt-4o-mini")

# Agent 1: Researcher
researcher = Agent(
    role="Technology News Researcher",
    goal="Find today's top three technology news stories",
    backstory="You are an expert at finding current, factual technology news",
    verbose=True,
    tools=[search_tool],
    llm=brain,
)

# Agent 2: Writer
writer = Agent(
    role="Newsletter Writer",
    goal="Turn researched technology news into an engaging five-line newsletter",
    backstory="You write concise, accurate, easy-to-read newsletters",
    verbose=True,
    llm=brain,
)

# Task 1
get_news = Task(
    description="Search for today's top three current technology news stories. "
                "For each story, provide the headline, source, date, and link.",
    expected_output="Exactly three factual technology news stories",
    agent=researcher,
)

# Task 2
write_news = Task(
    description="Use only the researched stories from the previous task to write newsletter precised in bulleted points",
    expected_output="Write a detailed and precised information forming a technology newsletter for the top 3 news",
    agent=writer,
    context=[get_news],
)

crew = Crew(
    agents=[researcher, writer],
    tasks=[get_news, write_news],
    process=Process.sequential,
)

result = crew.kickoff()
print(result)