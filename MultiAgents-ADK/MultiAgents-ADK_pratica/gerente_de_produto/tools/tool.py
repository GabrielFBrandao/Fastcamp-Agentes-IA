# importando bibliotecas nativas do Python.
import os
from datetime import datetime

# aqui, defini a função, que será nossa ferramenta personalizada para exportar o planejamento gerado pelos agentes 
# em um arquivo físico no formato Markdown (.md). 
def exportar_para_markdown(conteudo: str, nome_projeto: str) -> dict:
    """
    Salva o planejamento gerado pelos agentes em um arquivo físico no formato Markdown (.md). 
    
    O arquivo é nomeado com base no nome do projeto e a data/hora atual para garantir unicidade e fácil identificação.
    """

    print(f"Ferramenta: exportando planejamento do projeto '{nome_projeto}' ")

    try:
        # removendo caracteres especiais e espaços do nome do projeto para criar um nome de arquivo seguro.
        # usa-se `.replace(" ", "_")` para substituir espaços por underscores e `.lower()` para garantir 
        # que o nome do arquivo seja todo em minúsculas.
        nome_seguro = nome_projeto.replace(" ", "_").lower()
        nome_arquivo = f"{nome_seguro}_planejamento.md"

        # `with open(...)` é a forma recomendada de lidar com arquivos em Python, pois garante que o arquivo 
        # seja fechado corretamente após a escrita, mesmo que ocorra um erro durante o processo.
        with open(nome_arquivo, "w", enconding="utf-8") as arquivo:
            arquivo.write(f"# Planejamento do Projeto: {nome_projeto}\n")
            arquivo.write(f"Gerado em: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            arquivo.write(conteudo)

        return {
            "status": "successo",
            "mensagem": f"Planejamento salvo com sucesso para {nome_arquivo}"
        }

    except Exception as erro:
        return {
            "status": "erro",
            "mensagem_erro": f"Falha ao salvar o planejamento: {str(erro)}"
        }
