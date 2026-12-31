# Comandos de fluxo de trabalho

Execute os comandos com o ambiente Python do projeto e a partir da raiz do código-fonte,
salvo indicação explícita de outra raiz. Substitua os idiomas do exemplo pelos
selecionados pelo utilizador.

## Tradução e sincronização do repositório

Para Markdown e notebooks no `translations/<lang>/` esquema predefinido:

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

Use apenas `-md` quando os notebooks estiverem fora do âmbito. Sem uma opção de tipo de conteúdo,
a tradução inclui imagens e requer configuração do Vision.
A CLI de revisão verifica Markdown e notebooks em conjunto; use `run_review` com
tipos explícitos quando for necessária uma revisão mais restrita. A revisão devolve um estado de saída diferente de zero
ou lança `RuntimeError` através de Python quando encontra erros. Inspecione
os problemas comunicados antes de considerar que se trata de uma falha de execução.

O segundo comando faz chamadas ao fornecedor e grava ficheiros. A orquestração normal
também pode atualizar as tabelas de idiomas do README, migrar pastas de idiomas antigas e
limpar traduções órfãs. Inspecione o diff final. `-y` remove as
solicitações interativas; não alarga a autorização do utilizador.

O progresso estruturado usa `co-op.translation.event.v1`. Leia `type`, `stage_key`,
`language`, `current_path`, `completed`, e `total` quando estiver presente. As contagens são
específicas de cada fase. Inspecione os erros e a revisão final, não apenas o último evento.
`--dry-run` não grava um ficheiro de eventos.

Para esquemas personalizados, use a API pública. Isto funciona sem depender de opções
mais recentes da CLI para diretórios de saída:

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

Reveja cuidadosamente os esquemas personalizados: se um diagnóstico tratar as traduções
geradas como ficheiros de origem, inspecione a descoberta e as exclusões antes de interpretar a contagem.
Não elimine traduções nem suprima uma categoria inteira de avisos para fazer a revisão passar.

Para MCP existente, chame `run_translation` com as mesmas definições e
`dry_run=true`. Para executar trabalho já autorizado, defina `dry_run=false` e
`confirm_write=true`. Inspecione `ok`, `error`, e `events`. Use `run_review`
posteriormente. Os nomes das ferramentas podem ter um espaço de nomes específico do anfitrião.

## Markdown assistido por agentes

A API pública de Python e o MCP usam o mesmo contrato de preparação/conclusão. Com Python,
guarde a tarefa e os blocos traduzidos como JSON UTF-8 fora da análise do código-fonte se
comandos separados precisarem de partilhar o estado. Não mantenha o estado da tarefa apenas em memória
entre processos da shell.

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

`source_text` e `completed_translations` acima são as traduções de origem e as
traduções efetivas fornecidas pelo agente anfitrião. Não constituem um ciclo automático de chamadas ao fornecedor.
Se o destino alterar os caminhos relativos, chame `rewrite_markdown_paths`
antes de guardar e inspecione os exemplos de código reescritos:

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

Com MCP, envie o `job` original completo e os blocos traduzidos para
`finish_markdown_agent_translation`, e depois grave o `content`.

## Notebooks assistidos por agentes

Use `start_notebook_agent_translation(notebook, language_code, source_path)` e
`finish_notebook_agent_translation(job, translated_chunks)` em vez disso. Traduza
os blocos das células Markdown devolvidos. Preserve os IDs das células, o código, os resultados, as contagens de execução e os metadados do notebook. Use
para caminhos alterados. `rewrite_notebook_paths` O resultado de conclusão guarda a cadeia JSON em
; Markdown `result["notebook"]`usa
. Inspecione `result["content"]`, analise o JSON do notebook `result["warnings"]`e compare as células que não são Markdown com a origem.
Configuração e referência atual

## Use a configuração existente. Os lotes do repositório requerem credenciais do Azure OpenAI, OpenAI ou

Anthropic; o texto das imagens também requer Azure AI Vision. O modo de agente anfitrião
acima não utiliza essas credenciais dos fornecedores.
Configuração do fornecedor

- [API Python](https://azure.github.io/co-op-translator/configuration/)
- [Configuração e ferramentas MCP](https://azure.github.io/co-op-translator/api/)
- [Referência da CLI](https://azure.github.io/co-op-translator/mcp/)
- [Consulte a ajuda da versão instalada e estas referências quando o comportamento for diferente.](https://azure.github.io/co-op-translator/cli/)

Consult these references?