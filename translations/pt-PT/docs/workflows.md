# Escolha o seu fluxo de trabalho

O Co-op Translator pode ser utilizado de três formas: através da CLI, da API Python e do servidor MCP. Todos oferecem as mesmas capacidades de tradução, mas cada um se adequa a um fluxo de trabalho diferente.

Utilize esta página para decidir por onde começar.

**Se editar as traduções manualmente:** os fluxos de trabalho predefinidos da CLI e do Actions voltam a traduzir por completo os ficheiros de origem alterados, pelo que as alterações que fizer nesses ficheiros podem ser substituídas. Reveja as diferenças antes de aceitar uma atualização. Para preservar ao nível dos blocos Markdown as alterações aceites, utilize o opcional [fornecedor do estado de tradução da API Python](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Decisão rápida

| Se pretende... | Utilize | Comece aqui |
| --- | --- | --- |
| Traduzir ou rever um repositório a partir de um terminal | CLI | [Referência da CLI](cli.md) |
| Adicionar tradução a um script Python, serviço, bloco de notas ou tarefa de CI | API Python | [API Python](api.md) |
| Permitir que um agente de IA traduza ou sincronize a documentação de um repositório | Competência do agente | [Fluxo de trabalho do agente de IA](agents.md) |
| Permitir que um editor ou cliente compatível com MCP utilize ferramentas de tradução | Servidor MCP | [Servidor MCP](mcp.md) |
| Traduzir um documento Markdown, bloco de notas ou imagem que a sua aplicação já carregou | API Python ou servidor MCP | [API Python](api.md) ou [Servidor MCP](mcp.md) |
| Traduzir um repositório inteiro com pastas de saída e metadados padrão | CLI ou `run_translation` | [Referência da CLI](cli.md) ou [API Python](api.md) |

## Utilize a CLI quando

Escolha a CLI quando uma pessoa ou tarefa de CI controlar a tradução do repositório a partir de uma shell.

A CLI é a opção mais direta quando pretende que o Co-op Translator detete ficheiros do projeto, crie saídas traduzidas, preserve a estrutura do projeto, atualize metadados e execute comandos de revisão.

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -md -nb
co-op-review -l "ko"
migrate-links -l "ko" --dry-run
```

Este exemplo traduz Markdown e blocos de notas. Adicione `-img` apenas depois de configurar [um fornecedor de imagens](configuration.md#azure-ai-vision). Para uma primeira execução apenas com Markdown, siga [A sua primeira tradução](first-translation.md).

Opções adequadas:

- Está a traduzir um repositório a partir do seu terminal.
- Pretende um comando repetível para fluxos de trabalho de CI ou de lançamento.
- Pretende funcionalidades integradas de deteção do projeto, caminhos de saída, metadados, limpeza e revisão.
- Prefere uma interface de comandos a escrever código Python.

## Utilize a API Python quando

Escolha a API Python quando o seu próprio código deve controlar o fluxo de trabalho.

A API é útil para aplicações, scripts de automatização, blocos de notas, serviços e pipelines personalizados. Permite-lhe chamar APIs de baixo nível para traduzir conteúdos de ficheiros individuais ou executar a mesma orquestração ao nível do repositório utilizada pela CLI.

Traduzir um documento Markdown e decidir onde o guardar:

```python
import asyncio
from pathlib import Path

from co_op_translator.api import rewrite_markdown_paths, translate_markdown_content


async def main() -> None:
    source_path = Path("docs/guide.md")
    target_path = Path("translations/ko/docs/guide.md")

    translated = await translate_markdown_content(
        source_path.read_text(encoding="utf-8"),
        "ko",
        {"source_path": source_path},
    )

    rewritten = rewrite_markdown_paths(
        translated,
        source_path=source_path,
        target_path=target_path,
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten, encoding="utf-8")


asyncio.run(main())
```

Executar uma tradução de repositório a partir de Python:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    notebook=True,
    images=False,
    dry_run=True,
)
```

Opções adequadas:

- A sua aplicação já lê ficheiros, buffers, blocos de notas ou bytes de imagens.
- Precisa de fluxos personalizados de validação, armazenamento, registo, novas tentativas ou aprovação.
- Pretende traduzir um único documento, bloco de notas ou imagem sem processar um repositório inteiro.
- Pretende traduzir um repositório, mas através de automatização Python em vez de um comando de shell.

## Utilize o servidor MCP quando

Escolha o servidor MCP quando um agente, editor ou cliente compatível com MCP deve utilizar as ferramentas do Co-op Translator.

Na configuração local habitual, o utilizador não tem de manter um servidor em execução manualmente. O cliente MCP inicia-o `co-op-translator-mcp` quando `stdio` precisa das ferramentas.

Exemplos de pedidos de utilizadores que um agente poderia tratar:

- "Traduz este ficheiro Markdown para coreano e mantém as ligações corretas."
- "Traduz este ficheiro Markdown para coreano com o fluxo de trabalho MCP assistido por agente, utilizando o teu próprio modelo para os segmentos traduzidos."
- "Traduz este bloco de notas para coreano, preserva as células de código e utiliza o MCP do Co-op Translator para reconstruir o bloco de notas."
- "Traduz o texto desta imagem para japonês e guarda o resultado."
- "Faz uma simulação da tradução de um repositório para espanhol e diz-me o que seria alterado."
- "Verifica se a saída da tradução para coreano está atualizada."

Para Markdown e blocos de notas, o MCP pode funcionar em dois modos:

| Modo | Utilize quando | Ferramentas principais |
| --- | --- | --- |
| Assistido por agente | O agente anfitrião do MCP deve traduzir os segmentos com o seu próprio modelo, sem credenciais de fornecedor de LLM do Co-op Translator. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Com suporte de fornecedor | O Co-op Translator deve chamar diretamente o Azure OpenAI, o OpenAI ou o Anthropic. | `translate_markdown_content`, `translate_notebook_content` |

Formato de chamada de ferramenta Markdown do MCP com suporte de fornecedor:

```json
{
  "tool": "translate_markdown_content",
  "arguments": {
    "document": "# Setup\n\nInstall Co-op Translator first.",
    "language_code": "ko",
    "options": {
      "source_path": "docs/setup.md"
    }
  }
}
```

Formato de chamada de ferramenta de imagem do MCP:

```json
{
  "tool": "translate_image_content",
  "arguments": {
    "image_path": "assets/architecture.png",
    "language_code": "ko",
    "output_path": "translated_images/ko/assets/architecture.png"
  }
}
```

Por predefinição, a tradução de repositórios através do MCP é uma simulação:

```json
{
  "tool": "run_translation",
  "arguments": {
    "language_codes": ["ko"],
    "translate_markdown": true,
    "translate_notebooks": true,
    "translate_images": false,
    "dry_run": true
  }
}
```

Opções adequadas:

- Pretende fluxos de trabalho de tradução em linguagem natural num agente ou editor.
- Pretende traduzir Markdown ou blocos de notas em que o modelo do agente anfitrião traduz segmentos preparados.
- Pretende que o agente traduza conteúdo selecionado em vez de um repositório inteiro.
- Pretende uma etapa de aprovação antes de efetuar alterações em todo o repositório.
- Pretende uma interface única que disponibilize ferramentas de Markdown, blocos de notas, imagens, revisão e reescrita de caminhos.

## Como se complementam

A CLI é a melhor opção predefinida para as pessoas que traduzem repositórios. A API Python é a melhor opção quando o seu código controla o fluxo de trabalho. O servidor MCP é a melhor opção quando um agente ou editor controla o fluxo de trabalho.

As três opções utilizam a mesma API pública do Co-op Translator, pelo que pode começar com a CLI, automatizar mais tarde com Python e disponibilizar as mesmas capacidades a clientes MCP quando precisar de fluxos de trabalho controlados por agentes.