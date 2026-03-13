# Este módulo isola as integrações com o sistema hospedeiro ou APIs externas.
# Na arquitetura multi-agentes, ferramentas ajudam muito o LLM, permitindo
# que ele saia do isolamento de texto e interaja com o mundo real (como buscar
# a hora do sistema, acessar um banco de dados ou chamar uma API REST).
from datetime import datetime

# FUNÇÃO GET_CURRENT_TIME
# A tipagem de retorno (-> dict) e a Docstring clara são 
# obrigatórias. O framework ADK realiza o 'parsing' automático da assinatura 
# da função para gerar o esquema JSON (Tool Calling) consumido pelo LLM. Sem a 
# Docstring, o agente não saberia quando invocar a ferramenta.
def get_current_time() -> dict:
    """
    Get the current time in the format YYYY-MM-DD HH:MM:SS
    """
    return {
        "current_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }