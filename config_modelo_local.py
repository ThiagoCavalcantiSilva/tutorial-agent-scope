"""01. Conexão local usada na aula: LM Studio (ou Ollama compatível)."""
from pydantic import SecretStr
from agentscope.credential import OpenAICredential
from agentscope.model import OpenAIChatModel


def criar_modelo() -> OpenAIChatModel:
    return OpenAIChatModel(
        credential=OpenAICredential(
            api_key=SecretStr("lm-studio"),  # Marcador para servidor sem autenticação.
            base_url="http://127.0.0.1:1234/v1",
            # Ollama: base_url="http://127.0.0.1:11434/v1"
        ),
        model="qwen3.5-4b",  # Use o ID carregado no servidor local.
        stream=False,
        max_retries=0,
        client_kwargs={"timeout": 90.0},
        # Opção do template Qwen/LM Studio usado no projeto.
        # Remova se o servidor/template escolhido não aceitar esse parâmetro.
        extra_body={"chat_template_kwargs": {"enable_thinking": False}},
    )


def exigir_conclusao(resposta) -> None:
    """Recusa erro, pausa ou limite excedido antes de consumir a resposta."""
    if resposta.finished_reason != "completed":
        raise RuntimeError(
            f"Resposta incompleta: {resposta.finished_reason}; erro={resposta.error}"
        )
