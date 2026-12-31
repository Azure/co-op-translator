# API របស់ Python

API សាធារណៈដែលមានស្ថិរភាពរបស់ Python ត្រូវបាននាំចេញពី `co_op_translator.api`។ ការរួមបញ្ចូលភាគច្រើនប្រើលំហូរការងារមួយក្នុងចំណោមលំហូរទាំងនេះ៖

| ស្ថានការណ៍ | ប្រើវានៅពេល | API សំខាន់ៗ |
| --- | --- | --- |
| បកប្រែឯកសារ ឬឯកសារប្រភេទផ្សេងៗនីមួយៗ | កម្មវិធីរបស់អ្នកអានខ្លឹមសារប្រភព ហៅ Co-op Translator ដើម្បីបកប្រែ ហើយសម្រេចថាត្រូវរក្សាទុកលទ្ធផលនៅទីណា។ | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| រៀបចំខ្លឹមសារសម្រាប់ការបកប្រែដោយ host-agent | MCP host ឬម៉ូដែលកម្មវិធីរបស់អ្នកនឹងបកប្រែជាកំណាត់ៗ ខណៈ Co-op Translator គ្រប់គ្រងការបែងចែកជាកំណាត់ និងការផ្គុំត្រឡប់វិញ។ | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| បកប្រែឃ្លាំងកូដទាំងមូល | អ្នកចង់ឱ្យ API របស់ Python ដំណើរការដូច CLI និងគ្រប់គ្រងការស្វែងរក ផ្លូវលទ្ធផល ទិន្នន័យមេតា ការសម្អាត និងការសរសេរឯកសារ។ | `run_translation` |

ម៉ូឌុលកម្រិតទាបភាគច្រើននៅក្រោម `core`, `config`, `review`និង `utils` គឺជាព័ត៌មានលម្អិតនៃការអនុវត្តដែលចំណុចចូល API ទាំងនេះប្រើ។

កម្មវិធី MCP ប្រើ API សាធារណៈដូចគ្នាតាមរយៈ [ម៉ាស៊ីនមេ MCP](mcp.md)។ ប្រើទំព័រនេះនៅពេលហៅ Python ដោយផ្ទាល់ ហើយប្រើមគ្គុទ្ទេសក៍ MCP នៅពេលបង្ហាញ Co-op Translator ឱ្យភ្នាក់ងារ ឬកម្មវិធីកែសម្រួលប្រើ។ ប្រសិនបើអ្នកកំពុងសម្រេចថាត្រូវប្រើ CLI, API របស់ Python ឬ MCP សូមចាប់ផ្ដើមពី [ជ្រើសរើសលំហូរការងាររបស់អ្នក](workflows.md).

## លំហូរ API សម្រាប់អ្នកប្រើលើកដំបូង

ចាប់ផ្ដើមនៅទីនេះ ប្រសិនបើអ្នកហៅ Co-op Translator ពីកូដ Python៖

1. កំណត់រចនាសម្ព័ន្ធអ្នកផ្ដល់ LLM ដូចបានពិពណ៌នានៅក្នុង [ការកំណត់រចនាសម្ព័ន្ធ](configuration.md)លុះត្រាតែអ្នកគ្រាន់តែរៀបចំកំណាត់ Markdown ឬ notebook សម្រាប់ការបកប្រែដោយ host-agent ប៉ុណ្ណោះ។
2. សម្រេចថាតើកម្មវិធីរបស់អ្នកជាអ្នកគ្រប់គ្រងការបញ្ចូល//បញ្ចេញឯកសារ។
3. ប្រើ API ខ្លឹមសារ នៅពេលកម្មវិធីរបស់អ្នកអាន និងសរសេរឯកសារនីមួយៗ។
4. ប្រើ `run_translation` នៅពេល Co-op Translator គួរដំណើរការឃ្លាំងកូដដូច CLI។
5. ប្រើ `run_review` បន្ទាប់ពីការបកប្រែ ប្រសិនបើអ្នកត្រូវការការត្រួតពិនិត្យដែលអាចធ្វើឡើងវិញបានក្នុងស្វ័យប្រវត្តិកម្ម។

| គោលដៅ | API ដែលត្រូវចាប់ផ្ដើមប្រើ |
| --- | --- |
| បកប្រែអត្ថបទ Markdown ឬឯកសារមួយ | `translate_markdown_content` |
| បកប្រែទិន្នន័យ notebook មួយ | `translate_notebook_content` |
| បកប្រែរូបភាពមួយ | `translate_image_content` |
| ឱ្យ host agent បកប្រែកំណាត់ Markdown ឬ notebook | `start_markdown_agent_translation` ឬ `start_notebook_agent_translation` |
| សរសេរតំណដែលបានបកប្រែឡើងវិញ បន្ទាប់ពីជ្រើសរើសផ្លូវលទ្ធផល | `rewrite_markdown_paths` ឬ `rewrite_notebook_paths` |
| បកប្រែឃ្លាំងកូដទាំងមូល | `run_translation` |
| ពិនិត្យលទ្ធផលដែលបានបកប្រែ | `run_review` |

## ស្ថានការណ៍ 1៖ បកប្រែឯកសារ ឬឯកសារប្រភេទផ្សេងៗនីមួយៗ

ប្រើលំហូរការងារនេះ នៅពេលអ្នកមានឯកសារ បណ្ដោះអាសន្នផ្ទុកក្នុងកម្មវិធីកែសម្រួល ទិន្នន័យ notebook សំណើ MCP ឬទិន្នន័យបញ្ចូលពីបំពង់ដំណើរការផ្ទាល់ខ្លួនរួចហើយ។ កូដរបស់អ្នកជាអ្នកគ្រប់គ្រងការបញ្ចូល//បញ្ចេញឯកសារ៖

1. អានខ្លឹមសារប្រភព។
2. ហៅ API បកប្រែខ្លឹមសារ។
3. ជាជម្រើស ហៅ API សរសេរផ្លូវឡើងវិញ ប្រសិនបើខ្លឹមសារដែលបានបកប្រែនឹងត្រូវសរសេរទៅក្នុងថតបកប្រែរបស់គម្រោង។
4. រក្សាទុក ឬបញ្ជូនលទ្ធផលត្រឡប់ពីកម្មវិធីរបស់អ្នក។

API បកប្រែខ្លឹមសារមិនស្វែងរកគម្រោង មិនសរសេរទិន្នន័យមេតា មិនបន្ថែមសេចក្ដីបដិសេធ និងមិនសរសេរតំណឡើងវិញដោយស្វ័យប្រវត្តិទេ។

### ឯកសារ Markdown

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

ប្រសិនបើ Markdown ដែលបានបកប្រែមិនត្រូវបានរក្សាទុកក្នុងរចនាសម្ព័ន្ធគម្រោង Co-op Translator សូមរំលង `rewrite_markdown_paths` ហើយរក្សាទុកអត្ថបទដែលបានបកប្រែដោយផ្ទាល់។

### ឯកសារ Notebook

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

`translate_notebook_content` បកប្រែក្រឡា Markdown និងរក្សាក្រឡាដែលមិនមែនជា Markdown។ ការសរសេរផ្លូវឡើងវិញអនុវត្តតែលើក្រឡា Markdown ប៉ុណ្ណោះ។

### ឯកសាររូបភាព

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

`translate_image_content` អានរូបភាពប្រភព ហើយបញ្ជូនរូបភាពដែលបានបង្ហាញ `PIL.Image.Image`ត្រឡប់មកវិញ។ វាមិនសរសេរទិន្នន័យមេតារូបភាពដែលបានបកប្រែទេ។

## ស្ថានការណ៍ 2៖ បកប្រែឃ្លាំងកូដទាំងមូល

ប្រើលំហូរការងារនេះ នៅពេលអ្នកចង់ឱ្យ API របស់ Python ដំណើរការដូច `translate` CLI។ `run_translation` ស្វែងរកឯកសារដែលគាំទ្រ បកប្រែប្រភេទខ្លឹមសារដែលបានជ្រើសរើស សរសេរផ្លូវឡើងវិញ សរសេរឯកសារលទ្ធផល ធ្វើបច្ចុប្បន្នភាពទិន្នន័យមេតា និងអនុវត្តកិច្ចការថែទាំការបកប្រែ ដូចជាការសម្អាត។

`run_translation` គឺជាចំណុចចូលដែលណែនាំសម្រាប់ការរៀបចំលំហូរការងារគម្រោង។ `translate_project` ត្រូវបាននាំចេញជាឈ្មោះក្លែងក្លាយសម្រាប់ភាពឆបគ្នា ដែលមានឥរិយាបថដូចគ្នា។

បកប្រែឯកសារ Markdown ក្នុងឃ្លាំងបច្ចុប្បន្នទៅជាភាសាកូរ៉េ និងជប៉ុន៖

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

បកប្រែតែ notebook ពីឫសគម្រោងជាក់លាក់មួយ៖

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

មើលជាមុនអំពីបរិមាណការបកប្រែ ដោយមិនសរសេរឯកសារ៖

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

ប្រើការកំណត់ប្រភព លទ្ធផល ការស្វែងរក និងបរិបទជាក់លាក់សម្រាប់ការដំណើរការដោយ agent៖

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

`source` និង `output` គឺជាឈ្មោះក្លែងក្លាយសម្រាប់ `root_dir` និង `translations_dir`.
កម្មវិធីកំណត់ផ្លូវរួមនឹងដកថតលទ្ធផលដែលស្ថិតនៅ
ក្នុងប្រភពចេញដោយស្វ័យប្រវត្តិ។ អត្ថបទបរិបទ ឬឯកសារបរិបទ UTF-8 ត្រូវបានបញ្ចូលបន្ទាប់ពី
ច្បាប់រក្សាទម្រង់វាក្យសម្ព័ន្ធជាកាតព្វកិច្ច និងមុនខ្លឹមសារប្រភព។

បកប្រែឯកសារអត្ថបទស្របគ្នាក្នុងដំណាក់កាលបកប្រែនីមួយៗ៖

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` ត្រូវតែជាចំនួនគត់វិជ្ជមាន ហើយលំនាំដើមគឺ `1`។ វាកំណត់ចំនួនអតិបរមានៃ
ការងារ/ឯកសារ-ភាសា រួមទាំងការបកប្រែហួសសម័យ និងភាសាដែលមានតែ README។
រូបភាពនៅតែប្រើកម្រិតស្របគ្នាដែលមានស្រាប់ ហើយឫស និងក្រុមនៅតែដំណើរការ
តាមលំដាប់។ ជ្រើសរើសកម្រិតដែលសមនឹងកូតារបស់អ្នកផ្ដល់សេវា។ នេះមិនមែនជា
កម្មវិធីកំណត់អត្រាសំណើក្នុងមួយនាទីទេ។ លទ្ធផលនៅតែភ្ជាប់នឹងគូ
ឯកសារ/ភាសាបញ្ចូលរបស់វា ទោះបីការងារបញ្ចប់មិនតាមលំដាប់ក៏ដោយ។

កត់ត្រាព្រឹត្តិការណ៍វឌ្ឍនភាពដែលមានរចនាសម្ព័ន្ធ សម្រាប់ការរួមបញ្ចូល៖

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

ព្រឹត្តិការណ៍ប្រើស្គីម៉ាដែលមានកំណែ `co-op.translation.event.v1`។ ការរួមបញ្ចូលគួរតែ
ពឹងផ្អែកលើវាលដែលមានស្ថិរភាព ដូចជា `type` និង `stage_key`មិនមែនលើអត្ថបទ
កុងសូល ឬ `stage_label`ដែលបង្ហាញសម្រាប់អ្នកប្រើទេ។ រាល់ព្រឹត្តិការណ៍មាន `schema`, `type`,
`run_id`ហើយ `timestamp`; វាលជាក់លាក់តាមប្រភេទរួមមានឯកសារ និងភាសា
ប្លុកសាកល្បងឡើងវិញ និងចំនួនដងសាកល្បង វឌ្ឍនភាពដំណាក់កាល ការប៉ាន់ប្រមាណ និងចំនួនចុងក្រោយនៃការបកប្រែជោគជ័យ និងបរាជ័យ។
ព្រឹត្តិការណ៍មិនមានព័ត៌មានសម្ងាត់របស់អ្នកផ្ដល់សេវា សំណើបញ្ចូល ឬ
ខ្លឹមសារឯកសារដែលបានបកប្រែទេ។

នៅពេល `plan_json_path` ត្រូវបានកំណត់ គម្រោងប្រើ
`co-op.translation.plan.v1`។ វាកត់ត្រាផ្លូវដែលបានដោះស្រាយ លំនាំរួមបញ្ចូល និងដកចេញ
ភាសា ឯកសារថ្មី/ហួសសម័យ/គូឯកសារ-ភាសាបច្ចុប្បន្ន ការប៉ាន់ប្រមាណ និង
ថាតើត្រូវការចូលប្រើអ្នកផ្ដល់សេវាឬអត់។ គម្រោងដែលមានឫសច្រើនរួមមានអារេ `plans`
នៃកំណត់ត្រាតាមឫសនីមួយៗ។

បកប្រែឫសខ្លឹមសារច្រើនក្នុងការហៅតែមួយ៖

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

សរសេរការបកប្រែទៅក្នុងក្រុមលទ្ធផលជាក់លាក់៖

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

ប្រើអក្សរជំនួសតាមភាសា នៅពេលថតរងត្រូវដាក់ក្នុងថតនីមួយៗ៖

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

ប្រសិនបើមិនកំណត់ `markdown`, `notebook`ឬ `images` ទេ API នឹងបកប្រែប្រភេទទាំងអស់ដែលគាំទ្រ៖ Markdown, notebook និងរូបភាព។

<a id="configure-markdown-recovery-models"></a>

**កំណត់រចនាសម្ព័ន្ធម៉ូដែលសង្គ្រោះ Markdown**

បញ្ជូនឈ្មោះ deployment ពីធនធាន Azure OpenAI ដែលបានកំណត់រចនាសម្ព័ន្ធដំបូង ដើម្បីជ្រើសរើស
ម៉ូដែលចម្បង និងម៉ូដែលសង្គ្រោះសម្រាប់ដំណើរការបកប្រែ Python។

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

នៅពេល deployment ចម្បងបរាជ័យក្នុងការត្រួតពិនិត្យលទ្ធផលកំណាត់ពីរដង Co-op
Translator នឹងប្រើ deployment សង្គ្រោះម្ដងសម្រាប់កំណាត់នោះ។ ប្រសិនបើអ្នកបកប្រែ
បានផ្ទៀងផ្ទាត់ដើមកំណាត់រួច វានឹងបញ្ជូនតែផ្នែកដែលខ្វះប៉ុណ្ណោះ។ ថវិកា
អនុវត្តចំពោះឯកសារ និងក្រុមទាំងអស់ក្នុងដំណើរការនេះ។ នៅពេលស្នើភាសាច្រើន
ថវិកាត្រូវបានបែងចែកស្មើៗគ្នា ដោយហៅបន្ថែមណាមួយតាមលំដាប់
សំណើ។ ប្រសិនបើចំនួនភាសាលើសថវិកា ភាសានីមួយៗ
អាចប្រើការហៅមួយ ខណៈពេលនៅមានថវិកាសម្រាប់ដំណើរការ។

នៅពេលការផ្ទៀងផ្ទាត់ទីតាំងតំណ ឬកូដបរាជ័យ ការសាកល្បងម្ដងទៀតនឹងបកប្រែ
បំណែកអត្ថបទដែលអាចកែបាន ផ្គុំវាឡើងវិញក្នុង Markdown ដើម ហើយផ្ទៀងផ្ទាត់
លទ្ធផល។ ជាមួយការកំណត់ផ្លូវម៉ូដែល Markdown ជាក់លាក់ ការផ្ទៀងផ្ទាត់រក្សា
លំដាប់ដើមនៃសញ្ញាសម្គាល់តំណ និងកូដដែលត្រូវការពារនៅលើបន្ទាត់នីមួយៗ ហើយបដិសេធកូដ Markdown ថ្មី
ដែលត្រូវបានបញ្ចូលនៅក្រៅសញ្ញាសម្គាល់ទាំងនោះ។

### រក្សាការកែសម្រួលដែលមនុស្សបានទទួលយក ដោយប្រើអ្នកផ្ដល់ស្ថានភាពការបកប្រែ

តាមលំនាំដើម Co-op Translator បន្តដំណើរការតាមកម្រិតឯកសារ។ ឯកសារដែលបានបញ្ចប់ និង
មាន hash ប្រភពដូចគ្នានឹងត្រូវរំលង ហើយឯកសារដែលបរាជ័យនឹងត្រូវសាកល្បងម្ដងទៀតនៅក្នុងដំណើរការបន្ទាប់។
នៅពេលប្រភព Markdown ហួសសម័យ ឯកសារបកប្រែទាំងមូលនឹងត្រូវបង្កើតឡើងវិញ។
បច្ចុប្បន្នមិនមានការបន្តស្ថានភាពដែលរក្សាទុកតាមកម្រិតប្លុកទេ។ ការរួមបញ្ចូលដែលបង្ហោះលើម៉ាស៊ីនមេអាចជាជម្រើសបញ្ជូន
ដើម្បី `TranslationStateProvider` រក្សាការកែសម្រួលដោយមនុស្ស
នៅក្នុងប្លុកប្រភពដែលមិនបានផ្លាស់ប្ដូរ។

អ្នកផ្ដល់ផ្ដល់គូប្រភព-/គោលដៅដែលបានទទួលយកចុងក្រោយ និងកត់ត្រា
បេក្ខភាពថ្មីនីមួយៗ។ ការទទួលយកនៅតែជាការទទួលខុសត្រូវរបស់ការរួមបញ្ចូល—ឧទាហរណ៍
បន្ទាប់ពី pull request សម្រាប់ការបកប្រែត្រូវបានបញ្ចូល៖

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

សម្រាប់ឯកសារ Markdown ដែលមានមូលដ្ឋានទទួលយកត្រឹមត្រូវ Co-op Translator តម្រឹម
ប្លុក Markdown កម្រិតកំពូល។ ប្លុកប្រភពដែលមិនបានផ្លាស់ប្ដូរនឹងប្រើប្លុក
បកប្រែបច្ចុប្បន្នឡើងវិញ រួមទាំងការកែសម្រួលដោយមនុស្ស។ ប្លុកប្រភពដែលបានផ្លាស់ប្ដូរ ឬបន្ថែមនឹងត្រូវបញ្ជូន
ទៅបកប្រែ។ ប្លុកប្រភពដែលបានលុបនឹងត្រូវដកចេញ។ ប្រសិនបើការតម្រឹមមិនច្បាស់លាស់
រចនាសម្ព័ន្ធគោលដៅបានផ្លាស់ប្ដូរ ការបកប្រែប្លុកមិនត្រឹមត្រូវ ឬគ្មានមូលដ្ឋាន
ទេ Co-op Translator នឹងត្រឡប់ទៅប្រើវិធីបកប្រែឯកសារទាំងមូលដែលមានស្រាប់
ដោយសុវត្ថិភាព។

API នេះរក្សាទុកស្ថានភាពបកប្រែឯកសារ មិនមែនអង្គចងចាំបកប្រែឃ្លា ឬ
ផ្នែកដែលឆ្លងកាត់ឯកសារច្រើនទេ។ បច្ចុប្បន្នវាអនុវត្តចំពោះការបកប្រែគម្រោង
Markdown ប៉ុណ្ណោះ។ ឥរិយាបថ notebook និងរូបភាពមិនផ្លាស់ប្ដូរទេ។ ការបញ្ជូន `update=True`
នៅតែស្នើឱ្យបង្កើតឡើងវិញទាំងស្រុង។

ប្រសិនបើឯកសារមួយ ឬច្រើនមិនអាចបកប្រែបាន `run_translation` នឹងបង្កើតកំហុស
`PartialTranslationError` បន្ទាប់ពីលំហូរការងារគម្រោងបញ្ចប់ ជំនួសឱ្យ
រាយការណ៍ថាដំណើរការជោគជ័យ ទោះបីខ្វះលទ្ធផលក៏ដោយ។ វាល `translated`, `failed`,
និង `errors` ពណ៌នាលទ្ធផលមួយផ្នែក។ ការរួមបញ្ចូលគួររក្សា
ស្ថានភាពការបកប្រែដែលបានទទួលយកពីមុនសម្រាប់ឯកសារដែលបរាជ័យ។

## ពិនិត្យលទ្ធផលដែលបានបកប្រែ

`run_review` ដំណើរការការត្រួតពិនិត្យការបកប្រែដែលកំណត់ច្បាស់លាស់ ដោយមិនប្រើព័ត៌មានសម្ងាត់ LLM ឬ Vision។

!!! កំណត់ចំណាំ «បេតា»
    `run_review` គឺជា API ពិនិត្យដែលកំណត់ច្បាស់លាស់ក្នុងដំណាក់កាលបេតា។ វាមិនហៅអ្នកផ្ដល់ម៉ូដែល ឬសរសេរឯកសារទេ ប៉ុន្តែស្គីម៉ានៃការត្រួតពិនិត្យ និងបញ្ហាអាចវិវត្ត។

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

បន្ទាប់ពីបកប្រែតែ README សូមប្រើវិសាលភាពដូចគ្នាសម្រាប់ការពិនិត្យ៖

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` ពិនិត្យតែ `README.md` នៅក្រោមឫសប្រភពដែលបានកំណត់នីមួយៗប៉ុណ្ណោះ
រួមទាំង `groups` ផ្ទាល់ខ្លួន និងថតលទ្ធផល។ ឯកសារផ្សេងៗ និង
README ដែលនៅក្នុងថតរងត្រូវបានដកចេញ។ ប្រសិនបើគ្មាន README ប្រភព នឹងបង្កើត `ValueError`; ការត្រួតពិនិត្យការបកប្រែដែលបរាជ័យនឹងបង្កើត
។ `RuntimeError`.

ពិនិត្យតែឯកសារដែលបានផ្លាស់ប្ដូរធៀបនឹង base ref ហើយបង្ហាញលទ្ធផលតាមទម្រង់ GitHub៖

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

## ឧទាហរណ៍ API សម្រាប់ចម្លង-បិទភ្ជាប់

បកប្រែខ្លឹមសារ Markdown ដោយមិនសរសេរឯកសារ៖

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

ការបកប្រែ Markdown ការពារកូដដែលព័ទ្ធជុំវិញ កូដដែលចូលបន្ទាត់ និងកូដក្នុងបន្ទាត់, HTTP(S) URL,
គោលដៅ fragment របស់ GitHub គោលដៅតំណ និងរូបភាព Markdown និង
`href`/`src` គុណលក្ខណៈ HTML មុនពេលបញ្ជូនអត្ថបទទៅម៉ូដែល។ ស្លាកតំណដែលមើលឃើញ
អត្ថបទ HTML និងអត្ថបទជុំវិញនៅតែអាចបកប្រែបាន។ ដាក់ឈ្មោះអថេរ
បរិស្ថាន ពាក្យបញ្ជា shell ផ្លូវឯកសារ និងកំណត់សម្គាល់កម្មវិធីក្នុង
ចន្លោះកូដ ឬផ្ដល់ការណែនាំច្បាស់លាស់អំពីអ្វីដែលត្រូវរក្សាទុកតាមរយៈ `context` ឬ
`context_file`.

បកប្រែ និងសរសេរតំណ Markdown ឡើងវិញ៖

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

បកប្រែឃ្លាំងកូដពី Python៖

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

បកប្រែឫសច្រើន៖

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

រក្សាពាក្យក្នុងសទ្ទានុក្រម៖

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

## ចំណុចចូលសាធារណៈ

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

## API បកប្រែខ្លឹមសារ

API បកប្រែខ្លឹមសារត្រូវបានបង្កើតឡើងសម្រាប់ការរួមបញ្ចូលដែលមានខ្លឹមសារក្នុងអង្គចងចាំរួចហើយ ដូចជា ផ្នែកបន្ថែមកម្មវិធីកែសម្រួល ឧបករណ៍ MCP កម្មវិធីដំណើរការ notebook ឬបំពង់ដំណើរការផ្ទាល់ខ្លួន។

| មុខងារ | ធាតុបញ្ចូល | លទ្ធផល | ការបញ្ចូល//បញ្ចេញឯកសារ | កំណត់ចំណាំ |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | ទេ | អសមកាល។ បកប្រែតែខ្លឹមសារ Markdown ប៉ុណ្ណោះ។ វាមិនសរសេរតំណឡើងវិញ សរសេរទិន្នន័យមេតា ឬបន្ថែមសេចក្ដីបដិសេធទេ។ |
| `translate_notebook_content` | JSON របស់ Notebook `str` ឬ `dict` | JSON របស់ Notebook `str` | ទេ | អសមកាល។ បកប្រែក្រឡា Markdown និងរក្សាក្រឡាដែលមិនមែនជា Markdown។ វាមិនសរសេរតំណឡើងវិញ សរសេរទិន្នន័យមេតា ឬបន្ថែមសេចក្ដីបដិសេធទេ។ |
| `translate_image_content` | ផ្លូវរូបភាព | `PIL.Image.Image` | អានតែរូបភាពប្រភព | ដំណើរការសមកាលកម្ម។ ស្រង់ និងបកប្រែអត្ថបទក្នុងរូបភាព រួចត្រឡប់រូបភាពដែលបានបង្ហាញ។ វាមិនរក្សាទុកទិន្នន័យមេតារបស់រូបភាពដែលបានបកប្រែទេ។ |

`translate_markdown_content` និង `translate_notebook_content` ទទួលយក `source_path` ជាជម្រើស តាមរយៈជម្រើសរបស់ពួកវា។ ផ្លូវត្រូវបានបញ្ជូនជាបរិបទទៅអ្នកបកប្រែ។ អ្នកហៅត្រូវទទួលខុសត្រូវចំពោះការកែសម្រួលផ្លូវជាក់លាក់តាមគម្រោង បន្ទាប់ពីការបកប្រែ។

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

ជម្រើសដូចគ្នានេះក៏អាចបញ្ជូនជាវចនានុក្រមបានដែរ៖

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## API បកប្រែដោយមានជំនួយពីភ្នាក់ងារ

API ដែលមានជំនួយពីភ្នាក់ងារ មិនហៅអ្នកផ្តល់សេវា LLM ដែលបានកំណត់រចនាសម្ព័ន្ធពី Co-op Translator ទេ។ ពួកវារៀបចំផ្នែក Markdown ឬ notebook សម្រាប់ឱ្យភ្នាក់ងារម្ចាស់ផ្ទះបកប្រែ រួចបង្កើតមាតិកាចុងក្រោយឡើងវិញពីផ្នែកដែលបានបកប្រែ។

| មុខងារ | គោលបំណង |
| --- | --- |
| `start_markdown_agent_translation` | ត្រឡប់ការងារ Markdown ដែលមានទាំងស្រុងដោយខ្លួនឯង ជាមួយនឹងផ្នែក សំណើ និងស្ថានភាពសម្រាប់បង្កើតឡើងវិញ។ |
| `finish_markdown_agent_translation` | បង្កើត Markdown ឡើងវិញពីការងារ និងផ្នែកដែលភ្នាក់ងារម្ចាស់ផ្ទះបានបកប្រែ។ |
| `start_notebook_agent_translation` | ត្រឡប់ការងារ notebook ដែលមានផ្នែកក្រឡា Markdown សម្រាប់ការបកប្រែដោយភ្នាក់ងារម្ចាស់ផ្ទះ។ |
| `finish_notebook_agent_translation` | បង្កើត JSON របស់ notebook ឡើងវិញ ដោយរក្សាក្រឡាកូដ លទ្ធផល និងទិន្នន័យមេតា។ |

លំហូរការងារនេះមានគោលបំណងសំខាន់សម្រាប់ MCP hosts។ ប្រសិនបើអ្នកត្រូវការបកប្រែឃ្លាំងកូដក្នុងបរិយាកាសផលិតកម្ម ដោយឱ្យ Co-op Translator គ្រប់គ្រងការហៅអ្នកផ្តល់សេវា សូមប្រើ `translate_markdown_content`, `translate_notebook_content`ឬ `run_translation`.

## API កែសម្រួលផ្លូវ

API កែសម្រួលផ្លូវមិនធ្វើការបកប្រែទេ។ ពួកវាធ្វើបច្ចុប្បន្នភាពតំណ និងផ្លូវ frontmatter បន្ទាប់ពីអ្នកហៅដឹងផ្លូវប្រភព ផ្លូវគោលដៅដែលបានបកប្រែ និងប្លង់គម្រោង។

| មុខងារ | វិសាលភាព | កំណត់សម្គាល់ |
| --- | --- | --- |
| `rewrite_markdown_paths` | តួអត្ថបទ Markdown និង frontmatter | កែសម្រួលតំណ Markdown និងវាលផ្លូវ frontmatter ដែលគាំទ្រ សម្រាប់គោលដៅដែលបានបកប្រែ។ |
| `rewrite_notebook_paths` | ក្រឡា Markdown ក្នុង JSON របស់ notebook | អនុវត្តការកែសម្រួលផ្លូវ Markdown ទៅកាន់ក្រឡា Markdown នីមួយៗ ហើយទុកក្រឡាដែលមិនមែនជា Markdown ឱ្យនៅដដែល។ |

អាគុយម៉ង់ `policy` អាចជាវចនានុក្រមដែលមានវាលដូចខាងក្រោម៖

| វាល | ត្រូវការ | គោលបំណង |
| --- | --- | --- |
| `language_code` | បាទ/ចាស | កូដភាសាគោលដៅ ដូចជា `"ko"` ឬ `"pt-BR"`. |
| `root_dir` | ទេ | ឫសគម្រោងប្រភព។ លំនាំដើមគឺ `"."`. |
| `translations_dir` | ទេ | ថតលទ្ធផលបកប្រែអត្ថបទ។ លំនាំដើមគឺ `translations` នៅក្រោម `root_dir`. |
| `translated_images_dir` | ទេ | ថតលទ្ធផលរូបភាពដែលបានបកប្រែ។ លំនាំដើមគឺ `translated_images` នៅក្រោម `root_dir`. |
| `translation_types` | ទេ | ប្រភេទការបកប្រែដែលបានបើក។ លំនាំដើមរួមមាន Markdown, notebooks និងរូបភាព។ |
| `lang_subdir` | ទេ | ថតរងជាជម្រើសក្នុងថតភាសានីមួយៗ។ |

## ប៉ារ៉ាម៉ែត្របកប្រែគម្រោង

| ប៉ារ៉ាម៉ែត្រ | ប្រភេទ | លំនាំដើម | គោលបំណង |
| --- | --- | --- | --- |
| `language_codes` | `str` | ត្រូវការ | កូដភាសាគោលដៅដែលបំបែកដោយដកឃ្លា ដូចជា `"ko ja fr"`ឬ `"all"`កូដ alias ត្រូវបានធ្វើឱ្យមានទម្រង់ BCP 47 ស្តង់ដារ។ |
| `root_dir` | `str` | `"."` | ឫសគម្រោងសម្រាប់គោលដៅបកប្រែតែមួយ។ មិនអើពើ ប្រសិនបើបានផ្តល់ `root_dirs` ឬ `groups` ។ |
| `source` | `str \| Path \| None` | `None` | Alias សម្រាប់ `root_dir` សម្រាប់គោលដៅបកប្រែតែមួយ។ |
| `update` | `bool` | `False` | លុប និងបង្កើតការបកប្រែដែលមានស្រាប់ឡើងវិញ សម្រាប់ភាសាដែលបានជ្រើស។ |
| `images` | `bool` | `False` | រួមបញ្ចូលការបកប្រែរូបភាពជាមួយ [អ្នកផ្តល់សេវាដែលបានកំណត់រចនាសម្ព័ន្ធ](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | រួមបញ្ចូលការបកប្រែ Markdown។ |
| `notebook` | `bool` | `False` | រួមបញ្ចូលការបកប្រែ Jupyter notebook។ |
| `debug` | `bool` | `False` | បើកការកត់ត្រាបំបាត់កំហុស។ |
| `save_logs` | `bool` | `False` | រក្សាទុកឯកសារកំណត់ហេតុកម្រិត DEBUG នៅក្នុងថត `logs/` នៅថតឫស។ |
| `yes` | `bool` | `True` | បញ្ជាក់សំណួរដោយស្វ័យប្រវត្តិសម្រាប់ការប្រើប្រាស់តាមកម្មវិធី និង CI។ |
| `add_disclaimer` | `bool` | `False` | បន្ថែមសេចក្តីបដិសេធការបកប្រែដោយម៉ាស៊ីនទៅក្នុង Markdown និង notebooks ដែលបានបកប្រែ។ |
| `translations_dir` | `str \| None` | `None` | ថតលទ្ធផលបកប្រែអត្ថបទផ្ទាល់ខ្លួន។ ផ្លូវទាក់ទងត្រូវបានដោះស្រាយដោយយោងទៅតាមឫសនីមួយៗ។ |
| `output` | `str \| Path \| None` | `None` | Alias សម្រាប់ `translations_dir`. |
| `image_dir` | `str \| None` | `None` | ថតលទ្ធផលរូបភាពដែលបានបកប្រែផ្ទាល់ខ្លួន។ ផ្លូវទាក់ទងត្រូវបានដោះស្រាយដោយយោងទៅតាមឫសនីមួយៗ។ |
| `root_dirs` | `Iterable[str] \| None` | `None` | ឫសច្រើនដែលប្រើការកំណត់លទ្ធផលដូចគ្នា។ |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | គូ `(root_dir, translations_dir)` ដែលបានបញ្ជាក់ច្បាស់។ មានអាទិភាពជាង `root_dirs`. |
| `repo_url` | `str \| None` | `None` | URL ឃ្លាំងកូដដែលប្រើនៅពេលបង្ហាញការណែនាំអំពីតារាងភាសា README។ |
| `glossaries` | `Iterable[str] \| None` | `None` | ពាក្យក្នុងសទ្ទានុក្រមដែលត្រូវរក្សាទុកពេលបកប្រែ។ ពាក្យស្ទួន និងពាក្យទទេត្រូវបានកែសម្រួលឱ្យមានស្តង់ដារ។ |
| `dry_run` | `bool` | `False` | ប៉ាន់ស្មានទំហំនៃការបកប្រែ និងមើលជាមុនពីឥរិយាបថផ្ទេរ ដោយមិនសរសេរឯកសារ។ |
| `concurrency` | `int` | `1` | ចំនួនឯកសារអត្ថបទអតិបរមាដែលដំណើរការក្នុងពេលតែមួយ សម្រាប់ការបកប្រែភាសា/ក្នុងដំណាក់កាលនីមួយៗ។ ត្រូវតែជាចំនួនគត់វិជ្ជមាន ហើយមិនផ្លាស់ប្តូរកម្រិតដំណើរការរូបភាពក្នុងពេលតែមួយទេ។ |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | ឈ្មោះ Azure deployment ជាជម្រើស និងថវិកាកម្រិតដំណើរការសម្រាប់ការសង្គ្រោះផ្នែក Markdown។ |
| `include` | `Iterable[str] \| None` | `None` | រួមបញ្ចូលផ្លូវប្រភពដែលត្រូវនឹង glob ណាមួយដែលបានផ្តល់។ |
| `exclude` | `Iterable[str] \| None` | `None` | ដកផ្លូវប្រភពដែលត្រូវនឹង glob ណាមួយដែលបានផ្តល់ចេញ។ មែកធាងលទ្ធផលដែលបានដោះស្រាយតែងតែត្រូវបានដកចេញ ប្រសិនបើវាស្ថិតនៅក្នុងថតប្រភព។ |
| `context` | `str \| None` | `None` | ការណែនាំអំពីពាក្យសព្ទ និងរចនាប័ទ្មដែលត្រូវអនុវត្តបន្ទាប់ពីច្បាប់វាក្យសម្ព័ន្ធចាំបាច់។ |
| `context_file` | `str \| Path \| None` | `None` | ឯកសារ UTF-8 ដែលមានបរិបទសម្រាប់ការបកប្រែ។ នៅពេល `context` ក៏ត្រូវបានកំណត់ផងដែរ ខ្លឹមសារឯកសារនឹងត្រូវបន្ថែមបន្ទាប់ពីវា។ |
| `progress_callback` | `Callable \| None` | `None` | ទទួល `co-op.translation.event.v1` objects។ |
| `json_events_path` | `str \| Path \| None` | `None` | សរសេរព្រឹត្តិការណ៍វឌ្ឍនភាពជា NDJSON។ បិទនៅពេលដំណើរការសាកល្បង។ |
| `plan_json_path` | `str \| Path \| None` | `None` | សរសេរ `co-op.translation.plan.v1` plan រួមទាំងពេលដំណើរការសាកល្បង។ |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | អាដាប់ទ័ររក្សាទុក baseline ដែលបានទទួលយក និងបេក្ខភាព ជាជម្រើស សម្រាប់ការធ្វើបច្ចុប្បន្នភាព Markdown ជាបន្តបន្ទាប់។ ប្រសិនបើមិនបញ្ចូលវា នឹងរក្សាឥរិយាបថឯកសារពេញលេញដែលមានស្រាប់។ |

## ប៉ារ៉ាម៉ែត្រពិនិត្យឡើងវិញ

`run_review` ត្រូវបានរៀបចំឱ្យស្រដៀងដោយចេតនាទៅនឹង `run_translation` signature តាមដែលអាចធ្វើទៅបាន ដើម្បីឱ្យស្វ័យប្រវត្តិកម្មអាចប្តូររវាងលំហូរការងារបកប្រែ និងពិនិត្យឡើងវិញ ដោយមានការបែងចែកលក្ខខណ្ឌតិចតួចបំផុត។

| ប៉ារ៉ាម៉ែត្រ | ប្រភេទ | លំនាំដើម | គោលបំណង |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | ថតភាសាគោលដៅដែលត្រូវពិនិត្យ។ អាចប្រើខ្សែអក្សរដែលបំបែកដោយដកឃ្លា និង iterable។ `"all"` ពិនិត្យភាសាបកប្រែទាំងអស់ដែលបានរកឃើញ។ |
| `root_dir` | `str` | `"."` | ឫសគម្រោងសម្រាប់គោលដៅពិនិត្យតែមួយ។ មិនអើពើ ប្រសិនបើបានផ្តល់ `root_dirs` ឬ `groups` ។ |
| `markdown` | `bool` | `False` | រួមបញ្ចូលឯកសារប្រភព Markdown និង MDX។ |
| `notebook` | `bool` | `False` | រួមបញ្ចូលឯកសារប្រភព Jupyter notebook។ |
| `images` | `bool` | `False` | បម្រុងទុកសម្រាប់ភាពស្របគ្នានឹងជម្រើសបកប្រែ។ ឯកសារយោងតំណទៅកាន់រូបភាពត្រូវបានពិនិត្យពី Markdown។ |
| `translations_dir` | `str \| None` | `None` | ថតលទ្ធផលបកប្រែអត្ថបទផ្ទាល់ខ្លួន។ ផ្លូវទាក់ទងត្រូវបានដោះស្រាយដោយយោងទៅតាមឫសនីមួយៗ។ |
| `include` | `Iterable[str] \| None` | `None` | រួមបញ្ចូលផ្លូវប្រភពដែលត្រូវនឹង glob ណាមួយដែលបានផ្តល់។ |
| `exclude` | `Iterable[str] \| None` | `None` | ដកផ្លូវប្រភពដែលត្រូវនឹង glob ណាមួយដែលបានផ្តល់ចេញ។ មែកធាងលទ្ធផលដែលស្ថិតនៅខាងក្នុងនឹងត្រូវបានដកចេញដោយស្វ័យប្រវត្តិ។ |
| `root_dirs` | `Iterable[str] \| None` | `None` | ឫសច្រើនដែលប្រើការកំណត់លទ្ធផលដូចគ្នា។ |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | គូ `(root_dir, translations_dir)` ដែលបានបញ្ជាក់ច្បាស់។ មានអាទិភាពជាង `root_dirs`. |
| `changed_from` | `str \| None` | `None` | Git ref ដែលប្រើដើម្បីកំណត់ការពិនិត្យត្រឹមឯកសារប្រភពដែលបានផ្លាស់ប្តូរ។ |
| `readme_only` | `bool` | `False` | ពិនិត្យតែ `README.md` នៅក្រោមឫសប្រភពនីមួយៗ។ ប្រសិនបើ README ប្រភពបាត់ នឹងបង្កឱ្យមាន `ValueError`. |
| `output_format` | `str` | `"text"` | ទម្រង់លទ្ធផលពិនិត្យ។ តម្លៃដែលគាំទ្ររួមមាន `"text"`, `"github"`និង `"json"`. |
| `fail_on_warnings` | `bool` | `False` | ចាត់ទុកការព្រមានជាកំហុសបរាជ័យ បន្ថែមពីលើកំហុសធម្មតា។ |
| `debug` | `bool` | `False` | បើកការកត់ត្រាបំបាត់កំហុស។ |
| `save_logs` | `bool` | `False` | រក្សាទុកឯកសារកំណត់ហេតុកម្រិត DEBUG នៅក្នុងថត `logs/` នៅថតឫស។ |

ប្រសិនបើមិនបានកំណត់ណាមួយក្នុងចំណោម `markdown`, `notebook`ឬ `images` ទេ API នឹងពិនិត្យ Markdown, notebooks និងឯកសារយោងតំណរូបភាពនៅកន្លែងដែលអាចអនុវត្តបាន។ ការពិនិត្យមិនហៅអ្នកផ្តល់សេវា LLM ហើយមិនត្រូវការសោ API ទេ។

លទ្ធផលពិនិត្យជា JSON ប្រើ `co-op.translation.verification.v1`។ វារាយការណ៍
ឯកសារប្រភព និងភាសាដែលបានដោះស្រាយ ចំនួនស្ថានភាព និងបញ្ហា តម្លៃប៊ូលីនសម្រាប់
ភាពថ្មីៗរបស់ប្រភព រចនាសម្ព័ន្ធ Markdown ភាពពេញលេញដែលមើលឃើញ ការការពារ
អត្ថបទតាមព្យញ្ជនៈ និងតំណ ហើយបន្ទាប់មកកត់ត្រាបញ្ហាតាមរចនាសម្ព័ន្ធ។ ការរកឃើញប្លុកដែលបាត់
ប្លុកស្ទួន និងអត្ថបទរៀបរាប់ដែលគួរឱ្យសង្ស័យថាមិនបានបកប្រែ ប្រើវិធីសាស្ត្រសាកល្បងដែលអាចកំណត់លទ្ធផលបាន។
ការត្រួតពិនិត្យទាំងនេះសម្គាល់ការខូចខាត ឬការខកខានដែលទំនងជាមាន ប៉ុន្តែមិនវាស់វែង
ភាពត្រឹមត្រូវផ្នែកភាសា ឬគុណភាពរចនាប័ទ្មទេ។

## តម្រូវការកំណត់រចនាសម្ព័ន្ធ

API បកប្រែដែលប្រើអ្នកផ្តល់សេវាត្រូវការការកំណត់រចនាសម្ព័ន្ធអ្នកផ្តល់សេវាមុនពេលបកប្រែ៖

- ការបកប្រែ Markdown និង notebook ត្រូវការអ្នកផ្តល់សេវា LLM។ កំណត់រចនាសម្ព័ន្ធ Azure OpenAI, OpenAI ឬ Anthropic។
- ការបកប្រែរូបភាពប្រើ [អ្នកផ្តល់សេវារូបភាពដែលបានកំណត់រចនាសម្ព័ន្ធ](configuration.md#azure-ai-vision).
- `run_translation` ដំណើរការត្រួតពិនិត្យការតភ្ជាប់កម្រិតស្រាល មុនពេលចាប់ផ្តើមបកប្រែគម្រោង។
- ការជួយដោយភ្នាក់ងារ `start_*_agent_translation` និង `finish_*_agent_translation` API មិនហៅអ្នកផ្តល់សេវា LLM របស់ Co-op Translator ទេ។ កម្មវិធីម្ចាស់ផ្ទះ ឬភ្នាក់ងារ MCP ជាអ្នកបកប្រែផ្នែកដែលបានរៀបចំ។
- `rewrite_markdown_paths`, `rewrite_notebook_paths`និង `run_review` មានលទ្ធផលកំណត់ច្បាស់ ហើយមិនត្រូវការព័ត៌មានសម្គាល់អ្នកផ្តល់សេវាទេ។

អថេរ Azure OpenAI ដែលត្រូវការ៖

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

អថេរ OpenAI ដែលត្រូវការ៖

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

អថេរ Anthropic ដែលត្រូវការ៖

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` និង `ANTHROPIC_MAX_TOKENS` ជាជម្រើស។ Microsoft Agent Framework គឺជាកម្មវិធីម៉ូដែលលំនាំដើមសម្រាប់អ្នកផ្តល់សេវាទាំងអស់ ចាប់ពី Co-op Translator 0.22.0 តទៅ។ អាចជ្រើសរើស Semantic Kernel ជាបណ្តោះអាសន្នបាន ដោយប្រើ `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`ប៉ុន្តែការធ្វើដូច្នេះនឹងបង្កើតការព្រមានអំពីការលែងប្រើ។ សូមមើល [ការកំណត់រចនាសម្ព័ន្ធ](configuration.md#model-client-backend) សម្រាប់ផែនការដកចេញតាមដំណាក់កាល។

តាមលំនាំដើម រូបភាពប្រើ [GPT-6.1 Terra លើ Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai)។ ដើម្បីប្រើ OCR ដាច់ដោយឡែកជំនួសវិញ សូមកំណត់រចនាសម្ព័ន្ធ Document Intelligence Read ដូចខាងក្រោម។

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` មានលទ្ធផលកំណត់ច្បាស់លាស់ ហើយមិនត្រូវការកំណត់រចនាសម្ព័ន្ធ LLM ឬ Azure AI Vision ទេ។

## កំណត់ចំណាំអំពីឥរិយាបថ

- API បកប្រែខ្លឹមសាររក្សាការបកប្រែឱ្យដាច់ដោយឡែកពីការកែសម្រួលផ្លូវក្នុងគម្រោង។ សូមហៅ `rewrite_markdown_paths` ឬ `rewrite_notebook_paths` ដោយផ្ទាល់ នៅពេលខ្លឹមសារដែលបានបកប្រែត្រូវការកែតំណភ្ជាប់ដែលទាក់ទងនឹងគម្រោងឱ្យសមនឹងទីតាំងគោលដៅ។
- API រៀបចំដំណើរការគម្រោងបន្ថែមឥរិយាបថគម្រោងជុំវិញការបកប្រែខ្លឹមសារ រួមមានការស្វែងរកឯកសារ ការសរសេរឯកសារ ការកែសម្រួលផ្លូវ ទិន្នន័យមេតា ការសម្អាត និងការបញ្ចូលសេចក្តីបដិសេធជាជម្រើស។
- `run_translation` បង្ហាញវឌ្ឍនភាព និងសេចក្តីសង្ខេបនៃការប៉ាន់ប្រមាណតាមរយៈកម្មវិធីរាយការណ៍ដែលប្រើ Rich ដូចគ្នានឹង CLI។ លទ្ធផលដែលមិនមែនជាអន្តរកម្មនឹងប្រើអត្ថបទធម្មតាជំនួស។
- `dry_run=True` គណនាការប៉ាន់ប្រមាណដោយប្រើការធ្វើបច្ចុប្បន្នភាព README និម្មិត ប៉ុន្តែមិនសរសេរ README ឬឯកសារបកប្រែទេ។
- `groups` ត្រូវបានដំណើរការតាមលំដាប់លំដោយ។ សេចក្តីសង្ខេបនៃការប៉ាន់ប្រមាណសរុបតែមួយត្រូវបានបង្ហាញមុនពេលចាប់ផ្តើមការងារ។
- នៅពេលជ្រើសរើសការបកប្រែរូបភាព ការខ្វះការកំណត់រចនាសម្ព័ន្ធ Vision នឹងបង្កឱ្យមានកំហុស មុនពេលចាប់ផ្តើមការបកប្រែ។
- ថតភាសាដែលប្រើឈ្មោះក្លែងក្លាយដែលមានស្រាប់ត្រូវបានរកឃើញ ហើយអាចត្រូវបានបម្លែងទៅជាឈ្មោះថតភាសាស្តង់ដារក្នុងអំឡុងពេលដំណើរការ។
- `run_review` បរាជ័យនៅពេលបាត់ឯកសារដែលបានបកប្រែ បាត់ទិន្នន័យមេតានៃការបកប្រែ ឬទិន្នន័យមេតានោះហួសសុពលភាព ព្រមទាំងមាន frontmatter របស់ Markdown មិនត្រឹមត្រូវ/code fence និង JSON របស់ notebook ដែលបានបកប្រែមិនត្រឹមត្រូវ។
- `run_review` រាយការណ៍អំពីគោលដៅតំណភ្ជាប់ Markdown និងរូបភាពក្នុងមូលដ្ឋានដែលបាត់ ជាការព្រមានតាមលំនាំដើម។

## លំហូរហៅផ្ទៃក្នុង

API ប្រគល់ការងារទៅឱ្យការអនុវត្តស្នូលដូចគ្នាដែល CLI ប្រើ៖

ការបកប្រែ៖

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`, ឬ `translate_image_content` សម្រាប់ការបកប្រែក្នុងអង្គចងចាំ។
2. `co_op_translator.api.translation.rewrite_markdown_paths` ឬ `rewrite_notebook_paths` សម្រាប់ការដំណើរការក្រោយលើផ្លូវឯកសារដោយចេតនា។
3. `co_op_translator.api.translation.run_translation` សម្រាប់ការរៀបចំដំណើរការគម្រោងពេញលេញ។
4. `co_op_translator.config.Config`, `LLMConfig`, និង `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. មីកស៊ីនបកប្រែគម្រោងដែលផ្តោតលើ Markdown, notebook និងរូបភាព។
8. ឧបករណ៍បកប្រែ Markdown, notebook, អត្ថបទ និងរូបភាពនៅក្រោម `co_op_translator.core`.

ការត្រួតពិនិត្យ៖

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. ការត្រួតពិនិត្យដែលមានលក្ខណៈកំណត់ច្បាស់លាស់នៅក្រោម `co_op_translator.review.checks`

ថ្នាក់ខាងក្រោមមានប្រយោជន៍សម្រាប់អ្នកថែទាំប្រព័ន្ធ ប៉ុន្តែមិនត្រូវបាននាំចេញជាផ្នែកនៃ API ស្ថិរភាពកម្រិតកញ្ចប់ទេ។

| ថ្នាក់ | ម៉ូឌុល | ការទទួលខុសត្រូវ |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | សម្របសម្រួលការបកប្រែកម្រិតគម្រោង ការគ្រប់គ្រងថត ការធ្វើឱ្យទិន្នន័យមេតាតាមភាសាមានទម្រង់ស្តង់ដារ និងការប្រគល់ការងារទៅឧបករណ៍បកប្រែ Markdown, notebook និងរូបភាព។ |
| `TranslationManager` | `co_op_translator.core.project.translation` | អនុវត្តការងារដំណើរការឯកសារអសមកាលសម្រាប់ Markdown, notebook និងរូបភាព ព្រមទាំងការរកឃើញឯកសារហួសសុពលភាព និងការធ្វើបច្ចុប្បន្នភាពទិន្នន័យមេតានៃការបកប្រែ។ |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | រៀបចំការអានឯកសារ Markdown ការបកប្រែខ្លឹមសារ ការកែសម្រួលផ្លូវ ទិន្នន័យមេតា សេចក្តីបដិសេធ និងការសរសេរឯកសារ។ |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | រៀបចំការអានឯកសារ notebook ការបកប្រែក្រឡា Markdown ការកែសម្រួលផ្លូវ ទិន្នន័យមេតា សេចក្តីបដិសេធ និងការសរសេរឯកសារ។ |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | រៀបចំការស្វែងរករូបភាពប្រភព ការបកប្រែរូបភាព ផ្លូវលទ្ធផល ទិន្នន័យមេតា និងការសរសេរឯកសារ។ |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | ស្វែងរកគូឯកសារ Markdown ដែលបានបកប្រែ វាយតម្លៃគុណភាពការបកប្រែ និងអានទិន្នន័យមេតាអំពីកម្រិតទំនុកចិត្ត សម្រាប់លំហូរការងារជួសជុលដែលមានកម្រិតទំនុកចិត្តទាប។ |
| `ReviewRunner` | `co_op_translator.review.runner` | សម្របសម្រួលការត្រួតពិនិត្យដែលមានលក្ខណៈកំណត់ច្បាស់លាស់លើឯកសារប្រភព ភាសាគោលដៅ និងឫសដើមការបកប្រែដែលបានកំណត់រចនាសម្ព័ន្ធ។ |
| `ReviewTarget` | `co_op_translator.review.targets` | ពិពណ៌នាអំពីឫសដើមប្រភព និងថតលទ្ធផលការបកប្រែដែលត្រូវបានត្រួតពិនិត្យសម្រាប់ឫសដើមនោះ។ |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | រកឃើញថតភាសាចាស់ដែលប្រើឈ្មោះក្លែងក្លាយ និងរៀបចំផែនការបម្លែងទៅជាថតស្តង់ដារ BCP 47។ |
| `Config` | `co_op_translator.config.base_config` | ផ្ទុក `.env` ឯកសារ និងពិនិត្យថាតើអ្នកផ្តល់សេវា LLM ដែលត្រូវការ និងអ្នកផ្តល់សេវា Vision ជាជម្រើស ត្រូវបានកំណត់រចនាសម្ព័ន្ធឬអត់។ |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | រកឃើញ Azure OpenAI, OpenAI ឬ Anthropic ដោយស្វ័យប្រវត្តិ ផ្ទៀងផ្ទាត់អថេរបរិស្ថានដែលត្រូវការ និងដំណើរការការត្រួតពិនិត្យការតភ្ជាប់ទៅអ្នកផ្តល់សេវា។ |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | រកឃើញអ្នកផ្តល់សេវារូបភាពដែលបានជ្រើសរើស និងដំណើរការការត្រួតពិនិត្យការតភ្ជាប់សម្រាប់ការបកប្រែរូបភាព។ |