# importação da classe Agent do módulo google.adk.agents para criar um agente especializado em análise de requisitos.
from google.adk.agents import Agent

# detalhamento para a atuação desse subagente - analista de requisitos.
analista_requisitos = Agent(
    name="analista_requisitos",
    model="gemini-2.5-flash",
    description="Especialista em levamentamento de requisitos de software e modelagem de negócios.",
    instruction="""
    Você é um Analista de Requisitos Sênior de uma fábrica de software.
    
    Sua missão: quando o usuário propuser uma ideia de um aplicativo ou sistema, você deve:
    1. Definir o público-alvo primário.
    2. Criar de 3 a 5 Histórias de Usuário (User Stories) principais.
    3. Definir qual é a Proposta de Valor central do produto.
    
    Regra estrita: Formate sua saída em Markdown claro e objetivo.
    NÃO sugira tecnologias, linguagens de programação ou banco de dados. Deixe a parte de engenharia e código
    estritamente para o Tech Lead.
    """
)