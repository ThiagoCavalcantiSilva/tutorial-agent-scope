# 🚀 Uso do AgentScope 2.0 com Python

Um projeto com exemplos de execução de código utilizando o framework **AgentScope** na versão 2.0.6, com o objetivo de ser um tutorial.

## 🎯 Objetivo

Este projeto fornece exemplos do AgentScope para:

- ⚙️ Padronizar criação de código
- 🛠️ Criar ferramentas
- 🤖 Criar agentes
- 🧪 Facilitar experimentos e benchmarks


---

## 🧰 Requisitos

- Python **3.11.8**
- Pip atualizado
- LM Studio / Ollama (local) ou Groq / Google AI Studio (API remota)
---

## ⚙️ Setup do Ambiente

Siga os passos abaixo para configurar e executar o ambiente do projeto:

```bash
# Criar ambiente virtual
python -m venv venv

# Atualizar o pip
pip install --upgrade pip

# Ativar ambiente (Windows)
venv\Scripts\activate

# Instalar dependências
pip install -r requirements.txt

# Caso for executar o modelo remotamente, criar cópia do ".env.example" e renomear para ".env", alterando a chave respectiva

# Verificar se o AgentScope está na versão esperada (2.0.6)
pip show agentscope

# Executar o código
python main.py

# Para sair do ambiente virtual
deactivate
```

## 💡 Fluxo para entender o código (ordem dos arquivos)
1. config_modelo (_local ou _remoto) → Conexão com o LLM através do servidor
    - Caso use o Google AI Studio, ver o gemini_compat
2. exemplo_agente_minimo.py → Criação de um agente (sem ferramentas, apenas um tutor para perguntas e respostas)
3. Base Íris → Criação de ferramentas e de um agente
    - exemplo_funcao_iris → Uma função, que virará ferramenta
    - exemplo_tool_iris → Transformando a função anterior em uma ferramenta que pode ser utilizada pelo agente
    - toolkit_iris → Reunindo as tools em um toolkit
    - agente_iris → Agente utilizando ferramentas