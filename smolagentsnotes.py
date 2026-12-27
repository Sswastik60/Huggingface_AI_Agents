import os

from dotenv import load_dotenv
from smolagents import CodeAgent, OpenAIServerModel,DuckDuckGoSearchTool

# Load variables from a local .env file if present
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise SystemExit(
        "Missing GROQ_API_KEY. Set it in PowerShell with:\n"
        '  $env:GROQ_API_KEY="gsk_your_key_here"\n'
        "Or add GROQ_API_KEY=gsk_your_key_here to a local .env file."
    )

# Initialize a model using Groq's OpenAI-compatible API
model = OpenAIServerModel(
    model_id="qwen/qwen3.8-27b",
    api_base="https://api.groq.com/openai/v1",
    api_key=api_key,
)

# Create an agent with no tools
agent = CodeAgent(tools=[DuckDuckGoSearchTool()], model=model)

# Now the agent can search the web!
result = agent.run("What is the current weather in Paris?")
print(result)