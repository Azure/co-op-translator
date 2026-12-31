# Configuração

O Co-op Translator requer um fornecedor de modelos de linguagem. A tradução de imagens também necessita de um [fornecedor de imagens](#azure-ai-vision).

A configuração é lida a partir de variáveis de ambiente. Nos projetos locais, coloque-as num `.env` ficheiro na raiz do projeto.

Para configurar um recurso do Azure, consulte [Configuração do Azure AI](azure-ai-setup.md).

## Configuração do ambiente de execução local

Utilize um ambiente virtual antes de executar a CLI localmente. O Co-op Translator suporta Python das versões 3.11 a 3.14.

Para uma utilização normal da CLI, instale o pacote publicado num ambiente virtual:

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

Para desenvolver no repositório, instale as dependências a partir da raiz do projeto:

```bash
poetry install
poetry run translate --help
```

Depois de a CLI estar disponível, configure um fornecedor de modelos de linguagem em `.env`.

## Seleção do fornecedor

A ferramenta deteta automaticamente os fornecedores pela seguinte ordem:

1. Azure OpenAI
2. OpenAI
3. Anthropic

A tradução requer credenciais do fornecedor, exceto para pré-visualizações como `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`, e `run_review` são operações de manutenção determinísticas e não requerem credenciais do fornecedor.

## Backend do cliente de modelos

A partir do Co-op Translator 0.22.0, o Azure OpenAI, o OpenAI e o Anthropic utilizam o Microsoft Agent Framework por predefinição. Não é necessária qualquer definição de backend para a utilização normal.

O Semantic Kernel continua temporariamente disponível por motivos de compatibilidade. Para o selecionar explicitamente, defina:

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

A utilização do Semantic Kernel gera um aviso de descontinuação. Está previsto que o pacote passe a incluir o Semantic Kernel como dependência opcional na versão 0.23.0 e remova a integração na versão 0.24.0, dependendo dos resultados de compatibilidade e dos comentários dos utilizadores. O Anthropic requer `agent-framework`; a seleção explícita de `semantic-kernel` com o Anthropic resulta num erro de configuração. Os valores inválidos falham durante a inicialização do tradutor que utiliza um fornecedor, em vez de recorrerem silenciosamente a um fornecedor alternativo. Acompanhe a implementação e comunique impedimentos em [problema no GitHub #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

Utilize o Azure OpenAI quando o seu modelo estiver implementado no Azure AI Foundry ou no Azure OpenAI Service.

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

A verificação de conectividade utiliza o ponto de acesso, a chave da API, a versão da API e o nome da implementação antes de iniciar a tradução.

## OpenAI

Utilize o OpenAI para chamar diretamente a API do OpenAI.

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` é obrigatório, pois o tradutor necessita de um modelo de chat explícito para as chamadas à API.

Deixe `OPENAI_ORG_ID` e `OPENAI_BASE_URL` sem definir para utilizar a configuração predefinida. Adicione um ID de organização apenas se a sua conta o exigir, ou um URL base apenas se utilizar um ponto de acesso personalizado. Não copie valores de marcador de posição para definições opcionais.

## Anthropic Claude

Utilize o Anthropic para chamar diretamente a API do Claude. Crie uma [chave da API do Anthropic](https://platform.claude.com/docs/en/get-started) e escolha um [ID de modelo Claude](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` e `ANTHROPIC_MODEL` são obrigatórios. Não precisa de definir `CO_OP_TRANSLATOR_MODEL_CLIENT`; o Agent Framework é o backend predefinido.

Deixe `ANTHROPIC_BASE_URL` sem definir para a API do Anthropic. Defina-o apenas se utilizar um ponto de acesso personalizado.

`ANTHROPIC_MAX_TOKENS` tem o valor predefinido `8192`, o que deixa espaço para scripts com elevada densidade de tokens, como os que utilizam Meitei Mayek. Reduza-o se o seu modelo ou ponto de acesso compatível com o Anthropic limitar a saída a um valor inferior.

## Azure AI Vision

A tradução de imagens utiliza por predefinição [GPT-6.1 Terra no Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Utiliza a implementação de chat Terra ou, no caso de outro modelo de texto, a implementação com o nome `gpt-6.1-terra`. Defina `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` para uma implementação personalizada. As chaves de OCR separadas não alteram o valor predefinido.

Para utilizar OCR separado, configure o Document Intelligence Read juntamente com o fornecedor de texto existente (Azure OpenAI, OpenAI ou Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

O fornecedor legado requer `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`. A Microsoft irá descontinuar o Image Analysis 4.0 em **25 de setembro de 2028**. [Consulte os passos de migração](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Se a tradução de imagens for selecionada com `-img`, `images=True`, ou sem um filtro de tipo de conteúdo, a ferramenta valida a configuração do Vision antes de iniciar a tradução.

## Vários conjuntos de credenciais

A camada de configuração suporta vários conjuntos de credenciais, acrescentando o mesmo índice como sufixo às variáveis:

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

Cada conjunto tem de estar completo. A verificação de estado seleciona um conjunto funcional antes de prosseguir com a tradução.

O OpenAI e o Anthropic suportam a mesma convenção de sufixos. Mantenha todas as variáveis de um conjunto de credenciais com o mesmo sufixo, incluindo valores opcionais como `OPENAI_BASE_URL_1` ou `ANTHROPIC_BASE_URL_1`.

## Requisitos dos comandos

| Comando ou API | LLM necessário | Vision necessário | Notas |
| --- | --- | --- | --- |
| `translate -md` | Sim | Não | Traduz apenas ficheiros Markdown. |
| `translate -nb` | Sim | Não | Traduz apenas blocos de notas. |
| `translate -img` | Sim | Sim | Traduz apenas imagens. |
| `translate` sem sinalizadores de tipo | Sim | Sim | O modo predefinido inclui ficheiros Markdown, blocos de notas e imagens. |
| `evaluate` | Sim | Não | Utiliza a avaliação por LLM, a menos que seja selecionado `--fast` . |
| `migrate-links` | Não | Não | Efetua a migração de ligações local sem chamadas a fornecedores. |
| `co-op-review` | Não | Não | Executa verificações determinísticas da estrutura da tradução, da atualização, de Markdown, de blocos de notas e de ligações locais. |
| `run_translation(markdown=True)` | Sim | Não | Tradução programática de Markdown. |
| `run_translation(images=True)` | Sim | Sim | Tradução programática de imagens. |
| `run_review(...)` | Não | Não | Revisão programática determinística. |

## Diretórios de saída

Saída predefinida da tradução de texto:

```text
translations/<language-code>/<source-relative-path>
```

Saída predefinida da tradução de imagens:

```text
translated_images/<language-code>/<source-relative-path>
```

A API Python pode substituir estes diretórios com `translations_dir` e `image_dir`.