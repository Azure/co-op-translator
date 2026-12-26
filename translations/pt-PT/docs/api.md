# API de Python

A API pública estável de Python é exportada a partir de `co_op_translator.api`. A maioria das integrações utiliza um destes fluxos de trabalho:

| Cenário | Utilize quando | Principais APIs |
| --- | --- | --- |
| Traduzir ficheiros ou documentos individuais | A sua aplicação lê o conteúdo de origem, chama o Co-op Translator para o traduzir e decide onde guardar o resultado. | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Preparar conteúdo para tradução por um agente anfitrião | O seu anfitrião MCP ou o modelo da aplicação traduzirá os blocos, enquanto o Co-op Translator trata da divisão em blocos e da reconstrução. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Traduzir um repositório inteiro | Pretende que a API de Python funcione como a CLI e trate da descoberta, dos caminhos de saída, dos metadados, da limpeza e da escrita. | `run_translation` |

A maioria dos módulos de nível inferior em `core`, `config`, `review`, e `utils` são detalhes de implementação utilizados por estes pontos de entrada da API.

Os clientes MCP utilizam a mesma API pública através do [Servidor MCP](mcp.md). Utilize esta página quando chamar Python diretamente e o guia MCP quando expuser o Co-op Translator a um agente ou editor. Se estiver a decidir entre a CLI, a API de Python e o MCP, comece por [Escolher o fluxo de trabalho](workflows.md).

## Fluxo inicial da API

Comece aqui se estiver a chamar o Co-op Translator a partir de código Python:

1. Configure um fornecedor LLM conforme descrito em [Configuração](configuration.md), a menos que esteja apenas a preparar blocos de Markdown ou de cadernos para tradução pelo agente anfitrião.
2. Decida se a sua aplicação é responsável pela I/O.
3. Utilize as APIs de conteúdo quando a sua aplicação lê e escreve ficheiros individuais.
4. Utilize `run_translation` quando o Co-op Translator deve processar um repositório como a CLI.
5. Utilize `run_review` após a tradução se precisar de verificações determinísticas na automatização.

| Objetivo | API por onde começar |
| --- | --- |
| Traduzir uma cadeia de Markdown ou um ficheiro | `translate_markdown_content` |
| Traduzir os dados de um caderno | `translate_notebook_content` |
| Traduzir uma imagem | `translate_image_content` |
| Permitir que um agente anfitrião traduza blocos de Markdown ou de um caderno | `start_markdown_agent_translation` ou `start_notebook_agent_translation` |
| Reescrever as ligações traduzidas depois de escolher um caminho de saída | `rewrite_markdown_paths` ou `rewrite_notebook_paths` |
| Traduzir um repositório inteiro | `run_translation` |
| Rever o conteúdo traduzido | `run_review` |

## Cenário 1: Traduzir ficheiros ou documentos individuais

Utilize este fluxo de trabalho quando já tiver um ficheiro, um buffer do editor, os dados de um caderno, um pedido MCP ou uma entrada de um pipeline personalizado. O seu código é responsável pela I/O:

1. Leia o conteúdo de origem.
2. Chame uma API de tradução de conteúdo.
3. Opcionalmente, chame uma API de reescrita de caminhos se o conteúdo traduzido for guardado numa pasta de traduções do projeto.
4. Guarde ou devolva o resultado a partir da sua aplicação.

As APIs de tradução de conteúdo não descobrem projetos, não escrevem metadados, não acrescentam avisos legais e não reescrevem ligações automaticamente.

### Ficheiro Markdown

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

Se o Markdown traduzido não ficar numa estrutura de projeto do Co-op Translator, ignore `rewrite_markdown_paths` e guarde diretamente a cadeia traduzida.

### Ficheiro de caderno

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

`translate_notebook_content` traduz as células Markdown e preserva as células que não são Markdown. A reescrita de caminhos só é aplicada às células Markdown.

### Ficheiro de imagem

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

`translate_image_content` lê a imagem de origem e devolve uma imagem processada `PIL.Image.Image`. Não escreve metadados da imagem traduzida.

## Cenário 2: Traduzir um repositório inteiro

Utilize este fluxo de trabalho quando pretender que a API de Python funcione como a `translate` CLI. `run_translation` descobre os ficheiros suportados, traduz os tipos de conteúdo selecionados, reescreve caminhos, escreve ficheiros de saída, atualiza metadados e executa tarefas de manutenção da tradução, como a limpeza.

`run_translation` é o ponto de entrada preferencial para a orquestração de projetos. `translate_project` é exportado como um alias de compatibilidade com o mesmo comportamento.

Traduza ficheiros Markdown do repositório atual para coreano e japonês:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

Traduza apenas cadernos a partir de uma raiz de projeto específica:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

Pré-visualize o volume de tradução sem escrever ficheiros:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

Utilize definições explícitas de origem, saída, descoberta e contexto para uma execução com agente:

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
O resolvedor de caminhos partilhado exclui automaticamente um diretório de saída aninhado
na origem. Uma cadeia de contexto ou um ficheiro de contexto UTF-8 é inserido depois
das regras obrigatórias de preservação da sintaxe e antes do conteúdo de origem.

Traduza ficheiros de texto em simultâneo em cada fase da tradução:

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` tem de ser um número inteiro positivo e, por predefinição, é `1`. Limita os trabalhos ativos de
ficheiro/e idioma, incluindo traduções desatualizadas e idiomas apenas com README.
As imagens mantêm a concorrência existente, e as raízes e os grupos continuam a ser processados
sequencialmente. Escolha um limite adequado às quotas do seu fornecedor; isto não é um limitador de
pedidos por minuto. Os resultados continuam associados ao respetivo par de
ficheiro/e idioma de origem, mesmo quando os trabalhos terminam fora de ordem.

Registe eventos de progresso estruturados para uma integração:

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

Os eventos utilizam o esquema versionado `co-op.translation.event.v1`. As integrações devem
depender de campos estáveis, como `type` e `stage_key`, e não de texto de consola destinado a utilizadores
ou de `stage_label`. Todos os eventos incluem `schema`, `type`,
`run_id`, e `timestamp`; os campos específicos do tipo incluem ficheiro e idioma,
bloco de repetição e tentativa, progresso da fase, estimativas e contagens finais de traduções e
falhas. Os eventos não contêm credenciais do fornecedor, instruções ou
conteúdo dos documentos traduzidos.

Quando `plan_json_path` está definido, o plano utiliza
`co-op.translation.plan.v1`. Regista caminhos resolvidos, padrões de inclusão e exclusão,
idiomas, pares de ficheiro-idioma novos,/desatualizados,/e atuais, estimativas e
se é necessário acesso ao fornecedor. Um plano com várias raízes contém uma `plans`
matriz de registos por raiz.

Traduza várias raízes de conteúdo numa única chamada:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

Escreva as traduções em grupos de saída explícitos:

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

Utilize um marcador de posição por idioma quando cada idioma deve conter um subdiretório aninhado:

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

Se nenhum dos seguintes elementos `markdown`, `notebook`, ou `images` estiver definido, a API traduz todos os tipos suportados: Markdown, cadernos e imagens.

<a id="configure-markdown-recovery-models"></a>

**Configurar modelos de recuperação de Markdown**

Transmita nomes de implementação do primeiro recurso Azure OpenAI configurado para escolher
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

Se a implementação principal falhar duas vezes as verificações do resultado do bloco, o Co-op
Translator utiliza a implementação de recuperação uma vez para esse bloco. Se o tradutor
tiver verificado o início do bloco, envia apenas a parte em falta. O limite
aplica-se a todos os ficheiros e grupos desta execução. Quando são pedidos vários idiomas, o
limite é dividido igualmente, atribuindo-se eventuais chamadas adicionais pela
ordem dos pedidos. Se o número de idiomas exceder o limite, cada idioma
pode utilizar uma chamada enquanto a execução ainda tiver chamadas disponíveis.

Quando a validação da colocação de ligações ou código falha, a repetição traduz os
fragmentos de texto editáveis, volta a montá-los no Markdown original e valida o
resultado. Com encaminhamento explícito de modelos Markdown, a validação mantém
a ordem original dos marcadores protegidos de ligações e código em cada linha e rejeita
código Markdown novo introduzido fora desses marcadores.

### Preservar edições humanas aceites com um fornecedor de estado de tradução

Por predefinição, o Co-op Translator retoma o processamento ao nível do ficheiro. Os ficheiros concluídos com
hashes de origem correspondentes são ignorados e os ficheiros com falhas são novamente tentados na
execução seguinte. Quando uma origem Markdown está desatualizada, o ficheiro traduzido inteiro é regenerado.
Atualmente, não está disponível a persistência do estado de retoma ao nível dos blocos. As integrações alojadas
podem, opcionalmente, transmitir um `TranslationStateProvider` para preservar as edições humanas
nos blocos de origem que não foram alterados.

O fornecedor fornece o último par de origem e destino/aceite e regista cada novo
candidato. A aceitação continua a ser da responsabilidade da integração — por exemplo,
após a integração de um pedido de tradução no repositório:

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

Para ficheiros Markdown com uma base aceite válida, o Co-op Translator alinha
os blocos Markdown de nível superior. Os blocos de origem inalterados reutilizam os blocos
traduzidos atuais, incluindo as edições feitas por pessoas; os blocos de origem alterados ou adicionados são enviados
para tradução; os blocos de origem eliminados são removidos. Se o alinhamento for ambíguo,
a estrutura de destino tiver sido alterada, uma tradução de bloco for inválida ou não estiver
disponível uma base, o Co-op Translator recorre em segurança ao fluxo de tradução
existente para o ficheiro inteiro.

Esta API armazena o estado de tradução de documentos, não uma memória de tradução de frases ou
segmentos entre documentos. Atualmente, aplica-se à tradução de projetos
Markdown. O comportamento para cadernos e imagens não é alterado. Transmitir `update=True`
continua a solicitar a regeneração completa.

Se não for possível traduzir um ou mais ficheiros, `run_translation` gera uma
`PartialTranslationError` após a conclusão do fluxo de trabalho do projeto, em vez de
assinalar a execução como bem-sucedida apesar de faltarem resultados. Os campos `translated`, `failed`,
e `errors` descrevem o resultado parcial. As integrações devem conservar o
estado de tradução aceite anteriormente para os ficheiros com falhas.

## Rever o conteúdo traduzido

`run_review` executa verificações determinísticas da tradução sem credenciais LLM ou Vision.

!!! nota "Beta"
    `run_review` é uma API beta de revisão determinística. Não chama fornecedores de modelos nem escreve ficheiros, mas os esquemas de verificações e problemas podem evoluir.

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

Após uma tradução apenas do README, utilize o mesmo âmbito para a revisão:

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` revê apenas `README.md` em cada raiz de origem configurada,
incluindo diretórios `groups` personalizados e de saída. Os outros documentos e os README aninhados
são excluídos. A ausência de um README de origem gera `ValueError`; as verificações de tradução
com falhas geram `RuntimeError`.

Reveja apenas os ficheiros alterados em relação a uma referência base e apresente o resultado no formato GitHub-flavored:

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

## Exemplos de API prontos a copiar e colar

Traduza conteúdo Markdown sem escrever ficheiros:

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

A tradução Markdown protege blocos de código delimitados, indentados e em linha, URLs HTTP(S) ,
destinos de fragmentos do GitHub, destinos de ligações e imagens Markdown e
`href`/`src` atributos HTML antes de enviar texto ao modelo. Os rótulos visíveis das ligações,
o texto HTML e o texto corrido envolvente continuam a poder ser traduzidos. Coloque os nomes das
variáveis de ambiente, os comandos da shell, os caminhos de ficheiros e os identificadores de programação em blocos
de código, ou forneça instruções explícitas de preservação através de `context` ou
`context_file`.

Traduza e reescreva ligações Markdown:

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

Traduza um repositório a partir de Python:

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

As APIs de tradução de conteúdo destinam-se a integrações que já têm conteúdo em memória, como uma extensão de editor, uma ferramenta MCP, um processador de cadernos ou um pipeline personalizado.

| Função | Entrada | Saída | E/S de ficheiros/E/S | Notas |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | Não | Assíncrona. Traduz apenas conteúdo Markdown. Não reescreve ligações, não escreve metadados nem acrescenta avisos legais. |
| `translate_notebook_content` | JSON de caderno `str` ou `dict` | JSON de caderno `str` | Não | Assíncrona. Traduz células Markdown e preserva as células que não são Markdown. Não reescreve ligações, não escreve metadados nem acrescenta avisos legais. |
| `translate_image_content` | Caminho da imagem | `PIL.Image.Image` | Lê apenas a imagem de origem | Síncrona. Extrai e traduz o texto da imagem e, em seguida, devolve uma imagem renderizada. Não guarda metadados da imagem traduzida. |

`translate_markdown_content` e `translate_notebook_content` opcional `source_path` através das respetivas opções. O caminho é passado como contexto ao tradutor; os chamadores continuam a ser responsáveis por qualquer reescrita do caminho específica do projeto após a tradução.

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

As mesmas opções também podem ser passadas como dicionários:

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## APIs de tradução assistida por agentes

As APIs assistidas por agentes não chamam o fornecedor de LLM configurado a partir do Co-op Translator. Preparam blocos Markdown ou de notebooks para tradução por um agente anfitrião e, em seguida, reconstituem o conteúdo final a partir dos blocos traduzidos.

| Função | Finalidade |
| --- | --- |
| `start_markdown_agent_translation` | Devolve uma tarefa Markdown autónoma com blocos, instruções e estado de reconstrução. |
| `finish_markdown_agent_translation` | Reconstrói Markdown a partir de uma tarefa e dos blocos traduzidos pelo agente anfitrião. |
| `start_notebook_agent_translation` | Devolve uma tarefa de notebook com blocos de células Markdown para tradução pelo agente anfitrião. |
| `finish_notebook_agent_translation` | Reconstrói o JSON do notebook, preservando as células de código, os resultados e os metadados. |

Este fluxo de trabalho destina-se sobretudo a anfitriões MCP. Se precisar de traduzir repositórios em produção com o Co-op Translator a gerir as chamadas ao fornecedor, utilize `translate_markdown_content`, `translate_notebook_content`ou `run_translation`.

## APIs de reescrita de caminhos

As APIs de reescrita de caminhos não efetuam traduções. Atualizam as ligações e os caminhos do frontmatter depois de os chamadores conhecerem o caminho de origem, o caminho de destino traduzido e a estrutura do projeto.

| Função | Âmbito | Notas |
| --- | --- | --- |
| `rewrite_markdown_paths` | Corpo Markdown e frontmatter | Reescreve as ligações Markdown e os campos de caminho do frontmatter suportados para um destino traduzido. |
| `rewrite_notebook_paths` | Células Markdown em JSON de notebook | Aplica a reescrita de caminhos Markdown a cada célula Markdown e deixa inalteradas as células que não são Markdown. |

O argumento `policy` pode ser um dicionário com os seguintes campos:

| Campo | Obrigatório | Finalidade |
| --- | --- | --- |
| `language_code` | Sim | Código do idioma de destino, como `"ko"` ou `"pt-BR"`. |
| `root_dir` | Não | Raiz do projeto de origem. O valor predefinido é `"."`. |
| `translations_dir` | Não | Diretório de saída da tradução de texto. O valor predefinido é `translations` em `root_dir`. |
| `translated_images_dir` | Não | Diretório de saída das imagens traduzidas. O valor predefinido é `translated_images` em `root_dir`. |
| `translation_types` | Não | Tipos de tradução ativados. Por predefinição: Markdown, notebooks e imagens. |
| `lang_subdir` | Não | Subdiretório opcional dentro de cada pasta de idioma. |

## Parâmetros de tradução do projeto

| Parâmetro | Tipo | Predefinição | Finalidade |
| --- | --- | --- | --- |
| `language_codes` | `str` | Obrigatório | Códigos de idioma de destino separados por espaços, como `"ko ja fr"`, ou `"all"`. Os códigos alternativos são normalizados para valores BCP 47 canónicos. |
| `root_dir` | `str` | `"."` | Raiz do projeto para um único destino de tradução. Ignorada quando `root_dirs` ou `groups` são fornecidos. |
| `source` | `str \| Path \| None` | `None` | Alias de `root_dir` para um único destino de tradução. |
| `update` | `bool` | `False` | Elimina e recria as traduções existentes para os idiomas selecionados. |
| `images` | `bool` | `False` | Inclui a tradução de imagens com o [fornecedor configurado](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | Inclui a tradução de Markdown. |
| `notebook` | `bool` | `False` | Inclui a tradução de notebooks Jupyter. |
| `debug` | `bool` | `False` | Ativa o registo de depuração. |
| `save_logs` | `bool` | `False` | Guarda ficheiros de registo de nível DEBUG no diretório `logs/` raiz. |
| `yes` | `bool` | `True` | Confirma automaticamente as instruções para utilização programática e em CI. |
| `add_disclaimer` | `bool` | `False` | Adiciona avisos de tradução automática a Markdown e notebooks traduzidos. |
| `translations_dir` | `str \| None` | `None` | Diretório personalizado para a saída da tradução de texto. Os caminhos relativos são resolvidos relativamente a cada raiz. |
| `output` | `str \| Path \| None` | `None` | Alias de `translations_dir`. |
| `image_dir` | `str \| None` | `None` | Diretório personalizado para a saída das imagens traduzidas. Os caminhos relativos são resolvidos relativamente a cada raiz. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Várias raízes que partilham as mesmas definições de saída. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Pares `(root_dir, translations_dir)` explícitos. Têm precedência sobre `root_dirs`. |
| `repo_url` | `str \| None` | `None` | URL do repositório utilizada ao apresentar as orientações da tabela de idiomas do README. |
| `glossaries` | `Iterable[str] \| None` | `None` | Termos do glossário a preservar durante a tradução. As duplicações e os termos em branco são normalizados. |
| `dry_run` | `bool` | `False` | Estima o volume de tradução e pré-visualiza o comportamento da migração sem escrever ficheiros. |
| `concurrency` | `int` | `1` | Número máximo de ficheiros de texto traduzidos em simultâneo por/idioma, em cada fase. Tem de ser um número inteiro positivo; não altera a simultaneidade da tradução de imagens. |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | Nomes de implementação opcionais do Azure e um limite de execução para a recuperação de blocos Markdown. |
| `include` | `Iterable[str] \| None` | `None` | Inclui os caminhos de origem que correspondam a qualquer um dos padrões globais fornecidos. |
| `exclude` | `Iterable[str] \| None` | `None` | Exclui os caminhos de origem que correspondam a qualquer um dos padrões globais fornecidos. A árvore de saída resolvida é sempre excluída se estiver aninhada na origem. |
| `context` | `str \| None` | `None` | Orientações terminológicas e de estilo aplicadas após as regras de sintaxe obrigatórias. |
| `context_file` | `str \| Path \| None` | `None` | Ficheiro UTF-8 que contém o contexto da tradução. Quando `context` também está definido, o conteúdo do ficheiro é acrescentado depois desse valor. |
| `progress_callback` | `Callable \| None` | `None` | Recebe objetos `co-op.translation.event.v1` . |
| `json_events_path` | `str \| Path \| None` | `None` | Escreve eventos de progresso em formato NDJSON. Desativado durante uma execução de teste. |
| `plan_json_path` | `str \| Path \| None` | `None` | Escreve um plano `co-op.translation.plan.v1` , mesmo durante uma execução de teste. |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | Adaptador opcional de persistência da linha de base aceite e do candidato para atualizações incrementais de Markdown. Se for omitido, mantém-se o comportamento existente de ficheiro completo. |

## Parâmetros de revisão

`run_review` espelha intencionalmente a assinatura de `run_translation` sempre que possível, para que a automatização possa alternar entre fluxos de trabalho de tradução e revisão com o mínimo de ramificações.

| Parâmetro | Tipo | Predefinição | Finalidade |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | Pastas de idiomas de destino a rever. São aceites cadeias separadas por espaços e iteráveis. `"all"` revê todos os idiomas de tradução encontrados. |
| `root_dir` | `str` | `"."` | Raiz do projeto para um único destino de revisão. Ignorada quando `root_dirs` ou `groups` são fornecidos. |
| `markdown` | `bool` | `False` | Inclui ficheiros de origem Markdown e MDX. |
| `notebook` | `bool` | `False` | Inclui ficheiros de origem de notebooks Jupyter. |
| `images` | `bool` | `False` | Reservado para manter a compatibilidade com as opções de tradução. As referências a ligações de imagens são verificadas a partir de Markdown. |
| `translations_dir` | `str \| None` | `None` | Diretório personalizado para a saída da tradução de texto. Os caminhos relativos são resolvidos relativamente a cada raiz. |
| `include` | `Iterable[str] \| None` | `None` | Inclui os caminhos de origem que correspondam a qualquer um dos padrões globais fornecidos. |
| `exclude` | `Iterable[str] \| None` | `None` | Exclui os caminhos de origem que correspondam a qualquer um dos padrões globais fornecidos. A árvore de saída aninhada é excluída automaticamente. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Várias raízes que partilham as mesmas definições de saída. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Pares `(root_dir, translations_dir)` explícitos. Têm precedência sobre `root_dirs`. |
| `changed_from` | `str \| None` | `None` | Referência Git utilizada para limitar a revisão aos ficheiros de origem alterados. |
| `readme_only` | `bool` | `False` | Rever apenas `README.md` em cada raiz de origem. A ausência de um README de origem gera `ValueError`. |
| `output_format` | `str` | `"text"` | Formato de saída da revisão. Os valores suportados são `"text"`, `"github"`, e `"json"`. |
| `fail_on_warnings` | `bool` | `False` | Trata os avisos como falhas, além dos erros. |
| `debug` | `bool` | `False` | Ativa o registo de depuração. |
| `save_logs` | `bool` | `False` | Guarda ficheiros de registo de nível DEBUG no diretório `logs/` raiz. |

Se nenhum de `markdown`, `notebook`, ou `images` estiver definido, a API revê Markdown, notebooks e referências a ligações de imagens, quando aplicável. A revisão não chama um fornecedor de LLM nem requer chaves de API.

A saída da revisão em JSON utiliza `co-op.translation.verification.v1`. Inclui
os ficheiros de origem e os idiomas resolvidos, o estado e a contagem de problemas, valores booleanos relativos à
atualidade da origem, à estrutura Markdown, à completude aparente, aos literais protegidos
e às ligações, seguidos de registos estruturados de problemas. A deteção de blocos em falta,
blocos duplicados e prosa suspeita não traduzida utiliza heurísticas determinísticas.
Estas verificações assinalam possíveis danos ou omissões; não avaliam a
correção linguística nem a qualidade do estilo.

## Requisitos de configuração

As APIs de tradução que utilizam fornecedores exigem a configuração do fornecedor antes da tradução:

- A tradução de Markdown e de notebooks requer um fornecedor de LLM. Configure o Azure OpenAI, o OpenAI ou o Anthropic.
- A tradução de imagens utiliza o [fornecedor de imagens configurado](configuration.md#azure-ai-vision).
- `run_translation` executa verificações ligeiras de conectividade antes do início da tradução do projeto.
- As APIs assistidas por agentes `start_*_agent_translation` e `finish_*_agent_translation` não chamam os fornecedores de LLM do Co-op Translator. A aplicação anfitriã ou o agente MCP traduz os blocos preparados.
- `rewrite_markdown_paths`, `rewrite_notebook_paths`e `run_review` são determinísticas e não requerem credenciais do fornecedor.

Variáveis obrigatórias do Azure OpenAI:

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Variáveis obrigatórias do OpenAI:

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

Variáveis obrigatórias do Anthropic:

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` e `ANTHROPIC_MAX_TOKENS` são opcionais. O Microsoft Agent Framework é o cliente de modelo predefinido para todos os fornecedores a partir do Co-op Translator 0.22.0. Ainda é possível selecionar temporariamente o Semantic Kernel com `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`, mas isso gera um aviso de descontinuação; consulte [a configuração](configuration.md#model-client-backend) para conhecer o plano de remoção faseada.

Por predefinição, as imagens utilizam [GPT-6.1 Terra no Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Para utilizar OCR separado, configure o Document Intelligence Read da seguinte forma.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` é determinístico e não requer configuração de LLM nem do Azure AI Vision.

## Notas sobre o comportamento

- As APIs de tradução de conteúdo mantêm a tradução separada da reescrita dos caminhos do projeto. Chame `rewrite_markdown_paths` ou `rewrite_notebook_paths` explicitamente quando for necessário ajustar as ligações relativas ao projeto no conteúdo traduzido para uma localização de destino.
- As APIs de orquestração de projetos acrescentam comportamento de projeto à tradução de conteúdo, incluindo a descoberta de ficheiros, a escrita, a reescrita de caminhos, os metadados, a limpeza e avisos opcionais.
- `run_translation` apresenta o progresso e os resumos das estimativas através do mesmo relator baseado em Rich utilizado pela CLI. A saída não interativa recorre a texto simples.
- `dry_run=True` calcula estimativas usando atualizações virtuais do README, mas não escreve no README nem nos ficheiros de tradução.
- `groups` são processados sequencialmente. É apresentada uma única estimativa agregada antes do início do trabalho.
- Quando a tradução de imagens é selecionada, a ausência de configuração do Vision gera um erro antes de a tradução começar.
- As pastas de idiomas existentes baseadas em aliases são detetadas e podem ser migradas para nomes canónicos de pastas de idiomas durante a execução.
- `run_review` falha quando há ficheiros traduzidos em falta, metadados de tradução em falta ou desatualizados, frontmatter Markdown malformado/blocos de código e JSON de notebooks traduzidos inválido.
- `run_review` assinala por predefinição como avisos os destinos de ligações locais para Markdown e imagens que estejam em falta.

## Fluxo interno de chamadas

A API delega na mesma implementação central utilizada pela CLI:

Tradução:

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`, ou `translate_image_content` para tradução em memória.
2. `co_op_translator.api.translation.rewrite_markdown_paths` ou `rewrite_notebook_paths` para pós-processamento explícito de caminhos.
3. `co_op_translator.api.translation.run_translation` para orquestração completa do projeto.
4. `co_op_translator.config.Config`, `LLMConfig`, e `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. Mixins de tradução de projetos focados em Markdown, notebooks e imagens.
8. Tradutores de Markdown, notebooks, texto e imagens em `co_op_translator.core`.

Revisão:

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. Verificações determinísticas em `co_op_translator.review.checks`

As seguintes classes são úteis para quem mantém o projeto, mas não são exportadas como API estável ao nível do pacote.

| Classe | Módulo | Responsabilidade |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | Coordena a tradução ao nível do projeto, a gestão de diretórios, a normalização de metadados por idioma e a delegação nos tradutores de Markdown, notebooks e imagens. |
| `TranslationManager` | `co_op_translator.core.project.translation` | Executa o processamento assíncrono de ficheiros para Markdown, notebooks e imagens, a deteção de conteúdo desatualizado e as atualizações dos metadados de tradução. |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | Orquestra a leitura de ficheiros Markdown, a tradução de conteúdo, a reescrita de caminhos, os metadados, os avisos e a escrita. |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | Orquestra a leitura de ficheiros de notebooks, a tradução de células Markdown, a reescrita de caminhos, os metadados, os avisos e a escrita. |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | Orquestra a descoberta de imagens de origem, a tradução de imagens, os caminhos de saída, os metadados e a escrita. |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | Encontra pares de ficheiros Markdown traduzidos, avalia a qualidade da tradução e lê os metadados de confiança para fluxos de trabalho de correção de baixa confiança. |
| `ReviewRunner` | `co_op_translator.review.runner` | Coordena verificações determinísticas de revisão em ficheiros de origem, idiomas de destino e raízes de tradução configuradas. |
| `ReviewTarget` | `co_op_translator.review.targets` | Descreve uma raiz de origem e o diretório de saída da tradução revisto para essa raiz. |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | Deteta pastas de idiomas com aliases legados e prepara planos de migração para pastas com nomes canónicos BCP 47. |
| `Config` | `co_op_translator.config.base_config` | Carrega `.env` ficheiros e verifica se os fornecedores de LLM necessários e os fornecedores de Vision opcionais estão configurados. |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | Deteta automaticamente Azure OpenAI, OpenAI ou Anthropic, valida as variáveis de ambiente necessárias e executa verificações de conectividade dos fornecedores. |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | Deteta o fornecedor de imagens selecionado e executa verificações de conectividade para a tradução de imagens. |