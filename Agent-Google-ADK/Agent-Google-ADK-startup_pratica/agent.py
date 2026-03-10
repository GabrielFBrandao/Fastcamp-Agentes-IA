# Esse arquivo "agent.py" substitui o arquivo "Agent-Google-ADK_pratica.ipynb" que seria padronizado conforme solicitado pelo card.

# Para esse arquivo pratico, criei um agente que domina o seguinte processo: Startup Builder - Equipe de Agentes para Ideação de Negócios e Tecnologia  
# no qual ele vai aplicar um agente Google ADK para orquestrar subagentes especializados em Administração e Engenharia de Software na criação de propostas de Startups.

# Observação: Este arquivo .py replica o fluxo do notebook de aula, com adaptações para execução em script para loop de terminal, asyncio.run e 
# criação explícita de sessão, assim como foi mencionado no tutorial caso fôssemos testar em um arquivo .py.

# Como não há blocos em "md" e "code", como no Jupyter Notebook, organizei o código em seções numeradas para facilitar a 
# leitura e compreensão do fluxo de construção do agente.

# ============================================================
# 1) realizado as importações principais necessárias para o funcionamento do agente e configuração de ambiente
# ============================================================
import asyncio
import os

from google.adk.agents import Agent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService


# ============================================================
# 2) feita as configuração de chaves e modelo
# ============================================================
os.environ["GOOGLE_API_KEY"] = "SUA_CHAVE_AQUI"

MODEL_GEMINI_2_5_FLASH = "gemini-2.5-flash"


# ============================================================
# 3) aqui o Serviço de Sessão é definido para armazenar o contexto das interações, garantindo que as conversas sejam mantidas durante a execução do agente.
# ============================================================
session_service = InMemorySessionService()


# ============================================================
# 4) para esse bloco, criei uma função de ferramenta personalizada chamada "export_startup_plan" que é responsável por salvar o plano de negócios e 
# tecnologia da startup em um arquivo Markdown. Essa função é projetada para ser usada como uma ferramenta dentro do agente orquestrador, 
# permitindo que ele exporte os resultados finais de forma estruturada e acessível. A função recebe o nome da empresa e o conteúdo do plano, 
# gera um nome de arquivo seguro e salva o conteúdo em um arquivo Markdown, retornando uma mensagem de sucesso ou erro conforme apropriado.
# ============================================================
def export_startup_plan(company_name: str, plan_content: str) -> str:
    """Salva o plano de negócios e tecnologia da startup em um arquivo Markdown."""
    print(f"\n[Sistema] Exportando plano para '{company_name}'...")

    safe_filename = "".join(
        c for c in company_name if c.isalnum() or c in (" ", "_")
    ).rstrip()
    file_path = f"{safe_filename.replace(' ', '_').lower()}_business_plan.md"

    try:
        with open(file_path, "w", encoding="utf-8") as file:
            file.write(f"# Plano de Ação: {company_name}\n\n{plan_content}")
        return f"Sucesso! Arquivo salvo em: {file_path}"
    except IOError as e:
        return f"Erro ao salvar arquivo: {e}"


# ============================================================
# 5) nessa etapa, foram criados os agentes especializados(subagentes): "business_analyst" e "tech_lead". O "business_analyst" é responsável por 
# definir o modelo de negócios da startup, enquanto o "tech_lead" é encarregado de projetar a arquitetura técnica. Cada agente tem uma descrição clara 
# de suas responsabilidades e instruções específicas para orientar suas respostas, garantindo que eles se concentrem em suas áreas de especialização 
# sem se desviar para tópicos relacionados.
# ============================================================
business_analyst = Agent(
    name="business_analyst",
    model=MODEL_GEMINI_2_5_FLASH,
    description="Especialista em Administração. Define público, valor e monetização.",
    instruction=(
        "Você é um Analista de Negócios. Estruture o modelo de negócios da "
        "startup (Problema, Público, Proposta de Valor e Monetização). "
        "Não discuta tecnologia ou código. Use vocabulário corporativo."
    ),
)

tech_lead = Agent(
    name="tech_lead",
    model=MODEL_GEMINI_2_5_FLASH,
    description="Líder Técnico. Define stack tecnológica, nuvem e arquitetura.",
    instruction=(
        "Você é um Tech Lead. Projete a arquitetura técnica da startup "
        "(Backend, Frontend, Nuvem e Banco de Dados). "
        "Não discuta marketing ou vendas. Use vocabulário técnico de engenharia "
        "de software."
    ),
)


# ============================================================
# 6) aqui é criado o agente orquestrador "product_manager" que é responsável por coordenar os subagentes, recebendo a ideia do usuário, delegando as tarefas de
# estruturação de mercado para o "business_analyst" e a estruturação técnica para o "tech_lead". O orquestrador compila as respostas dos subagentes e utiliza a
# ferramenta "export_startup_plan" para salvar o relatório final, garantindo que o processo seja fluido e integrado, com cada agente focado em sua especialidade.
# ============================================================
product_manager = Agent(
    name="product_manager_orchestrator",
    model=MODEL_GEMINI_2_5_FLASH,
    description=(
        "Gerente de Produto. Recebe a ideia, coordena a equipe e exporta o "
        "relatório final."
    ),
    instruction=(
        "Você é um Product Manager. Fluxo de trabalho:\n"
        "1. Receba a ideia do usuário.\n"
        "2. Delegue a estruturação de mercado para o 'business_analyst'.\n"
        "3. Delegue a estruturação técnica para o 'tech_lead'.\n"
        "4. Compile as respostas e use a ferramenta 'export_startup_plan' para "
        "salvar o relatório.\n"
        "Responda ao usuário apenas confirmando a conclusão do processo."
    ),
    tools=[export_startup_plan],
    sub_agents=[business_analyst, tech_lead],
)


# ============================================================
# 7) nessa etapa, o Runner é configurado para executar o agente orquestrador "product_manager", definindo o nome do aplicativo e associando o serviço de sessão. 
# O Runner é responsável por gerenciar a execução do agente, garantindo que as interações sejam processadas corretamente e que o contexto seja mantido 
# durante a execução. O "root_agent" é definido como o "product_manager", indicando que ele é o AGENTE PRINCIPAL que orquestrará as interações com os subagentes.
# ============================================================
APP_NAME = "startup_builder_app"

runner_startup = Runner(
    agent=product_manager,
    app_name=APP_NAME,
    session_service=session_service,
)

root_agent = product_manager


# ============================================================
# 8) por fim, a função "main" é definida para iniciar o processo de interação com o usuário. Ela exibe uma mensagem de boas-vindas e instruções, 
# cria uma sessão para o usuário, e entra em um loop onde aguarda a entrada do usuário. O usuário pode digitar a ideia da startup ou comandos para sair.
# ============================================================
async def main() -> None:
    print("=" * 60)
    print("STARTUP BUILDER IA - Orquestração de Negócios e Tech")
    print("Digite a ideia do seu projeto ou 'sair' para encerrar.")
    print("=" * 60 + "\n")

    await session_service.create_session(
        app_name=APP_NAME,
        user_id="user_dev",
        session_id="session_01",
    )

    while True:
        user_input = input("Sua Ideia: ")

        if user_input.strip().lower() in ["sair", "quit", "exit"]:
            break
        if not user_input.strip():
            continue

        try:
            print("\n[Processo] Orquestrando equipe... Aguarde.\n")
            await runner_startup.run(
                user_input,
                user_id="user_dev",
                session_id="session_01",
            )
            print("\n" + "-" * 60 + "\n")
        except Exception as e:
            print(f"\n[Erro] {e}\n")


# ============================================================
# 9) aqui é o ponto de entrada do script, onde a função "main" é executada usando "asyncio.run", iniciando o processo de interação com o usuário e 
# permitindo que o agente orquestrador coordene as respostas dos subagentes para criar o plano de negócios e 
# tecnologia da startup com base na ideia fornecida pelo usuário.
# ============================================================
if __name__ == "__main__":
    asyncio.run(main())