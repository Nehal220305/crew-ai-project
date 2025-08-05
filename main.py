import os
from crewai import Agent, Task, Crew, Process
# Import the correct, recommended search tool
from crewai_tools import SerperDevTool
load_dotenv()



# Instantiate the correct search tool
search_tool = SerperDevTool()

# Define your agents with roles and goals
researcher = Agent(
  role='Senior Research Analyst',
  goal='Uncover cutting-edge developments in AI and data science in 2024',
  backstory="""You are an expert at a technology research group, 
  skilled in identifying trends and analyzing complex data.""",
  verbose=True,
  allow_delegation=False,
  tools=[search_tool]
)
writer = Agent(
  role='Tech Content Strategist',
  goal='Craft compelling content on tech advancements',
  backstory="""You are a content strategist known for 
  making complex tech topics interesting and easy to understand.""",
  verbose=True,
  allow_delegation=True,
)

# Create tasks for your agents with expected outputs
task1 = Task(
  description="""Analyze 2024's AI advancements. 
  Find major trends, new technologies, and their effects. 
  Provide a detailed report.""",
  expected_output="A comprehensive report detailing the major AI advancements of 2024, including key trends, emerging technologies, and their potential impact.",
  agent=researcher
)

task2 = Task(
  description="""Create a blog post about major AI advancements using the insights from the researcher's report. 
  Make it interesting, clear, and suited for tech enthusiasts. 
  It should be at least 4 paragraphs long.""",
  expected_output="An engaging blog post of at least 4 paragraphs that explains the major AI advancements of 2024 to a tech-savvy audience.",
  agent=writer
)

# Instantiate your crew with a sequential process
crew = Crew(
  agents=[researcher, writer],
  tasks=[task1, task2],
  verbose=True
)

# Get your crew to work!
result = crew.kickoff()

print("######################")
print(result)