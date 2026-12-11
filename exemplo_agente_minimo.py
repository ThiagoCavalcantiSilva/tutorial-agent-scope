"""02. Exemplo de agente, sem ferramentas."""
import asyncio
from agentscope.agent import Agent
from agentscope.message import UserMsg
#from config_modelo_local import criar_modelo, exigir_conclusao
from config_modelo_remoto import criar_modelo, exigir_conclusao


async def main() -> None:
    agente = Agent(
        name="Tutor",
        system_prompt="Responda em português, de forma breve.",
        model=criar_modelo(),
    )
    entrada = UserMsg(name="aluno", content="O que é uma tool?")
    resposta = await agente.reply(entrada)  # Msg, não uma string
    exigir_conclusao(resposta)
    print(resposta.get_text_content())  # Texto varia conforme o modelo.


if __name__ == "__main__":
    asyncio.run(main())
