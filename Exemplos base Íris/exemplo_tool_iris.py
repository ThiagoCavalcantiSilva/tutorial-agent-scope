"""02. Uma das formas de criar ferramentas: Schema manual.

Requer servidor local ativo. O exemplo termina no resultado da função;
o ciclo completo com duas ferramentas aparece em exemplo_agente_iris.py.
"""

# Para importar o config_modelo_local que está na pasta anterior
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import asyncio
import json
from agentscope.message import Msg
from config_modelo_local import criar_modelo
from exemplo_funcao_iris import consultar_amostra

tools = [
    {
        "type": "function",
        "function": {
            "name": "consultar_amostra",
            "description": "Consulta medidas em iris.data pelo ID local, de 1 a 150.",
            "parameters": {
                "type": "object",
                "properties": {
                    "id_amostra": {
                        "type": "integer",
                        "description": "Identificador de 1 a 150 no arquivo fornecido.",
                    },
                },
                "required": ["id_amostra"],
            },
        },
    },
]


async def main():
    model = criar_modelo()

    message = Msg(
        name="user",
        role="user",
        content=[
            {
                "type": "text",
                "text": "Use a ferramenta consultar_amostra para consultar a amostra 1.",
            }
        ],
    )

    # 1. Pergunta ao modelo
    response = await model(messages=[message], tools=tools)
    print("=== PRIMEIRA RESPOSTA ===")
    print(response)

    # 2. Encontrar o tool call
    tool_call = next(
        block for block in response.content if block.type == "tool_call"
    )

    # 3. Obter os argumentos
    arguments = json.loads(tool_call.input)
    print("\n=== TOOL CALL ===")
    print("Nome:", tool_call.name)
    print("Argumentos:", arguments)

    # 4. Executar a função Python
    result = consultar_amostra(**arguments)
    print("\n=== RESULTADO DA TOOL ===")
    print(result)


if __name__ == "__main__":
    asyncio.run(main())
