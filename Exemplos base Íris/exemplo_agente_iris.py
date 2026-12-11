"""04. Agente usando o toolkit pronto (slides 32 e 33).

Requer servidor local ativo. As funções de negócio estão prontas no
arquivo exemplo_funcao_iris.py e leem iris.data; exemplo_toolkit_iris.py registra
as duas ferramentas no toolkit. Não há treinamento de classificador.
"""

# Para importar o config_modelo_local que está na pasta anterior
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import asyncio
from agentscope.agent import Agent, ReActConfig
from agentscope.state import AgentState
from agentscope.permission import PermissionContext, PermissionMode
from agentscope.message import UserMsg
from config_modelo_local import criar_modelo, exigir_conclusao
from exemplo_toolkit_iris import toolkit


def criar_agente(modelo) -> Agent:
    prompt = """
                Você é um tutor para os alunos.

                Você possui ferramentas para consultar informações sobre espécies de flores.

                Regras:
                - Sempre utilize uma ferramenta quando precisar consultar informações.
                - Nunca invente resultados.
                - Nunca assuma informações que não vieram das ferramentas.
                - Explique sua resposta utilizando apenas os dados retornados pelas ferramentas.
            """


    # Compare a diferença entre os dois prompts
    '''
    prompt = """
                Consulte a amostra pelo ID e passe as quatro medidas retornadas 
                para classificar_flor. Relate a espécie retornada. 
                A função consulta o rótulo de medidas cadastradas em iris.data; 
                não prevê novas flores.
            """
    '''
            
    state = AgentState(
        permission_context=PermissionContext(
            mode=PermissionMode.BYPASS,
        ),
    )

    return Agent(
        name="Botanico",
        system_prompt=(prompt),
        model=modelo,
        toolkit=toolkit,
        react_config=ReActConfig(max_iters=6),
        state=state,
    )


async def main() -> None:    
    agente = criar_agente(criar_modelo())

    message = UserMsg(
        name="aluno",
        content=[
            {
                "type": "text",
                "text": (
                    "Identifique a espécie da amostra 1."
                ),
            }
        ],
    )

    # Executar o agente
    resposta = await agente.reply(message)
    
    exigir_conclusao(resposta)
    print("RESPOSTA:", resposta.get_text_content())  # Espécie esperada para a amostra 1: setosa.

    print("CHAMADAS FEITAS PELO AGENTE:")
    for mensagem in agente.state.context:
        for chamada in mensagem.get_content_blocks("tool_call"):
            print(chamada.name, chamada.input)


if __name__ == "__main__":
    asyncio.run(main())
