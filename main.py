from langchain_google_vertexai import ChatVertexAI
from langchain.agents import create_agent

# Install first: uv add langchain-google-vertexai

# The credentials will be picked up automatically from GOOGLE_APPLICATION_CREDENTIALS
llm = ChatVertexAI(
    model="gemini-2.5-flash"
)

def get_weather(city: str) -> str:
    """Get weather for a given city."""
    return f"It's always sunny in {city}!"

agent = create_agent(
    model=llm,
    tools=[get_weather],
    system_prompt="You are a helpful assistant",
)