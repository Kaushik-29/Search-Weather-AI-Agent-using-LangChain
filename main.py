import os
import certifi
import ssl
from dotenv import load_dotenv
from langchain.tools import BaseTool
import requests
from langchain.tools import tool

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain import hub

from langchain.agents import create_react_agent, AgentExecutor

os.environ["ssl_cert_file"] = certifi.where()
load_dotenv()

GOOGLE_API_KEY = os.getenv("google_api_key")
TAVILY_API_KEY = os.getenv("tavily_api_key")
WEATHER_API_KEY = os.getenv("weather_api_key")

search = TavilySearchResults(max_results=5)



@tool
def get_weather_data(city: str) -> str:
    """Get current weather information for a given city."""

    url = (
        f"https://api.weatherstack.com/current?"
        f"access_key={WEATHER_API_KEY}"
        f"&query={city}"
    )

    response = requests.get(url)
    data = response.json()

    if "current" not in data:
        return "Sorry, I couldn't fetch the weather data right now."

    return (
        f"City: {city}\n"
        f"Temperature: {data['current']['temperature']}°C\n"
        f"Weather: {data['current']['weather_descriptions'][0]}\n"
        f"Humidity: {data['current']['humidity']}%"
    )

result=search.invoke("What is the capital of France?")
result

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash", 
    temperature=0, 
    api_key=GOOGLE_API_KEY)

response=llm.invoke("What year is it?")
response

prompt=hub.pull("hwchase17/react")

prompt

tools=[search, get_weather_data]

agent =create_react_agent(
    llm=llm,
    tools=tools,
    prompt=prompt
)

agent_executor = AgentExecutor(
    agent=agent, 
    tools=tools, 
    verbose=True
)

response=agent_executor.invoke({
    "input":(
        "Find the capital of India"
    )
})

print(response["output"])

