# Referência da CLI

O Co-op Translator instala estes pontos de entrada de linha de comando:

- `translate`
- `evaluate`
- `migrate-links`
- `co-op-review`
- `co-op-translator-mcp`

Os comandos `translate`, `evaluate`, `migrate-links`, e `co-op-review` são encaminhados por `co_op_translator.__main__`, que seleciona a implementação do comando com base no nome do script invocado. O servidor MCP usa `co_op_translator.mcp.server` diretamente.

Se estiver decidindo entre CLI, API do Python e MCP, comece por [Escolha seu fluxo de trabalho](workflows.md).

## Saída do console

Os terminais interativos usam a formatação Rich para o cabeçalho do comando, o progresso e os resumos. Em CI e em saídas não interativas, o sistema muda automaticamente para texto simples.

Defina `CO_OP_TRANSLATOR_OUTPUT_STYLE=plain` para forçar a saída em texto simples, ou `CO_OP_TRANSLATOR_OUTPUT_STYLE=rich` para forçar a saída Rich. Defina `CO_OP_TRANSLATOR_NO_PROGRESS=1` para manter os resumos e suprimir as barras de progresso ao vivo.

Use `translate --json-events progress.ndjson` quando outro sistema precisar de progresso
legível por máquina. A CLI continua exibindo a saída voltada às pessoas, enquanto
o arquivo NDJSON recebe eventos `co-op.translation.event.v1` versionados com
campos estáveis como `type`, `stage_key`, `completed`, `total`e
`current_path`.

## Fluxo inicial da CLI

Comece aqui se estiver usando o Co-op Translator em um terminal:

1. Configure um provedor de LLM conforme descrito em [Configuração](configuration.md).
2. Escolha o tipo de conteúdo que deseja traduzir.
3. Primeiro, execute um comando específico, como a tradução somente de Markdown.
4. Use `--dry-run` antes de fazer alterações grandes no repositório.
5. Use `co-op-review` após a tradução para verificar a estrutura e se tudo está atualizado.

| Objetivo | Comando inicial |
| --- | --- |
| Traduzir documentos Markdown | `translate -l "ko" -md` |
| Traduzir notebooks | `translate -l "ko" -nb` |
| Traduzir texto em imagens | `translate -l "ko" -img` |
| Visualizar o trabalho sem gravar arquivos | `translate -l "ko" -md --dry-run` |
| Revisar traduções existentes | `co-op-review -l "ko"` |
| Atualizar links em notebooks e Markdown | `migrate-links -l "ko" --dry-run` |
| Disponibilizar ferramentas para um cliente MCP | Configure o [Servidor MCP](mcp.md) em vez de executar comandos da CLI diretamente. |

## translate

Traduzir arquivos Markdown, notebooks e texto em imagens para um ou mais idiomas de destino.

```bash
translate -l "ko ja fr"
```

### Exemplos comuns

Traduzir somente Markdown:

```bash
translate -l "de" -md
```

Traduzir somente notebooks:

```bash
translate -l "zh-CN" -nb
```

Gravar as traduções da documentação em `docs/i18n/<lang>/`:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md
```

`--source` é um alias de `--root-dir`e `--output` é um alias de
`--translations-dir`. Um caminho de saída que já esteja dentro da origem, como
`--source docs --output docs/i18n`, é resolvido corretamente e automaticamente
excluído da descoberta de origens. O mesmo modelo de caminho é usado para tradução,
revisão e migração de links. A saída de imagens permanece em
`<source>/translated_images/`. Sem `--output`, a saída de texto é gravada por padrão em
`<source>/translations/`.

Limite a descoberta e forneça a terminologia do projeto com um arquivo de contexto UTF-8:

```bash
translate --source docs --output docs/i18n -l "ko" -md \
  --include "guides/**/*.md" --exclude "archive/**" \
  --context-file translation-context.md --non-interactive
```

O contexto é inserido após as regras obrigatórias de proteção de Markdown do Co-op Translator,
portanto, não pode desativar a preservação de código nem dos destinos dos links.

Traduzir Markdown e imagens:

```bash
translate -l "pt-BR" -md -img
```

Atualizar traduções existentes, excluindo-as e criando-as novamente:

```bash
translate -l "ko" -u
```

Executar sem solicitações interativas:

```bash
translate -l "ko ja" -md -y
```

Salvar registros:

```bash
translate -l "ko" -s
```

Gravar eventos de progresso estruturados:

```bash
translate -l "ko ja" -md --json-events progress.ndjson
```

Criar um plano antes de uma execução grande:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md \
  --include "**/*.md" --dry-run --plan-json plan.json
```

Durante `--dry-run`, `--plan-json` o único arquivo de saída solicitado que é
gravado. Não são necessárias credenciais do provedor.

### Concorrência de texto

Use `--concurrency` para processar vários pares de arquivos de texto e/idiomas ao mesmo tempo:

```bash
translate -l "ko ja fr" -md -nb --concurrency 4
```

O padrão é `1`, mantendo a execução sequencial. O valor deve ser um inteiro
positivo. O limite se aplica, em cada etapa de texto, a traduções novas e desatualizadas de Markdown
e notebooks, novas tentativas de formatação, `--fix`e idiomas somente para o README.
Os blocos e as células de notebook dentro de um arquivo mantêm a ordem de processamento existente.
A concorrência da tradução de imagens não é alterada.

Escolha um valor compatível com as cotas de solicitações e tokens do provedor; reduza-o se
o provedor limitar as solicitações. Esta configuração limita os trabalhos ativos de arquivos e/idiomas,
não as solicitações por minuto. `--dry-run` continua sendo uma estimativa local e não inicia nenhum
processo de tradução.

### Opções

| Opção | Obrigatório | Descrição |
| --- | --- | --- |
| `-l`, `--language-codes` | Sim | Códigos de idioma separados por espaços, como `"es fr de"`ou `"all"`. |
| `-r`, `--root-dir`, `--source` | Não | Diretório raiz de origem. O padrão é o diretório atual. |
| `--translations-dir`, `--output` | Não | Diretório de saída para Markdown e notebooks. Caminhos relativos são resolvidos dentro da origem, a menos que já incluam o prefixo da origem; o padrão é `translations`. |
| `--include` | Não | Incluir caminhos de origem que correspondam a este padrão glob. Repita para vários padrões. |
| `--exclude` | Não | Excluir caminhos de origem que correspondam a este padrão glob. Repita para vários padrões. |
| `--context-file` | Não | Instruções de terminologia e estilo em UTF-8, aplicadas após as regras obrigatórias de preservação da sintaxe. |
| `--concurrency` | Não | Número máximo de traduções simultâneas de arquivos de texto e/idiomas. Inteiro positivo; o padrão é `1`. |
| `-u`, `--update` | Não | Excluir as traduções existentes dos idiomas selecionados e criá-las novamente. |
| `-img`, `--images` | Não | Traduzir somente arquivos de imagem. |
| `-md`, `--markdown` | Não | Traduzir somente arquivos Markdown. |
| `-nb`, `--notebook` | Não | Traduzir somente arquivos de notebook Jupyter. |
| `-d`, `--debug` | Não | Ativar o registro de depuração no console. |
| `-s`, `--save-logs` | Não | Salvar registros de nível DEBUG em `<root-dir>/logs/`. |
| `--json-events` | Não | Gravar eventos de progresso da tradução legíveis por máquina no formato NDJSON. |
| `--plan-json` | Não | Gravar um plano de tradução JSON versionado. Esta opção permanece ativada durante `--dry-run`. |
| `-x`, `--fix` | Não | Traduzir novamente arquivos Markdown com baixa confiança com base nos resultados de avaliações anteriores. |
| `-c`, `--min-confidence` | Não | Limite de confiança para `--fix`. O padrão é `0.7`. |
| `--add-disclaimer`, `--no-disclaimer` | Não | Adicionar ou suprimir avisos de tradução automática. Por padrão, a opção fica ativada na CLI. |
| `-f`, `--fast` | Não | Modo rápido de imagem obsoleto. |
| `-y`, `--yes`, `--non-interactive` | Não | Confirmar solicitações automaticamente, útil em CI e na execução por agentes. |
| `--repo-url` | Não | URL do repositório usada no aviso de sparse-checkout da tabela de idiomas do README. |
| `--migrate-language-folders` | Não | Renomear pastas de alias legadas, como `cn` ou `tw`, para pastas BCP 47 canônicas. |
| `--dry-run` | Não | Visualizar a migração de pastas de idiomas e as estimativas de tradução sem gravar arquivos. |

Se nenhuma opção de tipo for informada, `translate` processa Markdown, notebooks e imagens. Por padrão, as imagens usam GPT-6.1 Terra no Azure OpenAI. [Configure o Terra ou selecione OCR separado](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

## evaluate

Avaliar a qualidade do Markdown traduzido para um idioma.

!!! aviso "Experimental"
    `evaluate` é experimental. Pode usar verificações de qualidade baseadas em regras e em LLM, grava os resultados da avaliação nos metadados da tradução, e seu modelo de pontuação e comportamento dos metadados podem mudar.

```bash
evaluate -l "ko"
```

### Exemplos comuns

Usar um limite mais rigoroso para baixa confiança:

```bash
evaluate -l "es" -c 0.8
```

Executar somente verificações baseadas em regras:

```bash
evaluate -l "fr" -f
```

Executar somente verificações baseadas em LLM:

```bash
evaluate -l "ja" -D
```

### Opções

| Opção | Obrigatório | Descrição |
| --- | --- | --- |
| `-l`, `--language-code` | Sim | Código de idioma a avaliar. Códigos de alias são normalizados. |
| `-r`, `--root-dir` | Não | Raiz do projeto. O padrão é o diretório atual. |
| `-c`, `--min-confidence` | Não | Limite usado ao listar traduções com baixa confiança. O padrão é `0.7`. |
| `-d`, `--debug` | Não | Ativar o registro de depuração. |
| `-s`, `--save-logs` | Não | Salvar registros de nível DEBUG em `<root-dir>/logs/`. |
| `-f`, `--fast` | Não | Somente avaliação baseada em regras. |
| `-D`, `--deep` | Não | Somente avaliação baseada em LLM. |

Por padrão, `evaluate` usa avaliações baseadas em regras e em LLM. Os resultados são gravados nos metadados da tradução e resumidos no console.

## co-op-review

Executar verificações determinísticas de manutenção de tradução sem credenciais de API.

!!! nota "Beta"
    `co-op-review` é um comando de revisão determinístico em beta. Ele não chama provedores de modelos nem grava arquivos, mas suas verificações e o esquema de saída dos problemas podem evoluir.

```bash
co-op-review -l "ko"
```

### Exemplos comuns

Revisar traduções para coreano e japonês do diretório atual:

```bash
co-op-review -l "ko ja"
```

Revisar uma raiz de projeto específica:

```bash
co-op-review -l "fr" -r ./my-course
```

Revisar somente o README após uma tradução somente do README:

```bash
translate -l "ko" --readme-only -y
co-op-review -l "ko" --readme-only --format github
```

`--readme-only` ignora outros documentos e READMEs aninhados. Falha se a raiz
`README.md` estiver ausente. Combinado com `--changed-from`, revisa somente o README
quando o arquivo de origem foi alterado. A tradução somente do README deixa o README de origem
inalterado, incluindo quaisquer marcadores de seção compartilhada.

Revisar somente os arquivos de origem alterados em relação a uma referência base:

```bash
co-op-review -l "ko" --changed-from origin/main
```

Gerar saída em Markdown compatível com GitHub para resumos de CI:

```bash
co-op-review -l "ko ja" --changed-from origin/main --format github
```

Gerar um relatório de verificação JSON versionado:

```bash
co-op-review --source docs --output docs/i18n -l "ko" --format json
```

### Opções

| Opção | Obrigatório | Descrição |
| --- | --- | --- |
| `-l`, `--language-code` | Não | Código de idioma a revisar. Pode ser informado várias vezes ou como um valor separado por espaços. Por padrão, revisa todos os idiomas de tradução encontrados. |
| `-r`, `--root-dir`, `--source` | Não | Raiz de origem. O padrão é o diretório atual. |
| `--translations-dir`, `--output` | Não | Diretório de saída da tradução. O padrão é `translations` dentro da origem. |
| `--include` | Não | Incluir caminhos de origem que correspondam a este padrão glob. Repita para vários padrões. |
| `--exclude` | Não | Excluir caminhos de origem que correspondam a este padrão glob. Repita para vários padrões. |
| `--changed-from` | Não | Referência Git usada para limitar a revisão aos arquivos de origem alterados. |
| `--readme-only` | Não | Revisar somente a tradução do README `README.md` na raiz. |
| `--format` | Não | Formato de saída: `text`, `github`, ou `json`. O padrão é `text`. |

`co-op-review` verifica traduções ausentes ou desatualizadas, estrutura de Markdown e notebooks,
literais de código protegidos, links locais, blocos de prosa ausentes ou duplicados
e trechos suspeitos de prosa em inglês inalterada. As verificações de completude e de prosa não traduzida
são heurísticas determinísticas; elas identificam resultados suspeitos, mas
não comprovam a qualidade linguística. Links ausentes e prosa suspeita são avisos
por padrão; problemas estruturais, de atualização, de blocos ausentes e de literais protegidos
fazem o comando falhar.

## co-op-translator-mcp

Executar o servidor MCP do Co-op Translator para agentes, editores e clientes compatíveis com MCP.

```bash
co-op-translator-mcp
```

O transporte padrão é `stdio`. Consulte o guia do [Servidor MCP](mcp.md) para obter informações sobre a configuração de clientes, ferramentas, recursos e segurança.

### Opções

| Opção | Obrigatório | Descrição |
| --- | --- | --- |
| `--transport` | Nenhum | transporte MCP: `stdio`, `streamable-http`, ou `sse`. O padrão é `stdio`. |

## migrate-links

Reprocesse arquivos Markdown traduzidos e atualize os links dos notebooks para que apontem para os notebooks traduzidos, quando disponíveis.

```bash
migrate-links -l "ko ja"
```

### Exemplos comuns

Visualize as atualizações de links:

```bash
migrate-links -l "ko" --dry-run
```

Processe todos os idiomas compatíveis sem confirmação:

```bash
migrate-links -l "all" -y
```

Reescreva os links somente quando houver notebooks traduzidos:

```bash
migrate-links -l "ko" --no-fallback-to-original
```

### Opções

| Opção | Obrigatório | Descrição |
| --- | --- | --- |
| `-l`, `--language-codes` | Sim | Códigos de idioma separados por espaços ou `"all"`. |
| `-r`, `--root-dir`, `--source` | Não | Diretório raiz de origem. O padrão é o diretório atual. |
| `--translations-dir`, `--output` | Não | Diretório de saída da tradução. O padrão é `translations` dentro do diretório de origem. |
| `--include` | Não | Inclua caminhos de origem que correspondam a este padrão glob. Repita para vários padrões. |
| `--exclude` | Não | Exclua caminhos de origem que correspondam a este padrão glob. Repita para vários padrões. |
| `--image-dir` | Não | Diretório de imagens traduzidas relativo à raiz. O padrão é `translated_images`. |
| `--dry-run` | Não | Mostre os arquivos que seriam alterados, sem gravar as atualizações. |
| `--fallback-to-original`, `--no-fallback-to-original` | Não | Use os links originais dos notebooks quando não houver notebooks traduzidos. Ativado por padrão. |
| `-d`, `--debug` | Não | Ative o registro de depuração. |
| `-s`, `--save-logs` | Não | Salve os logs de nível DEBUG em `<root-dir>/logs/`. |
| `-y`, `--yes`, `--non-interactive` | Não | Confirme automaticamente os avisos ao processar todos os idiomas. |

## Esquemas legíveis por máquina

Todos os nomes de esquema têm versão. Campos adicionais podem ser introduzidos em uma
versão; os consumidores devem ignorar os campos que não reconhecem.

- `co-op.translation.plan.v1` contém `source`, `output`, `include`,
  `exclude`, `languages`, `new_files`, `outdated_files`, `current_files`,
  `estimated_words`, `estimated_tokens`, e `api_required`. Cada item de arquivo
  tem `file` e `language`. Os planos da API para várias raízes agrupam planos individuais em
  `plans`.
- `co-op.translation.event.v1` é um objeto JSON por linha NDJSON. Cada evento
  tem `schema`, `type`, `run_id`, e `timestamp`. Dependendo de `type`, ele
  pode incluir `file`, `language`, `block`, `attempt`, progresso por etapa, estimativas de tokens
  e palavras, ou totais `translated` e `failed` . Os eventos nunca
  incluem credenciais, segredos de provedores, prompts ou o conteúdo de documentos
  traduzidos.
- `co-op.translation.verification.v1` contém a raiz resolvida, os arquivos de origem,
  idiomas, status, contagens de problemas, indicadores booleanos de verificação e registros de problemas.
  Os indicadores booleanos de verificação abrangem a atualidade da origem, a estrutura do Markdown,
  heurísticas de completude, literais protegidos e links.

## Códigos de saída

Os comandos voltados à automação usam estes códigos de saída do processo:

| Código | Significado |
| ---: | --- |
| `0` | Sucesso. |
| `1` | Problemas encontrados na validação, incluindo um relatório de verificação com falha. |
| `2` | Falha parcial na tradução após a conclusão de outros arquivos. |
| `3` | Configuração ou caminhos inválidos, ou configuração obrigatória do provedor ausente. |
| `4` | Falha fatal de execução. |

Arquivos inalterados com sucesso são ignorados usando seus hashes de origem, portanto uma
execução interrompida é retomada por arquivo. Arquivos com falha são tentados novamente na
próxima execução. No momento, não há estado de retomada persistido no nível de bloco.

A tradução de Markdown protege blocos de código delimitados, indentados e em linha antes das chamadas ao modelo.
Ela também protege URLs HTTP(S) , destinos de fragmentos do GitHub, destinos de links do Markdown
e `href`/`src` atributos HTML. Rótulos legíveis por humanos
e texto corrido continuam disponíveis para tradução. Mantenha nomes de variáveis de ambiente
, comandos, caminhos, nomes de produtos e identificadores de programação em trechos de código
ou adicione regras explícitas de preservação com `--context-file`.

## Ambiente

Quando um comando exigir credenciais do provedor, configure um destes conjuntos de provedores. `translate --dry-run` e `co-op-review` não exigem credenciais do provedor:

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

As imagens usam por padrão [GPT-6.1 Terra no Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Para usar OCR separado, configure o Document Intelligence Read da seguinte forma.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

## Layout de saída

As traduções de texto são gravadas em:

```text
translations/<language-code>/<original-path>
```

A saída das imagens traduzidas é gravada em:

```text
translated_images/<language-code>/<original-path>
```

Por exemplo, traduzir `README.md` e `docs/setup.md` para coreano produz:

```text
translations/ko/README.md
translations/ko/docs/setup.md
```

## Exemplos de CLI para copiar e colar

Traduza Markdown para três idiomas:

```bash
translate -l "ko ja fr" -md
```

Traduza somente notebooks:

```bash
translate -l "zh-CN" -nb
```

Traduza somente imagens:

```bash
translate -l "pt-BR" -img
```

Visualize a tradução de Markdown sem gravar arquivos:

```bash
translate -l "de es" -md --dry-run
```

Corrija traduções de Markdown com baixa confiança:

```bash
evaluate -l "ko" -c 0.8
translate -l "ko" --fix -c 0.8 -md
```

Execute a tradução de Markdown de forma compatível com CI:

```bash
translate -l "ko ja" -md -y -s
```

Revise a saída traduzida:

```bash
co-op-review -l "ko ja"
```

Visualize a migração de links:

```bash
migrate-links -l "ko" --dry-run
```