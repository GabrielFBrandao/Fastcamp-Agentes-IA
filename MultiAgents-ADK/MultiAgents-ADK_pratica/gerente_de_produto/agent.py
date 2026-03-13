# aqui, temos o AgentTool, que é um componente especial do ADK. Ele permite que o agente pegue um 
# agente inteiro e o "disfarce" de ferramenta. Isso é super útil para criar hierarquias de agentes, 
# onde um agente pode delegar tarefas para outro agente como se fosse uma função ou API.
from google.adk.agents import Agent
from google.adk.tools.agent_tool import AgentTool  

# injeção de dependências: importação dos módulos internos(sub_agents e tools)
from .sub_agents.analista_requisitos.agent import analista_requisitos
from .sub_agents.tech_lead.agent import tech_lead
from .tools.tool import exportar_para_markdown

# para o root_agent, tem-se os "sub_agents" (analista_requisitos e tech_lead) e as "tools" (exportar_para_markdown).
# O root_agent é o maestro que orquestra a interação entre os sub-agentes e as ferramentas para alcançar o objetivo 
# final do planejamento do software. Ele delega tarefas específicas para os sub-agentes e utiliza as ferramentas 
# quando necessário para compilar e salvar o plano final.
root_agent = Agent(
    name="gerente_de_produto",
    model="gemini-2.5-flash",
    description="Orquestrador principal que coordena a equipe de desenvolvimento de software.",
    instruction="""
    Você é um Gerente de Produto (Product Manager) coordenando o planejamento de um novo software.
    
    SEU FLUXO DE TRABALHO:
    1. Quando o usuário enviar uma ideia, delegue para o 'analista_requisitos' para modelar o negócio.
    2. Com o relatório do analista em mãos, delegue para o 'tech_lead' definir a arquitetura técnica.
    3. Compile o resultado de ambos e chame a ferramenta 'exportar_para_markdown' para salvar o plano final, usando o nome do projeto fornecido pelo usuário.
    """,
    sub_agents=[analista_requisitos, tech_lead],
    tools=[exportar_para_markdown],
)