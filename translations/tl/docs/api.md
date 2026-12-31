# Python API

Ini-export ang matatag na pampublikong Python API mula sa `co_op_translator.api`. Kadalasang ginagamit ng mga integrasyon ang isa sa mga workflow na ito:

| Sitwasyon | Gamitin ito kapag | Mga pangunahing API |
| --- | --- | --- |
| Pagsasalin ng mga indibidwal na file o dokumento | Binabasa ng iyong application ang source content, tinatawag ang Co-op Translator para magsalin, at nagpapasya kung saan ise-save ang resulta. | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Paghahanda ng content para isalin ng host agent | Isasalin ng iyong MCP host o modelo ng application ang mga bahagi, habang ang Co-op Translator ang bahala sa paghahati at muling pagsasama-sama ng mga ito. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Pagsasalin ng buong repository | Gusto mong kumilos ang Python API gaya ng CLI at asikasuhin ang pagtuklas, mga output path, metadata, paglilinis, at pagsusulat. | `run_translation` |

Karamihan sa mga lower-level na module sa ilalim ng `core`, `config`, `review`, at `utils` ay mga detalye ng implementasyon na ginagamit ng mga API entry point na ito.

Ginagamit ng mga MCP client ang parehong pampublikong API sa pamamagitan ng [MCP Server](mcp.md). Gamitin ang pahinang ito kapag direktang tumatawag mula sa Python, at ang gabay sa MCP kapag inilalantad ang Co-op Translator sa isang agent o editor. Kung pinag-iisipan mo kung CLI, Python API, o MCP ang gagamitin, magsimula sa [Pagpili ng Workflow](workflows.md).

## Daloy ng API sa Unang Paggamit

Magsimula rito kung tinatawag mo ang Co-op Translator mula sa Python code:

1. Mag-configure ng LLM provider gaya ng inilalarawan sa [Configuration](configuration.md), maliban kung naghahanda ka lang ng mga bahagi ng Markdown o notebook para isalin ng host agent.
2. I/O.
3. Gamitin ang mga content API kapag ang application mo ang nagbabasa at nagsusulat ng mga indibidwal na file.
4. Gamitin ang `run_translation` kapag dapat iproseso ng Co-op Translator ang isang repository gaya ng CLI.
5. Gamitin ang `run_review` pagkatapos ng pagsasalin kung kailangan mo ng mga deterministikong pagsusuri sa automation.

| Layunin | API na uumpisahan |
| --- | --- |
| Pagsasalin ng isang Markdown string o file | `translate_markdown_content` |
| Pagsasalin ng isang notebook payload | `translate_notebook_content` |
| Pagsasalin ng isang larawan | `translate_image_content` |
| Pagpapasalin sa host agent ng mga bahagi ng Markdown o notebook | `start_markdown_agent_translation` o `start_notebook_agent_translation` |
| Muling pagsulat ng mga isinaling link matapos pumili ng output path | `rewrite_markdown_paths` o `rewrite_notebook_paths` |
| Pagsasalin ng buong repository | `run_translation` |
| Pagsusuri sa isinaling output | `run_review` |

## Sitwasyon 1: Pagsasalin ng mga Indibidwal na File o Dokumento

Gamitin ang workflow na ito kapag mayroon ka nang file, editor buffer, notebook payload, MCP request, o input mula sa custom na pipeline. Ang code mo ang namamahala sa file I/O:

1. Basahin ang source content.
2. Tumawag ng content translation API.
3. Opsyonal na tumawag ng path rewriting API kung isusulat ang isinaling content sa isang folder ng pagsasalin ng proyekto.
4. I-save o ibalik ang resulta mula sa iyong application.

Hindi nagsasagawa ng pagtuklas ng proyekto ang mga content translation API, hindi nagsusulat ng metadata, hindi nagdaragdag ng mga disclaimer, at hindi awtomatikong muling nagsusulat ng mga link.

### Markdown File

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

Kung hindi ilalagay ang isinaling Markdown sa layout ng proyekto ng Co-op Translator, laktawan ang `rewrite_markdown_paths` at direktang i-save ang isinaling string.

### Notebook File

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

`translate_notebook_content` nagsasalin ng mga Markdown cell at pinananatili ang mga cell na hindi Markdown. Sa mga Markdown cell lang inilalapat ang muling pagsulat ng path.

### Image File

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

`translate_image_content` binabasa ang source image at nagbabalik ng isang na-render na `PIL.Image.Image`. Hindi ito nagsusulat ng metadata ng isinaling larawan.

## Sitwasyon 2: Pagsasalin ng Buong Repository

Gamitin ang workflow na ito kapag gusto mong kumilos ang Python API gaya ng `translate` CLI. `run_translation` Tinutuklas nito ang mga sinusuportahang file, nagsasalin ng mga piniling uri ng content, muling nagsusulat ng mga path, nagsusulat ng mga output file, nag-a-update ng metadata, at nagsasagawa ng mga gawain sa pagpapanatili ng pagsasalin gaya ng paglilinis.

`run_translation` ang inirerekomendang entry point para sa pag-o-orchestrate ng proyekto. `translate_project` ini-export bilang alias para sa compatibility na may kaparehong gawi.

Isalin sa Korean at Japanese ang mga Markdown file sa kasalukuyang repository:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

Mga notebook lang ang isalin mula sa isang partikular na root ng proyekto:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

Silipin ang dami ng pagsasalin nang hindi nagsusulat ng mga file:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

Gumamit ng tahasang source, output, pagtuklas, at mga setting ng konteksto para sa isang agent run:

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

`source` at `output` ay mga alias para sa `root_dir` at `translations_dir`.
Awtomatikong hindi isinasama ng pinagsasaluhang path resolver ang isang output directory na nakapaloob
sa source. Inilalagay ang context string o UTF-8 context file pagkatapos ng
mga kinakailangang panuntunan sa pagpapanatili ng syntax at bago ang source content.

Magsalin ng mga text file nang sabay-sabay sa bawat yugto ng pagsasalin:

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` dapat positibong integer at ang default nito ay `1`. Nililimitahan nito ang mga aktibong
file/at language job, kabilang ang mga lumang salin at mga wikang README lang ang mayroon.
Nananatili ang dati nitong concurrency para sa mga larawan, at sunud-sunod pa ring pinoproseso ang mga root at grupo.
Pumili ng limitasyong akma sa mga quota ng iyong provider; hindi ito rate limiter para sa bilang ng mga kahilingan kada minuto.
Mananatiling nakatugma ang mga resulta sa input nilang
file/at language pair kahit matapos nang wala sa pagkakasunod-sunod ang mga job.

Magrekord ng mga structured na event ng pag-usad para sa isang integrasyon:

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

Gumagamit ang mga event ng naka-bersyong schema `co-op.translation.event.v1`. Dapat umasa ang mga integrasyon sa mga matatag na field gaya ng
at `type` , hindi sa text na nakikita ng tao sa `stage_key`console o
. Kasama sa bawat event ang `stage_label`, at `schema`, `type`,
`run_id`; kabilang sa mga field na nakadepende sa uri ang file at wika, `timestamp`retry block at pagtatangka, pag-usad ng yugto, mga pagtatantya, at huling bilang ng naisalin at nabigong isalin.
Walang mga credential ng provider, prompt, o nilalaman ng isinaling dokumento sa mga event.
Kapag
nakatakda, ginagamit ng plano ang

. Itinatala nito ang mga nalutas na path, mga pattern ng pagsasama at pagbubukod, mga wika, mga bagong `plan_json_path` lipas na
`co-op.translation.plan.v1`kasalukuyang pares ng file at wika, mga pagtatantya, at
kung kailangan ang access sa provider. Naglalaman ang planong may maraming root ng isang/hanay ng mga rekord para sa bawat root./Magsalin ng maraming content root sa iisang tawag:
Isulat ang mga salin sa mga tahasang output group: `plans`
Gumamit ng placeholder para sa bawat wika kapag dapat may nakapaloob na subdirectory sa bawat wika:

Kung wala sa

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

, o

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

ang nakatakda, isinasalin ng API ang lahat ng sinusuportahang uri: Markdown, mga notebook, at mga larawan.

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

I-configure ang mga modelo para sa pagbawi ng Markdown `markdown`, `notebook`Ipasa ang mga pangalan ng deployment mula sa unang naka-configure na Azure OpenAI resource upang pumili `images` ng pangunahing modelo at modelo para sa pagbawi sa isang Python translation run.

<a id="configure-markdown-recovery-models"></a>

**Kapag dalawang beses nabigo sa mga pagsusuri ng output para sa bahagi ang pangunahing deployment, gagamitin ng Co-op Translator ang deployment para sa pagbawi nang isang beses para sa bahaging iyon. Kung napatunayan na ng translator ang simula ng bahagi, ang nawawalang bahagi lang ang ipapadala nito. Nalalapat ang limitasyon sa lahat ng file at grupo sa run na ito. Kapag maraming wika ang hinihiling, pantay-pantay na paghahatian ang limitasyon, at ilalaan ang anumang sobrang tawag ayon sa pagkakasunod-sunod ng mga kahilingan. Kung mas marami ang wika kaysa sa limitasyon, maaaring gumamit ang bawat wika ng isang tawag habang may natitira pang limitasyon ang run.**

Kapag nabigo ang pagpapatunay sa pagkakalagay ng link o code, isinasalin muli ng retry ang mga nae-edit na text fragment, muling pinagsasama-sama ang mga ito sa orihinal na Markdown, at bineberipika ang resulta. Kapag tahasang itinakda ang pag-route ng modelo para sa Markdown, pinananatili ng pagpapatunay ang orihinal na pagkakasunod-sunod ng mga protektadong link at code marker sa bawat linya at tinatanggihan nito ang bagong Markdown code na idinagdag sa labas ng mga marker na iyon.
Panatilihin ang mga tinanggap na pag-edit ng tao sa pamamagitan ng translation state provider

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

Bilang default, sa antas ng file nagpapatuloy ang Co-op Translator. Nilalaktawan ang mga natapos na file na tumutugma ang source hash, at muling sinusubukan sa susunod na run ang mga nabigong file. Kapag luma na ang source ng Markdown, muling ginagawa ang buong isinaling file.
Kasalukuyang hindi available ang nakaimbak na estado ng pagpapatuloy sa antas ng block. Maaaring opsyonal na magpasa ang mga naka-host na integrasyon ng isang
upang mapanatili ang mga pag-edit ng tao sa mga source block na hindi nagbago.
Ibinibigay ng provider ang huling tinanggap na pares ng source at target at itinatala ang bawat bagong
kandidato. Responsibilidad ng integrasyon ang pagtanggap—halimbawa, pagkatapos ma-merge ang isang translation pull request:
Para sa mga Markdown file na may balidong tinanggap na batayan, itinutugma ng Co-op Translator ang mga top-level na Markdown block. Muling ginagamit ang kasalukuyang mga isinaling block para sa mga source block na hindi nagbago, kasama ang mga pag-edit ng tao; ipinapadala para isalin ang mga binago o idinagdag na source block; inaalis ang mga tinanggal na source block. Kung malabo ang pagtutugma, nagbago ang istruktura ng target, hindi balido ang pagsasalin ng isang block, o walang magagamit na batayan, ligtas na babalik ang Co-op Translator sa dati nitong landas ng pagsasalin sa buong file.
Iniimbak ng API na ito ang estado ng pagsasalin ng dokumento, hindi ang memorya ng pagsasalin ng mga parirala o segment sa iba’t ibang dokumento. Sa kasalukuyan, ginagamit ito para sa pagsasalin ng proyekto sa Markdown. Hindi nagbabago ang gawi para sa notebook at larawan. Ang pagpasa ng

ay humihiling pa rin ng muling pagbuo ng buong file.
Kung hindi maisalin ang isa o higit pang file,
ay naghahagis ng
pagkatapos makumpleto ang workflow ng proyekto sa halip na
mag-ulat na matagumpay ang run kahit may kulang na output. Inilalarawan ng mga field na

### at

ang bahagyang resulta. Dapat panatilihin ng mga integrasyon ang dating tinanggap na estado ng pagsasalin para sa mga nabigong file.
Suriin ang Isinaling Output
nagpapatakbo ng mga deterministikong pagsusuri sa pagsasalin nang hindi nangangailangan ng mga LLM o Vision credential.
tala na "Beta"
ay beta na deterministikong review API. Hindi ito tumatawag sa mga model provider o nagsusulat ng mga file, ngunit maaaring magbago ang mga pagsusuri at schema ng isyu. `TranslationStateProvider` Pagkatapos magsalin ng README lang, gamitin ang parehong saklaw para sa pagsusuri:
nagsusuri lang ng

sa ilalim ng bawat naka-configure na source root,/kabilang ang mga custom na
at output directory. Hindi kasama ang iba pang dokumento at mga nakapaloob na
README. Naghahagis ng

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

kapag walang source README; ang mga nabigong
pagsusuri ng pagsasalin ay naghahagis ng
Suriin lang ang mga file na nabago kumpara sa isang base ref at mag-print ng output na may format ng GitHub:
Mga Halimbawang API na Maaaring Kopyahin at Idikit
Magsalin ng Markdown content nang hindi nagsusulat ng mga file:
Pinoprotektahan ng pagsasalin ng Markdown ang mga naka-fence, naka-indent, at inline na code, mga HTTP
S

URL,
mga GitHub fragment destination, mga destination ng link at larawan sa Markdown, at mga HTML attribute bago ipadala ang text sa modelo. Maaaring isalin ang nakikitang mga label ng link, HTML text, at nakapaligid na prosa. Ilagay sa mga code span ang mga pangalan ng environment variable, shell command, file path, at programming identifier,
o magbigay ng tahasang tagubilin sa pagpapanatili sa pamamagitan ng `update=True`
o

Magsalin at muling magsulat ng mga link sa Markdown: `run_translation` Magsalin ng repository mula sa Python:
`PartialTranslationError` Magsalin ng maraming root:
Panatilihin ang mga termino sa glossary: `translated`, `failed`,
Mga Pampublikong Entry Point `errors` .api.
.api.

## .api.

`run_review` .api.

!!! .api.
    `run_review` .api.

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

.api.

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` .api. `README.md` .api.
.api. `groups` .api.MarkdownTranslationOptions
.api.NotebookTranslationOptions `ValueError`.api.ImageTranslationOptions
.api.TranslationBaseline `RuntimeError`.

.api.TranslationStateProvider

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

## .api.TranslationUpdate

.api.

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

.api.(.api.) Mga Content Translation API
Para sa mga integrasyong mayroon nang content sa memorya, gaya ng extension ng editor, MCP tool, processor ng notebook, o custom na pipeline, inilaan ang mga content translation API.
`href`/`src` Function
Input
Output
File I `context` O
`context_file`.

Mga tala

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

Markdown

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

Markdown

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

Hindi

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

## Asynchronous. Markdown content lang ang isinasalin. Hindi nito muling isinusulat ang mga link, nagsusulat ng metadata, o nagdaragdag ng mga disclaimer.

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

::: co_op_translatorNotebook JSONtranslate_markdown_content

::: co_op_translatorotranslate_notebook_content

::: co_op_translatorNotebook JSONtranslate_image_content

::: co_op_translatorHindistart_markdown_agent_translation

::: co_op_translatorAsynchronous. Isinasalin nito ang mga Markdown cell at pinananatili ang mga cell na hindi Markdown. Hindi nito muling isinusulat ang mga link, nagsusulat ng metadata, o nagdaragdag ng mga disclaimer.finish_markdown_agent_translation

::: co_op_translatorxstart_notebook_agent_translation

::: co_op_translatorxfinish_notebook_agent_translation

::: co_op_translatorxrewrite_markdown_paths

::: co_op_translatorxrewrite_notebook_paths

::: co_op_translatorx

::: co_op_translatorx

::: co_op_translatorx

::: co_op_translatorx

::: co_op_translatorx

::: co_op_translatorx

::: co_op_translatorxrun_translation

::: co_op_translatorxtranslate_project

::: co_op_translatorxrun_review

## x

x

| x | x | x | x/x | x |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | x `str` | x `str` | x | x |
| `translate_notebook_content` | x `str` x `dict` | x `str` | x | x |
| `translate_image_content` | Path ng larawan | `PIL.Image.Image` | Binabasa lamang ang pinagmulang larawan | Synchronous. Kinukuha at isinasalin ang teksto sa larawan, pagkatapos ay nagbabalik ng na-render na larawan. Hindi nito sine-save ang metadata ng isinaling larawan. |

`translate_markdown_content` at `translate_notebook_content` tumatanggap ng opsyonal na `source_path` sa pamamagitan ng kanilang mga opsyon. Ipinapasa ang path bilang konteksto sa tagasalin; mga tumatawag ang responsable sa anumang muling pagsulat ng path na partikular sa proyekto pagkatapos ng pagsasalin.

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

Maaari ring ipasa ang parehong mga opsyon bilang mga diksyunaryo:

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## Mga API para sa Pagsasaling Tinutulungan ng Agent

Hindi tinatawag ng mga API na tinutulungan ng agent ang naka-configure na LLM provider mula sa Co-op Translator. Inihahanda ng mga ito ang mga chunk ng Markdown o notebook para maisalin ng host agent, pagkatapos ay binubuo muli ang huling nilalaman mula sa mga isinaling chunk.

| Tungkulin | Layunin |
| --- | --- |
| `start_markdown_agent_translation` | Nagbabalik ng kumpletong Markdown job na may mga chunk, prompt, at estado ng muling pagbuo. |
| `finish_markdown_agent_translation` | Muling binubuo ang Markdown mula sa isang job at mga chunk na isinalin ng host agent. |
| `start_notebook_agent_translation` | Nagbabalik ng notebook job na may mga chunk ng Markdown cell para maisalin ng host agent. |
| `finish_notebook_agent_translation` | Muling binubuo ang notebook JSON habang pinananatili ang mga code cell, output, at metadata. |

Pangunahing nilayon ang workflow na ito para sa mga MCP host. Kung kailangan mo ng pagsasalin ng production repository na pinamamahalaan ng Co-op Translator ang mga tawag sa provider, gamitin ang `translate_markdown_content`, `translate_notebook_content`, o `run_translation`.

## Mga API para sa Muling Pagsulat ng Path

Walang ginagawang pagsasalin ang mga API para sa muling pagsulat ng path. Ina-update ng mga ito ang mga link at path sa frontmatter kapag alam na ng mga tumatawag ang pinagmulang path, isinaling target path, at layout ng proyekto.

| Tungkulin | Saklaw | Mga Tala |
| --- | --- | --- |
| `rewrite_markdown_paths` | Katawan ng Markdown at frontmatter | Muling isinusulat ang mga link sa Markdown at mga sinusuportahang field ng path sa frontmatter para sa isinaling target. |
| `rewrite_notebook_paths` | Mga Markdown cell sa notebook JSON | Inilalapat ang muling pagsulat ng path ng Markdown sa bawat Markdown cell at hindi binabago ang mga cell na hindi Markdown. |

Ang `policy` argumento ay maaaring isang diksyunaryong may mga sumusunod na field:

| Field | Kinakailangan | Layunin |
| --- | --- | --- |
| `language_code` | Oo | Code ng target na wika, gaya ng `"ko"` o `"pt-BR"`. |
| `root_dir` | Hindi | Ugat ng pinagmulang proyekto. Naka-default sa `"."`. |
| `translations_dir` | Hindi | Direktoryo ng output para sa pagsasalin ng teksto. Naka-default sa `translations` sa ilalim ng `root_dir`. |
| `translated_images_dir` | Hindi | Direktoryo ng output para sa mga isinaling larawan. Naka-default sa `translated_images` sa ilalim ng `root_dir`. |
| `translation_types` | Hindi | Mga uri ng pagsasaling pinagana. Naka-default sa Markdown, mga notebook, at mga larawan. |
| `lang_subdir` | Hindi | Opsyonal na subdirectory sa loob ng bawat folder ng wika. |

## Mga Parameter ng Pagsasalin ng Proyekto

| Parameter | Uri | Default | Layunin |
| --- | --- | --- | --- |
| `language_codes` | `str` | Kinakailangan | Mga code ng target na wika na pinaghihiwalay ng mga space, gaya ng `"ko ja fr"`, o `"all"`Nino-normalize ang mga alias code sa mga canonical na BCP 47 value. |
| `root_dir` | `str` | `"."` | Ugat ng proyekto para sa iisang target ng pagsasalin. Hindi ito pinapansin kapag ibinigay ang `root_dirs` o `groups` . |
| `source` | `str \| Path \| None` | `None` | Alias para sa `root_dir` para sa iisang target ng pagsasalin. |
| `update` | `bool` | `False` | Tinatanggal at muling ginagawa ang mga kasalukuyang salin para sa mga piniling wika. |
| `images` | `bool` | `False` | Isama ang pagsasalin ng larawan gamit ang [naka-configure na provider ng larawan](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | Isama ang pagsasalin ng Markdown. |
| `notebook` | `bool` | `False` | Isama ang pagsasalin ng Jupyter notebook. |
| `debug` | `bool` | `False` | Paganahin ang pag-log para sa pag-debug. |
| `save_logs` | `bool` | `False` | Sine-save ang mga log file na nasa antas na DEBUG sa ilalim ng direktoryong ugat `logs/` . |
| `yes` | `bool` | `True` | Awtomatikong kinukumpirma ang mga prompt para sa programatikong paggamit at CI. |
| `add_disclaimer` | `bool` | `False` | Nagdaragdag ng mga disclaimer sa machine translation sa isinaling Markdown at mga notebook. |
| `translations_dir` | `str \| None` | `None` | Pasadyang direktoryo ng output para sa pagsasalin ng teksto. Nireresolba ang mga relatibong path kaugnay ng bawat ugat. |
| `output` | `str \| Path \| None` | `None` | Alias para sa `translations_dir`. |
| `image_dir` | `str \| None` | `None` | Pasadyang direktoryo ng output para sa mga isinaling larawan. Nireresolba ang mga relatibong path kaugnay ng bawat ugat. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Maramihang ugat na gumagamit ng magkakaparehong setting ng output. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Tahasang `(root_dir, translations_dir)` mga pares. Mas pinapairal kaysa sa `root_dirs`. |
| `repo_url` | `str \| None` | `None` | URL ng repository na ginagamit kapag nirere-render ang gabay para sa talahanayan ng mga wika sa README. |
| `glossaries` | `Iterable[str] \| None` | `None` | Mga termino sa glossary na pananatilihin habang nagsasalin. Nino-normalize ang mga duplicate at blangkong termino. |
| `dry_run` | `bool` | `False` | Tinatantiya ang dami ng pagsasalin at sinusuri ang gawi ng paglilipat nang hindi nagsusulat ng mga file. |
| `concurrency` | `int` | `1` | Pinakamaraming sabay-sabay na text file/pagsasalin ng wika sa bawat yugto. Dapat positibong integer; hindi nito binabago ang concurrency ng larawan. |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | Opsyonal na mga pangalan ng deployment ng Azure at badyet para sa buong pagtakbo para sa pagbawi ng mga chunk ng Markdown. |
| `include` | `Iterable[str] \| None` | `None` | Isama ang mga source path na tumutugma sa alinman sa mga ibinigay na glob. |
| `exclude` | `Iterable[str] \| None` | `None` | Ibukod ang mga source path na tumutugma sa alinman sa mga ibinigay na glob. Palaging ibinubukod ang nalutas na output tree kapag nasa loob ito ng source. |
| `context` | `str \| None` | `None` | Gabay sa terminolohiya at estilo na inilalapat pagkatapos ng mga ipinag-uutos na tuntunin sa syntax. |
| `context_file` | `str \| Path \| None` | `None` | UTF-8 na file na naglalaman ng konteksto para sa pagsasalin. Kapag itinakda rin ang `context` , idinadagdag ang nilalaman ng file pagkatapos nito. |
| `progress_callback` | `Callable \| None` | `None` | Tumatanggap ng `co-op.translation.event.v1` mga object. |
| `json_events_path` | `str \| Path \| None` | `None` | Nagsusulat ng mga event ng pag-usad bilang NDJSON. Naka-disable habang dry run. |
| `plan_json_path` | `str \| Path \| None` | `None` | Nagsusulat ng `co-op.translation.plan.v1` plan, pati na habang dry run. |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | Opsyonal na adapter para sa pagpapatuloy ng accepted baseline at candidate para sa mga incremental na update ng Markdown. Kapag hindi ito ibinigay, mananatili ang kasalukuyang gawi na buong file ang pinoproseso. |

## Mga Parameter ng Pagsusuri

`run_review` sadyang ginagaya ang `run_translation` signature kung saan posible upang makapagpalipat-lipat ang automation sa pagitan ng mga workflow ng pagsasalin at pagsusuri nang kaunti lamang ang kailangang sangayin.

| Parameter | Uri | Default | Layunin |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | Mga folder ng target na wika na susuriin. Tinatanggap ang mga string na pinaghihiwalay ng mga space at mga iterable. `"all"` sinusuri ang bawat natuklasang wika ng pagsasalin. |
| `root_dir` | `str` | `"."` | Ugat ng proyekto para sa iisang target ng pagsusuri. Hindi ito pinapansin kapag ibinigay ang `root_dirs` o `groups` . |
| `markdown` | `bool` | `False` | Isama ang mga source file na Markdown at MDX. |
| `notebook` | `bool` | `False` | Isama ang mga source file ng Jupyter notebook. |
| `images` | `bool` | `False` | Nakalaan para tumugma sa mga opsyon sa pagsasalin. Sinusuri ang mga reference ng link sa mga larawan mula sa Markdown. |
| `translations_dir` | `str \| None` | `None` | Pasadyang direktoryo ng output para sa pagsasalin ng teksto. Nireresolba ang mga relatibong path kaugnay ng bawat ugat. |
| `include` | `Iterable[str] \| None` | `None` | Isama ang mga source path na tumutugma sa alinman sa mga ibinigay na glob. |
| `exclude` | `Iterable[str] \| None` | `None` | Ibukod ang mga source path na tumutugma sa alinman sa mga ibinigay na glob. Awtomatikong ibinubukod ang nested na output tree. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Maramihang ugat na gumagamit ng magkakaparehong setting ng output. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Tahasang `(root_dir, translations_dir)` mga pares. Mas pinapairal kaysa sa `root_dirs`. |
| `changed_from` | `str \| None` | `None` | Git ref na ginagamit upang limitahan ang pagsusuri sa mga binagong source file. |
| `readme_only` | `bool` | `False` | Suriin lamang ang `README.md` sa ilalim ng bawat source root. Nagdudulot ng error ang nawawalang source README `ValueError`. |
| `output_format` | `str` | `"text"` | Format ng output ng pagsusuri. Ang mga sinusuportahang value ay `"text"`, `"github"`at `"json"`. |
| `fail_on_warnings` | `bool` | `False` | Ituring na mga failure ang mga babala, bukod pa sa mga error. |
| `debug` | `bool` | `False` | Paganahin ang pag-log para sa pag-debug. |
| `save_logs` | `bool` | `False` | Sine-save ang mga log file na nasa antas na DEBUG sa ilalim ng direktoryong ugat `logs/` . |

Kung wala sa `markdown`, `notebook`, o `images` ang itinakda, susuriin ng API ang Markdown, mga notebook, at mga reference ng link sa larawan kung naaangkop. Hindi tumatawag ng LLM provider ang pagsusuri at hindi nito kailangan ng mga API key.

Gumagamit ang output ng JSON na pagsusuri ng `co-op.translation.verification.v1`. Iniuulat nito ang
mga nalutas na source file at wika, mga bilang ng status at isyu, mga boolean para sa pagiging napapanahon ng
source, estruktura ng Markdown, tila pagiging kumpleto, mga protektadong
literal, at mga link, na sinusundan ng mga nakaayos na talaan ng isyu. Gumagamit ng mga deterministikong heuristic ang pagtukoy sa nawawalang bloke,
dobleng bloke, at kahina-hinalang prosa na hindi naisalin. Itinatampok ng mga pagsusuring ito ang posibleng pinsala o pagkukulang; hindi sinusukat ng mga ito ang
kawastuang pangwika o kalidad ng estilo.
Hindi sinusukat ng mga ito ang kawastuang pangwika o kalidad ng estilo.

## Mga Kinakailangan sa Configuration

Kailangan ng mga API na gumagamit ng provider na ma-configure ang provider bago magsalin:

- Kailangan ng Markdown at notebook translation ng LLM provider. I-configure ang Azure OpenAI, OpenAI, o Anthropic.
- Gumagamit ang pagsasalin ng larawan ng [naka-configure na provider ng larawan](configuration.md#azure-ai-vision).
- `run_translation` nagsasagawa ng magagaang pagsusuri ng konektibidad bago magsimula ang pagsasalin ng proyekto.
- Ang mga API na tinutulungan ng agent `start_*_agent_translation` at `finish_*_agent_translation` ay hindi tumatawag sa mga LLM provider ng Co-op Translator. Ang host application o MCP agent ang nagsasalin ng mga inihandang chunk.
- `rewrite_markdown_paths`, `rewrite_notebook_paths`, at `run_review` ay deterministiko at hindi nangangailangan ng mga kredensyal ng provider.

Mga kinakailangang variable ng Azure OpenAI:

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Mga kinakailangang variable ng OpenAI:

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

Mga kinakailangang variable ng Anthropic:

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` at `ANTHROPIC_MAX_TOKENS` ay opsyonal. Ang Microsoft Agent Framework ang default na model client para sa lahat ng provider simula sa Co-op Translator 0.22.0. Maaari pa ring pansamantalang piliin ang Semantic Kernel gamit ang `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`, ngunit maglalabas ito ng babala tungkol sa paghinto ng suporta; tingnan ang [configuration](configuration.md#model-client-backend) para sa planong unti-unting pag-aalis.

Naka-default ang mga larawan sa [GPT-6.1 Terra sa Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Para gumamit ng hiwalay na OCR sa halip, i-configure ang Document Intelligence Read gaya ng sumusunod.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` ay deterministiko at hindi nangangailangan ng configuration para sa LLM o Azure AI Vision.

## Mga Tala sa Gawi

- Pinananatiling hiwalay ng mga API sa pagsasalin ng nilalaman ang pagsasalin mula sa muling pagsulat ng mga path ng proyekto. Tahasang tawagin ang `rewrite_markdown_paths` o `rewrite_notebook_paths` kapag kailangang iakma sa target na lokasyon ang mga link na relatibo sa proyekto sa isinaling nilalaman.
- Nagdaragdag ang mga API sa orkestrasyon ng proyekto ng gawi ng proyekto sa pagsasalin ng nilalaman, kabilang ang pagtuklas ng mga file, pagsusulat, muling pagsulat ng mga path, metadata, paglilinis, at mga opsyonal na disclaimer.
- `run_translation` nagpi-print ng mga buod ng progreso at pagtatantya sa pamamagitan ng parehong reporter na gumagamit ng Rich gaya ng ginagamit ng CLI. Para sa output na hindi interaktibo, gumagamit ito ng payak na teksto.
- `dry_run=True` kinakalkula ang mga pagtatantya gamit ang mga virtual na pag-update sa README, ngunit hindi nito isinusulat ang README o ang mga file ng pagsasalin.
- `groups` pinoproseso nang sunod-sunod. Nagpi-print ng pinagsama-samang pagtatantya bago magsimula ang gawain.
- Kapag pinili ang pagsasalin ng larawan, nagdudulot ng error ang nawawalang configuration ng Vision bago magsimula ang pagsasalin.
- Nakikita ang mga kasalukuyang folder ng wika na gumagamit ng alias at maaari itong ilipat sa mga kanonikong pangalan ng folder ng wika bilang bahagi ng pagtakbo.
- `run_review` nabibigo kapag may nawawalang isinaling file, nawawala o luma na ang metadata ng pagsasalin, mali ang pagkakabuo ng Markdown frontmatter/mga code fence, o hindi wasto ang isinaling JSON ng notebook.
- `run_review` nag-uulat bilang mga babala bilang default ng mga nawawalang lokal na target ng link sa Markdown at larawan.

## Panloob na Landas ng Pagtawag

Ipinapasa ng API ang gawain sa parehong pangunahing implementasyong ginagamit ng CLI:

Pagsasalin:

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`, o `translate_image_content` para sa pagsasalin sa memorya.
2. `co_op_translator.api.translation.rewrite_markdown_paths` o `rewrite_notebook_paths` para sa tahasang post-processing ng path.
3. `co_op_translator.api.translation.run_translation` para sa buong orkestrasyon ng proyekto.
4. `co_op_translator.config.Config`, `LLMConfig`, at `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. Mga nakatuong mixin para sa pagsasalin ng proyekto ng Markdown, mga notebook, at mga larawan.
8. Mga tagasalin ng Markdown, notebook, teksto, at larawan sa ilalim ng `co_op_translator.core`.

Pagsusuri:

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. Mga deterministikong pagsusuri sa ilalim ng `co_op_translator.review.checks`

Kapaki-pakinabang ang mga sumusunod na klase para sa mga tagapagpanatili, ngunit hindi iniluluwas ang mga ito bilang matatag na API sa antas ng package.

| Klase | Module | Responsibilidad |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | Nag-uugnay sa pagsasalin sa antas ng proyekto, pamamahala ng direktoryo, pag-normalize ng metadata para sa bawat wika, at pagpapasa ng gawain sa mga tagasalin ng Markdown, notebook, at larawan. |
| `TranslationManager` | `co_op_translator.core.project.translation` | Nagsasagawa ng async na pagproseso ng file para sa Markdown, mga notebook, mga larawan, pagtukoy sa luma na, at mga pag-update sa metadata ng pagsasalin. |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | Nag-oorkestra sa pagbasa ng mga Markdown file, pagsasalin ng nilalaman, muling pagsulat ng mga path, metadata, mga disclaimer, at pagsusulat. |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | Nag-oorkestra sa pagbasa ng mga file ng notebook, pagsasalin ng mga Markdown cell, muling pagsulat ng mga path, metadata, mga disclaimer, at pagsusulat. |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | Nag-oorkestra sa pagtuklas ng mga source na larawan, pagsasalin ng larawan, mga output path, metadata, at pagsusulat. |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | Naghahanap ng mga pares ng isinaling Markdown, sinusuri ang kalidad ng pagsasalin, at nagbabasa ng metadata ng kumpiyansa para sa mga daloy ng trabaho sa pag-aayos na mababa ang kumpiyansa. |
| `ReviewRunner` | `co_op_translator.review.runner` | Nag-uugnay sa mga deterministikong pagsusuri sa iba't ibang source file, target na wika, at naka-configure na root ng pagsasalin. |
| `ReviewTarget` | `co_op_translator.review.targets` | Naglalarawan ng source root at direktoryo ng output ng pagsasalin na sinusuri para sa root na iyon. |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | Nakakakita ng mga legacy na folder ng wika na gumagamit ng alias at naghahanda ng mga plano para sa paglipat sa mga kanonikong folder na sumusunod sa BCP 47. |
| `Config` | `co_op_translator.config.base_config` | Naglo-load ng `.env` mga file at sinusuri kung naka-configure ang mga kinakailangang provider ng LLM at mga opsyonal na provider ng Vision. |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | Awtomatikong nakakatukoy ng Azure OpenAI, OpenAI, o Anthropic, nagpapatunay ng mga kinakailangang environment variable, at nagsasagawa ng mga pagsusuri sa konektibidad ng provider. |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | Nakakatukoy sa napiling provider ng larawan at nagsasagawa ng mga pagsusuri sa konektibidad para sa pagsasalin ng larawan. |