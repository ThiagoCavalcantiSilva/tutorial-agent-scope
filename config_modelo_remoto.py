"""01. Conexão por API: Groq por padrão; alternativa Gemini comentada (ver também gemini_compat)."""
from pathlib import Path
from dotenv import dotenv_values
from pydantic import SecretStr
from agentscope.credential import OpenAICredential
from agentscope.formatter import OpenAIChatFormatter
from agentscope.model import OpenAIChatModel

# PADRÃO — Groq. Chave: https://console.groq.com/keys
BASE_URL = "https://api.groq.com/openai/v1"
MODEL_NAME = "openai/gpt-oss-20b"
CHAVES = dotenv_values(Path(__file__).with_name(".env"), interpolate=False)
API_KEY = CHAVES.get("GROQ_API_KEY") or ""

class FormatterAPI(OpenAIChatFormatter):
    """Groq não aceita o campo de remetente messages[].name."""
    async def format(self, msgs):
        mensagens = await super().format(msgs)
        for mensagem in mensagens:
            mensagem.pop("name", None)
        return mensagens


def criar_modelo() -> OpenAIChatModel:
    if not API_KEY.strip():
        raise ValueError("Preencha GROQ_API_KEY no arquivo .env dos exemplos")
    return OpenAIChatModel(
        credential=OpenAICredential(api_key=SecretStr(API_KEY), base_url=BASE_URL),
        model=MODEL_NAME,
        formatter=FormatterAPI(),
        stream=False,
        max_retries=0,
        client_kwargs={"timeout": 90.0},
    )

'''
# ALTERNATIVA — Gemini. Comente criar_modelo() acima e remova as aspas triplas.
# Chave: https://aistudio.google.com/api-keys
# A correção auxiliar preserva thought_signature no AgentScope 2.0.6.

from gemini_compat import GeminiChatModelCompat

def criar_modelo():
    chave = CHAVES.get("GEMINI_API_KEY") or ""
    if not chave.strip():
        raise ValueError("Preencha GEMINI_API_KEY no arquivo .env")
    return GeminiChatModelCompat(
        credential=OpenAICredential(
            api_key=SecretStr(chave),
            base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
        ),
        model="gemini-3.6-flash",  # Alternativa: "gemini-4-hydrogen"
        stream=False,
        max_retries=0,
        client_kwargs={"timeout": 90.0},
    )
'''


def exigir_conclusao(resposta) -> None:
    """Mesma interface do adaptador local: os exemplos só trocam o import."""
    if resposta.finished_reason != "completed":
        raise RuntimeError(
            f"Resposta incompleta: {resposta.finished_reason}; erro={resposta.error}"
        )
