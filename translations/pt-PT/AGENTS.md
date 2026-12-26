# AGENTS.md

## Descrição geral do projeto

O Co‑op Translator é uma ferramenta de linha de comandos Python e um fluxo de trabalho do GitHub Actions que traduz ficheiros Markdown, notebooks Jupyter e texto em imagens para vários idiomas. Organiza os resultados em pastas específicas de cada idioma e mantém as traduções sincronizadas com o conteúdo de origem. O projeto está estruturado como uma biblioteca gerida pelo Poetry, com pontos de entrada da CLI.

### Descrição geral da arquitetura

- Pontos de entrada da CLI (`translate`, `migrate-links`, `evaluate`) invocam uma CLI unificada que encaminha os pedidos para os fluxos de tradução, migração de ligações e avaliação.
- O carregador de configuração lê `.env` e deteta automaticamente o fornecedor de LLM (Azure OpenAI ou OpenAI) e, se solicitado, o fornecedor de tradução de imagens configurado.
- O núcleo de tradução processa Markdown e notebooks; o pipeline de visão extrai texto de imagens quando `-img` é utilizado.
- Os resultados são organizados em `translations/<lang>/` para texto e `translated_images/` para imagens, preservando a estrutura original.

### Principais tecnologias e frameworks

- Python 3.11–3.14, Poetry para empacotamento
- CLI: `click`
- LLM/SDKs de IA: Azure OpenAI, OpenAI, Semantic Kernel, Microsoft Agent Framework
- Visão: Azure AI Vision, Document Intelligence Read ou Azure OpenAI
- HTTP e dados: `httpx`, `pydantic`
- Processamento de imagens: `pillow`, `opencv-python`, `matplotlib`
- Ferramentas: `pytest`, `black`, `ruff`

## Comandos de configuração

### Pré-requisitos

- Python 3.11–3.14
- Subscrição do Azure (opcional, para serviços de IA do Azure)
- Acesso à Internet para as APIs de LLM/e de visão (por exemplo, Azure OpenAI/OpenAI, Azure AI Vision)

### Opção A: Poetry (recomendado)

```bash
# From repository root
pip install poetry
poetry install

# Run any command via Poetry
poetry run translate --help
```

### Opção B: pip/venv

```bash
# Create & activate virtual environment
python -m venv .venv
# Windows
.venv\\Scripts\\activate
# Linux/macOS
# source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# (Optional) Editable install for local development
pip install -e .
```

## Utilização por utilizadores finais

### Docker (imagem publicada)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

Notas:
- O ponto de entrada predefinido é `translate`. Substitua-o por `--entrypoint migrate-links` para migrar ligações.
- Certifique-se de que a visibilidade do pacote GHCR está definida como Pública para permitir transferências anónimas.

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### Configuração do ambiente

Crie um ficheiro `.env` na raiz do repositório e forneça as credenciais/e os pontos finais do modelo de linguagem escolhido e, (opcionalmente,) do serviço de visão. Para obter instruções específicas de configuração de cada fornecedor, consulte `docs/azure-ai-setup.md`.

### Variáveis de ambiente obrigatórias

É necessário configurar pelo menos um fornecedor de LLM. Para traduzir imagens, configure um fornecedor de visão.

- Azure OpenAI (tradução de texto):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (alternativa para tradução de texto):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (opcional)
  - `OPENAI_CHAT_MODEL_ID` (obrigatório ao utilizar o fornecedor OpenAI)
  - `OPENAI_BASE_URL` (opcional; predefinido como `https://api.openai.com/v1`)

- Escolha um fornecedor de tradução de imagens ao utilizar `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (predefinido) utiliza o GPT-6.1 Terra no Azure OpenAI para reconhecimento e tradução. Requer entrada de imagem, modo JSON e baixo esforço de raciocínio. Neste modo, não é necessário fornecer credenciais OCR separadas.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` seleciona Document Intelligence Read (`2024-11-30`). Só a opção explícita `azure_computer_vision` utiliza a análise de imagens preterida.
  - `AZURE_AI_SERVICE_API_KEY` (preferencial) ou a opção legada `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

Exemplo `.env` de código:

```bash
# Custom Terra deployment for image translation
AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME="<your-terra-deployment>"

# Azure OpenAI (primary option)
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<your-azure-openai>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"

# OpenAI (alternative option)
OPENAI_API_KEY="..."
OPENAI_ORG_ID="..."            # optional
OPENAI_CHAT_MODEL_ID="gpt-4o"   # required when using OpenAI
OPENAI_BASE_URL="https://api.openai.com/v1" # optional
```

Notas:

- A ferramenta deteta automaticamente o fornecedor de LLM disponível; configure Azure OpenAI ou OpenAI.
- O OCR separado requer ambos `AZURE_AI_SERVICE_API_KEY` e `AZURE_AI_SERVICE_ENDPOINT`.
- A CLI apresenta uma mensagem de erro clara se faltarem variáveis obrigatórias.

## Fluxo de trabalho de desenvolvimento

- O código-fonte encontra-se em `src/co_op_translator`; os testes, em `tests/`.
- Principais CLIs (instaladas através de pontos de entrada):

```bash
# Translate content to one or more languages (space‑separated codes)
translate -l "fr es de"

# Restrict by content type
translate -l "ja" -md            # only Markdown
translate -l "ko" -nb            # only notebooks
translate -l "zh" -md -img       # Markdown + images

# Update links in previously translated notebooks/Markdown
migrate-links -l "all" -y
```

Consulte documentação adicional sobre a utilização em `docs/`.

## Instruções de teste

Execute os testes a partir da raiz do repositório. Alguns testes podem exigir credenciais de API; ignore-os se necessário.

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

Cobertura de código opcional (requer `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## Diretrizes de estilo de código

- Formatador: Black (configurado em `pyproject.toml`, comprimento de linha 88)
- Linter: Ruff (configurado em `pyproject.toml`, comprimento de linha 120)
- Verificação de tipos: mypy (configuração presente; ativar se estiver instalado)

Comandos:

```bash
# Via Poetry
poetry run black .
poetry run ruff check .
poetry run ruff check . --fix   # safe auto‑fixes

# Or with global tools
black .
ruff check .
```

Organize o código-fonte Python em `src/`, os testes em `tests/`e prefira importações explícitas dentro do espaço de nomes do pacote (`co_op_translator.*`).

## Compilação e implementação

Os artefactos de compilação são publicados em `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

A automatização através do GitHub Actions é suportada; consulte:

- `docs/github-actions.md`

### Imagem de contentor (GHCR)

- Imagem oficial: `ghcr.io/azure/co-op-translator:<tag>`
- Etiquetas: `latest` (na main), etiquetas semânticas como `vX.Y.Z`e uma etiqueta `sha` de
- Suporte para várias arquiteturas: `linux/amd64, linux/arm64` suportado através do Buildx
- Padrão do Dockerfile: compilar rodas de dependências na imagem de compilação (com `build-essential` e `python3-dev`) instalar a partir do diretório local de rodas na imagem de execução (`pip install --no-index --find-links=/wheels`)
- Fluxo de trabalho: `.github/workflows/docker-publish.yml` compila e envia para o GHCR

## Considerações de segurança

- Guarde as chaves de API e os pontos finais em `.env` ou no armazenamento de segredos da CI; nunca confirme segredos no repositório.
- Para traduzir imagens, utilize credenciais do fornecedor de visão selecionado.
- Valide as quotas do fornecedor/e os limites de pedidos ao executar grandes lotes de tradução.

## Diretrizes para pedidos de integração

### Antes de submeter

1. **Teste as suas alterações:**
   - Execute integralmente os notebooks afetados
   - Verifique se todas as células são executadas sem erros
   - Confirme que os resultados são adequados

2. **Atualizações da documentação:**
   - Atualize `README.md` se adicionar novos conceitos
   - Adicione comentários aos notebooks para explicar código complexo
   - Certifique-se de que as células Markdown explicam o objetivo

3. **Alterações nos ficheiros:**
   - Evite confirmar `.env` ficheiros (utilize `.env.example`)
   - Não confirme `venv/` nem `__pycache__/` diretórios
   - Mantenha os resultados dos notebooks quando demonstrarem conceitos
   - Remova ficheiros temporários e cópias de segurança de notebooks (`*-backup.ipynb`)

4. **Estilo e formatação:**
   - Siga as diretrizes de estilo e formatação
   - Execute `poetry run black .` e `poetry run ruff check .` para verificar problemas de estilo e formatação

5. **Adicione/atualize os testes e a ajuda da CLI:**
   - Adicione ou atualize testes quando alterar o comportamento
   - Mantenha a ajuda da CLI coerente com as alterações


### Mensagem de confirmação e estratégia de integração

Utilizamos Squash and Merge como predefinição. A mensagem final da confirmação squash deve seguir este formato:

```bash
<type>: <description> (#<PR number>)
```

Tipos permitidos:
- `Docs` — atualizações da documentação
- `Build` — sistema de compilação, dependências, configuração/CI
- `Core` — funcionalidades principais e novas funcionalidades (por exemplo, `src/co_op_translator/core`)

Exemplos:
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

Notas:
- Os títulos dos pedidos de integração são muitas vezes prefixados automaticamente com base nas etiquetas; verifique se o prefixo gerado está correto.

### Formato do título do pedido de integração

Utilize títulos claros e concisos. Prefira a mesma estrutura da confirmação squash final:
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## Depuração e resolução de problemas

- Problemas comuns e soluções: `docs/troubleshooting.md`
- Idiomas suportados e notas (incluindo tipos de letra/problemas conhecidos): `docs/supported-languages.md`
- Para resolver problemas com ligações em notebooks, execute novamente: `migrate-links -l "all" -y`

## Notas para agentes

- Prefira o Poetry para obter ambientes reprodutíveis; caso contrário, utilize `requirements.txt`.
- Ao invocar CLIs na CI, forneça os segredos necessários através de variáveis de ambiente ou da `.env` injeção.
- Para quem utiliza monorepositórios, este repositório funciona como um pacote autónomo; não é necessária coordenação entre subpacotes.

- Orientações para várias arquiteturas: mantenha `linux/arm64` quando os utilizadores de ARM (Apple Silicon/servidores ARM) forem um público-alvo; caso contrário, apenas `linux/amd64` é aceitável por simplicidade.
- Indique aos utilizadores o Docker Quick Start em `README.md` quando preferirem utilizar um contentor; inclua variantes para Bash e PowerShell devido às diferenças nas regras de citação.