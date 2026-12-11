"""Correção do tutorial para Gemini/Chat Completions no AgentScope 2.0.6.

Preserva extra_content (incluindo thought_signature) após tool calls.
Escopo: stream=False, texto e ferramentas, com o mesmo adaptador em memória.
"""
from copy import deepcopy
from pydantic import Field
from agentscope.formatter import OpenAIChatFormatter
from agentscope.model import OpenAIChatModel


class GeminiFormatter(OpenAIChatFormatter):
    extras_tools: dict[str, dict] = Field(default_factory=dict, exclude=True)
    extras_mensagens: dict[str, dict] = Field(default_factory=dict, exclude=True)

    async def format(self, msgs):
        mensagens = await super().format(msgs)
        for mensagem in mensagens:
            mensagem.pop("name", None)
            for chamada in mensagem.get("tool_calls", []):
                identificador = chamada["id"]
                if identificador in self.extras_tools:
                    chamada["extra_content"] = deepcopy(self.extras_tools[identificador])
                if identificador in self.extras_mensagens:
                    mensagem["extra_content"] = deepcopy(
                        self.extras_mensagens[identificador])
        return mensagens


class GeminiChatModelCompat(OpenAIChatModel):
    """Adaptador criado no tutorial, não fornecido pelo AgentScope.

    Guarda os metadados originais, sem fabricar assinaturas. O cache não
    acompanha exportação/restauração de AgentState em outro processo.
    """
    def __init__(self, *args, **kwargs):
        if kwargs.get("stream", False):
            raise ValueError("GeminiChatModelCompat suporta apenas stream=False")
        kwargs["stream"] = False
        kwargs["formatter"] = GeminiFormatter()
        super().__init__(*args, **kwargs)

    def _parse_completion_response(self, start_datetime, response, audio_format="wav"):
        # A conversão original de 2.0.6 descarta extra_content: salve antes.
        if response.choices:
            original = response.choices[0].message.model_dump(exclude_none=True)
            for chamada in original.get("tool_calls", []):
                identificador = chamada["id"]
                if "extra_content" in chamada:
                    self.formatter.extras_tools[identificador] = deepcopy(
                        chamada["extra_content"])
                if "extra_content" in original:
                    self.formatter.extras_mensagens[identificador] = deepcopy(
                        original["extra_content"])
        return super()._parse_completion_response(start_datetime, response, audio_format)
