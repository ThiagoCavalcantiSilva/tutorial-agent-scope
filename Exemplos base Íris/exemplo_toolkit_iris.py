"""03. Outra foram de criar função é através do FunctionTool, ele registra as funções e Toolkit as reúne.

As mesmas funções da abordagem manual estão em exemplo_funcao_iris.py.
O framework gera os parâmetros do schema a partir dos tipos e docstrings.
"""
import asyncio
import json
from agentscope.tool import FunctionTool, Toolkit
from exemplo_funcao_iris import consultar_amostra, classificar_flor

consultar_amostra_tool = FunctionTool(
    func=consultar_amostra,
    name="consultar_amostra",
    description="Consulta medidas em iris.data pelo ID local, de 1 a 150.",
    is_read_only=True,
)

classificar_flor_tool = FunctionTool(
    func=classificar_flor,
    name="classificar_flor",
    description="Consulta a espécie cadastrada para medidas exatas da base Iris.",
    is_read_only=True,
)

toolkit = Toolkit(
    tools=[consultar_amostra_tool, classificar_flor_tool],
)


async def main() -> None:
    # Esta demonstração roda sem modelo; permite comparar com o schema manual.
    schemas = await toolkit.get_tool_schemas()
    print("CONTRATOS GERADOS PELO FRAMEWORK:")
    print(json.dumps(schemas, indent=2, ensure_ascii=False))
    # Chamada direta da função, sem precisar do modelo. Porém, também podemos usar com modelo, como no exemplo anterior
    resultado = await consultar_amostra_tool(id_amostra=1)
    print("CHAMADA DIRETA DA TOOL:")
    print(resultado.content[0].text)


if __name__ == "__main__":
    asyncio.run(main())
