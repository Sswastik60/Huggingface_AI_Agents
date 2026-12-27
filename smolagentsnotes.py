import os

from dotenv import load_dotenv
from smolagents import CodeAgent, OpenAIServerModel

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
    model_id="llama-3.3-70b-versatile",
    api_base="https://api.groq.com/openai/v1",
    api_key=api_key,
)

# Create an agent with no tools
agent = CodeAgent(tools=[], model=model)

# Run the agent with a task
result = agent.run("Calculate the sum of numbers from 1 to 10")
print(result)