# broken-agent.py
import os
from langchain.agents import initialize_agent, Tool, create_react_agent, AgentExecutor
from langchain.chains import llm
from langchain_core.prompts import PromptTemplate
from langchain_openai import OpenAI
from dotenv import load_dotenv
# Load environment variables
load_dotenv()

# Verify API key is loaded
if not os.getenv("OPENAI_API_KEY"):
    raise ValueError("OPENAI_API_KEY not found in .env file")
# Tool with vague description (will cause tool hallucination)
# tools = [
#     Tool(
#         name="DataTool",
#         func=lambda x: "Some data",
#         description="Does data stuff"  # Vague!
#     )
# ]

tools = [
    Tool(
        name="Flight Search Tool",
        func=lambda x: f"Searching flights: {x}. Found: LON-123 for $450",
        description="""
        Searches for flights between cities.
        Input: "from CITY to CITY on DATE"
        Returns: Flight options with prices"""
    ),
    Tool(
        name="Restaurant Search Tool",
        func=lambda x: f"Searching Restaurants: {x}. Found: TGIF for $20 pp",
        description="""
    Searches for restaurants in a given price range"""
    ),
    Tool(
        name="Nearby attraction finder",
        func=lambda x: f"Searching places to see : {x}. Found: Castle park, palance",
        description="""
    Searches for attraction in a radius of 10 miles"""
    ),
]
llm = OpenAI(temperature=0)

# No loop detection, no goal validation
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
    handle_parsing_errors=True,
    max_iterations=10,  # Prevent runaway
    max_execution_time=30  # 30 second timeout
)
# Complex goal likely to cause drift

result = agent_executor.invoke({
    "input": "Find me the cheapest flight to London, but also tell me about London's history, and recommend restaurants."
})

print("\n" + "="*50)
print("FIXED AGENT RESULT:")
print("="*50)
print(result['output'])

# Document what goes wrong!