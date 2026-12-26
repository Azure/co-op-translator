# Comandos de fluxo de trabalho

Execute os comandos no ambiente Python do projeto e a partir da raiz do código-fonte,
a menos que uma raiz explícita seja fornecida. Substitua os idiomas do exemplo pela
seleção do usuário.

## Tradução e sincronização do repositório

Para Markdown e notebooks no `translations/<lang>/` layout padrão:

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

Use apenas `-md` quando os notebooks estiverem fora do escopo. Sem uma opção de tipo de conteúdo,
a tradução inclui imagens e requer a configuração do Vision.
A CLI de revisão verifica Markdown e notebooks em conjunto; use `run_review` com
tipos explícitos quando for necessária uma revisão mais restrita. A revisão retorna um código de saída diferente de zero
ou gera `RuntimeError` por meio do Python, quando encontra erros. Inspecione
os problemas relatados antes de considerar isso uma falha de execução.

O segundo comando faz chamadas ao provedor e grava arquivos. A orquestração normal
também pode atualizar tabelas de idiomas no README, migrar pastas de idiomas legadas e
limpar traduções órfãs. Inspecione as diferenças finais. `-y` remove os
prompts interativos; isso não amplia a autorização do usuário.

O progresso estruturado usa `co-op.translation.event.v1`. Leia `type`, `stage_key`,
`language`, `current_path`, `completed`, e `total` quando disponível. As contagens são
específicas de cada etapa. Inspecione os erros e a revisão final, não apenas o último evento.
`--dry-run` não grava um arquivo de eventos.

Para layouts personalizados, use a API pública. Isso funciona sem depender de opções mais recentes da CLI para diretório de saída:
Para layouts personalizados, revise com atenção: se um diagnóstico tratar traduções geradas

```python
from co_op_translator.api import run_review, run_translation

settings = dict(
    language_codes="ko ja",
    root_dir="./docs",
    translations_dir="i18n",
    markdown=True,
)
run_translation(**settings, dry_run=True)
# After checking the preview, run these in the same environment:
run_translation(**settings, json_events_path="translation-events.ndjson")
run_translation(**settings, dry_run=True)
run_review(**settings)
```

como arquivos de origem, inspecione a descoberta e as exclusões antes de interpretar a contagem.
Não exclua traduções nem suprima uma classe inteira de avisos para fazer a revisão ser aprovada.
Para MCP existente, chame

com as mesmas configurações e `run_translation` . Para executar trabalho já autorizado, defina
`dry_run=true`e `dry_run=false` . Inspecione
`confirm_write=true`, e `ok`, `error`. Use `events`depois. Os nomes das ferramentas podem ter um namespace específico do host. `run_review`
Markdown assistido por agente

## A API pública de Python e o MCP usam o mesmo contrato de preparação

e conclusão. Com Python,/salve o trabalho e os blocos traduzidos como JSON UTF-8 fora da varredura da origem se
comandos separados precisarem compartilhar o estado. Não mantenha o estado do trabalho apenas na memória
entre processos do shell.
e

```python
from co_op_translator.api import (
    start_markdown_agent_translation,
    finish_markdown_agent_translation,
)

job = start_markdown_agent_translation(
    document=source_text,
    language_code="ko",
    source_path="docs/guide.md",
)
# Read job["chunks"]. Translate each chunk["source"] using chunk["prompt"].
# Keep every placeholder exactly as returned. Use chunk["id"] as chunk_id.
translated_chunks = [
    {"chunk_id": chunk_id, "translated_text": translated_text}
    for chunk_id, translated_text in completed_translations
]
result = finish_markdown_agent_translation(job, translated_chunks)
# Inspect result["warnings"], then use result["content"].
```

`source_text` acima são as traduções de origem e as traduções efetivas `completed_translations` fornecidas pelo agente do host. Elas não formam um loop automático com o provedor.
Se o destino alterar caminhos relativos, chame
antes de salvar e inspecione os exemplos de código reescritos: `rewrite_markdown_paths`
Com o MCP, envie o original completo

```python
from co_op_translator.api import rewrite_markdown_paths

content = rewrite_markdown_paths(
    result["content"],
    source_path="docs/guide.md",
    target_path="translations/ko/docs/guide.md",
    policy={
        "language_code": "ko",
        "root_dir": ".",
        "translations_dir": "translations",
        "translation_types": ["markdown"],
    },
)
```

e os blocos traduzidos para `job` , e então grave o resultado retornado
`finish_markdown_agent_translation`Notebooks assistidos por agente `content`.

## Use

e `start_notebook_agent_translation(notebook, language_code, source_path)` em vez disso. Traduza
`finish_notebook_agent_translation(job, translated_chunks)` os blocos de células Markdown retornados. Preserve os IDs das células, o código, as saídas, as contagens
de execução e os metadados do notebook. Use
para caminhos alterados. `rewrite_notebook_paths` O resultado da conclusão armazena a string JSON em
; Markdown `result["notebook"]`usa
. Inspecione `result["content"]`, analise o JSON do notebook `result["warnings"]`e compare as células que não são Markdown com a origem.
Configuração e referências atuais

## Use a configuração existente. Lotes do repositório exigem credenciais do Azure OpenAI, OpenAI ou

Anthropic; o texto das imagens também exige o Azure AI Vision. O modo de agente do host
acima não usa essas credenciais do provedor.
Configuração do provedor

- [API de Python](https://azure.github.io/co-op-translator/configuration/)
- [Configuração e ferramentas do MCP](https://azure.github.io/co-op-translator/api/)
- [Referência da CLI](https://azure.github.io/co-op-translator/mcp/)
- [Consulte a ajuda da versão instalada e estas referências quando o comportamento for diferente.](https://azure.github.io/co-op-translator/cli/)

}