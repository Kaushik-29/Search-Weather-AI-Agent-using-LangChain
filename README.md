# Search-Weather-AI-Agent-using-LangChain

An intelligent AI Agent built with **LangChain**, **Google Gemini**, **Tavily Search**, **WeatherStack API**, and **Streamlit**. The agent can perform real-time web searches and fetch live weather information by dynamically selecting the appropriate tool based on the user's query.

## Features

* Real-time web search using Tavily Search API
* Live weather information using WeatherStack API
* Google Gemini 2.5 Flash integration
* LangChain ReAct Agent architecture
* Streamlit-based interactive web interface
* Tool calling and reasoning capabilities
* Environment variable management using Python Dotenv

## Tech Stack

* Python
* LangChain
* Google Gemini
* Tavily Search API
* WeatherStack API
* Streamlit
* Python Dotenv

## Project Architecture

User Query
↓
LangChain ReAct Agent
↓
Google Gemini 2.5 Flash
↓
Tool Selection
├── Tavily Search Tool
└── Weather Tool
↓
Final Response

## Installation

### Clone Repository

```bash
git clone https://github.com/your-username/Search-Weather-AI-Agent-using-LangChain.git

cd Search-Weather-AI-Agent-using-LangChain
```

### Create Virtual Environment

```bash
python -m venv langagent
```

### Activate Virtual Environment

Windows:

```bash
langagent\Scripts\activate
```

Linux/Mac:

```bash
source langagent/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file in the project root directory.

```env
GOOGLE_API_KEY=your_google_api_key

TAVILY_API_KEY=your_tavily_api_key

WEATHER_API_KEY=your_weatherstack_api_key
```

## Running the Application

```bash
streamlit run app.py
```

The application will start locally and open in your browser.

## Example Queries

* What is the capital of India?
* Latest AI news today
* Weather in Chennai
* Current weather in New York
* Who won the latest IPL match?
* Top technology trends in 2026

## Folder Structure

```text
Search-Weather-AI-Agent-using-LangChain/
│
├── app.py
├── requirements.txt
├── .env
├── README.md
└── screenshots/
```

## Future Improvements

* Chat history memory
* Multi-tool agent support
* Voice assistant integration
* Docker deployment
* Advanced RAG capabilities
* Multi-agent workflows using LangGraph

## Learning Outcomes

This project demonstrates:

* Agentic AI workflows
* Tool Calling
* Prompt Engineering
* LangChain Agent Framework
* API Integration
* Streamlit Deployment
* Gemini Integration

## Author

Kaushik Kumar Reddy S

Computer Science Engineering Student | AI & Full-Stack Developer

If you found this project useful, consider giving it a ⭐ on GitHub.
