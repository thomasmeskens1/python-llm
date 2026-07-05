# 🐍 Python & LLM: Integração com Modelos de Linguagem

Este projeto faz parte dos meus estudos na carreira de **Engenharia de Agentes de IA da Alura**, mais especificamente consolidando os conhecimentos da **Etapa 2 da base da formação**. Aqui, explorei a integração prática de scripts Python com APIs de Inteligência Artificial, aprendendo a manipular prompts, gerenciar respostas estruturadas e tratar limitações de hardware/software.

## 🚀 O que este projeto faz?
O objetivo principal deste repositório é demonstrar como o Python pode atuar como uma ponte para consumir modelos de linguagem de grande porte (LLMs). Durante o desenvolvimento, o script foi desenhado para processar e classificar dados textuais (como listas de resenhas) utilizando provedores de nuvem.

## 🧠 Aprendizados
Ao construir este projeto, dominei conceitos essenciais de engenharia de software voltada para IA:
* **Ambientes Isolados:** Configuração e ativação de ambientes virtuais (`.venv`) no Linux para gestão de dependências.
* **Consumo de APIs de LLMs:** Integração prática utilizando os SDKs da OpenAI e da Groq.
* **Segurança de Credenciais:** Implementação de boas práticas com arquivos `.env` e `.gitignore` para proteção de chaves de API contra vazamentos públicos.
* **Tratamento de Limites (Rate Limiting):** Resolução de erros de estouro de capacidade como o `Error code: 413 (Rate Limit Exceeded/TPM)`, entendendo a necessidade de fragmentação de dados (batching) ou pausas no envio.

## 🛠️ Tecnologias Utilizadas
* **Python 3.14+**
* **LM Studio** (Orquestração de modelos locais)
* **Groq SDK / OpenAI API**
* **Python-dotenv** (Gerenciamento de variáveis de ambiente)
* **Git & GitHub** (Versionamento e Push Protection)

## 🔧 Como rodar este projeto localmente

1. **Clone o repositório:**
   ```bash
   git clone [https://github.com/thomasmeskens1/python-llm.git](https://github.com/thomasmeskens1/python-llm.git)
   cd python-llm

2. **Crie e ative o ambiente virtual:**
   ```bash
   python -m venv .venv
   source .venv/bin/activate

3. **Instale as dependências necessárias:**
   ```bash
   pip install openai python-dotenv groq

4. **Configure o arquivo de variáveis de ambiente (.env):**
   * Crie um arquivo chamado `.env` na raiz do projeto:
     ```bash
     touch .env
     ```
   * Abra o arquivo e insira as suas credenciais este é somente um exemplo caso opte por usar uma API externa e não localmente como fiz no meu projeto:
     ```env
     GROQ_API_KEY=sua_chave_da_groq_aqui
     GCP_API_KEY=sua_chave_do_google_aqui
     ```
   * *Nota: O arquivo `.env` está listado no `.gitignore` para garantir que suas chaves privadas nunca sejam enviadas ao histórico público do GitHub.*
