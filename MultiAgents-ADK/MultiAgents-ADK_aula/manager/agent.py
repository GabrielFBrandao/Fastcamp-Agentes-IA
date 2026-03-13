# Este é o 'Entrypoint' (Ponto de Entrada) do nosso Sistema Multi-Agentes (MAS).
# O Manager atua como um roteador de intenções: ele recebe o prompt do usuário
# e decide qual especialista acionar. As importações relativas (.) garantem que 
# o projeto possa ser empacotado e executado sem quebrar as referências de módulo.
from google.adk.agents import Agent
from google.adk.tools.agent_tool import AgentTool

# Injeção de Dependências: Importação dos módulos internos(sub_agents e tools)
from .sub_agents.funny_nerd.agent import funny_nerd
from .sub_agents.news_analyst.agent import news_analyst
from .sub_agents.stock_analyst.agent import stock_analyst
from .tools.tools import get_current_time

# O framework ADK permite duas estratégias de roteamento aqui:
# 1. 'sub_agents': Delegação hierárquica nativa (stock_analyst e funny_nerd).
# 2. 'AgentTool': Um wrapper poderoso que transforma um agente inteiro 
# (news_analyst) em uma ferramenta invocável, misturado com funções Python 
# puras (get_current_time).
root_agent = Agent(
    name="manager",
    model="gemini-2.0-flash",
    description="Manager agent",
    instruction="""
    You are a manager agent that is responsible for overseeing the work of the other agents.

    Always delegate the task to the appropriate agent. Use your best judgement 
    to determine which agent to delegate to.

    You are responsible for delegating tasks to the following agent:
    - stock_analyst
    - funny_nerd

    You also have access to the following tools:
    - news_analyst
    - get_current_time
    """,
    sub_agents=[stock_analyst, funny_nerd],
    tools=[
        AgentTool(news_analyst),
        get_current_time,
    ],
)