import os
from dotenv import load_dotenv
from langchain.agents import create_react_agent, AgentExecutor, Tool
from langchain_openai import OpenAI
from langchain.prompts import PromptTemplate

# Load environment variables
load_dotenv()

# Verify API key is loaded
if not os.getenv("OPENAI_API_KEY"):
    raise ValueError("OPENAI_API_KEY not found in .env file")

# Define tools the agent can use
tools = [
    Tool(
        name="Calculator",
        func=lambda x: str(eval(x)),  # Convert to string
        description="Useful for math calculations. Input should be a mathematical expression."
    ),
    Tool(
        name="Search",
        func=lambda x: f"Search results for: {x}",
        description="Useful for finding information. Input should be a search query."
    )
]

# Initialize LLM
llm = OpenAI(temperature=0)

# Create the prompt template manually
template = """Answer the following questions as best you can. You have access to the following tools:

{tools}

Use the following format:

Question: the input question you must answer
Thought: you should always think about what to do
Action: the action to take, should be one of [{tool_names}]
Action Input: the input to the action
Observation: the result of the action
... (this Thought/Action/Action Input/Observation can repeat N times)
Thought: I now know the final answer
Final Answer: the final answer to the original input question

Begin!

Question: {input}
Thought:{agent_scratchpad}"""

prompt = PromptTemplate.from_template(template)

# Create the ReAct agent
agent = create_react_agent(llm, tools, prompt)

# Create an agent executor
agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,  # This shows you what the agent is thinking!
    handle_parsing_errors=True
)

# Run agent
print("Running agent...")
print("-" * 50)

result = agent_executor.invoke({
    "input": "What is 25 * 4, and then search for that number of AI testing tools"
})

print("-" * 50)
print("Final Result:")
print(result["output"])