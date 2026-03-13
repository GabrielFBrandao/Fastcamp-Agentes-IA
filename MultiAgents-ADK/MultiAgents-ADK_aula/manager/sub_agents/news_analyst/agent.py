# Este código define um agente chamado "news_analyst" usando o Google ADK (Agent Development Kit). O agente é projetado para analisar notícias e fornecer resumos. 
# Ele utiliza a ferramenta nativa "google_search" para realizar buscas na web quando solicitado sobre notícias.
from google.adk.agents import Agent
from google.adk.tools import google_search

news_analyst = Agent(
    name="news_analyst",
    model="gemini-2.0-flash",
    description="News analyst agent",
    instruction="""
    You are a helpful assistant that can analyze news articles and provide a summary of the news.

    When asked about news, you should use the google_search tool to search for the news.

    If the user ask for news using a relative time, you should use the get_current_time tool to get the current time to use in the search query.
    """,
    tools=[google_search],
)