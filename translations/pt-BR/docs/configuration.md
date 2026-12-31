# Configuração

O Co-op Translator requer um provedor de modelo de linguagem. A tradução de imagens também precisa de um [provedor de imagens](#azure-ai-vision).

A configuração é lida de variáveis de ambiente. Para projetos locais, coloque-as em um `.env` arquivo na raiz do projeto.

Para configurar recursos do Azure, consulte [Configuração do Azure AI](azure-ai-setup.md).

## Configuração do ambiente de execução local

Use um ambiente virtual antes de executar a CLI localmente. O Co-op Translator oferece suporte ao Python 3.11 até 3.14.

Para uso normal da CLI, instale o pacote publicado em um ambiente virtual:

### Windows (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install co-op-translator
translate --help
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install co-op-translator
translate --help
```

### Desenvolvimento do repositório

Para desenvolver o repositório, instale as dependências na raiz do projeto:

```bash
poetry install
poetry run translate --help
```

Depois que a CLI estiver disponível, configure um provedor de modelo de linguagem em `.env`.

## Seleção de provedor

A ferramenta detecta automaticamente os provedores nesta ordem:

1. Azure OpenAI
2. OpenAI
3. Anthropic

A tradução requer credenciais do provedor, exceto para pré-visualizações como `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`, e `run_review` são operações determinísticas de manutenção e não exigem credenciais do provedor.

## Backend do cliente de modelo

A partir do Co-op Translator 0.22.0, Azure OpenAI, OpenAI e Anthropic usam o Microsoft Agent Framework por padrão. Nenhuma configuração de backend é necessária para o uso normal.

O Semantic Kernel continua disponível temporariamente por compatibilidade. Para selecioná-lo explicitamente, defina:

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

O uso do Semantic Kernel gera um aviso de descontinuação. Está previsto que o pacote passe o Semantic Kernel para uma dependência opcional na versão 0.23.0 e remova a integração na versão 0.24.0, sujeito aos resultados de compatibilidade e ao feedback dos usuários. O Anthropic requer `agent-framework`; selecionar explicitamente `semantic-kernel` com Anthropic causa um erro de configuração. Valores inválidos causam uma falha durante a inicialização do tradutor com suporte do provedor, em vez de recorrer silenciosamente a uma opção alternativa. Acompanhe a implementação e relate impedimentos na [issue do GitHub #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

Use o Azure OpenAI quando seu modelo estiver implantado no Azure AI Foundry ou no Azure OpenAI Service.

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

A verificação de conectividade usa o endpoint, a chave de API, a versão da API e o nome da implantação antes de iniciar a tradução.

## OpenAI

Use o OpenAI para chamar a API do OpenAI diretamente.

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` é obrigatório, pois o tradutor precisa de um modelo de chat explícito para chamadas de API.

Deixe `OPENAI_ORG_ID` e `OPENAI_BASE_URL` sem definir para a configuração padrão. Adicione um ID da organização somente se sua conta precisar dele, ou uma URL base apenas ao usar um endpoint personalizado. Não copie valores de espaço reservado para configurações opcionais.

## Anthropic Claude

Use o Anthropic para chamar a API do Claude diretamente. Crie uma [chave de API do Anthropic](https://platform.claude.com/docs/en/get-started) e escolha um [ID de modelo do Claude](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` e `ANTHROPIC_MODEL` são obrigatórios. Não é necessário definir `CO_OP_TRANSLATOR_MODEL_CLIENT`; o Agent Framework é o backend padrão.

Deixe `ANTHROPIC_BASE_URL` sem definir para a API do Anthropic. Defina-o somente ao usar um endpoint personalizado.

`ANTHROPIC_MAX_TOKENS` tem como padrão `8192`, o que deixa espaço para scripts com alta densidade de tokens, como Meitei Mayek. Reduza esse valor se seu modelo ou endpoint compatível com Anthropic limitar a saída a um valor menor.

## Azure AI Vision

A tradução de imagens usa por padrão [GPT-6.1 Terra no Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Ele usa a implantação de chat Terra ou, para outro modelo de texto, a implantação chamada `gpt-6.1-terra`. Defina `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` para uma implantação personalizada. Chaves de OCR separadas não alteram o padrão.

Para usar OCR separado, configure o Document Intelligence Read junto ao provedor de texto existente (Azure OpenAI, OpenAI ou Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

O provedor legado requer `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`. A Microsoft descontinuará o Image Analysis 4.0 em **25 de setembro de 2028**. [Consulte as etapas de migração](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Se a tradução de imagens for selecionada com `-img`, `images=True`, ou sem um filtro de tipo de conteúdo, a ferramenta validará a configuração do Vision antes de iniciar a tradução.

## Vários conjuntos de credenciais

A camada de configuração oferece suporte a vários conjuntos de credenciais ao adicionar o mesmo índice como sufixo às variáveis:

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"

AZURE_OPENAI_API_KEY_2="..."
AZURE_OPENAI_ENDPOINT_2="https://<resource-2>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_2="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_2="<deployment-2>"
AZURE_OPENAI_API_VERSION_2="2024-12-01-preview"
```

Cada conjunto deve estar completo. A verificação de integridade seleciona um conjunto funcional antes de prosseguir com a tradução.

OpenAI e Anthropic oferecem suporte à mesma convenção de sufixos. Mantenha todas as variáveis de um conjunto de credenciais com o mesmo sufixo, inclusive valores opcionais como `OPENAI_BASE_URL_1` ou `ANTHROPIC_BASE_URL_1`.

## Requisitos dos comandos

| Comando ou API | LLM obrigatório | Vision obrigatório | Observações |
| --- | --- | --- | --- |
| `translate -md` | Sim | Não | Traduz somente Markdown. |
| `translate -nb` | Sim | Não | Traduz somente notebooks. |
| `translate -img` | Sim | Sim | Traduz somente imagens. |
| `translate` sem sinalizadores de tipo | Sim | Sim | O modo padrão inclui Markdown, notebooks e imagens. |
| `evaluate` | Sim | Não | Usa avaliação por LLM, a menos que `--fast` seja selecionado. |
| `migrate-links` | Não | Não | Realiza a migração de links localmente, sem chamadas ao provedor. |
| `co-op-review` | Não | Não | Executa verificações determinísticas de estrutura da tradução, atualidade, Markdown, notebooks e links locais. |
| `run_translation(markdown=True)` | Sim | Não | Tradução programática de Markdown. |
| `run_translation(images=True)` | Sim | Sim | Tradução programática de imagens. |
| `run_review(...)` | Não | Não | Revisão determinística programática. |

## Diretórios de saída

Saída padrão da tradução de texto:

```text
translations/<language-code>/<source-relative-path>
```

Saída padrão das imagens traduzidas:

```text
translated_images/<language-code>/<source-relative-path>
```

A API Python pode substituir esses diretórios com `translations_dir` e `image_dir`.