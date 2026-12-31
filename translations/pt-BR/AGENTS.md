# AGENTS.md

## Visão geral do projeto

O Co‑op Translator é uma ferramenta de linha de comando em Python e um fluxo de trabalho do GitHub Actions que traduz arquivos Markdown, notebooks Jupyter e texto em imagens para vários idiomas. Ele organiza as saídas em pastas específicas para cada idioma e mantém as traduções sincronizadas com o conteúdo de origem. O projeto é estruturado como uma biblioteca gerenciada pelo Poetry, com pontos de entrada da CLI.

### Visão geral da arquitetura

- Pontos de entrada da CLI (`translate`, `migrate-links`, `evaluate`) invocam uma CLI unificada que direciona para os fluxos de tradução, migração de links e avaliação.
- O carregador de configuração lê `.env` e detecta automaticamente o provedor de LLM (Azure OpenAI ou OpenAI) e, se solicitado, o provedor de tradução de imagens configurado.
- O núcleo de tradução processa Markdown e notebooks; o pipeline de visão extrai texto de imagens quando `-img` é usado.
- As saídas são organizadas em `translations/<lang>/` para texto e `translated_images/` para imagens, preservando a estrutura original.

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
- Assinatura do Azure (opcional, para serviços de IA do Azure)
- Acesso à Internet para LLM/APIs de visão (por exemplo, Azure OpenAI/OpenAI, Azure AI Vision)

### Opção A: Poetry (recomendada)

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

## Uso pelo usuário final

### Docker (imagem publicada)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

Observações:
- O ponto de entrada padrão é `translate`. Substitua por `--entrypoint migrate-links` para migração de links.
- Certifique-se de que a visibilidade do pacote GHCR seja Pública para permitir downloads anônimos.

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### Configuração do ambiente

Crie um `.env` arquivo na raiz do repositório e forneça credenciais/endpoints para o modelo de linguagem escolhido e (opcionalmente) serviço de visão. Para obter instruções de configuração específicas de cada provedor, consulte `docs/azure-ai-setup.md`.

### Variáveis de ambiente obrigatórias

É necessário configurar pelo menos um provedor de LLM. Para traduzir imagens, configure um provedor de visão.

- Azure OpenAI (tradução de texto):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (alternativa de tradução de texto):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (opcional)
  - `OPENAI_CHAT_MODEL_ID` (obrigatório ao usar o provedor OpenAI)
  - `OPENAI_BASE_URL` (opcional; o padrão é `https://api.openai.com/v1`)

- Escolha um provedor de tradução de imagens ao usar `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (padrão) usa o GPT-6.1 Terra no Azure OpenAI para reconhecimento e tradução. Requer entrada de imagem, modo JSON e baixo esforço de raciocínio. Nesse modo, omita as credenciais de OCR separadas.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` seleciona Document Intelligence Read (`2024-11-30`). Somente o uso explícito de `azure_computer_vision` usa o Image Analysis obsoleto.
  - `AZURE_AI_SERVICE_API_KEY` (preferencial) ou legado `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

Exemplo `.env` trecho:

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

Observações:

- A ferramenta detecta automaticamente o provedor de LLM disponível; configure o Azure OpenAI ou o OpenAI.
- O OCR separado exige ambos `AZURE_AI_SERVICE_API_KEY` e `AZURE_AI_SERVICE_ENDPOINT`.
- A CLI exibirá um erro claro se houver variáveis obrigatórias ausentes.

## Fluxo de trabalho de desenvolvimento

- O código-fonte fica em `src/co_op_translator`; os testes ficam em `tests/`.
- CLIs principais (instaladas por meio de pontos de entrada):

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

Consulte a documentação adicional de uso em `docs/`.

## Instruções de teste

Execute os testes na raiz do repositório. Alguns testes podem exigir credenciais de API; ignore-os quando necessário.

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

cobertura opcional (requer `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## Diretrizes de estilo de código

- Formatador: Black (configurado em `pyproject.toml`, comprimento de linha 88)
- Linter: Ruff (configurado em `pyproject.toml`, comprimento de linha 120)
- Verificação de tipos: mypy (há configuração; habilite se estiver instalado)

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

Organize os fontes Python em `src/`, os testes em `tests/`e prefira imports explícitos dentro do namespace do pacote (`co_op_translator.*`).

## Compilação e implantação

Os artefatos de compilação são publicados em `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

Há suporte à automação por meio do GitHub Actions; consulte:

- `docs/github-actions.md`

### Imagem de contêiner (GHCR)

- Imagem oficial: `ghcr.io/azure/co-op-translator:<tag>`
- Tags: `latest` (na main), tags semânticas como `vX.Y.Z`e uma `sha` tag
- Multiarquitetura: `linux/amd64, linux/arm64` com suporte por meio do Buildx
- Padrão do Dockerfile: compile as wheels de dependências no estágio builder (com `build-essential` e `python3-dev`) instale a partir do diretório local de wheels no ambiente de execução (`pip install --no-index --find-links=/wheels`)
- Fluxo de trabalho: `.github/workflows/docker-publish.yml` compila e envia para o GHCR

## Considerações de segurança

- Mantenha as chaves de API e os endpoints em `.env` ou no armazenamento de segredos do CI; nunca faça commit de segredos.
- Para traduzir imagens, use credenciais do provedor de visão selecionado.
- Valide as cotas do provedor/e os limites de taxa ao executar grandes lotes de tradução.

## Diretrizes para pull requests

### Antes de enviar

1. **Teste suas alterações:**
   - Execute os notebooks afetados por completo
   - Verifique se todas as células são executadas sem erros
   - Confira se as saídas são adequadas

2. **Atualizações da documentação:**
   - Atualize `README.md` se adicionar novos conceitos
   - Adicione comentários nos notebooks para códigos complexos
   - Certifique-se de que as células Markdown expliquem o objetivo

3. **Alterações em arquivos:**
   - Evite fazer commit de `.env` arquivos (use `.env.example`)
   - Não faça commit de `venv/` ou `__pycache__/` diretórios
   - Mantenha as saídas dos notebooks quando elas demonstrarem conceitos
   - Remova arquivos temporários e notebooks de backup (`*-backup.ipynb`)

4. **Estilo e formatação:**
   - Siga as diretrizes de estilo e formatação
   - Execute `poetry run black .` e `poetry run ruff check .` para verificar problemas de estilo e formatação

5. **Adicione/atualize os testes e a ajuda da CLI:**
   - Adicione ou atualize os testes ao alterar o comportamento
   - Mantenha a ajuda da CLI consistente com as alterações


### Mensagem de commit e estratégia de merge

Usamos Squash and Merge como padrão. A mensagem do commit final resultante do squash deve seguir este formato:

```bash
<type>: <description> (#<PR number>)
```

Tipos permitidos:
- `Docs` — atualizações da documentação
- `Build` — sistema de compilação, dependências, configuração/CI
- `Core` — funcionalidades principais e recursos (por exemplo, `src/co_op_translator/core`)

Exemplos:
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

Observações:
- Os títulos de PR geralmente recebem um prefixo automático com base nos rótulos; verifique se o prefixo gerado está correto.

### Formato do título do PR

Use títulos claros e concisos. Prefira a mesma estrutura da mensagem final do commit resultante do squash:
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## Depuração e solução de problemas

- Problemas comuns e soluções: `docs/troubleshooting.md`
- Idiomas compatíveis e observações (incluindo fontes/problemas conhecidos): `docs/supported-languages.md`
- Para corrigir problemas com links em notebooks, execute novamente: `migrate-links -l "all" -y`

## Observações para agentes

- Prefira o Poetry para ambientes reproduzíveis; caso contrário, use `requirements.txt`.
- Ao invocar CLIs no CI, forneça os segredos necessários por meio de variáveis de ambiente ou `.env` injeção.
- Para consumidores de monorepos, este repositório funciona como um pacote independente; não é necessária coordenação entre subpacotes.

- Orientações para multiarquitetura: mantenha `linux/arm64` quando usuários de ARM (Apple Silicon/servidores ARM) forem um alvo; caso contrário, apenas `linux/amd64` é aceitável para simplificar.
- Indique aos usuários o Docker Quick Start em `README.md` quando preferirem usar contêineres; inclua variantes para Bash e PowerShell devido às diferenças de aspas.