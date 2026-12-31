# API do Python

A API pública estável do Python é exportada de `co_op_translator.api`. A maioria das integrações usa um destes fluxos de trabalho:

| Cenário | Use quando | Principais APIs |
| --- | --- | --- |
| Traduzir arquivos ou documentos individuais | Seu aplicativo lê o conteúdo de origem, chama o Co-op Translator para traduzir e decide onde salvar o resultado. | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Preparar conteúdo para tradução por um agente anfitrião | Seu host MCP ou modelo do aplicativo traduzirá os trechos, enquanto o Co-op Translator cuida da divisão e da reconstrução. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Traduzir um repositório inteiro | Você quer que a API do Python funcione como a CLI e cuide da descoberta, dos caminhos de saída, dos metadados, da limpeza e da gravação. | `run_translation` |

A maioria dos módulos de nível inferior em `core`, `config`, `review`, e `utils` são detalhes de implementação usados por esses pontos de entrada da API.

Os clientes MCP usam a mesma API pública por meio do [Servidor MCP](mcp.md). Use esta página ao chamar o Python diretamente e o guia do MCP ao disponibilizar o Co-op Translator para um agente ou editor. Se estiver decidindo entre CLI, API do Python e MCP, comece por [Escolha seu fluxo de trabalho](workflows.md).

## Fluxo inicial da API

Comece aqui se você estiver chamando o Co-op Translator a partir de código Python:

1. Configure um provedor de LLM conforme descrito em [Configuração](configuration.md), a menos que você esteja apenas preparando trechos de Markdown ou notebook para tradução pelo agente anfitrião.
2. Decida se seu aplicativo é responsável pela entrada e/saída de arquivos.
3. Use APIs de conteúdo quando seu aplicativo lê e grava arquivos individuais.
4. Use `run_translation` quando o Co-op Translator deve processar um repositório como a CLI.
5. Use `run_review` após a tradução se precisar de verificações determinísticas na automação.

| Objetivo | API para começar |
| --- | --- |
| Traduzir uma string ou arquivo Markdown | `translate_markdown_content` |
| Traduzir um payload de notebook | `translate_notebook_content` |
| Traduzir uma imagem | `translate_image_content` |
| Permitir que um agente anfitrião traduza trechos de Markdown ou notebook | `start_markdown_agent_translation` ou `start_notebook_agent_translation` |
| Reescrever links traduzidos após escolher um caminho de saída | `rewrite_markdown_paths` ou `rewrite_notebook_paths` |
| Traduzir um repositório inteiro | `run_translation` |
| Revisar a saída traduzida | `run_review` |

## Cenário 1: traduzir arquivos ou documentos individuais

Use este fluxo de trabalho quando você já tiver um arquivo, buffer do editor, payload de notebook, solicitação MCP ou entrada de um pipeline personalizado. Seu código é responsável pela entrada e/saída de arquivos:

1. Leia o conteúdo de origem.
2. Chame uma API de tradução de conteúdo.
3. Opcionalmente, chame uma API de reescrita de caminhos se o conteúdo traduzido for gravado em uma pasta de tradução do projeto.
4. Salve ou retorne o resultado no seu aplicativo.

As APIs de tradução de conteúdo não fazem a descoberta do projeto, não gravam metadados, não acrescentam avisos legais e não reescrevem links automaticamente.

### Arquivo Markdown

```python
import asyncio
from pathlib import Path

from co_op_translator.api import (
    rewrite_markdown_paths,
    translate_markdown_content,
)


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
        policy={
            "language_code": "ko",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["markdown", "images"],
        },
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten, encoding="utf-8")


asyncio.run(main())
```

Se o Markdown traduzido não for ficar no layout de um projeto do Co-op Translator, ignore `rewrite_markdown_paths` e salve a string traduzida diretamente.

### Arquivo de notebook

```python
import asyncio
from pathlib import Path

from co_op_translator.api import (
    rewrite_notebook_paths,
    translate_notebook_content,
)


async def main() -> None:
    source_path = Path("docs/tutorial.ipynb")
    target_path = Path("translations/ja/docs/tutorial.ipynb")

    translated_json = await translate_notebook_content(
        source_path.read_text(encoding="utf-8"),
        "ja",
        {"source_path": source_path},
    )

    rewritten_json = rewrite_notebook_paths(
        translated_json,
        source_path=source_path,
        target_path=target_path,
        policy={
            "language_code": "ja",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["notebook", "images"],
        },
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten_json, encoding="utf-8")


asyncio.run(main())
```

`translate_notebook_content` traduz as células Markdown e preserva as células que não são Markdown. A reescrita de caminhos é aplicada apenas às células Markdown.

### Arquivo de imagem

```python
from pathlib import Path

from co_op_translator.api import translate_image_content

source_path = Path("docs/images/hero.png")
target_path = Path("translated_images/fr/hero.png")

translated_image = translate_image_content(
    source_path,
    "fr",
    {
        "root_dir": ".",
        "fast_mode": False,
    },
)

target_path.parent.mkdir(parents=True, exist_ok=True)
translated_image.save(target_path)
```

`translate_image_content` lê a imagem de origem e retorna um `PIL.Image.Image`. Não grava metadados da imagem traduzida.

## Cenário 2: traduzir um repositório inteiro

Use este fluxo de trabalho quando quiser que a API do Python funcione como a `translate` CLI. `run_translation` descobre os arquivos compatíveis, traduz os tipos de conteúdo selecionados, reescreve caminhos, grava arquivos de saída, atualiza metadados e executa tarefas de manutenção da tradução, como a limpeza.

`run_translation` é o ponto de entrada recomendado para orquestração de projetos. `translate_project` é exportado como um alias de compatibilidade com o mesmo comportamento.

Traduza arquivos Markdown no repositório atual para coreano e japonês:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

Traduza apenas notebooks de uma raiz de projeto específica:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

Faça uma estimativa do volume de tradução sem gravar arquivos:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

Use configurações explícitas de origem, saída, descoberta e contexto para uma execução com agente:

```python
run_translation(
    language_codes="ko ja",
    source="docs",
    output="docs/i18n",
    include=["guides/**/*.md"],
    exclude=["archive/**"],
    markdown=True,
    context_file="translation-context.md",
    dry_run=True,
    plan_json_path="artifacts/translation-plan.json",
)
```

`source` e `output` são aliases de `root_dir` e `translations_dir`.
O resolvedor de caminhos compartilhado exclui automaticamente um diretório de saída aninhado
na origem. Uma string de contexto ou um arquivo de contexto UTF-8 é inserido após
as regras obrigatórias de preservação da sintaxe e antes do conteúdo de origem.

Traduza arquivos de texto simultaneamente em cada etapa de tradução:

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` deve ser um inteiro positivo e, por padrão, é `1`. Ele limita as tarefas ativas de
arquivo/e idioma, incluindo traduções desatualizadas e idiomas que tenham apenas um README.
As imagens mantêm a simultaneidade existente, e as raízes e os grupos continuam sendo processados
sequencialmente. Escolha um limite adequado às cotas do seu provedor; isso não é um limitador de
solicitações por minuto. Os resultados continuam associados ao par de
arquivo/e idioma de entrada, mesmo quando as tarefas terminam fora de ordem.

Registre eventos de progresso estruturados para uma integração:

```python
from co_op_translator.api import TranslationEvent, run_translation


def on_event(event: TranslationEvent) -> None:
    payload = event.to_dict()
    # Store payload in your job-event table or stream it to your UI.


run_translation(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    progress_callback=on_event,
)
```

Os eventos usam o esquema versionado `co-op.translation.event.v1`. As integrações devem
depender de campos estáveis, como `type` e `stage_key`, e não de textos voltados ao usuário no
console nem de `stage_label`. Todo evento inclui `schema`, `type`,
`run_id`e `timestamp`; os campos específicos de cada tipo incluem arquivo e idioma,
bloco e tentativa de repetição, progresso da etapa, estimativas e contagens finais de traduções e falhas. Os eventos não contêm credenciais do provedor, prompts nem
conteúdo dos documentos traduzidos.
Os eventos não contêm credenciais do provedor, prompts nem conteúdo dos documentos traduzidos.

Quando `plan_json_path` é definido, o plano usa
`co-op.translation.plan.v1`. Ele registra os caminhos resolvidos, os padrões de inclusão e exclusão
e os idiomas, os pares de arquivo e idioma novos/ou desatualizados/e atuais, as estimativas e
se o acesso ao provedor é necessário. Um plano com várias raízes contém uma `plans`
matriz de registros, um para cada raiz.

Traduza várias raízes de conteúdo em uma única chamada:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

Grave traduções em grupos de saída explícitos:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ja",
    markdown=True,
    groups=[
        ("./course-a", "./localized/course-a"),
        ("./course-b", "./localized/course-b"),
    ],
)
```

Use um marcador por idioma quando cada idioma precisar conter um subdiretório aninhado:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    groups=[
        ("./course", "./translations/<lang>/course"),
    ],
)
```

Se nenhum de `markdown`, `notebook`, ou `images` estiver definido, a API traduz todos os tipos compatíveis: Markdown, notebooks e imagens.

<a id="configure-markdown-recovery-models"></a>

**Configurar modelos de recuperação para Markdown**

Informe os nomes de implantação do primeiro recurso do Azure OpenAI configurado para escolher
um modelo principal e um modelo de recuperação para uma execução de tradução em Python.

```python
from co_op_translator.api import MarkdownModelOptions, run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    markdown_models=MarkdownModelOptions(
        primary_deployment="markdown-primary",
        recovery_deployment="markdown-recovery",
        max_recovery_calls=20,
    ),
)
```

Se a implantação principal falhar duas vezes nas verificações de saída do trecho, o Co-op
Translator usará a implantação de recuperação uma vez para esse trecho. Se o tradutor
tiver verificado o início do trecho, enviará apenas a parte que falta. O limite
se aplica a todos os arquivos e grupos desta execução. Quando vários idiomas forem
solicitados, o limite será dividido igualmente, e as chamadas extras serão alocadas na
ordem das solicitações. Se o número de idiomas exceder o limite, cada idioma
poderá usar uma chamada enquanto ainda houver chamadas disponíveis na execução.

Quando a validação do posicionamento de links ou código falhar, a nova tentativa traduz fragmentos de texto editáveis,
remonta-os no Markdown original e valida o resultado. Com o roteamento explícito de modelos do Markdown, a validação preserva a
ordem original dos marcadores protegidos de links e código em cada linha e rejeita novos
trechos de código Markdown inseridos fora desses marcadores.
trechos de código Markdown inseridos fora desses marcadores.

### Preservar edições humanas aceitas com um provedor de estado de tradução

Por padrão, o Co-op Translator retoma o trabalho no nível do arquivo. Arquivos concluídos com
hashes de origem correspondentes são ignorados, e arquivos com falha são tentados novamente na
próxima execução. Quando uma origem Markdown fica desatualizada, o arquivo traduzido inteiro é gerado novamente.
No momento, não há suporte para estado persistido de retomada no nível de bloco. Integrações hospedadas
podem, opcionalmente, passar um `TranslationStateProvider` para preservar edições humanas
em blocos de origem que não foram alterados.

O provedor fornece o último par de origem e destino aceito/e registra cada novo candidato. A aceitação continua sendo responsabilidade da integração, por exemplo,
após a mesclagem de uma solicitação de pull de tradução:
após a mesclagem de uma solicitação de pull de tradução:

```python
from pathlib import Path

from co_op_translator.api import (
    TranslationBaseline,
    TranslationUpdate,
    run_translation,
)


class DatabaseTranslationState:
    def load_baseline(
        self,
        *,
        source_path: Path,
        translation_path: Path,
        language_code: str,
    ) -> TranslationBaseline | None:
        row = load_accepted_translation(
            source_path=source_path,
            translation_path=translation_path,
            language_code=language_code,
        )
        if row is None:
            return None
        return TranslationBaseline(
            source_text=row.source_text,
            target_text=row.target_text,
            revision=row.accepted_revision,
        )

    def record_candidate(
        self,
        *,
        source_path: Path,
        translation_path: Path,
        language_code: str,
        source_text: str,
        target_text: str,
        update: TranslationUpdate,
    ) -> None:
        save_translation_candidate(
            source_path=source_path,
            translation_path=translation_path,
            language_code=language_code,
            source_text=source_text,
            target_text=target_text,
            mode=update.mode,
            fallback_reason=update.fallback_reason,
        )


run_translation(
    language_codes="ko",
    root_dir="./course",
    markdown=True,
    translation_state_provider=DatabaseTranslationState(),
)
```

Para arquivos Markdown com uma linha de base aceita válida, o Co-op Translator alinha
os blocos Markdown de nível superior. Blocos de origem inalterados reutilizam os blocos traduzidos atuais,
incluindo edições feitas por pessoas; blocos de origem alterados ou adicionados são enviados
para tradução; blocos de origem excluídos são removidos. Se o alinhamento for ambíguo,
a estrutura de destino tiver sido alterada, a tradução de um bloco for inválida ou não houver uma linha de base
disponível, o Co-op Translator retornará com segurança ao fluxo existente de tradução
do arquivo inteiro.

Esta API armazena o estado da tradução de documentos, não uma memória de tradução de frases ou
segmentos entre documentos. Atualmente, ela se aplica à tradução de projetos Markdown.
O comportamento de notebooks e imagens não muda. Passar `update=True`
ainda solicita a geração completa.

Se não for possível traduzir um ou mais arquivos, `run_translation` gera um
`PartialTranslationError` após a conclusão do fluxo de trabalho do projeto, em vez de
informar uma execução bem-sucedida com saída ausente. Os campos `translated`, `failed`,
e `errors` descrevem o resultado parcial. As integrações devem manter o
estado de tradução aceito anteriormente para arquivos com falha.

## Revisar a saída traduzida

`run_review` executa verificações determinísticas da tradução sem credenciais de LLM ou Vision.

!!! nota "Beta"
    `run_review` é uma API beta de revisão determinística. Ela não chama provedores de modelos nem grava arquivos, mas os esquemas de verificações e problemas podem evoluir.

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

Após uma tradução somente do README, use o mesmo escopo para a revisão:

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` revisa apenas `README.md` em cada raiz de origem configurada,
incluindo os diretórios `groups` personalizados e de saída. Outros documentos e READMEs
aninhados são excluídos. Se não houver um README de origem, será gerado `ValueError`; verificações de tradução com falha geram
verificações de tradução com falha geram `RuntimeError`.

Revise apenas os arquivos alterados em relação a uma referência base e imprima a saída no formato GitHub:

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    changed_from="origin/main",
    output_format="github",
)
```

## Exemplos de API para copiar e colar

Traduza conteúdo Markdown sem gravar arquivos:

```python
import asyncio

from co_op_translator.api import translate_markdown_content


async def main() -> None:
    translated = await translate_markdown_content(
        "# Hello\n\nWelcome to the course.",
        "ko",
    )
    print(translated)


asyncio.run(main())
```

A tradução de Markdown protege blocos de código cercados, indentados e em linha, URLs(HTTP) , destinos de fragmentos do GitHub, destinos de links e imagens Markdown e
atributos HTML antes de enviar o texto ao modelo. Os rótulos visíveis dos links,
`href`/`src` o texto HTML e a prosa ao redor continuam podendo ser traduzidos. Coloque nomes de
variáveis de ambiente, comandos de shell, caminhos de arquivos e identificadores de programação em trechos de código,
ou forneça instruções explícitas de preservação por meio de
ou `context` ou
`context_file`.

Traduza e reescreva links Markdown:

```python
import asyncio

from co_op_translator.api import rewrite_markdown_paths, translate_markdown_content


async def main() -> None:
    translated = await translate_markdown_content(
        "[Setup](../setup.md)\n\n![Hero](images/hero.png)",
        "ko",
        {"source_path": "docs/guide.md"},
    )
    rewritten = rewrite_markdown_paths(
        translated,
        source_path="docs/guide.md",
        target_path="translations/ko/docs/guide.md",
        policy={
            "language_code": "ko",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["markdown", "images"],
        },
    )
    print(rewritten)


asyncio.run(main())
```

Traduza um repositório usando Python:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

Traduza várias raízes:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=[
        "./docs",
        "./labs",
    ],
)
```

Preserve os termos do glossário:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    markdown=True,
    glossaries=[
        "Co-op Translator",
        "Azure AI Foundry",
        "GitHub Actions",
    ],
)
```

## Pontos de entrada públicos

```python
from co_op_translator.api import (
    ImageTranslationOptions,
    MarkdownTranslationOptions,
    NotebookTranslationOptions,
    TranslationBaseline,
    TranslationStateProvider,
    TranslationUpdate,
    finish_markdown_agent_translation,
    finish_notebook_agent_translation,
    run_review,
    run_translation,
    rewrite_markdown_paths,
    rewrite_notebook_paths,
    start_markdown_agent_translation,
    start_notebook_agent_translation,
    translate_image_content,
    translate_markdown_content,
    translate_notebook_content,
    translate_project,
)
```

::: co_op_translator.api.translate_markdown_content

::: co_op_translator.api.translate_notebook_content

::: co_op_translator.api.translate_image_content

::: co_op_translator.api.start_markdown_agent_translation

::: co_op_translator.api.finish_markdown_agent_translation

::: co_op_translator.api.start_notebook_agent_translation

::: co_op_translator.api.finish_notebook_agent_translation

::: co_op_translator.api.rewrite_markdown_paths

::: co_op_translator.api.rewrite_notebook_paths

::: co_op_translator.api.MarkdownTranslationOptions

::: co_op_translator.api.NotebookTranslationOptions

::: co_op_translator.api.ImageTranslationOptions

::: co_op_translator.api.TranslationBaseline

::: co_op_translator.api.TranslationStateProvider

::: co_op_translator.api.TranslationUpdate

::: co_op_translator.api.run_translation

::: co_op_translator.api.translate_project

::: co_op_translator.api.run_review

## APIs de tradução de conteúdo

As APIs de tradução de conteúdo destinam-se a integrações que já têm conteúdo em memória, como uma extensão de editor, ferramenta MCP, processador de notebook ou pipeline personalizado.

| Função | Entrada | Saída | Entrada e/saída de arquivos | Observações |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | Não | Assíncrona. Traduz apenas o conteúdo Markdown. Não reescreve links, não grava metadados nem acrescenta avisos legais. |
| `translate_notebook_content` | JSON de notebook `str` ou `dict` | JSON de notebook `str` | Não | Assíncrona. Traduz células Markdown e preserva as células que não são Markdown. Não reescreve links, não grava metadados nem acrescenta avisos legais. |
| `translate_image_content` | Caminho da imagem | `PIL.Image.Image` | Lê apenas a imagem de origem | Síncrono. Extrai e traduz o texto da imagem e, em seguida, retorna uma imagem renderizada. Não salva metadados da imagem traduzida. |

`translate_markdown_content` e `translate_notebook_content` aceitam um argumento opcional `source_path` por meio de suas opções. O caminho é passado como contexto ao tradutor; os chamadores continuam responsáveis por qualquer reescrita de caminho específica do projeto após a tradução.

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

As mesmas opções podem ser passadas como dicionários:

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## APIs de tradução assistida por agente

As APIs assistidas por agente não chamam o provedor de LLM configurado pelo Co-op Translator. Elas preparam blocos de Markdown ou notebook para tradução por um agente anfitrião e, em seguida, reconstroem o conteúdo final a partir dos blocos traduzidos.

| Função | Finalidade |
| --- | --- |
| `start_markdown_agent_translation` | Retorna um trabalho Markdown autocontido com blocos, prompts e estado de reconstrução. |
| `finish_markdown_agent_translation` | Reconstrói Markdown a partir de um trabalho e dos blocos traduzidos pelo agente anfitrião. |
| `start_notebook_agent_translation` | Retorna um trabalho de notebook com blocos de células Markdown para tradução pelo agente anfitrião. |
| `finish_notebook_agent_translation` | Reconstrói o JSON do notebook preservando células de código, saídas e metadados. |

Esse fluxo de trabalho destina-se principalmente a hosts MCP. Se precisar traduzir um repositório de produção com o Co-op Translator gerenciando as chamadas ao provedor, use `translate_markdown_content`, `translate_notebook_content`, ou `run_translation`.

## APIs de reescrita de caminhos

As APIs de reescrita de caminhos não realizam traduções. Elas atualizam links e caminhos do frontmatter depois que os chamadores conhecem o caminho de origem, o caminho de destino traduzido e a estrutura do projeto.

| Função | Escopo | Observações |
| --- | --- | --- |
| `rewrite_markdown_paths` | Corpo e frontmatter do Markdown | Reescreve links Markdown e campos de caminho compatíveis do frontmatter para um destino traduzido. |
| `rewrite_notebook_paths` | Células Markdown no JSON do notebook | Aplica a reescrita de caminhos do Markdown a cada célula Markdown e deixa inalteradas as células que não são Markdown. |

O argumento `policy` pode ser um dicionário com estes campos:

| Campo | Obrigatório | Finalidade |
| --- | --- | --- |
| `language_code` | Sim | Código do idioma de destino, como `"ko"` ou `"pt-BR"`. |
| `root_dir` | Não | Raiz do projeto de origem. O padrão é `"."`. |
| `translations_dir` | Não | Diretório de saída da tradução de texto. O padrão é `translations` em `root_dir`. |
| `translated_images_dir` | Não | Diretório de saída das imagens traduzidas. O padrão é `translated_images` em `root_dir`. |
| `translation_types` | Não | Tipos de tradução habilitados. O padrão é Markdown, notebooks e imagens. |
| `lang_subdir` | Não | Subdiretório opcional dentro de cada pasta de idioma. |

## Parâmetros de tradução do projeto

| Parâmetro | Tipo | Padrão | Finalidade |
| --- | --- | --- | --- |
| `language_codes` | `str` | Obrigatório | Códigos de idioma de destino separados por espaços, como `"ko ja fr"`, ou `"all"`. Os códigos alternativos são normalizados para valores BCP 47 canônicos. |
| `root_dir` | `str` | `"."` | Raiz do projeto para um único destino de tradução. Ignorada quando `root_dirs` ou `groups` são fornecidos. |
| `source` | `str \| Path \| None` | `None` | Alias para `root_dir` para um único destino de tradução. |
| `update` | `bool` | `False` | Exclui e recria as traduções existentes para os idiomas selecionados. |
| `images` | `bool` | `False` | Inclui tradução de imagens com o provedor [configurado](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | Inclui tradução de Markdown. |
| `notebook` | `bool` | `False` | Inclui tradução de notebooks Jupyter. |
| `debug` | `bool` | `False` | Habilita o registro de depuração. |
| `save_logs` | `bool` | `False` | Salva arquivos de log no nível DEBUG no diretório raiz `logs/` . |
| `yes` | `bool` | `True` | Confirma automaticamente os prompts para uso programático e em CI. |
| `add_disclaimer` | `bool` | `False` | Adiciona avisos de isenção de responsabilidade sobre tradução ao Markdown e aos notebooks traduzidos. |
| `translations_dir` | `str \| None` | `None` | Diretório personalizado de saída da tradução de texto. Caminhos relativos são resolvidos em relação a cada raiz. |
| `output` | `str \| Path \| None` | `None` | Alias para `translations_dir`. |
| `image_dir` | `str \| None` | `None` | Diretório personalizado de saída das imagens traduzidas. Caminhos relativos são resolvidos em relação a cada raiz. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Várias raízes que compartilham as mesmas configurações de saída. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Pares explícitos de `(root_dir, translations_dir)` . Têm precedência sobre `root_dirs`. |
| `repo_url` | `str \| None` | `None` | URL do repositório usada ao renderizar as orientações da tabela de idiomas do README. |
| `glossaries` | `Iterable[str] \| None` | `None` | Termos do glossário a preservar durante a tradução. Termos duplicados ou em branco são normalizados. |
| `dry_run` | `bool` | `False` | Estima o volume de tradução e pré-visualiza o comportamento da migração sem gravar arquivos. |
| `concurrency` | `int` | `1` | Número máximo de traduções simultâneas de arquivos de texto por idioma/em cada etapa. Deve ser um inteiro positivo; não altera a simultaneidade das imagens. |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | Nomes de implantação opcionais do Azure e um orçamento para toda a execução para recuperação de blocos Markdown. |
| `include` | `Iterable[str] \| None` | `None` | Inclui caminhos de origem que correspondam a qualquer padrão glob fornecido. |
| `exclude` | `Iterable[str] \| None` | `None` | Exclui caminhos de origem que correspondam a qualquer padrão glob fornecido. A árvore de saída resolvida é sempre excluída quando aninhada na origem. |
| `context` | `str \| None` | `None` | Orientações de terminologia e estilo aplicadas após as regras de sintaxe obrigatórias. |
| `context_file` | `str \| Path \| None` | `None` | Arquivo UTF-8 que contém o contexto da tradução. Quando `context` também é definido, o conteúdo do arquivo é acrescentado após ele. |
| `progress_callback` | `Callable \| None` | `None` | Recebe objetos `co-op.translation.event.v1` . |
| `json_events_path` | `str \| Path \| None` | `None` | Grava eventos de progresso em NDJSON. Desabilitado durante uma execução de teste. |
| `plan_json_path` | `str \| Path \| None` | `None` | Grava um plano `co-op.translation.plan.v1` , inclusive durante uma execução de teste. |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | Adaptador opcional de persistência de linha de base aceita e de candidatos para atualizações incrementais de Markdown. Se omitido, o comportamento existente de arquivo completo é mantido. |

## Parâmetros de revisão

`run_review` intencionalmente espelha a assinatura de `run_translation` sempre que possível, para que a automação possa alternar entre fluxos de tradução e revisão com o mínimo de ramificações.

| Parâmetro | Tipo | Padrão | Finalidade |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | Pastas de idiomas de destino a revisar. São aceitas strings separadas por espaços e iteráveis. `"all"` revisa todos os idiomas de tradução encontrados. |
| `root_dir` | `str` | `"."` | Raiz do projeto para um único destino de revisão. Ignorada quando `root_dirs` ou `groups` são fornecidos. |
| `markdown` | `bool` | `False` | Inclui arquivos de origem Markdown e MDX. |
| `notebook` | `bool` | `False` | Inclui arquivos de origem de notebooks Jupyter. |
| `images` | `bool` | `False` | Reservado para manter a paridade com as opções de tradução. As referências a links de imagens são verificadas no Markdown. |
| `translations_dir` | `str \| None` | `None` | Diretório personalizado de saída da tradução de texto. Caminhos relativos são resolvidos em relação a cada raiz. |
| `include` | `Iterable[str] \| None` | `None` | Inclui caminhos de origem que correspondam a qualquer padrão glob fornecido. |
| `exclude` | `Iterable[str] \| None` | `None` | Exclui caminhos de origem que correspondam a qualquer padrão glob fornecido. A árvore de saída aninhada é excluída automaticamente. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Várias raízes que compartilham as mesmas configurações de saída. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Pares explícitos de `(root_dir, translations_dir)` . Têm precedência sobre `root_dirs`. |
| `changed_from` | `str \| None` | `None` | Referência Git usada para limitar a revisão aos arquivos de origem alterados. |
| `readme_only` | `bool` | `False` | Revisa apenas `README.md` em cada raiz de origem. A ausência de um README de origem gera `ValueError`. |
| `output_format` | `str` | `"text"` | Formato de saída da revisão. Valores aceitos: `"text"`, `"github"`, e `"json"`. |
| `fail_on_warnings` | `bool` | `False` | Trata avisos como falhas, além dos erros. |
| `debug` | `bool` | `False` | Habilita o registro de depuração. |
| `save_logs` | `bool` | `False` | Salva arquivos de log no nível DEBUG no diretório raiz `logs/` . |

Se nenhum dos itens `markdown`, `notebook`, ou `images` for definido, a API revisará Markdown, notebooks e referências a links de imagens, quando aplicável. A revisão não chama um provedor de LLM e não exige chaves de API.

A saída JSON da revisão usa `co-op.translation.verification.v1`. Ela informa
os arquivos de origem e idiomas resolvidos, contagens de status e problemas, valores booleanos para
atualidade da origem, estrutura do Markdown, completude aparente, literais
protegidos e links, seguidos de registros de problemas estruturados. A detecção de blocos ausentes,
blocos duplicados e prosa suspeita não traduzida usa heurísticas determinísticas.
Essas verificações sinalizam possíveis danos ou omissões; elas não medem a
correção linguística nem a qualidade do estilo.

## Requisitos de configuração

As APIs de tradução que usam provedores exigem a configuração do provedor antes da tradução:

- A tradução de Markdown e notebooks exige um provedor de LLM. Configure Azure OpenAI, OpenAI ou Anthropic.
- A tradução de imagens usa o provedor de imagens [configurado](configuration.md#azure-ai-vision).
- `run_translation` executa verificações leves de conectividade antes de iniciar a tradução do projeto.
- As APIs assistidas por agente `start_*_agent_translation` e `finish_*_agent_translation` não chamam os provedores de LLM do Co-op Translator. O aplicativo anfitrião ou o agente MCP traduz os blocos preparados.
- `rewrite_markdown_paths`, `rewrite_notebook_paths`, e `run_review` são determinísticas e não exigem credenciais de provedor.

Variáveis obrigatórias do Azure OpenAI:

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Variáveis obrigatórias da OpenAI:

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

Variáveis obrigatórias da Anthropic:

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` e `ANTHROPIC_MAX_TOKENS` são opcionais. O Microsoft Agent Framework é o cliente de modelo padrão para todos os provedores a partir do Co-op Translator 0.22.0. O Semantic Kernel ainda pode ser selecionado temporariamente com `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`, mas isso emite um aviso de descontinuação; consulte [a configuração](configuration.md#model-client-backend) para ver o plano de remoção em etapas.

Por padrão, as imagens usam [GPT-6.1 Terra no Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Para usar OCR separado, configure o Document Intelligence Read da seguinte forma.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` é determinístico e não exige configuração de LLM ou Azure AI Vision.

## Observações sobre o comportamento

- As APIs de tradução de conteúdo mantêm a tradução separada da reescrita dos caminhos do projeto. Chame `rewrite_markdown_paths` ou `rewrite_notebook_paths` explicitamente quando o conteúdo traduzido precisar ter os links relativos ao projeto ajustados para um local de destino.
- As APIs de orquestração de projetos adicionam comportamentos de projeto à tradução de conteúdo, incluindo descoberta de arquivos, gravações, reescrita de caminhos, metadados, limpeza e avisos opcionais.
- `run_translation` imprime resumos de progresso e estimativas usando o mesmo relator baseado em Rich usado pela CLI. A saída não interativa usa texto simples como alternativa.
- `dry_run=True` calcula estimativas usando atualizações virtuais do README, mas não grava o README nem os arquivos de tradução.
- `groups` são processados sequencialmente. Uma estimativa agregada única é impressa antes do início do trabalho.
- Quando a tradução de imagens é selecionada, a falta de configuração do Vision gera um erro antes do início da tradução.
- Pastas de idiomas existentes baseadas em aliases são detectadas e podem ser migradas para nomes canônicos de pastas de idiomas durante a execução.
- `run_review` falha quando há arquivos traduzidos ausentes, metadados de tradução ausentes ou desatualizados e frontmatter Markdown malformado/cercas de código e JSON inválido em notebooks traduzidos.
- `run_review` por padrão, informa como avisos os destinos ausentes de links locais para Markdown e imagens.

## Caminho interno das chamadas

A API delega à mesma implementação principal usada pela CLI:

Tradução:

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`, ou `translate_image_content` para tradução em memória.
2. `co_op_translator.api.translation.rewrite_markdown_paths` ou `rewrite_notebook_paths` para pós-processamento explícito de caminhos.
3. `co_op_translator.api.translation.run_translation` para orquestração completa do projeto.
4. `co_op_translator.config.Config`, `LLMConfig`, e `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. Mixins especializados de tradução de projetos para Markdown, notebooks e imagens.
8. Tradutores de Markdown, notebooks, texto e imagens em `co_op_translator.core`.

Revisão:

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. Verificações determinísticas em `co_op_translator.review.checks`

As classes a seguir são úteis para quem mantém o projeto, mas não são exportadas como parte da API estável no nível do pacote.

| Classe | Módulo | Responsabilidade |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | Coordena a tradução no nível do projeto, o gerenciamento de diretórios, a normalização de metadados por idioma e a delegação aos tradutores de Markdown, notebooks e imagens. |
| `TranslationManager` | `co_op_translator.core.project.translation` | Executa o processamento assíncrono de arquivos para Markdown, notebooks e imagens, a detecção de conteúdo desatualizado e as atualizações dos metadados de tradução. |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | Orquestra a leitura de arquivos Markdown, a tradução do conteúdo, a reescrita de caminhos, os metadados, os avisos e as gravações. |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | Orquestra a leitura de arquivos de notebook, a tradução de células Markdown, a reescrita de caminhos, os metadados, os avisos e as gravações. |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | Orquestra a descoberta de imagens de origem, a tradução de imagens, os caminhos de saída, os metadados e as gravações. |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | Encontra pares de arquivos Markdown traduzidos, avalia a qualidade da tradução e lê metadados de confiança para fluxos de trabalho de correção de baixa confiança. |
| `ReviewRunner` | `co_op_translator.review.runner` | Coordena verificações determinísticas de revisão entre arquivos de origem, idiomas de destino e diretórios de tradução configurados. |
| `ReviewTarget` | `co_op_translator.review.targets` | Descreve um diretório de origem e o diretório de saída da tradução revisado para esse diretório. |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | Detecta pastas legadas de idiomas baseadas em aliases e prepara planos de migração para pastas canônicas BCP 47. |
| `Config` | `co_op_translator.config.base_config` | Carrega `.env` arquivos e verifica se os provedores LLM obrigatórios e os provedores Vision opcionais estão configurados. |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | Detecta automaticamente Azure OpenAI, OpenAI ou Anthropic, valida as variáveis de ambiente obrigatórias e executa verificações de conectividade dos provedores. |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | Detecta o provedor de imagens selecionado e executa verificações de conectividade para a tradução de imagens. |