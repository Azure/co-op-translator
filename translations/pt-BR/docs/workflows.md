# Escolha seu fluxo de trabalho

O Co-op Translator pode ser usado de três maneiras: pela CLI, pela API do Python e pelo servidor MCP. Eles compartilham os mesmos recursos de tradução, mas cada um se adapta a um fluxo de trabalho diferente.

Use esta página para decidir por onde começar.

**Se você editar traduções manualmente:** os fluxos de trabalho padrão da CLI e do Actions traduzem novamente por completo os arquivos de origem alterados, então o texto que você escreveu nesses arquivos pode ser sobrescrito. Revise as diferenças antes de aceitar uma atualização. Para preservar edições aceitas no nível de bloco em Markdown, use o provedor opcional [de estado de tradução da API do Python](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Decisão rápida

| Se você quer... | Use | Comece aqui |
| --- | --- | --- |
| Traduzir ou revisar um repositório pelo terminal | CLI | [Referência da CLI](cli.md) |
| Adicionar tradução a um script Python, serviço, notebook ou tarefa de CI | API do Python | [API do Python](api.md) |
| Permitir que um agente de IA traduza ou sincronize a documentação do repositório | Habilidade do agente | [Fluxo de trabalho do agente de IA](agents.md) |
| Permitir que um editor ou cliente compatível com MCP acione ferramentas de tradução | Servidor MCP | [Servidor MCP](mcp.md) |
| Traduzir um documento Markdown, notebook ou imagem que seu aplicativo já carregou | API do Python ou servidor MCP | [API do Python](api.md) ou [Servidor MCP](mcp.md) |
| Traduzir um repositório inteiro com pastas de saída e metadados padrão | CLI ou `run_translation` | [Referência da CLI](cli.md) ou [API do Python](api.md) |

## Use a CLI quando

Escolha a CLI quando uma pessoa ou tarefa de CI estiver conduzindo a tradução do repositório pelo shell.

A CLI é o caminho mais direto quando você quer que o Co-op Translator descubra os arquivos do projeto, crie saídas traduzidas, preserve a estrutura do projeto, atualize metadados e execute comandos de revisão.

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -md -nb
co-op-review -l "ko"
migrate-links -l "ko" --dry-run
```

Este exemplo traduz arquivos Markdown e notebooks. Adicione `-img` somente após configurar [um provedor de imagens](configuration.md#azure-ai-vision). Para uma primeira execução somente com Markdown, siga [Sua primeira tradução](first-translation.md).

Ideal para:

- Você está traduzindo um repositório pelo terminal.
- Você quer um comando reproduzível para fluxos de trabalho de CI ou de lançamento.
- Você quer descoberta de projetos, caminhos de saída, metadados, limpeza e revisão integrados.
- Você prefere uma interface de linha de comando a escrever código Python.

## Use a API do Python quando

Escolha a API do Python quando seu próprio código deve controlar o fluxo de trabalho.

A API é útil para aplicativos, scripts de automação, notebooks, serviços e pipelines personalizados. Ela permite chamar APIs de baixo nível para tradução de conteúdo em arquivos individuais ou executar a mesma orquestração no nível do repositório usada pela CLI.

Traduza um documento Markdown e decida onde salvá-lo:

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

Execute uma tradução do repositório em Python:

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

Ideal para:

- Seu aplicativo já lê arquivos, buffers, notebooks ou bytes de imagem.
- Você precisa de validação, armazenamento, registro em log, novas tentativas ou fluxos de aprovação personalizados.
- Você quer traduzir um documento, notebook ou imagem sem processar um repositório inteiro.
- Você quer traduzir um repositório, mas usando automação em Python em vez de um comando do shell.

## Use o servidor MCP quando

Escolha o servidor MCP quando um agente, editor ou cliente compatível com MCP precisar acionar as ferramentas do Co-op Translator.

Na configuração local habitual, o usuário não precisa manter um servidor em execução manualmente. O cliente MCP inicia `co-op-translator-mcp` por meio de `stdio` quando precisa das ferramentas.

Exemplos de solicitações que um agente poderia atender:

- "Traduza este arquivo Markdown para coreano e mantenha os links corretos."
- "Traduza este arquivo Markdown para coreano com o fluxo de trabalho MCP assistido por agente, usando seu próprio modelo para os trechos traduzidos."
- "Traduza este notebook para coreano, preserve as células de código e use o MCP do Co-op Translator para reconstruir o notebook."
- "Traduza o texto desta imagem para japonês e salve o resultado."
- "Faça uma simulação da tradução de um repositório para espanhol e me diga o que mudaria."
- "Verifique se a tradução para coreano está atualizada."

Para Markdown e notebooks, o MCP pode funcionar em dois modos:

| Modo | Use quando | Principais ferramentas |
| --- | --- | --- |
| Assistido por agente | O agente host MCP deve traduzir os trechos usando seu próprio modelo, sem credenciais de provedor de LLM do Co-op Translator. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Com provedor | O Co-op Translator deve chamar o Azure OpenAI, o OpenAI ou o Anthropic diretamente. | `translate_markdown_content`, `translate_notebook_content` |

Formato da chamada da ferramenta MCP para Markdown com provedor:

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

Formato da chamada da ferramenta MCP para imagens:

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

Por padrão, a tradução de repositórios via MCP é executada em modo de simulação:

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

Ideal para:

- Você quer fluxos de trabalho de tradução em linguagem natural dentro de um agente ou editor.
- Você quer traduzir Markdown ou notebooks usando o modelo do agente host para traduzir trechos preparados.
- Você quer que o agente traduza conteúdo selecionado, em vez de um repositório inteiro.
- Você quer uma etapa de aprovação antes de gravar alterações em todo o repositório.
- Você quer uma única interface que ofereça ferramentas para Markdown, notebooks, imagens, revisão e reescrita de caminhos.

## Como eles se complementam

A CLI é a opção padrão mais indicada para pessoas que traduzem repositórios. A API do Python é a melhor opção quando seu código controla o fluxo de trabalho. O servidor MCP é a melhor opção quando um agente ou editor controla o fluxo de trabalho.

Os três caminhos usam a mesma API pública do Co-op Translator, então você pode começar com a CLI, automatizar com Python mais tarde e disponibilizar os mesmos recursos para clientes MCP quando precisar de fluxos de trabalho conduzidos por agentes.