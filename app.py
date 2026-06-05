import os
import requests
import certifi
import streamlit as st

from dotenv import load_dotenv
from langchain.tools import tool
from langchain import hub
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain.agents import create_react_agent, AgentExecutor

# =========================

# Environment Setup

# =========================

os.environ["SSL_CERT_FILE"] = certifi.where()

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")

# =========================

# Page Config

# =========================

st.set_page_config(
    page_title="Gemini AI Agent",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Gemini LangChain Agent")
st.caption("Gemini + Tavily Search + Weather Tool")

# =========================

# Sidebar

# =========================

with st.sidebar:
    st.header("API Status")

    st.write(
        "Google API:",
        "✅ Loaded" if GOOGLE_API_KEY else "❌ Missing"
    )

    st.write(
        "Tavily API:",
        "✅ Loaded" if TAVILY_API_KEY else "❌ Missing"
    )

    st.write(
        "Weather API:",
        "✅ Loaded" if WEATHER_API_KEY else "❌ Missing"
    )

# =========================

# Tools

# =========================

search_tool = TavilySearchResults(max_results=5)

@tool
def get_weather_data(city: str) -> str:
    """Get current weather information for a city."""
    try:
        url = (
            f"https://api.weatherstack.com/current?"
            f"access_key={WEATHER_API_KEY}"
            f"&query={city}"
        )

        response = requests.get(url, timeout=10)
        data = response.json()

        if "current" not in data:
            return f"Unable to fetch weather for {city}"

        return (
            f"City: {city}\n"
            f"Temperature: {data['current']['temperature']}°C\n"
            f"Weather: {data['current']['weather_descriptions'][0]}\n"
            f"Humidity: {data['current']['humidity']}%"
        )

    except Exception as e:
        return f"Weather tool error: {str(e)}"

tools = [search_tool, get_weather_data]

# =========================

# Build Agent

# =========================

@st.cache_resource
def build_agent():
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=GOOGLE_API_KEY,
        temperature=0
    )

    prompt = hub.pull("hwchase17/react")

    agent = create_react_agent(
        llm=llm,
        tools=tools,
        prompt=prompt
    )

    executor = AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=True,
        handle_parsing_errors=True
    )

    return executor

# =========================

# Validation

# =========================

if not GOOGLE_API_KEY:
    st.error("GOOGLE_API_KEY not found in .env")
    st.stop()

# =========================

# Agent Instance

# =========================

agent_executor = build_agent()

# =========================

# UI

# =========================

query = st.text_input(
    "Ask a question",
    placeholder="What is the capital of India?"
)

if st.button("Run Agent"):
    if not query.strip():
        st.warning("Please enter a question.")
    else:
        with st.spinner("Thinking..."):
            try:
                result = agent_executor.invoke(
                    {"input": query}
                )

                st.success("Completed")

                st.subheader("Answer")
                st.write(result["output"])

            except Exception as e:
                st.error(str(e))
