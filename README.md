# pos_t4_aula_fastapi

API de exemplo em FastAPI desenvolvida na disciplina de Construção de APIs para IA. Possui rotas de operações matemáticas e uma rota que gera histórias com IA usando a [Groq](https://groq.com/).

## Pré requisitos

* Python 3.12 ou superior
* [uv](https://docs.astral.sh/uv/getting-started/installation/) (gerenciador de pacotes e ambientes Python)
* Uma chave de API da Groq, criada gratuitamente em https://console.groq.com/keys

Para instalar o uv:

```bash
# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

# Linux e macOS
curl -LsSf https://astral.sh/uv/install.sh | sh
```

## 1. Instalar as bibliotecas

Na raiz do projeto, execute:

```bash
uv sync
```

Esse comando cria o ambiente virtual `.venv` e instala as dependências definidas em `pyproject.toml`, nas versões travadas em `uv.lock`.

## 2. Criar o arquivo .env

Copie o modelo `.env.example` para `.env`:

```bash
# Windows (PowerShell)
Copy-Item .env.example .env

# Linux e macOS
cp .env.example .env
```

Abra o `.env` e preencha as variáveis:

```env
GROQ_API_KEY=sua_chave_da_groq
API_TOKEN=um_token_de_sua_escolha
```

| Variável | Para que serve |
| --- | --- |
| `GROQ_API_KEY` | Chave usada para chamar a Groq na rota de gerar história. |
| `API_TOKEN` | Token que os clientes devem enviar para acessar a API. |

O `.env` já está no `.gitignore`. Nunca faça commit dele.

## 3. Executar a aplicação

```bash
uv run fastapi dev main.py
```

A API sobe em modo de desenvolvimento, com recarga automática ao salvar o código, no endereço http://127.0.0.1:8000.

## 4. Testar

Acesse a documentação interativa (Swagger) em http://127.0.0.1:8000/docs.

Todas as rotas exigem o parâmetro de consulta `api_token` com o mesmo valor definido em `API_TOKEN` no `.env`. Nos exemplos abaixo, troque `SEU_TOKEN` por esse valor.

**Soma:**

```bash
curl -X POST "http://127.0.0.1:8000/soma/v2?numero1=3&numero2=4&api_token=SEU_TOKEN"
```

Resposta esperada:

```json
{"resultado": 7.0}
```

**Gerar história:**

```bash
curl -X POST "http://127.0.0.1:8000/gerar_historia/v1?api_token=SEU_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"tema": "um robô que aprende a cozinhar"}'
```

Resposta esperada:

```json
{"historia": "Era uma vez um robô..."}
```

A história é gerada pelo modelo `openai/gpt-oss-20b` na Groq, então o texto muda a cada chamada e a resposta pode levar alguns segundos.
