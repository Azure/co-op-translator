# Referência da CLI

O Co-op Translator instala estes pontos de entrada da linha de comandos:

- `translate`
- `evaluate`
- `migrate-links`
- `co-op-review`
- `co-op-translator-mcp`

Os comandos `translate`, `evaluate`, `migrate-links`, e `co-op-review` são encaminhados através de `co_op_translator.__main__`, que seleciona a implementação do comando com base no nome do script invocado. O servidor MCP utiliza `co_op_translator.mcp.server` diretamente.

Se estiver a decidir entre CLI, API Python e MCP, comece por [Escolher o fluxo de trabalho](workflows.md).

## Saída da consola

Os terminais interativos utilizam a formatação Rich para o cabeçalho do comando, o progresso e os resumos. A saída em CI e a saída não interativa mudam automaticamente para texto simples.

Defina `CO_OP_TRANSLATOR_OUTPUT_STYLE=plain` para forçar a saída em texto simples, ou `CO_OP_TRANSLATOR_OUTPUT_STYLE=rich` para forçar a saída Rich. Defina `CO_OP_TRANSLATOR_NO_PROGRESS=1` para manter os resumos e suprimir as barras de progresso em tempo real.

Utilize `translate --json-events progress.ndjson` quando outro sistema precisar de
progresso legível por máquina. A CLI continua a apresentar saída destinada a pessoas, enquanto
o ficheiro NDJSON recebe eventos versionados `co-op.translation.event.v1` com
campos estáveis, como `type`, `stage_key`, `completed`, `total`e
`current_path`.

## Fluxo inicial da CLI

Comece aqui se estiver a utilizar o Co-op Translator a partir de um terminal:

1. Configure um fornecedor de LLM conforme descrito em [Configuração](configuration.md).
2. Escolha o tipo de conteúdo que pretende traduzir.
3. Comece por executar um comando específico, como a tradução apenas de ficheiros Markdown.
4. Utilize `--dry-run` antes de fazer alterações a repositórios de grandes dimensões.
5. Utilize `co-op-review` após a tradução para verificar a estrutura e se o conteúdo está atualizado.

| Objetivo | Comando inicial |
| --- | --- |
| Traduzir documentos Markdown | `translate -l "ko" -md` |
| Traduzir notebooks | `translate -l "ko" -nb` |
| Traduzir texto em imagens | `translate -l "ko" -img` |
| Pré-visualizar o trabalho sem gravar ficheiros | `translate -l "ko" -md --dry-run` |
| Rever traduções existentes | `co-op-review -l "ko"` |
| Atualizar ligações em notebooks e Markdown | `migrate-links -l "ko" --dry-run` |
| Disponibilizar ferramentas a um cliente MCP | Configure o [Servidor MCP](mcp.md) em vez de executar comandos da CLI diretamente. |

## translate

Traduzir ficheiros Markdown, notebooks e texto em imagens para um ou mais idiomas de destino.

```bash
translate -l "ko ja fr"
```

### Exemplos comuns

Traduzir apenas ficheiros Markdown:

```bash
translate -l "de" -md
```

Traduzir apenas notebooks:

```bash
translate -l "zh-CN" -nb
```

Gravar as traduções da documentação em `docs/i18n/<lang>/`:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md
```

`--source` é um alias de `--root-dir`, e `--output` é um alias de
`--translations-dir`. Um caminho de saída já localizado dentro da origem, como
`--source docs --output docs/i18n`, é resolvido corretamente e automaticamente
excluído da deteção de origens. O mesmo modelo de caminhos é utilizado na tradução,
revisão e migração de ligações. A saída das imagens permanece em
`<source>/translated_images/`. Sem `--output`, a saída de texto predefinida é
`<source>/translations/`.

Limite a deteção e forneça a terminologia do projeto através de um ficheiro de contexto UTF-8:

```bash
translate --source docs --output docs/i18n -l "ko" -md \
  --include "guides/**/*.md" --exclude "archive/**" \
  --context-file translation-context.md --non-interactive
```

O contexto é inserido após as regras obrigatórias de proteção Markdown do Co-op Translator,
pelo que não pode desativar a preservação de código ou dos destinos das ligações.

Traduzir Markdown e imagens:

```bash
translate -l "pt-BR" -md -img
```

Atualizar as traduções existentes, eliminando-as e recriando-as:

```bash
translate -l "ko" -u
```

Executar sem pedidos interativos:

```bash
translate -l "ko ja" -md -y
```

Guardar registos:

```bash
translate -l "ko" -s
```

Escrever eventos de progresso estruturados:

```bash
translate -l "ko ja" -md --json-events progress.ndjson
```

Criar um plano antes de uma execução de grandes dimensões:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md \
  --include "**/*.md" --dry-run --plan-json plan.json
```

Durante `--dry-run`, `--plan-json` é o único ficheiro de saída pedido que é
escrito. Não são necessárias credenciais do fornecedor.

### Concorrência de texto

Utilize `--concurrency` para processar vários pares de ficheiros de texto e/idiomas em simultâneo:

```bash
translate -l "ko ja fr" -md -nb --concurrency 4
```

O valor predefinido é `1`, mantendo a execução sequencial. O valor tem de ser um número inteiro
positivo. O limite aplica-se, em cada etapa de texto, às traduções Markdown
e de notebooks novas e desatualizadas, às novas tentativas de formatação, `--fix`e aos idiomas apenas para README.
Os blocos e as células dos notebooks dentro de um ficheiro mantêm a ordem de processamento existente.
A concorrência da tradução de imagens não é alterada.

Escolha um valor adequado aos limites de pedidos e tokens do seu fornecedor; reduza-o se
o fornecedor limitar os pedidos. Esta definição limita o número de tarefas ativas de ficheiros e/idiomas,
não os pedidos por minuto. `--dry-run` continua a ser uma estimativa local e não inicia quaisquer
processos de tradução.

### Opções

| Opção | Obrigatório | Descrição |
| --- | --- | --- |
| `-l`, `--language-codes` | Sim | Códigos de idioma separados por espaços, como `"es fr de"`, ou `"all"`. |
| `-r`, `--root-dir`, `--source` | Não | Raiz da origem. Predefinida para o diretório atual. |
| `--translations-dir`, `--output` | Não | Diretório de saída para Markdown e notebooks. Os caminhos relativos são resolvidos dentro da origem, a menos que já incluam o prefixo da origem; predefinido para `translations`. |
| `--include` | Não | Incluir caminhos de origem que correspondam a este padrão glob. Repita para vários padrões. |
| `--exclude` | Não | Excluir caminhos de origem que correspondam a este padrão glob. Repita para vários padrões. |
| `--context-file` | Não | Instruções de terminologia e estilo em UTF-8, aplicadas após as regras obrigatórias de preservação da sintaxe. |
| `--concurrency` | Não | Número máximo de traduções simultâneas de ficheiros de texto e/idiomas. Número inteiro positivo; predefinido para `1`. |
| `-u`, `--update` | Não | Eliminar as traduções existentes para os idiomas selecionados e recriá-las. |
| `-img`, `--images` | Não | Traduzir apenas ficheiros de imagem. |
| `-md`, `--markdown` | Não | Traduzir apenas ficheiros Markdown. |
| `-nb`, `--notebook` | Não | Traduzir apenas ficheiros de notebooks Jupyter. |
| `-d`, `--debug` | Não | Ativar o registo de depuração na consola. |
| `-s`, `--save-logs` | Não | Guardar registos de nível DEBUG em `<root-dir>/logs/`. |
| `--json-events` | Não | Escrever eventos de progresso da tradução legíveis por máquina em formato NDJSON. |
| `--plan-json` | Não | Escrever um plano de tradução JSON versionado. Esta opção continua ativada durante `--dry-run`. |
| `-x`, `--fix` | Não | Voltar a traduzir ficheiros Markdown com baixa confiança, com base nos resultados de avaliações anteriores. |
| `-c`, `--min-confidence` | Não | Limite de confiança para `--fix`. Predefinido para `0.7`. |
| `--add-disclaimer`, `--no-disclaimer` | Não | Adicionar ou suprimir avisos de tradução automática. Ativados por predefinição na CLI. |
| `-f`, `--fast` | Não | Modo rápido de imagem obsoleto. |
| `-y`, `--yes`, `--non-interactive` | Não | Confirmar pedidos automaticamente; útil em CI e em execuções por agentes. |
| `--repo-url` | Não | URL do repositório utilizada no aviso de checkout esparso da tabela de idiomas do README. |
| `--migrate-language-folders` | Não | Mudar o nome de pastas de alias antigas, como `cn` ou `tw`, para pastas BCP 47 canónicas. |
| `--dry-run` | Não | Pré-visualizar a migração de pastas de idiomas e as estimativas de tradução sem gravar ficheiros. |

Se não for fornecida nenhuma opção de tipo, `translate` processa Markdown, notebooks e imagens. Para imagens, o modelo predefinido é GPT-6.1 Terra no Azure OpenAI. [Configure o Terra ou selecione um OCR separado](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

## evaluate

Avaliar a qualidade do Markdown traduzido para um idioma.

!!! aviso "Experimental"
    `evaluate` é experimental. Pode utilizar verificações de qualidade baseadas em regras e em LLM, grava os resultados da avaliação nos metadados da tradução e o modelo de pontuação e o comportamento dos metadados podem mudar.

```bash
evaluate -l "ko"
```

### Exemplos comuns

Utilizar um limite mais rigoroso para baixa confiança:

```bash
evaluate -l "es" -c 0.8
```

Executar apenas verificações baseadas em regras:

```bash
evaluate -l "fr" -f
```

Executar apenas verificações baseadas em LLM:

```bash
evaluate -l "ja" -D
```

### Opções

| Opção | Obrigatório | Descrição |
| --- | --- | --- |
| `-l`, `--language-code` | Sim | Código de idioma a avaliar. Os códigos de alias são normalizados. |
| `-r`, `--root-dir` | Não | Raiz do projeto. Predefinida para o diretório atual. |
| `-c`, `--min-confidence` | Não | Limite utilizado ao apresentar traduções com baixa confiança. Predefinido para `0.7`. |
| `-d`, `--debug` | Não | Ativar o registo de depuração. |
| `-s`, `--save-logs` | Não | Guardar registos de nível DEBUG em `<root-dir>/logs/`. |
| `-f`, `--fast` | Não | Apenas avaliação baseada em regras. |
| `-D`, `--deep` | Não | Apenas avaliação baseada em LLM. |

Por predefinição, `evaluate` utiliza avaliações baseadas em regras e em LLM. Os resultados são gravados nos metadados da tradução e resumidos na consola.

## co-op-review

Executar verificações determinísticas de manutenção de traduções sem credenciais de API.

!!! nota "Beta"
    `co-op-review` é um comando de revisão determinístico em fase beta. Não contacta fornecedores de modelos nem grava ficheiros, mas as verificações e o esquema de saída dos problemas podem evoluir.

```bash
co-op-review -l "ko"
```

### Exemplos comuns

Rever as traduções para coreano e japonês a partir do diretório atual:

```bash
co-op-review -l "ko ja"
```

Rever uma raiz de projeto específica:

```bash
co-op-review -l "fr" -r ./my-course
```

Rever apenas o README após uma tradução apenas do README:

```bash
translate -l "ko" --readme-only -y
co-op-review -l "ko" --readme-only --format github
```

`--readme-only` ignora os restantes documentos e os README aninhados. Falha se a raiz
`README.md` estiver em falta. Em conjunto com `--changed-from`, revê apenas o README
se esse ficheiro de origem tiver sido alterado. A tradução apenas do README deixa o README de origem
inalterado, incluindo quaisquer marcadores de secções partilhadas.

Rever apenas os ficheiros de origem alterados em relação a uma referência base:

```bash
co-op-review -l "ko" --changed-from origin/main
```

Gerar saída em Markdown compatível com GitHub para resumos de CI:

```bash
co-op-review -l "ko ja" --changed-from origin/main --format github
```

Gerar um relatório de verificação versionado em JSON:

```bash
co-op-review --source docs --output docs/i18n -l "ko" --format json
```

### Opções

| Opção | Obrigatório | Descrição |
| --- | --- | --- |
| `-l`, `--language-code` | Não | Código de idioma a rever. Pode ser fornecido várias vezes ou como um valor separado por espaços. Predefinido para todos os idiomas de tradução detetados. |
| `-r`, `--root-dir`, `--source` | Não | Raiz da origem. Predefinida para o diretório atual. |
| `--translations-dir`, `--output` | Não | Diretório de saída das traduções. Predefinido para `translations` dentro da origem. |
| `--include` | Não | Incluir caminhos de origem que correspondam a este padrão glob. Repita para vários padrões. |
| `--exclude` | Não | Excluir caminhos de origem que correspondam a este padrão glob. Repita para vários padrões. |
| `--changed-from` | Não | Referência Git utilizada para limitar a revisão aos ficheiros de origem alterados. |
| `--readme-only` | Não | Rever apenas a tradução `README.md` da raiz. |
| `--format` | Não | Formato de saída: `text`, `github`, ou `json`. Predefinido para `text`. |

`co-op-review` verifica se existem traduções em falta ou desatualizadas, a estrutura de Markdown e notebooks,
literais de código protegidos, ligações locais, blocos de texto em falta ou duplicados
e texto em inglês suspeito que não foi alterado. As verificações de completude e de texto
não traduzido são heurísticas determinísticas; identificam resultados suspeitos, mas
não comprovam a qualidade linguística. As ligações em falta e o texto suspeito são avisos
por predefinição; os problemas estruturais, de atualidade, de blocos em falta e de literais
protegidos fazem o comando falhar.

## co-op-translator-mcp

Executar o servidor MCP do Co-op Translator para agentes, editores e clientes compatíveis com MCP.

```bash
co-op-translator-mcp
```

O transporte predefinido é `stdio`. Consulte o guia [Servidor MCP](mcp.md) para obter informações sobre a configuração de clientes, ferramentas, recursos e segurança.

### Opções

| Opção | Obrigatório | Descrição |
| --- | --- | --- |
| `--transport` | Não | transporte MCP: `stdio`, `streamable-http`, ou `sse`. Predefinição: `stdio`. |

## migrate-links

Volte a processar os ficheiros Markdown traduzidos e atualize as ligações dos notebooks para apontarem para notebooks traduzidos, quando disponíveis.

```bash
migrate-links -l "ko ja"
```

### Exemplos comuns

Pré-visualizar as atualizações das ligações:

```bash
migrate-links -l "ko" --dry-run
```

Processar todos os idiomas suportados sem confirmação:

```bash
migrate-links -l "all" -y
```

Reescrever ligações apenas quando existirem notebooks traduzidos:

```bash
migrate-links -l "ko" --no-fallback-to-original
```

### Opções

| Opção | Obrigatório | Descrição |
| --- | --- | --- |
| `-l`, `--language-codes` | Sim | Códigos de idioma separados por espaços, ou `"all"`. |
| `-r`, `--root-dir`, `--source` | Não | Raiz de origem. Predefinição: diretório atual. |
| `--translations-dir`, `--output` | Não | Diretório de saída das traduções. Predefinição: `translations` dentro da origem. |
| `--include` | Não | Incluir caminhos de origem que correspondam a este padrão glob. Repita para vários padrões. |
| `--exclude` | Não | Excluir caminhos de origem que correspondam a este padrão glob. Repita para vários padrões. |
| `--image-dir` | Não | Diretório de imagens traduzidas relativo à raiz. Predefinição: `translated_images`. |
| `--dry-run` | Não | Mostrar os ficheiros que seriam alterados sem gravar as atualizações. |
| `--fallback-to-original`, `--no-fallback-to-original` | Não | Usar as ligações dos notebooks originais quando não existirem notebooks traduzidos. Ativado por predefinição. |
| `-d`, `--debug` | Não | Ativar o registo de depuração. |
| `-s`, `--save-logs` | Não | Guardar os registos de nível DEBUG em `<root-dir>/logs/`. |
| `-y`, `--yes`, `--non-interactive` | Não | Confirmar automaticamente as solicitações ao processar todos os idiomas. |

## Esquemas legíveis por máquina

Todos os nomes de esquemas têm controlo de versões. Podem ser introduzidos campos adicionais numa
versão; os consumidores devem ignorar os campos que não reconhecem.

- `co-op.translation.plan.v1` contém `source`, `output`, `include`,
  `exclude`, `languages`, `new_files`, `outdated_files`, `current_files`,
  `estimated_words`, `estimated_tokens`, e `api_required`. Cada item de ficheiro
  tem `file` e `language`. Os planos da API com várias raízes agrupam planos individuais em
  `plans`.
- `co-op.translation.event.v1` é um objeto JSON por linha NDJSON. Cada evento
  tem `schema`, `type`, `run_id`, e `timestamp`. Consoante `type`, pode
  incluir `file`, `language`, `block`, `attempt`, progresso das etapas, contagens de tokens
  e estimativas de palavras, ou contagens finais de `translated` e `failed` . Os eventos nunca
  incluem credenciais, segredos de fornecedores, pedidos ou o conteúdo de documentos
  traduzidos.
- `co-op.translation.verification.v1` contém a raiz resolvida, os ficheiros de origem,
  idiomas, estado, contagens de problemas, indicadores booleanos de verificação e registos de problemas.
  Os indicadores booleanos de verificação abrangem a atualidade da origem, a estrutura Markdown,
  heurísticas de completude, literais protegidos e ligações.

## Códigos de saída

Os comandos destinados à automatização usam os seguintes códigos de saída do processo:

| Código | Significado |
| ---: | --- |
| `0` | Êxito. |
| `1` | Problemas detetados na validação, incluindo um relatório de verificação com falhas. |
| `2` | Falha parcial na tradução, após a conclusão de outros ficheiros. |
| `3` | Configuração ou caminhos inválidos, ou configuração obrigatória do fornecedor em falta. |
| `4` | Falha fatal de execução. |

Os ficheiros inalterados processados com êxito são ignorados com base nos respetivos hashes de origem, pelo que uma
execução interrompida é retomada ao nível do ficheiro. Os ficheiros com falhas são novamente processados na
execução seguinte. Atualmente, não está disponível a persistência do estado de retoma ao nível dos blocos.

A tradução de Markdown protege o código delimitado por cercas, indentado e em linha antes das
chamadas ao modelo. Também protege URLs HTTP(S) , destinos de fragmentos do GitHub e destinos Markdown de
ligações e imagens, bem como `href`/`src` atributos HTML. Os rótulos legíveis por pessoas e o texto corrido continuam disponíveis para tradução. Mantenha os nomes das variáveis de ambiente,
comandos, caminhos, nomes de produtos e identificadores de programação em trechos de código
ou adicione regras explícitas de preservação com
. `--context-file`.

## Ambiente

Quando um comando exige credenciais do fornecedor, configure um destes conjuntos de fornecedores. `translate --dry-run` e `co-op-review` não exigem credenciais do fornecedor:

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

Por predefinição, as imagens são processadas por [GPT-6.1 Terra no Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Para usar OCR separado, configure o Document Intelligence Read da seguinte forma.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

## Estrutura de saída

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

Traduzir Markdown para três idiomas:

```bash
translate -l "ko ja fr" -md
```

Traduzir apenas notebooks:

```bash
translate -l "zh-CN" -nb
```

Traduzir apenas imagens:

```bash
translate -l "pt-BR" -img
```

Pré-visualizar a tradução de Markdown sem gravar ficheiros:

```bash
translate -l "de es" -md --dry-run
```

Corrigir traduções Markdown com baixa confiança:

```bash
evaluate -l "ko" -c 0.8
translate -l "ko" --fix -c 0.8 -md
```

Executar uma tradução Markdown adequada para CI:

```bash
translate -l "ko ja" -md -y -s
```

Rever o resultado traduzido:

```bash
co-op-review -l "ko ja"
```

Pré-visualizar a migração de ligações:

```bash
migrate-links -l "ko" --dry-run
```