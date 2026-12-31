# Servidor MCP

O Co-op Translator inclui um servidor Model Context Protocol para agentes, editores e clientes compatíveis com MCP.

Na configuração local predefinida, os utilizadores não mantêm um servidor separado em execução manualmente. Configuram o cliente MCP, e este inicia `co-op-translator-mcp` automaticamente através de `stdio` quando precisa das ferramentas do Co-op Translator.

Se estiver a decidir entre CLI, API Python e MCP, comece por [Escolher o fluxo de trabalho](workflows.md).

Utilize MCP quando pretender que um agente ou editor invoque diretamente o Co-op Translator:

| Objetivo do utilizador | Ferramentas MCP |
| --- | --- |
| Traduzir um documento Markdown, bloco de notas ou imagem | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| Traduzir conteúdo Markdown ou de blocos de notas com o modelo do agente anfitrião | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Reescrever ligações em Markdown ou blocos de notas traduzidos depois de escolher o caminho de destino | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Traduzir um repositório completo, como com a CLI | `run_translation`, `translate_project` |
| Rever o resultado traduzido sem credenciais LLM | `run_review` |
| Inspecionar as capacidades e o estado do ambiente | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

O servidor MCP encapsula a mesma API pública Python documentada em [API Python](api.md). As ferramentas que recorrem a fornecedores utilizam os mesmos fornecedores configurados que a CLI e a API Python. As ferramentas assistidas por agente preparam blocos para o agente anfitrião MCP traduzir e, em seguida, utilizam o Co-op Translator para reconstruir o Markdown ou bloco de notas final.

## Passo 1: Instalar e configurar o Co-op Translator

Instale o Co-op Translator no ambiente Python que o cliente MCP irá utilizar:

```bash
pip install co-op-translator
```

Para desenvolvimento local a partir deste repositório, instale o pacote em modo editável:

```bash
pip install -e .
```

Escolha o modo de tradução que o cliente MCP irá utilizar:

| Modo | Utilize para | Credenciais |
| --- | --- | --- |
| Com recurso a fornecedores | O Co-op Translator invoca `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`ou `run_translation`. | A tradução requer Azure OpenAI, OpenAI ou Anthropic. A tradução de imagens também requer um fornecedor de imagens. |
| Assistido por agente | O agente anfitrião MCP traduz os blocos devolvidos por `start_markdown_agent_translation` ou `start_notebook_agent_translation`. | Não são necessárias credenciais de fornecedor LLM do Co-op Translator para blocos Markdown ou de blocos de notas. A tradução de imagens ainda não é abrangida pelo modo assistido por agente. |

Se estiver a começar a traduzir conteúdo Markdown ou de blocos de notas dentro de um agente como o Codex ou o Claude Code, comece pelo modo assistido por agente. Utilize o modo com recurso a fornecedores quando quiser que o próprio Co-op Translator invoque os fornecedores configurados, quando estiver a traduzir imagens ou quando estiver a executar uma tradução ao nível do repositório, como com a CLI.

Configure um fornecedor para fluxos de trabalho com recurso a fornecedores:

```bash
# Azure OpenAI
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"

# Or OpenAI
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"

# Or Anthropic
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

Por predefinição, as imagens utilizam [GPT-6.1 Terra no Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Para utilizar separadamente o OCR, configure o Document Intelligence Read da seguinte forma.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! nota
    Atualmente, o modo assistido por agente abrange Markdown e células Markdown de blocos de notas. A tradução de imagens continua a utilizar o pipeline de imagens com recurso a fornecedores e o fornecedor de imagens selecionado.

## Passo 2: Configurar o cliente MCP

Para a configuração local `stdio` habitual, adicione o Co-op Translator à configuração do cliente MCP. O cliente inicia e termina o processo automaticamente.

Configuração do pacote instalado:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "co-op-translator-mcp",
      "args": []
    }
  }
}
```

Configuração do código-fonte no Windows:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "C:\\Users\\you\\dev\\co-op-translator\\.venv\\Scripts\\python.exe",
      "args": ["-m", "co_op_translator.mcp.server"],
      "cwd": "C:\\Users\\you\\dev\\co-op-translator"
    }
  }
}
```

Configuração do código-fonte no macOS ou Linux:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "/Users/you/dev/co-op-translator/.venv/bin/python",
      "args": ["-m", "co_op_translator.mcp.server"],
      "cwd": "/Users/you/dev/co-op-translator"
    }
  }
}
```

Depois de alterar a configuração do cliente MCP, reinicie ou volte a carregar o cliente para que este detete o novo servidor.

## Passo 3: Verificar o servidor no cliente

Peça ao cliente MCP que apresente as ferramentas disponíveis ou invoque primeiro um dos auxiliares só de leitura:

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

Verificações iniciais úteis:

| Ferramenta | O que verificar |
| --- | --- |
| `get_api_overview` | Confirma que o servidor está acessível e apresenta os fluxos de trabalho disponíveis. |
| `list_supported_languages` | Confirma que é possível carregar os dados de idiomas incluídos no pacote. |
| `get_configuration_status` | Confirma a disponibilidade dos fornecedores LLM e de visão sem expor valores secretos. |

## Passo 4: Escolher um fluxo de trabalho

### Traduzir ficheiros ou documentos individuais

Utilize ferramentas de conteúdo com recurso a fornecedores quando o cliente MCP já tiver o conteúdo do documento ou o caminho de uma imagem e o Co-op Translator tiver de invocar os fornecedores de tradução configurados.

Para Markdown:

1. Invoque `translate_markdown_content` com `document`, `language_code`e, opcionalmente, `source_path`.
2. Se o resultado traduzido for escrito numa estrutura de destino do Co-op Translator, invoque `rewrite_markdown_paths`.
3. Peça ao cliente para escrever ou devolver o resultado final `content`.

Para blocos de notas:

1. Invoque `translate_notebook_content` com o JSON do bloco de notas e `language_code`.
2. Invoque `rewrite_notebook_paths` se for necessário ajustar as ligações do bloco de notas traduzido a um caminho de destino.
3. Escreva ou devolva o JSON final do bloco de notas.

Para imagens:

1. Invoque `translate_image_content` com `image_path`, `language_code`e, opcionalmente, `root_dir` ou `fast_mode`.
2. Leia o `data_base64` devolvido e `mime_type`.
3. Se `output_path` for fornecido, a imagem traduzida também é guardada nesse caminho.

As ferramentas de conteúdo não efetuam a descoberta do projeto, atualizações de metadados, avisos nem a reescrita automática de caminhos. Se pretender que o agente anfitrião traduza blocos Markdown ou de blocos de notas sem credenciais de fornecedor LLM do Co-op Translator, utilize o fluxo de trabalho assistido por agente abaixo.

### Traduzir com o modelo do agente anfitrião

Utilize ferramentas assistidas por agente quando pretender que o agente anfitrião MCP, como um assistente de programação, produza o texto traduzido em vez de configurar um fornecedor LLM para o Co-op Translator.

Num cliente MCP baseado em conversa, normalmente não precisa de escrever o JSON da ferramenta. Peça ao agente para utilizar o fluxo de trabalho assistido por agente:

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

Para blocos de notas, utilize o mesmo padrão:

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

Se o cliente MCP suportar instruções do servidor, utilize `agent_assisted_markdown_translation_prompt` para que o cliente carregue as mesmas instruções do fluxo de trabalho.

Para Markdown:

1. Invoque `start_markdown_agent_translation` com `document`, `language_code`e, opcionalmente, `source_path`.
2. Traduza cada bloco devolvido no agente anfitrião, seguindo o bloco `prompt`.
3. Invoque `finish_markdown_agent_translation` com o original `job` e os blocos traduzidos, utilizando `chunk_id` e `translated_text`.
4. Se o conteúdo for escrito num caminho de destino traduzido, invoque `rewrite_markdown_paths`.

Para blocos de notas:

1. Invoque `start_notebook_agent_translation` com o JSON do bloco de notas e `language_code`.
2. Traduza cada bloco devolvido no agente anfitrião.
3. Invoque `finish_notebook_agent_translation` com o original `job` e os blocos traduzidos.
4. Invoque `rewrite_notebook_paths` se for necessário ajustar as ligações do bloco de notas traduzido ao caminho de destino.

As ferramentas assistidas por agente não invocam o fornecedor LLM configurado através do Co-op Translator. Cabe ao agente anfitrião traduzir os blocos devolvidos. O Co-op Translator trata da divisão do Markdown em blocos, da preservação dos marcadores de posição, da reconstrução do frontmatter, da substituição de células de blocos de notas e da normalização pós-tradução.

### Traduzir um repositório completo

Utilize `run_translation` quando o utilizador pretender que o Co-op Translator funcione como a `translate` CLI.

Por predefinição, a tradução de repositórios utiliza `dry_run=true` para que um agente possa inspecionar o âmbito antes de alterar ficheiros:

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

O resultado `run_translation` inclui uma matriz `events` com eventos de progresso versionados. Os clientes MCP devem utilizar campos como
`co-op.translation.event.v1` em vez de
analisar `type`, `stage_key`, `completed`, `total`texto da consola capturado. Passe `current_path` para também escrever esses eventos
num ficheiro NDJSON. `json_events_path` Para permitir escritas, o autor da chamada tem de definir ambos
e

é exposto como alias de compatibilidade de `dry_run=false` Rever o resultado traduzido `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` Utilize `run_translation`.

### para verificações determinísticas que não requerem credenciais LLM nem de visão:

nota "Beta" `run_review` O MCP expõe a API beta

!!! . É segura para fluxos de trabalho de revisão só de leitura, mas as verificações de revisão e os esquemas de problemas podem evoluir.
    O resultado inclui texto de saída capturado e um resumo de revisão estruturado, quando disponível. `run_review` Execução manual do servidor

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

A execução manual destina-se sobretudo à depuração ou a transportes que funcionam como servidores de longa duração.

## Depurar o servidor stdio predefinido:

Executar a partir de uma cópia do código-fonte:

Executar um servidor HTTP ou SSE de longa duração:

```bash
co-op-translator-mcp
```

Para integrações locais com editores e agentes, prefira a configuração

```bash
python -m co_op_translator.mcp.server
```

gerida pelo cliente no Passo 2.

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

Ferramentas `stdio` Ferramenta

## Finalidade

| Escreve ficheiros | Traduz uma cadeia Markdown. | Não |
| --- | --- | --- |
| `translate_markdown_content` | Traduz células Markdown em JSON de blocos de notas. | Não |
| `translate_notebook_content` | Traduz texto numa imagem e devolve dados de imagem em base64. | Opcional, apenas quando |
| `translate_image_content` | é fornecido | Prepara blocos Markdown para serem traduzidos pelo agente anfitrião sem credenciais LLM do Co-op Translator. `output_path` Não |
| `start_markdown_agent_translation` | Reconstrói Markdown a partir de blocos traduzidos pelo agente anfitrião. | Não |
| `finish_markdown_agent_translation` | Prepara blocos de células Markdown de blocos de notas para serem traduzidos pelo agente anfitrião. | Não |
| `start_notebook_agent_translation` | Reconstrói JSON de blocos de notas a partir de blocos traduzidos pelo agente anfitrião. | Não |
| `finish_notebook_agent_translation` | Reescreve os caminhos do corpo Markdown e do frontmatter para um destino traduzido. | Não |
| `rewrite_markdown_paths` | Reescreve caminhos dentro de células Markdown de blocos de notas. | Não |
| `rewrite_notebook_paths` | Executa uma tradução ao nível do projeto, como a CLI. | Sim, quando |
| `run_translation` | e | Alias de compatibilidade de `dry_run=false` Sim, quando `confirm_write=true` |
| `translate_project` | e `run_translation`. | Executa verificações de revisão determinísticas. `dry_run=false` Não `confirm_write=true` |
| `run_review` | Indica os fornecedores LLM e de visão configurados sem expor segredos. | Não |
| `get_configuration_status` | Apresenta os códigos de idiomas de destino suportados. | Não |
| `list_supported_languages` | Descreve os fluxos de trabalho e as ferramentas MCP disponíveis. | Não |
| `get_api_overview` | Recursos | URI do recurso |

## Finalidade

| Descrição geral em JSON dos fluxos de trabalho e das ferramentas. | Lista JSON dos códigos de idiomas suportados. |
| --- | --- |
| `co-op://api` | Resumo JSON da disponibilidade dos fornecedores, sem segredos. |
| `co-op://supported-languages` | Instruções |
| `co-op://configuration` | Instrução |

## Finalidade

| Orienta um cliente MCP na tradução de conteúdo e na reescrita opcional de caminhos. | Orienta um cliente MCP na tradução Markdown pelo agente anfitrião, sem credenciais de fornecedor LLM do Co-op Translator. |
| --- | --- |
| `translate_markdown_document_prompt` | Orienta um cliente MCP na tradução de repositórios, começando por uma execução de simulação. |
| `agent_assisted_markdown_translation_prompt` | Exemplos para copiar e colar |
| `translate_repository_prompt` | Traduzir conteúdo Markdown: |

## Reescrever ligações Markdown traduzidas:

Traduzir Markdown com o modelo do agente anfitrião:

```json
{
  "tool": "translate_markdown_content",
  "arguments": {
    "document": "# Hello\n\nWelcome to the course.",
    "language_code": "ko",
    "source_path": "docs/guide.md"
  }
}
```

Depois de o agente anfitrião traduzir cada bloco devolvido, conclua a tarefa com o objeto

```json
{
  "tool": "rewrite_markdown_paths",
  "arguments": {
    "content": "[Setup](../setup.md)\n\n![Hero](images/hero.png)",
    "source_path": "docs/guide.md",
    "target_path": "translations/ko/docs/guide.md",
    "policy": {
      "language_code": "ko",
      "root_dir": ".",
      "translations_dir": "translations",
      "translated_images_dir": "translated_images",
      "translation_types": ["markdown", "images"]
    }
  }
}
```

completo devolvido por

```json
{
  "tool": "start_markdown_agent_translation",
  "arguments": {
    "document": "# Hello\n\nUse `pip install` to get started.",
    "language_code": "ko",
    "source_path": "docs/guide.md"
  }
}
```

Pré-visualizar a tradução do repositório: `job` Resolução de problemas `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

Problema

```json
{
  "tool": "run_translation",
  "arguments": {
    "language_codes": "ko",
    "root_dir": ".",
    "markdown": true,
    "dry_run": true
  }
}
```

## O que experimentar

| O cliente MCP não consegue encontrar | Utilize o caminho absoluto do executável Python e a configuração do |
| --- | --- |
| código-fonte. `co-op-translator-mcp`. | O servidor aparece na lista, mas a tradução falha. `["-m", "co_op_translator.mcp.server"]` Invoque |
| e confirme que há um fornecedor LLM disponível. | Pretende traduzir Markdown ou blocos de notas sem credenciais de fornecedor. `get_configuration_status` Utilize |
| ou os equivalentes para blocos de notas, para que o agente anfitrião traduza os blocos. | A tradução de imagens falha. `start_markdown_agent_translation` / `finish_markdown_agent_translation` Verifique as credenciais do fornecedor de imagens selecionado e invoque |
| A tradução do repositório não escreve ficheiros. | Defina `get_configuration_status`. |
| e | apenas após aprovação explícita do utilizador. `dry_run=false` As alterações à configuração do cliente não aparecem. `confirm_write=true` Reinicie ou volte a carregar o cliente MCP. |
| Notas de segurança | As chamadas de ferramentas MCP são controladas pelo modelo da aplicação anfitriã, pelo que a tradução de repositórios é executada em modo de simulação por predefinição. |

## As chamadas de ferramentas MCP são controladas pelo modelo da aplicação anfitriã, pelo que a tradução de repositórios é executada em modo de simulação por predefinição.

- As chamadas de ferramentas MCP são controladas pelo modelo da aplicação anfitriã, pelo que a tradução de repositórios é executada em modo de simulação por predefinição.
- A tradução de todo o repositório pode criar, atualizar ou remover muitos ficheiros. Exija a aprovação explícita do utilizador antes de definir `confirm_write=true`.
- A ferramenta de estado da configuração nunca devolve chaves API, pontos de extremidade ou outros valores secretos.
- A tradução de imagens devolve dados de imagem em base64. Imagens grandes podem gerar respostas da ferramenta muito grandes.
- As ferramentas assistidas por agentes devolvem fragmentos do código-fonte e prompts ao anfitrião MCP. Utilize-as apenas com conteúdo que o utilizador se sinta confortável em enviar para o modelo de agente desse anfitrião.