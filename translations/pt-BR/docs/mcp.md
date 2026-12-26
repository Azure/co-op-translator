# Servidor MCP

O Co-op Translator inclui um servidor Model Context Protocol para agentes, editores e clientes compatíveis com MCP.

Para a configuração local padrão, os usuários não precisam manter um servidor separado em execução manualmente. Eles configuram o cliente MCP, e o cliente inicia `co-op-translator-mcp` automaticamente via `stdio` quando precisar das ferramentas do Co-op Translator.

Se estiver decidindo entre CLI, API do Python e MCP, comece por [Escolha seu fluxo de trabalho](workflows.md).

Use o MCP quando um agente ou editor precisar chamar o Co-op Translator diretamente:

| Objetivo do usuário | Ferramentas MCP |
| --- | --- |
| Traduzir um documento Markdown, notebook ou imagem | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| Traduzir conteúdo Markdown ou de notebook com o modelo do agente hospedeiro | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Reescrever links em Markdown ou notebook traduzidos depois de escolher o caminho de saída | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Traduzir um repositório inteiro como na CLI | `run_translation`, `translate_project` |
| Revisar o conteúdo traduzido sem credenciais de LLM | `run_review` |
| Inspecionar recursos e status do ambiente | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

O servidor encapsula a mesma API pública do Python documentada em [API do Python](api.md). As ferramentas que usam provedores utilizam os mesmos provedores configurados que a CLI e a API do Python. As ferramentas assistidas por agente preparam blocos para o agente hospedeiro MCP traduzir e, em seguida, usam o Co-op Translator para reconstruir o Markdown ou notebook final.

## Etapa 1: instalar e configurar o Co-op Translator

Instale o Co-op Translator no ambiente Python que seu cliente MCP usará:

```bash
pip install co-op-translator
```

Para desenvolvimento local a partir deste repositório, instale o pacote em modo editável:

```bash
pip install -e .
```

Escolha o modo de tradução que seu cliente MCP usará:

| Modo | Use para | Credenciais |
| --- | --- | --- |
| Com provedor | O Co-op Translator chama `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, ou `run_translation`. | A tradução requer Azure OpenAI, OpenAI ou Anthropic. A tradução de imagens também requer um provedor de imagens. |
| Assistido por agente | O agente hospedeiro MCP traduz blocos retornados por `start_markdown_agent_translation` ou `start_notebook_agent_translation`. | Não são necessárias credenciais de provedor de LLM do Co-op Translator para blocos Markdown ou de notebook. A tradução de imagens ainda não está disponível no modo assistido por agente. |

Se estiver começando a traduzir conteúdo Markdown ou notebooks em um agente como Codex ou Claude Code, comece pelo modo assistido por agente. Use o modo com provedor quando quiser que o próprio Co-op Translator chame seus provedores configurados, ao traduzir imagens ou ao traduzir repositórios como na CLI.

Configure um provedor para fluxos de trabalho que usam provedores:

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

Por padrão, imagens usam [GPT-6.1 Terra no Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Para usar o Document Intelligence Read separadamente, configure-o da seguinte forma.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! observação
    Atualmente, o modo assistido por agente abrange Markdown e células Markdown de notebooks. A tradução de imagens ainda usa o pipeline de imagens com provedor, utilizando o provedor de imagens selecionado.

## Etapa 2: configurar seu cliente MCP

Para a configuração local `stdio` normal, adicione o Co-op Translator à configuração do seu cliente MCP. O cliente iniciará e encerrará o processo automaticamente.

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

Configuração do checkout do código-fonte no Windows:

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

Configuração do checkout do código-fonte no macOS ou Linux:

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

Depois de alterar a configuração do cliente MCP, reinicie ou recarregue o cliente para que ele detecte o novo servidor.

## Etapa 3: verificar o servidor no cliente

Peça ao cliente MCP para listar as ferramentas disponíveis ou chame primeiro um dos auxiliares somente leitura:

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

Verificações iniciais úteis:

| Ferramenta | O que verificar |
| --- | --- |
| `get_api_overview` | Confirma que o servidor está acessível e mostra os fluxos de trabalho disponíveis. |
| `list_supported_languages` | Confirma que os dados de idioma do pacote podem ser carregados. |
| `get_configuration_status` | Confirma a disponibilidade dos provedores de LLM e Visão sem expor valores secretos. |

## Etapa 4: escolher um fluxo de trabalho

### Traduzir arquivos ou documentos individuais

Use ferramentas de conteúdo com provedor quando o cliente MCP já tiver o conteúdo do documento ou o caminho de uma imagem e o Co-op Translator deva chamar os provedores de tradução configurados.

Para Markdown:

1. Chame `translate_markdown_content` com `document`, `language_code`e, opcionalmente, `source_path`.
2. Se o resultado traduzido for gravado em um layout de saída do Co-op Translator, chame `rewrite_markdown_paths`.
3. Deixe o cliente gravar ou retornar o `content`.

Para notebooks:

1. Chame `translate_notebook_content` com o JSON do notebook e `language_code`.
2. Chame `rewrite_notebook_paths` se for necessário ajustar os links do notebook traduzido para um caminho de destino.
3. Grave ou retorne o JSON final do notebook.

Para imagens:

1. Chame `translate_image_content` com `image_path`, `language_code`e, opcionalmente, `root_dir` ou `fast_mode`.
2. Leia o `data_base64` retornado e `mime_type`.
3. Se `output_path` for fornecido, a imagem traduzida também será salva nesse caminho.

As ferramentas de conteúdo não fazem descoberta de projetos, atualizações de metadados, inclusão de avisos nem reescrita automática de caminhos. Se quiser que o agente hospedeiro traduza blocos Markdown ou de notebook sem credenciais de provedor de LLM do Co-op Translator, use o fluxo de trabalho assistido por agente abaixo.

### Traduzir com o modelo do agente hospedeiro

Use ferramentas assistidas por agente quando quiser que o agente hospedeiro MCP, como um assistente de programação, produza o texto traduzido em vez de configurar um provedor de LLM para o Co-op Translator.

Em um cliente MCP baseado em chat, geralmente não é necessário escrever o JSON das ferramentas. Peça ao agente para usar o fluxo de trabalho assistido por agente:

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

Para notebooks, use o mesmo padrão:

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

Se o cliente MCP for compatível com prompts do servidor, use `agent_assisted_markdown_translation_prompt` para que o cliente carregue as mesmas instruções do fluxo de trabalho.

Para Markdown:

1. Chame `start_markdown_agent_translation` com `document`, `language_code`e, opcionalmente, `source_path`.
2. Traduza cada bloco retornado no agente hospedeiro, seguindo o bloco `prompt`.
3. Chame `finish_markdown_agent_translation` com o `job` original e os blocos traduzidos usando `chunk_id` e `translated_text`.
4. Se o conteúdo for gravado em um caminho de destino traduzido, chame `rewrite_markdown_paths`.

Para notebooks:

1. Chame `start_notebook_agent_translation` com o JSON do notebook e `language_code`.
2. Traduza cada bloco retornado no agente hospedeiro.
3. Chame `finish_notebook_agent_translation` com o `job` original e os blocos traduzidos.
4. Chame `rewrite_notebook_paths` se for necessário ajustar os links do notebook traduzido para o caminho de destino.

As ferramentas assistidas por agente não chamam o provedor de LLM configurado pelo Co-op Translator. O agente hospedeiro é responsável por traduzir os blocos retornados. O Co-op Translator cuida da divisão do Markdown em blocos, da preservação de marcadores de posição, da reconstrução do frontmatter, da substituição de células do notebook e da normalização pós-tradução.

### Traduzir um repositório inteiro

Use `run_translation` quando o usuário quiser que o Co-op Translator funcione como a `translate` CLI.

Por padrão, a tradução do repositório usa `dry_run=true` para que um agente possa inspecionar o escopo antes de alterar arquivos:

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

O resultado de `run_translation` inclui um `events` array com eventos de progresso versionados. Os clientes MCP devem usar campos como
`co-op.translation.event.v1` e
como `type`, `stage_key`, `completed`, `total`, e `current_path` em vez de
analisar o texto do console capturado. Passe `json_events_path` para também gravar esses eventos
em um arquivo NDJSON.

Para permitir gravações, o chamador precisa definir ambos `dry_run=false` e `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` é exposto como um alias de compatibilidade para `run_translation`.

### Revisar o conteúdo traduzido

Use `run_review` para verificações determinísticas que não exigem credenciais de LLM ou Visão:

!!! observação "Beta"
    O MCP expõe a API beta `run_review` . É seguro usá-la em fluxos de trabalho de revisão somente leitura, mas as verificações de revisão e os esquemas de problemas podem mudar.

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

O resultado inclui o texto capturado e, quando disponível, um resumo estruturado da revisão.

## Execuções manuais do servidor

As execuções manuais são principalmente para depuração ou para transportes que funcionam como servidores de longa duração.

Depure o servidor stdio padrão:

```bash
co-op-translator-mcp
```

Execute a partir de um checkout do código-fonte:

```bash
python -m co_op_translator.mcp.server
```

Execute um servidor HTTP ou SSE de longa duração:

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

Para integrações locais com editores e agentes, prefira a configuração `stdio` gerenciada pelo cliente na Etapa 2.

## Ferramentas

| Ferramenta | Finalidade | Grava arquivos |
| --- | --- | --- |
| `translate_markdown_content` | Traduz uma string Markdown. | Não |
| `translate_notebook_content` | Traduz células Markdown no JSON do notebook. | Não |
| `translate_image_content` | Traduz o texto de uma imagem e retorna os dados da imagem em base64. | Opcional, somente quando `output_path` é fornecido |
| `start_markdown_agent_translation` | Prepara blocos Markdown para tradução pelo agente hospedeiro, sem credenciais de LLM do Co-op Translator. | Não |
| `finish_markdown_agent_translation` | Reconstrói o Markdown a partir dos blocos traduzidos pelo agente hospedeiro. | Não |
| `start_notebook_agent_translation` | Prepara blocos de células Markdown do notebook para tradução pelo agente hospedeiro. | Não |
| `finish_notebook_agent_translation` | Reconstrói o JSON do notebook a partir dos blocos traduzidos pelo agente hospedeiro. | Não |
| `rewrite_markdown_paths` | Reescreve os caminhos do corpo Markdown e do frontmatter para um destino traduzido. | Não |
| `rewrite_notebook_paths` | Reescreve os caminhos dentro das células Markdown do notebook. | Não |
| `run_translation` | Executa a tradução no nível do projeto como na CLI. | Sim, quando `dry_run=false` e `confirm_write=true` |
| `translate_project` | Alias de compatibilidade para `run_translation`. | Sim, quando `dry_run=false` e `confirm_write=true` |
| `run_review` | Executa verificações determinísticas de revisão. | Não |
| `get_configuration_status` | Informa os provedores de LLM e Visão configurados sem expor segredos. | Não |
| `list_supported_languages` | Lista os códigos de idiomas de destino compatíveis. | Não |
| `get_api_overview` | Descreve os fluxos de trabalho e as ferramentas MCP disponíveis. | Não |

## Recursos

| URI do recurso | Finalidade |
| --- | --- |
| `co-op://api` | Visão geral em JSON dos fluxos de trabalho e ferramentas. |
| `co-op://supported-languages` | Lista em JSON dos códigos de idiomas compatíveis. |
| `co-op://configuration` | Resumo em JSON da disponibilidade de provedores, sem segredos. |

## Prompts

| Prompt | Finalidade |
| --- | --- |
| `translate_markdown_document_prompt` | Orientar um cliente MCP na tradução de conteúdo e na reescrita opcional de caminhos. |
| `agent_assisted_markdown_translation_prompt` | Orientar um cliente MCP na tradução de Markdown pelo agente hospedeiro sem credenciais de provedor de LLM do Co-op Translator. |
| `translate_repository_prompt` | Orientar um cliente MCP na tradução de repositório, começando pela simulação. |

## Exemplos para copiar e colar

Traduzir conteúdo Markdown:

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

Reescrever links do Markdown traduzido:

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

Traduzir Markdown com o modelo do agente hospedeiro:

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

Depois que o agente hospedeiro traduzir cada bloco retornado, conclua o trabalho com o objeto `job` completo retornado por `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

Visualizar a tradução do repositório:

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

## Solução de problemas

| Problema | O que tentar |
| --- | --- |
| O cliente MCP não consegue encontrar `co-op-translator-mcp`. | Use o caminho absoluto do executável Python e a `["-m", "co_op_translator.mcp.server"]` configuração de checkout do código-fonte. |
| O servidor aparece na lista, mas a tradução falha. | Chame `get_configuration_status` e confirme se há um provedor de LLM disponível. |
| Você quer traduzir Markdown ou notebooks sem credenciais de provedor. | Use `start_markdown_agent_translation` / `finish_markdown_agent_translation` ou os equivalentes para notebooks, para que o agente hospedeiro traduza os blocos. |
| A tradução de imagens falha. | Verifique as credenciais do provedor de imagens selecionado e chame `get_configuration_status`. |
| A tradução do repositório não grava arquivos. | Defina `dry_run=false` e `confirm_write=true` somente após aprovação explícita do usuário. |
| As alterações na configuração do cliente não aparecem. | Reinicie ou recarregue o cliente MCP. |

## Observações de segurança

- As chamadas de ferramentas MCP são controladas pelo modelo do aplicativo hospedeiro; por isso, a tradução de repositórios usa simulação por padrão.
- A tradução completa do repositório pode criar, atualizar ou remover muitos arquivos. Exija aprovação explícita do usuário antes de definir `confirm_write=true`.
- A ferramenta de status da configuração nunca retorna chaves de API, endpoints ou outros valores secretos.
- A tradução de imagens retorna dados de imagem em base64. Imagens grandes podem gerar respostas extensas da ferramenta.
- As ferramentas assistidas por agente retornam trechos do código-fonte e prompts ao host MCP. Use-as somente com conteúdo que o usuário se sinta à vontade para enviar ao modelo de agente desse host.