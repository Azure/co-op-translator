# Python API

ಸ್ಥಿರವಾದ ಸಾರ್ವಜನಿಕ Python API ಅನ್ನು `co_op_translator.api`ನಿಂದ ರಫ್ತು ಮಾಡಲಾಗಿದೆ. ಹೆಚ್ಚಿನ ಏಕೀಕರಣಗಳು ಈ ಕಾರ್ಯವಿಧಾನಗಳಲ್ಲಿ ಒಂದನ್ನು ಬಳಸುತ್ತವೆ:

| ಸನ್ನಿವೇಶ | ಇದನ್ನು ಯಾವಾಗ ಬಳಸಬೇಕು | ಮುಖ್ಯ APIಗಳು |
| --- | --- | --- |
| ಪ್ರತ್ಯೇಕ ಫೈಲ್‌ಗಳು ಅಥವಾ ದಾಖಲೆಗಳನ್ನು ಅನುವಾದಿಸಿ | ನಿಮ್ಮ ಅಪ್ಲಿಕೇಶನ್ ಮೂಲ ವಿಷಯವನ್ನು ಓದುತ್ತದೆ, ಅನುವಾದಕ್ಕಾಗಿ Co-op Translator ಅನ್ನು ಕರೆಯುತ್ತದೆ ಮತ್ತು ಫಲಿತಾಂಶವನ್ನು ಎಲ್ಲಿ ಉಳಿಸಬೇಕೆಂದು ನಿರ್ಧರಿಸುತ್ತದೆ. | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| ಹೋಸ್ಟ್-ಏಜೆಂಟ್ ಅನುವಾದಕ್ಕಾಗಿ ವಿಷಯವನ್ನು ಸಿದ್ಧಪಡಿಸಿ | ನಿಮ್ಮ MCP ಹೋಸ್ಟ್ ಅಥವಾ ಅಪ್ಲಿಕೇಶನ್ ಮಾದರಿ ತುಣುಕುಗಳನ್ನು ಅನುವಾದಿಸುತ್ತದೆ; Co-op Translator ತುಣುಕುಗಳಾಗಿ ವಿಭಜಿಸುವುದು ಮತ್ತು ಮರುಜೋಡಿಸುವುದನ್ನು ನಿರ್ವಹಿಸುತ್ತದೆ. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| ಸಂಪೂರ್ಣ ರೆಪೊಸಿಟರಿಯನ್ನು ಅನುವಾದಿಸಿ | Python API CLIಯಂತೆ ವರ್ತಿಸಿ, ಫೈಲ್‌ಗಳ ಪತ್ತೆ, ಔಟ್‌ಪುಟ್ ಮಾರ್ಗಗಳು, ಮೆಟಾಡೇಟಾ, ಸ್ವಚ್ಛಗೊಳಿಸುವಿಕೆ ಮತ್ತು ಬರವಣಿಗೆಯನ್ನು ನಿರ್ವಹಿಸಬೇಕೆಂದು ನೀವು ಬಯಸುತ್ತೀರಿ. | `run_translation` |

ಕೆಳಮಟ್ಟದ ಹೆಚ್ಚಿನ ಮಾಡ್ಯೂಲ್‌ಗಳು `core`, `config`, `review`ಮತ್ತು `utils` ಈ API ಪ್ರವೇಶಬಿಂದುಗಳು ಬಳಸುವ ಅನುಷ್ಠಾನದ ವಿವರಗಳಾಗಿವೆ.

MCP ಕ್ಲೈಂಟ್‌ಗಳು ಇದೇ ಸಾರ್ವಜನಿಕ API ಅನ್ನು [MCP Server](mcp.md)ಮೂಲಕ ಬಳಸುತ್ತವೆ. Python ಅನ್ನು ನೇರವಾಗಿ ಕರೆಯುವಾಗ ಈ ಪುಟವನ್ನು ಬಳಸಿ; Co-op Translator ಅನ್ನು ಏಜೆಂಟ್ ಅಥವಾ ಸಂಪಾದಕಕ್ಕೆ ಒದಗಿಸುವಾಗ MCP ಮಾರ್ಗದರ್ಶಿಯನ್ನು ಬಳಸಿ. CLI, Python API ಮತ್ತು MCP ನಡುವೆ ಆಯ್ಕೆ ಮಾಡುತ್ತಿದ್ದರೆ, ಮೊದಲು [ನಿಮ್ಮ ಕಾರ್ಯವಿಧಾನವನ್ನು ಆಯ್ಕೆಮಾಡಿ](workflows.md).

## ಮೊದಲ ಬಾರಿಯ API ಕಾರ್ಯವಿಧಾನ

Python ಕೋಡ್‌ನಿಂದ Co-op Translator ಅನ್ನು ಕರೆಯುತ್ತಿದ್ದರೆ ಇಲ್ಲಿಂದ ಪ್ರಾರಂಭಿಸಿ:

1. ನಲ್ಲಿ ವಿವರಿಸಿರುವಂತೆ LLM ಪೂರೈಕೆದಾರರನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡಿ [ಕಾನ್ಫಿಗರೇಶನ್](configuration.md)ಹೋಸ್ಟ್-ಏಜೆಂಟ್ ಅನುವಾದಕ್ಕಾಗಿ Markdown ಅಥವಾ ನೋಟ್‌ಬುಕ್ ತುಣುಕುಗಳನ್ನು ಮಾತ್ರ ಸಿದ್ಧಪಡಿಸುತ್ತಿದ್ದರೆ ಇದನ್ನು ಮಾಡಬೇಕಿಲ್ಲ.
2. ನಿಮ್ಮ ಅಪ್ಲಿಕೇಶನ್ ಫೈಲ್ ಇನ್‌ಪುಟ್//ಔಟ್‌ಪುಟ್‌ನ ಜವಾಬ್ದಾರಿ ಹೊಂದಿದೆಯೇ ಎಂದು ನಿರ್ಧರಿಸಿ.
3. ನಿಮ್ಮ ಅಪ್ಲಿಕೇಶನ್ ಪ್ರತ್ಯೇಕ ಫೈಲ್‌ಗಳನ್ನು ಓದಿ ಬರೆಯುತ್ತಿದ್ದರೆ ವಿಷಯ APIಗಳನ್ನು ಬಳಸಿ.
4. ಅನ್ನು ಬಳಸಿ `run_translation` Co-op Translator CLIಯಂತೆ ರೆಪೊಸಿಟರಿಯನ್ನು ಪ್ರಕ್ರಿಯೆಗೊಳಿಸಬೇಕಾದರೆ.
5. ಅನ್ನು ಬಳಸಿ `run_review` ಸ್ವಯಂಚಾಲಿತ ಪ್ರಕ್ರಿಯೆಗಳಲ್ಲಿ ನಿರ್ಣಾಯಕ ಪರಿಶೀಲನೆಗಳು ಬೇಕಿದ್ದರೆ ಅನುವಾದದ ನಂತರ.

| ಗುರಿ | ಪ್ರಾರಂಭಿಸಲು API |
| --- | --- |
| ಒಂದು Markdown ಸ್ಟ್ರಿಂಗ್ ಅಥವಾ ಫೈಲ್ ಅನ್ನು ಅನುವಾದಿಸಿ | `translate_markdown_content` |
| ಒಂದು ನೋಟ್‌ಬುಕ್ ಪೇಲೋಡ್ ಅನ್ನು ಅನುವಾದಿಸಿ | `translate_notebook_content` |
| ಒಂದು ಚಿತ್ರವನ್ನು ಅನುವಾದಿಸಿ | `translate_image_content` |
| ಹೋಸ್ಟ್ ಏಜೆಂಟ್‌ನಿಂದ Markdown ಅಥವಾ ನೋಟ್‌ಬುಕ್ ತುಣುಕುಗಳನ್ನು ಅನುವಾದಿಸಿ | `start_markdown_agent_translation` ಅಥವಾ `start_notebook_agent_translation` |
| ಔಟ್‌ಪುಟ್ ಮಾರ್ಗವನ್ನು ಆಯ್ಕೆ ಮಾಡಿದ ನಂತರ ಅನುವಾದಿತ ಲಿಂಕ್‌ಗಳನ್ನು ಮರುಬರೆಯಿರಿ | `rewrite_markdown_paths` ಅಥವಾ `rewrite_notebook_paths` |
| ಸಂಪೂರ್ಣ ರೆಪೊಸಿಟರಿಯನ್ನು ಅನುವಾದಿಸಿ | `run_translation` |
| ಅನುವಾದಿತ ಔಟ್‌ಪುಟ್ ಪರಿಶೀಲಿಸಿ | `run_review` |

## ಸನ್ನಿವೇಶ 1: ಪ್ರತ್ಯೇಕ ಫೈಲ್‌ಗಳು ಅಥವಾ ದಾಖಲೆಗಳನ್ನು ಅನುವಾದಿಸಿ

ನಿಮ್ಮ ಬಳಿ ಈಗಾಗಲೇ ಫೈಲ್, ಸಂಪಾದಕ ಬಫರ್, ನೋಟ್‌ಬುಕ್ ಪೇಲೋಡ್, MCP ವಿನಂತಿ ಅಥವಾ ಕಸ್ಟಮ್ ಪೈಪ್‌ಲೈನ್ ಇನ್‌ಪುಟ್ ಇದ್ದಾಗ ಈ ಕಾರ್ಯವಿಧಾನವನ್ನು ಬಳಸಿ. ಫೈಲ್ ಇನ್‌ಪುಟ್/ಔಟ್‌ಪುಟ್‌ನ ಜವಾಬ್ದಾರಿ ನಿಮ್ಮ ಕೋಡ್‌ನದ್ದಾಗಿರುತ್ತದೆ/:

1. ಮೂಲ ವಿಷಯವನ್ನು ಓದಿ.
2. ವಿಷಯ ಅನುವಾದ APIಯನ್ನು ಕರೆ ಮಾಡಿ.
3. ಅನುವಾದಿತ ವಿಷಯವನ್ನು ಪ್ರಾಜೆಕ್ಟ್ ಅನುವಾದ ಫೋಲ್ಡರ್‌ನಲ್ಲಿ ಬರೆಯುವುದಾದರೆ, ಐಚ್ಛಿಕವಾಗಿ ಮಾರ್ಗ ಮರುಬರೆಯುವ APIಯನ್ನು ಕರೆ ಮಾಡಿ.
4. ನಿಮ್ಮ ಅಪ್ಲಿಕೇಶನ್‌ನಿಂದ ಫಲಿತಾಂಶವನ್ನು ಉಳಿಸಿ ಅಥವಾ ಹಿಂತಿರುಗಿಸಿ.

ವಿಷಯ ಅನುವಾದ APIಗಳು ಪ್ರಾಜೆಕ್ಟ್ ಫೈಲ್‌ಗಳನ್ನು ಪತ್ತೆಹಚ್ಚುವುದಿಲ್ಲ, ಮೆಟಾಡೇಟಾವನ್ನು ಬರೆಯುವುದಿಲ್ಲ, ಹಕ್ಕುತ್ಯಾಗಗಳನ್ನು ಸೇರಿಸುವುದಿಲ್ಲ ಮತ್ತು ಲಿಂಕ್‌ಗಳನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಮರುಬರೆಯುವುದಿಲ್ಲ.

### Markdown ಫೈಲ್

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

ಅನುವಾದಿತ Markdown Co-op Translator ಪ್ರಾಜೆಕ್ಟ್ ವಿನ್ಯಾಸದಲ್ಲಿ ಇರದಿದ್ದರೆ, `rewrite_markdown_paths` ಅನ್ನು ಬಿಟ್ಟು ಅನುವಾದಿತ ಸ್ಟ್ರಿಂಗ್ ಅನ್ನು ನೇರವಾಗಿ ಉಳಿಸಿ.

### ನೋಟ್‌ಬುಕ್ ಫೈಲ್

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

`translate_notebook_content` Markdown ಸೆಲ್‌ಗಳನ್ನು ಅನುವಾದಿಸಿ, Markdown ಅಲ್ಲದ ಸೆಲ್‌ಗಳನ್ನು ಹಾಗೆಯೇ ಉಳಿಸುತ್ತದೆ. ಮಾರ್ಗ ಮರುಬರೆಯುವಿಕೆ Markdown ಸೆಲ್‌ಗಳಿಗೆ ಮಾತ್ರ ಅನ್ವಯಿಸುತ್ತದೆ.

### ಚಿತ್ರ ಫೈಲ್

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

`translate_image_content` ಮೂಲ ಚಿತ್ರವನ್ನು ಓದಿ, ರೆಂಡರ್ ಮಾಡಿದ `PIL.Image.Image`ಅನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ. ಇದು ಅನುವಾದಿತ ಚಿತ್ರದ ಮೆಟಾಡೇಟಾವನ್ನು ಬರೆಯುವುದಿಲ್ಲ.

## ಸನ್ನಿವೇಶ 2: ಸಂಪೂರ್ಣ ರೆಪೊಸಿಟರಿಯನ್ನು ಅನುವಾದಿಸಿ

Python API `translate` ಯಂತೆ ವರ್ತಿಸಬೇಕೆಂದು ನೀವು ಬಯಸಿದಾಗ ಈ ಕಾರ್ಯವಿಧಾನವನ್ನು ಬಳಸಿ. `run_translation` ಬೆಂಬಲಿತ ಫೈಲ್‌ಗಳನ್ನು ಪತ್ತೆಹಚ್ಚುತ್ತದೆ, ಆಯ್ದ ವಿಷಯ ಪ್ರಕಾರಗಳನ್ನು ಅನುವಾದಿಸುತ್ತದೆ, ಮಾರ್ಗಗಳನ್ನು ಮರುಬರೆಯುತ್ತದೆ, ಔಟ್‌ಪುಟ್ ಫೈಲ್‌ಗಳನ್ನು ಬರೆಯುತ್ತದೆ, ಮೆಟಾಡೇಟಾವನ್ನು ನವೀಕರಿಸುತ್ತದೆ ಮತ್ತು ಸ್ವಚ್ಛಗೊಳಿಸುವಿಕೆಯಂತಹ ಅನುವಾದ ನಿರ್ವಹಣಾ ಕಾರ್ಯಗಳನ್ನು ಮಾಡುತ್ತದೆ.

`run_translation` ಪ್ರಾಜೆಕ್ಟ್ ಸಂಯೋಜನೆಗಾಗಿ ಆದ್ಯತೆಯ ಪ್ರವೇಶಬಿಂದುವಾಗಿದೆ. `translate_project` ಅದೇ ನಡವಳಿಕೆಯೊಂದಿಗೆ ಹೊಂದಾಣಿಕೆಯ ಪರ್ಯಾಯ ಹೆಸರಾಗಿ ರಫ್ತು ಮಾಡಲಾಗಿದೆ.

ಪ್ರಸ್ತುತ ರೆಪೊಸಿಟರಿಯಲ್ಲಿರುವ Markdown ಫೈಲ್‌ಗಳನ್ನು ಕೊರಿಯನ್ ಮತ್ತು ಜಪಾನೀಸ್‌ಗೆ ಅನುವಾದಿಸಿ:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

ನಿರ್ದಿಷ್ಟ ಪ್ರಾಜೆಕ್ಟ್ ಮೂಲದಿಂದ ನೋಟ್‌ಬುಕ್‌ಗಳನ್ನು ಮಾತ್ರ ಅನುವಾದಿಸಿ:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

ಫೈಲ್‌ಗಳನ್ನು ಬರೆಯದೆ ಅನುವಾದದ ಪ್ರಮಾಣವನ್ನು ಪೂರ್ವವೀಕ್ಷಿಸಿ:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

ಏಜೆಂಟ್ ರನ್‌ಗಾಗಿ ಸ್ಪಷ್ಟ ಮೂಲ, ಔಟ್‌ಪುಟ್, ಪತ್ತೆಹಚ್ಚುವಿಕೆ ಮತ್ತು ಸಂದರ್ಭ ಸೆಟ್ಟಿಂಗ್‌ಗಳನ್ನು ಬಳಸಿ:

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

`source` ಮತ್ತು `output` ಇವು `root_dir` ಗೆ ಪರ್ಯಾಯ ಹೆಸರುಗಳಾಗಿವೆ `translations_dir`.
ಹಂಚಿಕೆಯ ಮಾರ್ಗ ಪರಿಹಾರಕವು ಮೂಲದೊಳಗೆ ಇರುವ ಔಟ್‌ಪುಟ್ ಡೈರೆಕ್ಟರಿಯನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಹೊರತುಪಡಿಸುತ್ತದೆ.
ಸಂದರ್ಭ ಸ್ಟ್ರಿಂಗ್ ಅಥವಾ UTF-8 ಸಂದರ್ಭ ಫೈಲ್ ಅನ್ನು
ಕಡ್ಡಾಯ ಸಿಂಟ್ಯಾಕ್ಸ್-ಸಂರಕ್ಷಣಾ ನಿಯಮಗಳ ನಂತರ ಮತ್ತು ಮೂಲ ವಿಷಯದ ಮೊದಲು ಸೇರಿಸಲಾಗುತ್ತದೆ.

ಪ್ರತಿ ಅನುವಾದ ಹಂತದೊಳಗೆ ಪಠ್ಯ ಫೈಲ್‌ಗಳನ್ನು ಏಕಕಾಲದಲ್ಲಿ ಅನುವಾದಿಸಿ:

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` ಧನಾತ್ಮಕ ಪೂರ್ಣಾಂಕವಾಗಿರಬೇಕು; ಡೀಫಾಲ್ಟ್ ಮೌಲ್ಯ `1`ಆಗಿರುತ್ತದೆ. ಇದು ಸಕ್ರಿಯ
ಫೈಲ್/ಭಾಷಾ ಕಾರ್ಯಗಳ ಸಂಖ್ಯೆಯನ್ನು ಮಿತಿಗೊಳಿಸುತ್ತದೆ; ಇದರಲ್ಲಿ ಹಳೆಯ ಅನುವಾದಗಳು ಮತ್ತು README ಮಾತ್ರ ಇರುವ ಭಾಷೆಗಳೂ ಸೇರಿವೆ.
ಚಿತ್ರಗಳು ತಮ್ಮ ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ ಸಮಕಾಲೀನತೆಯನ್ನು ಉಳಿಸಿಕೊಳ್ಳುತ್ತವೆ; ಮೂಲಗಳು ಮತ್ತು ಗುಂಪುಗಳು ಇನ್ನೂ
ಕ್ರಮವಾಗಿ ನಡೆಯುತ್ತವೆ. ನಿಮ್ಮ ಪೂರೈಕೆದಾರರ ಕೋಟಾಗಳಿಗೆ ಹೊಂದುವ ಮಿತಿಯನ್ನು ಆಯ್ಕೆಮಾಡಿ; ಇದು ಪ್ರತಿ ನಿಮಿಷದ
ವಿನಂತಿಗಳ ಮಿತಿ ನಿಯಂತ್ರಕವಲ್ಲ. ಕಾರ್ಯಗಳು ಕ್ರಮವಲ್ಲದ ರೀತಿಯಲ್ಲಿ ಪೂರ್ಣಗೊಂಡರೂ ಫಲಿತಾಂಶಗಳು ಅವುಗಳ ಇನ್‌ಪುಟ್
ಫೈಲ್/ಭಾಷಾ ಜೋಡಿಯೊಂದಿಗೆ ಹೊಂದಿಕೊಂಡೇ ಇರುತ್ತವೆ.

ಏಕೀಕರಣಕ್ಕಾಗಿ ರಚನಾತ್ಮಕ ಪ್ರಗತಿ ಈವೆಂಟ್‌ಗಳನ್ನು ದಾಖಲಿಸಿ:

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

ಈವೆಂಟ್‌ಗಳು ಆವೃತ್ತಿ ಹೊಂದಿದ ಸ್ಕೀಮಾವನ್ನು ಬಳಸುತ್ತವೆ `co-op.translation.event.v1`. ಏಕೀಕರಣಗಳು
ಮುಂತಾದ ಸ್ಥಿರ ಕ್ಷೇತ್ರಗಳನ್ನು ಆಧರಿಸಬೇಕು `type` ಮತ್ತು `stage_key`; ಬಳಕೆದಾರರಿಗೆ ತೋರಿಸುವ
ಕನ್ಸೋಲ್ ಪಠ್ಯ ಅಥವಾ `stage_label`ಅನ್ನು ಆಧರಿಸಬಾರದು. ಪ್ರತಿ ಈವೆಂಟ್‌ನಲ್ಲಿ `schema`, `type`,
`run_id`ಮತ್ತು `timestamp`ಇರುತ್ತವೆ; ಪ್ರಕಾರ-ನಿರ್ದಿಷ್ಟ ಕ್ಷೇತ್ರಗಳಲ್ಲಿ ಫೈಲ್ ಮತ್ತು ಭಾಷೆ,
ಮರುಪ್ರಯತ್ನ ಬ್ಲಾಕ್ ಮತ್ತು ಪ್ರಯತ್ನ ಸಂಖ್ಯೆ, ಹಂತದ ಪ್ರಗತಿ, ಅಂದಾಜುಗಳು, ಹಾಗೂ ಅಂತಿಮ ಅನುವಾದಿತ ಮತ್ತು
ವಿಫಲ ಎಣಿಕೆಗಳು ಸೇರಿವೆ. ಈವೆಂಟ್‌ಗಳಲ್ಲಿ ಪೂರೈಕೆದಾರರ ರುಜುವಾತುಗಳು, ಪ್ರಾಂಪ್ಟ್‌ಗಳು ಅಥವಾ
ಅನುವಾದಿತ ದಾಖಲೆಗಳ ವಿಷಯ ಇರುವುದಿಲ್ಲ.

ಯಾವಾಗ `plan_json_path` ಹೊಂದಿಸಲಾಗುತ್ತದೆಯೋ, ಯೋಜನೆಯು
`co-op.translation.plan.v1`ಅನ್ನು ಬಳಸುತ್ತದೆ. ಇದು ಪರಿಹರಿಸಿದ ಮಾರ್ಗಗಳು, ಸೇರಿಸುವ ಮತ್ತು ಹೊರತುಪಡಿಸುವ
ಮಾದರಿಗಳು, ಭಾಷೆಗಳು, ಹೊಸ/ಹಳೆಯ/ಪ್ರಸ್ತುತ ಫೈಲ್-ಭಾಷಾ ಜೋಡಿಗಳು, ಅಂದಾಜುಗಳು ಮತ್ತು
ಪೂರೈಕೆದಾರರ ಪ್ರವೇಶ ಅಗತ್ಯವಿದೆಯೇ ಎಂಬುದನ್ನು ದಾಖಲಿಸುತ್ತದೆ. ಬಹು-ಮೂಲ ಯೋಜನೆಯಲ್ಲಿ ಪ್ರತಿ ಮೂಲದ ದಾಖಲೆಗಳ `plans`
ಅರೇ ಇರುತ್ತದೆ.

ಒಂದೇ ಕರೆಯಲ್ಲೇ ಅನೇಕ ವಿಷಯ ಮೂಲಗಳನ್ನು ಅನುವಾದಿಸಿ:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

ಅನುವಾದಗಳನ್ನು ಸ್ಪಷ್ಟ ಔಟ್‌ಪುಟ್ ಗುಂಪುಗಳಲ್ಲಿ ಬರೆಯಿರಿ:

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

ಪ್ರತಿ ಭಾಷೆಯೊಳಗೆ ನೆಸ್ಟೆಡ್ ಉಪಡೈರೆಕ್ಟರಿ ಇರಬೇಕಾದರೆ, ಪ್ರತಿ ಭಾಷೆಗೆ ಪ್ರತ್ಯೇಕ ಪ್ಲೇಸ್‌ಹೋಲ್ಡರ್ ಬಳಸಿ:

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

ಇವುಗಳಲ್ಲಿ ಯಾವುದೂ `markdown`, `notebook`, ಅಥವಾ `images` ಹೊಂದಿಸದಿದ್ದರೆ, API ಎಲ್ಲಾ ಬೆಂಬಲಿತ ಪ್ರಕಾರಗಳನ್ನು ಅನುವಾದಿಸುತ್ತದೆ: Markdown, ನೋಟ್‌ಬುಕ್‌ಗಳು ಮತ್ತು ಚಿತ್ರಗಳು.

<a id="configure-markdown-recovery-models"></a>

**Markdown ಮರುಪಡೆಯುವಿಕೆ ಮಾದರಿಗಳನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡಿ**

Python ಅನುವಾದ ರನ್‌ಗಾಗಿ ಪ್ರಾಥಮಿಕ ಮತ್ತು ಮರುಪಡೆಯುವಿಕೆ ಮಾದರಿಯನ್ನು ಆಯ್ಕೆಮಾಡಲು, ಮೊದಲು ಕಾನ್ಫಿಗರ್ ಮಾಡಿದ Azure OpenAI ಸಂಪನ್ಮೂಲದ ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ಹೆಸರುಗಳನ್ನು ಒದಗಿಸಿ.
.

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

ಪ್ರಾಥಮಿಕ ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್‌ನಿಂದ ತುಣುಕಿನ ಔಟ್‌ಪುಟ್ ಪರಿಶೀಲನೆಗಳು ಎರಡು ಬಾರಿ ವಿಫಲವಾದಾಗ, Co-op
Translator ಆ ತುಣುಕಿಗಾಗಿ ಮರುಪಡೆಯುವಿಕೆ ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ಅನ್ನು ಒಮ್ಮೆ ಬಳಸುತ್ತದೆ. ಅನುವಾದಕನು
ತುಣುಕಿನ ಆರಂಭವನ್ನು ಪರಿಶೀಲಿಸಿದ್ದರೆ, ಕಾಣೆಯಾದ ಭಾಗವನ್ನಷ್ಟೇ ಕಳುಹಿಸುತ್ತದೆ. ಈ ಮಿತಿ
ಈ ರನ್‌ನಲ್ಲಿರುವ ಎಲ್ಲಾ ಫೈಲ್‌ಗಳು ಮತ್ತು ಗುಂಪುಗಳಿಗೆ ಅನ್ವಯಿಸುತ್ತದೆ. ಬಹು ಭಾಷೆಗಳನ್ನು
ಕೋರಿದಾಗ, ಮಿತಿಯನ್ನು ಸಮವಾಗಿ ಹಂಚಲಾಗುತ್ತದೆ; ಹೆಚ್ಚುವರಿ ಕರೆಗಳಿದ್ದರೆ ಅವನ್ನು ವಿನಂತಿಯ
ಕ್ರಮದಲ್ಲಿ ಹಂಚಲಾಗುತ್ತದೆ. ಭಾಷೆಗಳ ಸಂಖ್ಯೆ ಮಿತಿಗಿಂತ ಹೆಚ್ಚಿದ್ದರೆ, ರನ್‌ನಲ್ಲಿ ಇನ್ನೂ
ಬಜೆಟ್ ಇರುವವರೆಗೆ ಪ್ರತಿ ಭಾಷೆಯೂ ಒಂದು ಕರೆಯನ್ನು ಬಳಸಬಹುದು.

ಲಿಂಕ್ ಅಥವಾ ಕೋಡ್‌ನ ಸ್ಥಾನೀಕರಣ ಪರಿಶೀಲನೆ ವಿಫಲವಾದಾಗ, ಮರುಪ್ರಯತ್ನವು ಸಂಪಾದಿಸಬಹುದಾದ
ಪಠ್ಯ ತುಣುಕುಗಳನ್ನು ಅನುವಾದಿಸಿ, ಅವುಗಳನ್ನು ಮೂಲ Markdown‌ನಲ್ಲಿ ಮರುಜೋಡಿಸಿ, ಫಲಿತಾಂಶವನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ.
Markdown ಮಾದರಿಯ ಸ್ಪಷ್ಟ ಮಾರ್ಗನಿರ್ದೇಶನ ಇದ್ದಾಗ, ಪರಿಶೀಲನೆಯು ಪ್ರತಿ ಸಾಲಿನಲ್ಲಿನ ಸಂರಕ್ಷಿತ ಲಿಂಕ್ ಮತ್ತು ಕೋಡ್ ಗುರುತುಗಳ
ಮೂಲ ಕ್ರಮವನ್ನು ಉಳಿಸುತ್ತದೆ; ಆ ಗುರುತುಗಳ ಹೊರಗೆ ಹೊಸ
Markdown ಕೋಡ್ ಸೇರಿದ್ದರೆ ಅದನ್ನು ತಿರಸ್ಕರಿಸುತ್ತದೆ.

### ಅಂಗೀಕರಿಸಿದ ಮಾನವ ಸಂಪಾದನೆಗಳನ್ನು ಅನುವಾದ ಸ್ಥಿತಿ ಪೂರೈಕೆದಾರರೊಂದಿಗೆ ಉಳಿಸಿ

ಡೀಫಾಲ್ಟ್ ಆಗಿ, Co-op Translator ಫೈಲ್ ಮಟ್ಟದಲ್ಲಿ ಮುಂದುವರಿಯುತ್ತದೆ. ಹೊಂದಿಕೆಯಾಗುವ ಮೂಲ ಹ್ಯಾಶ್‌ಗಳನ್ನು ಹೊಂದಿರುವ ಪೂರ್ಣಗೊಂಡ ಫೈಲ್‌ಗಳನ್ನು
ಬಿಟ್ಟುಬಿಡಲಾಗುತ್ತದೆ; ವಿಫಲವಾದ ಫೈಲ್‌ಗಳನ್ನು ಮುಂದಿನ ರನ್‌ನಲ್ಲಿ ಮರುಪ್ರಯತ್ನಿಸಲಾಗುತ್ತದೆ. Markdown ಮೂಲವು ಹಳೆಯದಾದಾಗ,
ಸಂಪೂರ್ಣ ಅನುವಾದಿತ ಫೈಲ್ ಅನ್ನು ಮತ್ತೆ ರಚಿಸಲಾಗುತ್ತದೆ.
ಸಂಗ್ರಹಿತ ಬ್ಲಾಕ್-ಮಟ್ಟದ ಪುನರಾರಂಭ ಸ್ಥಿತಿ ಪ್ರಸ್ತುತ ಲಭ್ಯವಿಲ್ಲ. ಹೋಸ್ಟ್ ಮಾಡಿದ
ಏಕೀಕರಣಗಳು ಐಚ್ಛಿಕವಾಗಿ ಒಂದು `TranslationStateProvider` ಅನ್ನು ಒದಗಿಸಿ, ಬದಲಾಗದ ಮೂಲ ಬ್ಲಾಕ್‌ಗಳಲ್ಲಿನ ಮಾನವ
ಸಂಪಾದನೆಗಳನ್ನು ಉಳಿಸಬಹುದು.

ಪೂರೈಕೆದಾರರು ಕೊನೆಯದಾಗಿ ಅಂಗೀಕರಿಸಿದ ಮೂಲ-/ಗುರಿ ಜೋಡಿಯನ್ನು ಒದಗಿಸಿ, ಪ್ರತಿ ಹೊಸ
ಅಭ್ಯರ್ಥಿಯನ್ನು ದಾಖಲಿಸುತ್ತಾರೆ. ಸ್ವೀಕಾರದ ಜವಾಬ್ದಾರಿ ಏಕೀಕರಣದ್ದೇ—ಉದಾಹರಣೆಗೆ,
ಅನುವಾದ ಪುಲ್ ರಿಕ್ವೆಸ್ಟ್ ವಿಲೀನಗೊಂಡ ನಂತರ:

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

ಮಾನ್ಯವಾಗಿ ಅಂಗೀಕರಿಸಿದ ಮೂಲ ಆವೃತ್ತಿಯಿರುವ Markdown ಫೈಲ್‌ಗಳಿಗೆ, Co-op Translator
ಉನ್ನತ ಮಟ್ಟದ Markdown ಬ್ಲಾಕ್‌ಗಳನ್ನು ಹೊಂದಿಸುತ್ತದೆ. ಬದಲಾಗದ ಮೂಲ ಬ್ಲಾಕ್‌ಗಳಿಗೆ, ಜನರು ಮಾಡಿದ ಸಂಪಾದನೆಗಳನ್ನೂ ಒಳಗೊಂಡಂತೆ, ಪ್ರಸ್ತುತ ಅನುವಾದಿತ
ಬ್ಲಾಕ್‌ಗಳನ್ನು ಮರುಬಳಕೆ ಮಾಡಲಾಗುತ್ತದೆ; ಬದಲಾಗಿರುವ ಅಥವಾ ಸೇರಿಸಲಾದ ಮೂಲ ಬ್ಲಾಕ್‌ಗಳನ್ನು
ಅನುವಾದಕ್ಕೆ ಕಳುಹಿಸಲಾಗುತ್ತದೆ; ಅಳಿಸಲಾದ ಮೂಲ ಬ್ಲಾಕ್‌ಗಳನ್ನು ತೆಗೆದುಹಾಕಲಾಗುತ್ತದೆ. ಹೊಂದಾಣಿಕೆ ಅಸ್ಪಷ್ಟವಾಗಿದ್ದರೆ,
ಗುರಿ ರಚನೆ ಬದಲಾಗಿದ್ದರೆ, ಬ್ಲಾಕ್ ಅನುವಾದ ಅಮಾನ್ಯವಾಗಿದ್ದರೆ ಅಥವಾ ಮೂಲ ಆವೃತ್ತಿ
ಲಭ್ಯವಿಲ್ಲದಿದ್ದರೆ, Co-op Translator ಸುರಕ್ಷಿತವಾಗಿ ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ ಸಂಪೂರ್ಣ ಫೈಲ್
ಅನುವಾದ ವಿಧಾನಕ್ಕೆ ಮರಳುತ್ತದೆ.

ಈ API ದಾಖಲೆಗಳ ಅನುವಾದ ಸ್ಥಿತಿಯನ್ನು ಸಂಗ್ರಹಿಸುತ್ತದೆ; ವಿವಿಧ ದಾಖಲೆಗಳ ನಡುವಿನ ಪದಗುಚ್ಛ ಅಥವಾ
ವಿಭಾಗಗಳ ಅನುವಾದ ಸ್ಮರಣೆಯನ್ನು ಅಲ್ಲ. ಪ್ರಸ್ತುತ ಇದು Markdown ಪ್ರಾಜೆಕ್ಟ್
ಅನುವಾದಕ್ಕೆ ಅನ್ವಯಿಸುತ್ತದೆ. ನೋಟ್‌ಬುಕ್ ಮತ್ತು ಚಿತ್ರದ ನಡವಳಿಕೆ ಬದಲಾಗುವುದಿಲ್ಲ. `update=True`
ಒದಗಿಸಿದರೆ, ಪೂರ್ಣ ಪುನರುತ್ಪಾದನೆಗೆ ವಿನಂತಿಸಿದಂತಾಗುತ್ತದೆ.

ಒಂದು ಅಥವಾ ಹೆಚ್ಚು ಫೈಲ್‌ಗಳನ್ನು ಅನುವಾದಿಸಲಾಗದಿದ್ದರೆ, `run_translation` ಪ್ರಾಜೆಕ್ಟ್ ಕಾರ್ಯವಿಧಾನ ಪೂರ್ಣಗೊಂಡ ನಂತರ
`PartialTranslationError` ಹಿಂತಿರುಗಿಸುವ ಬದಲು
ಅನ್ನು ಎತ್ತುತ್ತದೆ. ಅದರ `translated`, `failed`,
ಮತ್ತು `errors` ಕ್ಷೇತ್ರಗಳು ಭಾಗಶಃ ಫಲಿತಾಂಶವನ್ನು ವಿವರಿಸುತ್ತವೆ. ವಿಫಲವಾದ ಫೈಲ್‌ಗಳಿಗೆ ಹಿಂದಿನ ಅಂಗೀಕೃತ ಅನುವಾದ ಸ್ಥಿತಿಯನ್ನು ಏಕೀಕರಣಗಳು
ಉಳಿಸಿಕೊಳ್ಳಬೇಕು.

## ಅನುವಾದಿತ ಔಟ್‌ಪುಟ್ ಪರಿಶೀಲಿಸಿ

`run_review` LLM ಅಥವಾ Vision ರುಜುವಾತುಗಳಿಲ್ಲದೆ ನಿರ್ಣಾಯಕ ಅನುವಾದ ಪರಿಶೀಲನೆಗಳನ್ನು ನಡೆಸುತ್ತದೆ.

!!! ಟಿಪ್ಪಣಿ "ಬೀಟಾ"
    `run_review` ಇದು ಬೀಟಾ ನಿರ್ಣಾಯಕ ಪರಿಶೀಲನಾ API. ಇದು ಮಾದರಿ ಪೂರೈಕೆದಾರರನ್ನು ಕರೆಯುವುದಿಲ್ಲ ಅಥವಾ ಫೈಲ್‌ಗಳನ್ನು ಬರೆಯುವುದಿಲ್ಲ; ಆದರೆ ಪರಿಶೀಲನೆಗಳು ಮತ್ತು ಸಮಸ್ಯೆಗಳ ಸ್ಕೀಮಾಗಳು ಬದಲಾಗಬಹುದು.

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

README ಮಾತ್ರ ಅನುವಾದಿಸಿದ ನಂತರ, ಪರಿಶೀಲನೆಗೂ ಅದೇ ವ್ಯಾಪ್ತಿಯನ್ನು ಬಳಸಿ:

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` ಇವುಗಳನ್ನು ಮಾತ್ರ ಪರಿಶೀಲಿಸುತ್ತದೆ `README.md` ಕಾನ್ಫಿಗರ್ ಮಾಡಿದ ಪ್ರತಿ ಮೂಲ ರೂಟ್‌ನಲ್ಲಿರುವ
ಕಸ್ಟಮ್ `groups` ಮತ್ತು ಔಟ್‌ಪುಟ್ ಡೈರೆಕ್ಟರಿಗಳನ್ನೂ ಒಳಗೊಂಡಂತೆ. ಇತರ ದಾಖಲೆಗಳು ಮತ್ತು ಒಳಗಿನ
README ಫೈಲ್‌ಗಳನ್ನು ಹೊರತುಪಡಿಸಲಾಗುತ್ತದೆ. ಮೂಲ README ಇಲ್ಲದಿದ್ದರೆ `ValueError`ಎತ್ತುತ್ತದೆ; ವಿಫಲವಾದ
ಅನುವಾದ ಪರಿಶೀಲನೆಗಳು `RuntimeError`.

ಬೇಸ್ ರೆಫ್‌ಗೆ ಹೋಲಿಸಿದಾಗ ಬದಲಾಗಿರುವ ಫೈಲ್‌ಗಳನ್ನು ಮಾತ್ರ ಪರಿಶೀಲಿಸಿ, GitHub-ಶೈಲಿಯ ಔಟ್‌ಪುಟ್ ಮುದ್ರಿಸಿ:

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

## ನಕಲಿಸಿ-ಅಂಟಿಸಬಹುದಾದ API ಉದಾಹರಣೆಗಳು

ಫೈಲ್‌ಗಳನ್ನು ಬರೆಯದೆ Markdown ವಿಷಯವನ್ನು ಅನುವಾದಿಸಿ:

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

Markdown ಅನುವಾದವು ಬೇಲಿಯಿಂದ ಸುತ್ತುವರಿದ, ಇಂಡೆಂಟ್ ಮಾಡಲಾದ ಮತ್ತು ಇನ್‌ಲೈನ್ ಕೋಡ್, HTTP(S) URLಗಳು,
GitHub ಫ್ರಾಗ್ಮೆಂಟ್ ಗಮ್ಯಸ್ಥಾನಗಳು, Markdown ಲಿಂಕ್ ಮತ್ತು ಚಿತ್ರದ ಗಮ್ಯಸ್ಥಾನಗಳು ಹಾಗೂ
`href`/`src` HTML ಗುಣಲಕ್ಷಣಗಳನ್ನು ಮಾದರಿಗೆ ಕಳುಹಿಸುವ ಮೊದಲು ಸಂರಕ್ಷಿಸುತ್ತದೆ. ಗೋಚರಿಸುವ ಲಿಂಕ್
ಲೇಬಲ್‌ಗಳು, HTML ಪಠ್ಯ ಮತ್ತು ಸುತ್ತಲಿನ ಗದ್ಯವನ್ನು ಅನುವಾದಿಸಬಹುದು. ಪರಿಸರ
ವೇರಿಯಬಲ್ ಹೆಸರುಗಳು, ಶೆಲ್ ಕಮಾಂಡ್‌ಗಳು, ಫೈಲ್ ಮಾರ್ಗಗಳು ಮತ್ತು ಪ್ರೋಗ್ರಾಮಿಂಗ್ ಗುರುತುಗಳನ್ನು ಕೋಡ್
ವಿಭಾಗಗಳಲ್ಲಿ ಇರಿಸಿ, ಅಥವಾ `context` ಅಥವಾ
`context_file`.

ಮೂಲಕ ಸ್ಪಷ್ಟ ಸಂರಕ್ಷಣಾ ಸೂಚನೆಗಳನ್ನು ಒದಗಿಸಿ.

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

Markdown ಲಿಂಕ್‌ಗಳನ್ನು ಅನುವಾದಿಸಿ ಮರುಬರೆಯಿರಿ:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

Python ಮೂಲಕ ರೆಪೊಸಿಟರಿಯನ್ನು ಅನುವಾದಿಸಿ:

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

ಬಹು ಮೂಲಗಳನ್ನು ಅನುವಾದಿಸಿ:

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

## ಪದಕೋಶದ ಪದಗಳನ್ನು ಸಂರಕ್ಷಿಸಿ:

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

## ಸಾರ್ವಜನಿಕ ಪ್ರವೇಶಬಿಂದುಗಳು

ಸಂಪಾದಕ ವಿಸ್ತರಣೆ, MCP ಸಾಧನ, ನೋಟ್‌ಬುಕ್ ಪ್ರೊಸೆಸರ್ ಅಥವಾ ಕಸ್ಟಮ್ ಪೈಪ್‌ಲೈನ್‌ನಂತಹ ವಿಷಯವನ್ನು ಈಗಾಗಲೇ ಮೆಮೊರಿಯಲ್ಲಿ ಹೊಂದಿರುವ ಏಕೀಕರಣಗಳಿಗಾಗಿ ವಿಷಯ ಅನುವಾದ APIಗಳನ್ನು ವಿನ್ಯಾಸಗೊಳಿಸಲಾಗಿದೆ.

| ಕಾರ್ಯ | ಇನ್‌ಪುಟ್ | ಔಟ್‌ಪುಟ್ | ಫೈಲ್ ಇನ್‌ಪುಟ್//ಔಟ್‌ಪುಟ್ | ಟಿಪ್ಪಣಿಗಳು |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | ಇಲ್ಲ | ಅಸಿಂಕ್. Markdown ವಿಷಯವನ್ನು ಮಾತ್ರ ಅನುವಾದಿಸುತ್ತದೆ. ಇದು ಲಿಂಕ್‌ಗಳನ್ನು ಮರುಬರೆಯುವುದಿಲ್ಲ, ಮೆಟಾಡೇಟಾವನ್ನು ಬರೆಯುವುದಿಲ್ಲ ಅಥವಾ ಹಕ್ಕುತ್ಯಾಗಗಳನ್ನು ಸೇರಿಸುವುದಿಲ್ಲ. |
| `translate_notebook_content` | ನೋಟ್‌ಬುಕ್ JSON `str` ಅಥವಾ `dict` | ನೋಟ್‌ಬುಕ್ JSON `str` | ಇಲ್ಲ | ಅಸಿಂಕ್. Markdown ಸೆಲ್‌ಗಳನ್ನು ಅನುವಾದಿಸಿ, Markdown ಅಲ್ಲದ ಸೆಲ್‌ಗಳನ್ನು ಹಾಗೆಯೇ ಉಳಿಸುತ್ತದೆ. ಇದು ಲಿಂಕ್‌ಗಳನ್ನು ಮರುಬರೆಯುವುದಿಲ್ಲ, ಮೆಟಾಡೇಟಾವನ್ನು ಬರೆಯುವುದಿಲ್ಲ ಅಥವಾ ಹಕ್ಕುತ್ಯಾಗಗಳನ್ನು ಸೇರಿಸುವುದಿಲ್ಲ. |
| `translate_image_content` | ಚಿತ್ರದ ಮಾರ್ಗ | `PIL.Image.Image` | ಮೂಲ ಚಿತ್ರವನ್ನಷ್ಟೇ ಓದುತ್ತದೆ | ಸಮಕಾಲಿಕ. ಚಿತ್ರದ ಪಠ್ಯವನ್ನು ಹೊರತೆಗೆದು ಅನುವಾದಿಸಿ, ನಂತರ ಪ್ರದರ್ಶಿತ ಚಿತ್ರವನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ. ಅನುವಾದಿತ ಚಿತ್ರದ ಮೆಟಾಡೇಟಾವನ್ನು ಇದು ಉಳಿಸುವುದಿಲ್ಲ. |

`translate_markdown_content` ಮತ್ತು `translate_notebook_content` ಐಚ್ಛಿಕವಾದ `source_path` ಅನ್ನು ತಮ್ಮ ಆಯ್ಕೆಗಳ ಮೂಲಕ ಸ್ವೀಕರಿಸುತ್ತವೆ. ಮಾರ್ಗವನ್ನು ಅನುವಾದಕಕ್ಕೆ ಸಂದರ್ಭವಾಗಿ ಒದಗಿಸಲಾಗುತ್ತದೆ; ಅನುವಾದದ ನಂತರ ಯೋಜನೆ-ನಿರ್ದಿಷ್ಟ ಮಾರ್ಗ ಮರುಬರಹಕ್ಕೆ ಕರೆ ಮಾಡುವವರೇ ಜವಾಬ್ದಾರರಾಗಿರುತ್ತಾರೆ.

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

ಅದೇ ಆಯ್ಕೆಗಳನ್ನು ನಿಘಂಟುಗಳಾಗಿಯೂ ಒದಗಿಸಬಹುದು:

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## ಏಜೆಂಟ್-ಸಹಾಯಕ ಅನುವಾದ APIಗಳು

ಏಜೆಂಟ್-ಸಹಾಯಕ APIಗಳು Co-op Translator‌ನಿಂದ ಸಂರಚಿಸಲಾದ LLM ಪೂರೈಕೆದಾರರನ್ನು ಕರೆಯುವುದಿಲ್ಲ. ಅವು ಹೋಸ್ಟ್ ಏಜೆಂಟ್ ಅನುವಾದಿಸಲು Markdown ಅಥವಾ ನೋಟ್‌ಬುಕ್ ತುಣುಕುಗಳನ್ನು ಸಿದ್ಧಪಡಿಸಿ, ನಂತರ ಅನುವಾದಿತ ತುಣುಕುಗಳಿಂದ ಅಂತಿಮ ವಿಷಯವನ್ನು ಪುನರ್ರಚಿಸುತ್ತವೆ.

| ಕಾರ್ಯ | ಉದ್ದೇಶ |
| --- | --- |
| `start_markdown_agent_translation` | ತುಣುಕುಗಳು, ಪ್ರಾಂಪ್ಟ್‌ಗಳು ಮತ್ತು ಪುನರ್ರಚನೆ ಸ್ಥಿತಿಯನ್ನು ಒಳಗೊಂಡ ಸ್ವಯಂಪೂರ್ಣ Markdown ಕಾರ್ಯವನ್ನು ಹಿಂತಿರುಗಿಸಿ. |
| `finish_markdown_agent_translation` | ಕಾರ್ಯ ಮತ್ತು ಹೋಸ್ಟ್ ಏಜೆಂಟ್‌ನಿಂದ ಅನುವಾದಿಸಲಾದ ತುಣುಕುಗಳಿಂದ Markdown ಅನ್ನು ಪುನರ್ರಚಿಸಿ. |
| `start_notebook_agent_translation` | ಹೋಸ್ಟ್ ಏಜೆಂಟ್ ಅನುವಾದಿಸಲು Markdown ಸೆಲ್ ತುಣುಕುಗಳಿರುವ ನೋಟ್‌ಬುಕ್ ಕಾರ್ಯವನ್ನು ಹಿಂತಿರುಗಿಸಿ. |
| `finish_notebook_agent_translation` | ಕೋಡ್ ಸೆಲ್‌ಗಳು, ಔಟ್‌ಪುಟ್‌ಗಳು ಮತ್ತು ಮೆಟಾಡೇಟಾವನ್ನು ಉಳಿಸಿಕೊಂಡು ನೋಟ್‌ಬುಕ್ JSON ಅನ್ನು ಪುನರ್ರಚಿಸಿ. |

ಈ ಕಾರ್ಯವಿಧಾನವು ಮುಖ್ಯವಾಗಿ MCP ಹೋಸ್ಟ್‌ಗಳಿಗಾಗಿ ಉದ್ದೇಶಿಸಲಾಗಿದೆ. ಪೂರೈಕೆದಾರರ ಕರೆಗಳನ್ನು Co-op Translator ನಿರ್ವಹಿಸುವಂತೆ ಮಾಡಿ, ಉತ್ಪಾದನಾ ರೆಪೊಸಿಟರಿ ಅನುವಾದ ಬೇಕಿದ್ದರೆ, ಬಳಸಿ `translate_markdown_content`, `translate_notebook_content`, ಅಥವಾ `run_translation`.

## ಮಾರ್ಗ ಮರುಬರಹ APIಗಳು

ಮಾರ್ಗ ಮರುಬರಹ APIಗಳು ಯಾವುದೇ ಅನುವಾದ ಮಾಡುವುದಿಲ್ಲ. ಕರೆ ಮಾಡುವವರಿಗೆ ಮೂಲ ಮಾರ್ಗ, ಅನುವಾದಿತ ಗುರಿ ಮಾರ್ಗ ಮತ್ತು ಯೋಜನೆಯ ವಿನ್ಯಾಸ ತಿಳಿದ ಬಳಿಕ ಅವು ಲಿಂಕ್‌ಗಳು ಮತ್ತು frontmatter ಮಾರ್ಗಗಳನ್ನು ನವೀಕರಿಸುತ್ತವೆ.

| ಕಾರ್ಯ | ವ್ಯಾಪ್ತಿ | ಟಿಪ್ಪಣಿಗಳು |
| --- | --- | --- |
| `rewrite_markdown_paths` | Markdown ಮುಖ್ಯಭಾಗ ಮತ್ತು frontmatter | ಅನುವಾದಿತ ಗುರಿಗಾಗಿ Markdown ಲಿಂಕ್‌ಗಳು ಮತ್ತು ಬೆಂಬಲಿತ frontmatter ಮಾರ್ಗ ಕ್ಷೇತ್ರಗಳನ್ನು ಮರುಬರೆಯುತ್ತದೆ. |
| `rewrite_notebook_paths` | ನೋಟ್‌ಬುಕ್ JSON‌ನಲ್ಲಿರುವ Markdown ಸೆಲ್‌ಗಳು | ಪ್ರತಿ Markdown ಸೆಲ್‌ಗೆ Markdown ಮಾರ್ಗ ಮರುಬರಹವನ್ನು ಅನ್ವಯಿಸುತ್ತದೆ ಮತ್ತು Markdown ಅಲ್ಲದ ಸೆಲ್‌ಗಳನ್ನು ಹಾಗೆಯೇ ಬಿಡುತ್ತದೆ. |

ಈ `policy` ಆರ್ಗ್ಯುಮೆಂಟ್ ಕೆಳಗಿನ ಕ್ಷೇತ್ರಗಳನ್ನು ಹೊಂದಿರುವ ನಿಘಂಟಾಗಿರಬಹುದು:

| ಕ್ಷೇತ್ರ | ಅಗತ್ಯವಿದೆ | ಉದ್ದೇಶ |
| --- | --- | --- |
| `language_code` | ಹೌದು | ಗುರಿ ಭಾಷೆಯ ಕೋಡ್, ಉದಾಹರಣೆಗೆ `"ko"` ಅಥವಾ `"pt-BR"`. |
| `root_dir` | ಇಲ್ಲ | ಮೂಲ ಯೋಜನೆಯ ರೂಟ್. ಡೀಫಾಲ್ಟ್ `"."`. |
| `translations_dir` | ಇಲ್ಲ | ಪಠ್ಯ ಅನುವಾದದ ಔಟ್‌ಪುಟ್ ಡೈರೆಕ್ಟರಿ. ಡೀಫಾಲ್ಟ್ `translations` ಅಡಿಯಲ್ಲಿ `root_dir`. |
| `translated_images_dir` | ಇಲ್ಲ | ಅನುವಾದಿತ ಚಿತ್ರಗಳ ಔಟ್‌ಪುಟ್ ಡೈರೆಕ್ಟರಿ. ಡೀಫಾಲ್ಟ್ `translated_images` ಅಡಿಯಲ್ಲಿ `root_dir`. |
| `translation_types` | ಇಲ್ಲ | ಸಕ್ರಿಯಗೊಳಿಸಿದ ಅನುವಾದ ಪ್ರಕಾರಗಳು. ಡೀಫಾಲ್ಟ್ Markdown, ನೋಟ್‌ಬುಕ್‌ಗಳು ಮತ್ತು ಚಿತ್ರಗಳು. |
| `lang_subdir` | ಇಲ್ಲ | ಪ್ರತಿ ಭಾಷಾ ಫೋಲ್ಡರ್‌ನಲ್ಲಿನ ಐಚ್ಛಿಕ ಉಪಡೈರೆಕ್ಟರಿ. |

## ಯೋಜನೆಯ ಅನುವಾದ ನಿಯತಾಂಕಗಳು

| ನಿಯತಾಂಕ | ಪ್ರಕಾರ | ಡೀಫಾಲ್ಟ್ | ಉದ್ದೇಶ |
| --- | --- | --- | --- |
| `language_codes` | `str` | ಅಗತ್ಯವಿದೆ | ಸ್ಪೇಸ್‌ನಿಂದ ಬೇರ್ಪಡಿಸಿದ ಗುರಿ ಭಾಷೆಯ ಕೋಡ್‌ಗಳು, ಉದಾಹರಣೆಗೆ `"ko ja fr"`, ಅಥವಾ `"all"`. ಅಲಿಯಾಸ್ ಕೋಡ್‌ಗಳನ್ನು ಪ್ರಮಾಣಿತ BCP 47 ಮೌಲ್ಯಗಳಿಗೆ ಸಾಮಾನ್ಯೀಕರಿಸಲಾಗುತ್ತದೆ. |
| `root_dir` | `str` | `"."` | ಒಂದೇ ಅನುವಾದ ಗುರಿಗಾಗಿ ಯೋಜನೆಯ ರೂಟ್. ಯಾವಾಗ ನಿರ್ಲಕ್ಷಿಸಲಾಗುತ್ತದೆ `root_dirs` ಅಥವಾ `groups` ಒದಗಿಸಿದರೆ. |
| `source` | `str \| Path \| None` | `None` | ಇದಕ್ಕೆ ಅಲಿಯಾಸ್ `root_dir` ಒಂದೇ ಅನುವಾದ ಗುರಿಗಾಗಿ. |
| `update` | `bool` | `False` | ಆಯ್ದ ಭಾಷೆಗಳಿಗೆ ಈಗಿರುವ ಅನುವಾದಗಳನ್ನು ಅಳಿಸಿ, ಮರುಸೃಷ್ಟಿಸಿ. |
| `images` | `bool` | `False` | ಇದರೊಂದಿಗೆ ಚಿತ್ರ ಅನುವಾದವನ್ನು ಸೇರಿಸಿ [ಸಂರಚಿಸಲಾದ ಪೂರೈಕೆದಾರ](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | Markdown ಅನುವಾದವನ್ನು ಸೇರಿಸಿ. |
| `notebook` | `bool` | `False` | Jupyter ನೋಟ್‌ಬುಕ್ ಅನುವಾದವನ್ನು ಸೇರಿಸಿ. |
| `debug` | `bool` | `False` | ಡೀಬಗ್ ಲಾಗಿಂಗ್ ಸಕ್ರಿಯಗೊಳಿಸಿ. |
| `save_logs` | `bool` | `False` | DEBUG-ಮಟ್ಟದ ಲಾಗ್ ಫೈಲ್‌ಗಳನ್ನು ರೂಟ್‌ನಲ್ಲಿರುವ `logs/` ಡೈರೆಕ್ಟರಿಯಲ್ಲಿ ಉಳಿಸಿ. |
| `yes` | `bool` | `True` | ಪ್ರೋಗ್ರಾಮ್ಯಾಟಿಕ್ ಮತ್ತು CI ಬಳಕೆಗಾಗಿ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ದೃಢೀಕರಿಸಿ. |
| `add_disclaimer` | `bool` | `False` | ಅನುವಾದಿತ Markdown ಮತ್ತು ನೋಟ್‌ಬುಕ್‌ಗಳಿಗೆ ಯಂತ್ರ ಅನುವಾದದ ಹಕ್ಕುತ್ಯಾಗಗಳನ್ನು ಸೇರಿಸಿ. |
| `translations_dir` | `str \| None` | `None` | ಕಸ್ಟಮ್ ಪಠ್ಯ ಅನುವಾದ ಔಟ್‌ಪುಟ್ ಡೈರೆಕ್ಟರಿ. ಸಾಪೇಕ್ಷ ಮಾರ್ಗಗಳನ್ನು ಪ್ರತಿ ರೂಟ್‌ಗೆ ಸಂಬಂಧಿಸಿ ಪರಿಹರಿಸಲಾಗುತ್ತದೆ. |
| `output` | `str \| Path \| None` | `None` | ಇದಕ್ಕೆ ಅಲಿಯಾಸ್ `translations_dir`. |
| `image_dir` | `str \| None` | `None` | ಕಸ್ಟಮ್ ಅನುವಾದಿತ ಚಿತ್ರಗಳ ಔಟ್‌ಪುಟ್ ಡೈರೆಕ್ಟರಿ. ಸಾಪೇಕ್ಷ ಮಾರ್ಗಗಳನ್ನು ಪ್ರತಿ ರೂಟ್‌ಗೆ ಸಂಬಂಧಿಸಿ ಪರಿಹರಿಸಲಾಗುತ್ತದೆ. |
| `root_dirs` | `Iterable[str] \| None` | `None` | ಒಂದೇ ಔಟ್‌ಪುಟ್ ಸೆಟ್ಟಿಂಗ್‌ಗಳನ್ನು ಹಂಚಿಕೊಳ್ಳುವ ಬಹು ರೂಟ್‌ಗಳು. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | ಸ್ಪಷ್ಟವಾದ `(root_dir, translations_dir)` ಜೋಡಿಗಳು. ಇದಕ್ಕೆ ಆದ್ಯತೆ ನೀಡಲಾಗುತ್ತದೆ `root_dirs`. |
| `repo_url` | `str \| None` | `None` | README ಭಾಷಾ ಪಟ್ಟಿಯ ಮಾರ್ಗದರ್ಶನವನ್ನು ಪ್ರದರ್ಶಿಸುವಾಗ ಬಳಸುವ ರೆಪೊಸಿಟರಿ URL. |
| `glossaries` | `Iterable[str] \| None` | `None` | ಅನುವಾದದ ವೇಳೆ ಹಾಗೆಯೇ ಉಳಿಸಬೇಕಾದ ಪದಕೋಶದ ಪದಗಳು. ನಕಲಿ ಮತ್ತು ಖಾಲಿ ಪದಗಳನ್ನು ಸಾಮಾನ್ಯೀಕರಿಸಲಾಗುತ್ತದೆ. |
| `dry_run` | `bool` | `False` | ಫೈಲ್‌ಗಳನ್ನು ಬರೆಯದೆ ಅನುವಾದದ ಪ್ರಮಾಣವನ್ನು ಅಂದಾಜಿಸಿ, ಸ್ಥಳಾಂತರದ ನಡವಳಿಕೆಯನ್ನು ಪೂರ್ವವೀಕ್ಷಿಸಿ. |
| `concurrency` | `int` | `1` | ಗರಿಷ್ಠ ಸಮಕಾಲೀನ ಪಠ್ಯ ಫೈಲ್/ಪ್ರತಿ ಹಂತದೊಳಗಿನ ಭಾಷಾ ಅನುವಾದಗಳು. ಧನಾತ್ಮಕ ಪೂರ್ಣಾಂಕವಾಗಿರಬೇಕು; ಚಿತ್ರಗಳ ಸಮಕಾಲೀನತೆಯನ್ನು ಇದು ಬದಲಾಯಿಸುವುದಿಲ್ಲ. |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | Markdown ತುಣುಕುಗಳ ಮರುಪಡೆಯುವಿಕೆಗಾಗಿ ಐಚ್ಛಿಕ Azure ನಿಯೋಜನೆ ಹೆಸರುಗಳು ಮತ್ತು ಎಲ್ಲಾ ರನ್‌ಗಳಿಗೆ ಅನ್ವಯಿಸುವ ಬಜೆಟ್. |
| `include` | `Iterable[str] \| None` | `None` | ಒದಗಿಸಿದ ಯಾವುದೇ glob‌ಗೆ ಹೊಂದುವ ಮೂಲ ಮಾರ್ಗಗಳನ್ನು ಸೇರಿಸಿ. |
| `exclude` | `Iterable[str] \| None` | `None` | ಒದಗಿಸಿದ ಯಾವುದೇ glob‌ಗೆ ಹೊಂದುವ ಮೂಲ ಮಾರ್ಗಗಳನ್ನು ಹೊರತುಪಡಿಸಿ. ಪರಿಹರಿಸಲಾದ ಔಟ್‌ಪುಟ್ ಟ್ರೀ ಮೂಲದೊಳಗೆ ನೆಸ್ಟ್ ಆಗಿದ್ದರೆ ಅದನ್ನು ಯಾವಾಗಲೂ ಹೊರತುಪಡಿಸಲಾಗುತ್ತದೆ. |
| `context` | `str \| None` | `None` | ಕಡ್ಡಾಯ ಸಿಂಟ್ಯಾಕ್ಸ್ ನಿಯಮಗಳ ನಂತರ ಅನ್ವಯಿಸುವ ಪರಿಭಾಷೆ ಮತ್ತು ಶೈಲಿಯ ಮಾರ್ಗದರ್ಶನ. |
| `context_file` | `str \| Path \| None` | `None` | ಅನುವಾದದ ಸಂದರ್ಭ ಹೊಂದಿರುವ UTF-8 ಫೈಲ್. ಯಾವಾಗ `context` ಅನ್ನೂ ಹೊಂದಿಸಿದರೆ, ಫೈಲ್‌ನ ವಿಷಯವನ್ನು ಅದರ ನಂತರ ಸೇರಿಸಲಾಗುತ್ತದೆ. |
| `progress_callback` | `Callable \| None` | `None` | ಸ್ವೀಕರಿಸುವುದು `co-op.translation.event.v1` ಆಬ್ಜೆಕ್ಟ್‌ಗಳು. |
| `json_events_path` | `str \| Path \| None` | `None` | NDJSON ಆಗಿ ಪ್ರಗತಿ ಈವೆಂಟ್‌ಗಳನ್ನು ಬರೆಯುತ್ತದೆ. ಡ್ರೈ ರನ್‌ನಲ್ಲಿ ನಿಷ್ಕ್ರಿಯವಾಗಿರುತ್ತದೆ. |
| `plan_json_path` | `str \| Path \| None` | `None` | ಒಂದು `co-op.translation.plan.v1` ಯೋಜನೆಯನ್ನು ಬರೆಯುತ್ತದೆ; ಡ್ರೈ ರನ್‌ನಲ್ಲಿಯೂ ಸಹ. |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | ಹಂತಹಂತದ Markdown ನವೀಕರಣಗಳಿಗಾಗಿ ಐಚ್ಛಿಕವಾಗಿ ಸ್ವೀಕರಿಸಲಾದ ಬೇಸ್‌ಲೈನ್ ಮತ್ತು ಅಭ್ಯರ್ಥಿ ಸ್ಥಿರೀಕರಣ ಅಡಾಪ್ಟರ್. ಇದನ್ನು ಒದಗಿಸದಿದ್ದರೆ, ಈಗಿರುವ ಪೂರ್ಣ-ಫೈಲ್ ನಡವಳಿಕೆಯೇ ಉಳಿಯುತ್ತದೆ. |

## ಪರಿಶೀಲನೆ ನಿಯತಾಂಕಗಳು

`run_review` ಉದ್ದೇಶಪೂರ್ವಕವಾಗಿ ಪ್ರತಿಬಿಂಬಿಸುತ್ತದೆ `run_translation` ಸಿಗ್ನೇಚರ್ ಅನ್ನು ಸಾಧ್ಯವಾದಷ್ಟು ಹೋಲುವಂತೆ, ಇದರಿಂದ ಅನುವಾದ ಮತ್ತು ಪರಿಶೀಲನಾ ಕಾರ್ಯವಿಧಾನಗಳ ನಡುವೆ ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಕನಿಷ್ಠ ಶಾಖೀಕರಣದೊಂದಿಗೆ ಬದಲಾಯಿಸಬಹುದು.

| ನಿಯತಾಂಕ | ಪ್ರಕಾರ | ಡೀಫಾಲ್ಟ್ | ಉದ್ದೇಶ |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | ಪರಿಶೀಲಿಸಬೇಕಾದ ಗುರಿ ಭಾಷೆಯ ಫೋಲ್ಡರ್‌ಗಳು. ಸ್ಪೇಸ್‌ನಿಂದ ಬೇರ್ಪಡಿಸಿದ ಸ್ಟ್ರಿಂಗ್‌ಗಳು ಮತ್ತು ಇಟರೇಬಲ್‌ಗಳನ್ನು ಸ್ವೀಕರಿಸಲಾಗುತ್ತದೆ. `"all"` ಪತ್ತೆಯಾದ ಪ್ರತಿಯೊಂದು ಅನುವಾದ ಭಾಷೆಯನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ. |
| `root_dir` | `str` | `"."` | ಒಂದೇ ಪರಿಶೀಲನಾ ಗುರಿಗಾಗಿ ಯೋಜನೆಯ ರೂಟ್. ಯಾವಾಗ ನಿರ್ಲಕ್ಷಿಸಲಾಗುತ್ತದೆ `root_dirs` ಅಥವಾ `groups` ಒದಗಿಸಿದರೆ. |
| `markdown` | `bool` | `False` | Markdown ಮತ್ತು MDX ಮೂಲ ಫೈಲ್‌ಗಳನ್ನು ಸೇರಿಸಿ. |
| `notebook` | `bool` | `False` | Jupyter ನೋಟ್‌ಬುಕ್ ಮೂಲ ಫೈಲ್‌ಗಳನ್ನು ಸೇರಿಸಿ. |
| `images` | `bool` | `False` | ಅನುವಾದ ಆಯ್ಕೆಗಳೊಂದಿಗೆ ಸಮಾನತೆಗಾಗಿ ಮೀಸಲಿಡಲಾಗಿದೆ. ಚಿತ್ರಗಳಿಗೆ ಲಿಂಕ್ ಉಲ್ಲೇಖಗಳನ್ನು Markdown‌ನಿಂದ ಪರಿಶೀಲಿಸಲಾಗುತ್ತದೆ. |
| `translations_dir` | `str \| None` | `None` | ಕಸ್ಟಮ್ ಪಠ್ಯ ಅನುವಾದ ಔಟ್‌ಪುಟ್ ಡೈರೆಕ್ಟರಿ. ಸಾಪೇಕ್ಷ ಮಾರ್ಗಗಳನ್ನು ಪ್ರತಿ ರೂಟ್‌ಗೆ ಸಂಬಂಧಿಸಿ ಪರಿಹರಿಸಲಾಗುತ್ತದೆ. |
| `include` | `Iterable[str] \| None` | `None` | ಒದಗಿಸಿದ ಯಾವುದೇ glob‌ಗೆ ಹೊಂದುವ ಮೂಲ ಮಾರ್ಗಗಳನ್ನು ಸೇರಿಸಿ. |
| `exclude` | `Iterable[str] \| None` | `None` | ಒದಗಿಸಿದ ಯಾವುದೇ glob‌ಗೆ ಹೊಂದುವ ಮೂಲ ಮಾರ್ಗಗಳನ್ನು ಹೊರತುಪಡಿಸಿ. ನೆಸ್ಟೆಡ್ ಔಟ್‌ಪುಟ್ ಟ್ರೀ ಅನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಹೊರತುಪಡಿಸಲಾಗುತ್ತದೆ. |
| `root_dirs` | `Iterable[str] \| None` | `None` | ಒಂದೇ ಔಟ್‌ಪುಟ್ ಸೆಟ್ಟಿಂಗ್‌ಗಳನ್ನು ಹಂಚಿಕೊಳ್ಳುವ ಬಹು ರೂಟ್‌ಗಳು. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | ಸ್ಪಷ್ಟವಾದ `(root_dir, translations_dir)` ಜೋಡಿಗಳು. ಇದಕ್ಕೆ ಆದ್ಯತೆ ನೀಡಲಾಗುತ್ತದೆ `root_dirs`. |
| `changed_from` | `str \| None` | `None` | ಪರಿಶೀಲನೆಯನ್ನು ಬದಲಾಗಿರುವ ಮೂಲ ಫೈಲ್‌ಗಳಿಗೆ ಮಾತ್ರ ಸೀಮಿತಗೊಳಿಸುವ Git ref. |
| `readme_only` | `bool` | `False` | ಇದನ್ನು ಮಾತ್ರ ಪರಿಶೀಲಿಸಿ `README.md` ಪ್ರತಿ ಮೂಲ ರೂಟ್‌ನ ಅಡಿಯಲ್ಲಿ. ಮೂಲ README ಇಲ್ಲದಿದ್ದರೆ `ValueError`. |
| `output_format` | `str` | `"text"` | ಪರಿಶೀಲನೆಯ ಔಟ್‌ಪುಟ್ ಸ್ವರೂಪ. ಬೆಂಬಲಿತ ಮೌಲ್ಯಗಳು `"text"`, `"github"`, ಮತ್ತು `"json"`. |
| `fail_on_warnings` | `bool` | `False` | ದೋಷಗಳ ಜೊತೆಗೆ ಎಚ್ಚರಿಕೆಗಳನ್ನೂ ವೈಫಲ್ಯಗಳೆಂದು ಪರಿಗಣಿಸಿ. |
| `debug` | `bool` | `False` | ಡೀಬಗ್ ಲಾಗಿಂಗ್ ಸಕ್ರಿಯಗೊಳಿಸಿ. |
| `save_logs` | `bool` | `False` | DEBUG-ಮಟ್ಟದ ಲಾಗ್ ಫೈಲ್‌ಗಳನ್ನು ರೂಟ್‌ನಲ್ಲಿರುವ `logs/` ಡೈರೆಕ್ಟರಿಯಲ್ಲಿ ಉಳಿಸಿ. |

ಇವುಗಳಲ್ಲಿ ಯಾವುದೂ ಇಲ್ಲದಿದ್ದರೆ `markdown`, `notebook`, ಅಥವಾ `images` ಹೊಂದಿಸಿದರೆ, ಅನ್ವಯವಾಗುವಲ್ಲಿ API Markdown, ನೋಟ್‌ಬುಕ್‌ಗಳು ಮತ್ತು ಚಿತ್ರಗಳ ಲಿಂಕ್ ಉಲ್ಲೇಖಗಳನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ. ಪರಿಶೀಲನೆಯು LLM ಪೂರೈಕೆದಾರರನ್ನು ಕರೆಯುವುದಿಲ್ಲ ಮತ್ತು API ಕೀಗಳ ಅಗತ್ಯವಿಲ್ಲ.

JSON ಪರಿಶೀಲನಾ ಔಟ್‌ಪುಟ್ ಬಳಸುವುದು `co-op.translation.verification.v1`. ಇದು ವರದಿ ಮಾಡುವವು
ಪರಿಹರಿಸಲಾದ ಮೂಲ ಫೈಲ್‌ಗಳು ಮತ್ತು ಭಾಷೆಗಳು, ಸ್ಥಿತಿ ಮತ್ತು ಸಮಸ್ಯೆಗಳ ಎಣಿಕೆಗಳು, ಹಾಗೆಯೇ ಕೆಳಗಿನವುಗಳಿಗಾಗಿ ಬೂಲಿಯನ್ ಮೌಲ್ಯಗಳು:
ಮೂಲದ ತಾಜಾತನ, Markdown ರಚನೆ, ಪೂರ್ಣತೆಯ ಅಂದಾಜು, ಸಂರಕ್ಷಿತ
ಲಿಟರಲ್‌ಗಳು ಮತ್ತು ಲಿಂಕ್‌ಗಳು; ನಂತರ ರಚನಾತ್ಮಕ ಸಮಸ್ಯೆಯ ದಾಖಲೆಗಳು. ಕಾಣೆಯಾದ ಬ್ಲಾಕ್‌ಗಳು,
ನಕಲಿ ಬ್ಲಾಕ್‌ಗಳು ಮತ್ತು ಅನುವಾದವಾಗದೆ ಉಳಿದಿರುವಂತೆ ತೋರುವ ಗದ್ಯದ ಪತ್ತೆಗೆ ನಿರ್ಣಾಯಕ
ಹ್ಯೂರಿಸ್ಟಿಕ್‌ಗಳನ್ನು ಬಳಸಲಾಗುತ್ತದೆ. ಈ ಪರಿಶೀಲನೆಗಳು ಸಂಭವನೀಯ ಹಾನಿ ಅಥವಾ ಲೋಪಗಳನ್ನು ಗುರುತಿಸುತ್ತವೆ; ಅವು
ಭಾಷಾ ನಿಖರತೆ ಅಥವಾ ಶೈಲಿಯ ಗುಣಮಟ್ಟವನ್ನು ಅಳೆಯುವುದಿಲ್ಲ.

## ಸಂರಚನಾ ಅವಶ್ಯಕತೆಗಳು

ಪೂರೈಕೆದಾರ-ಆಧಾರಿತ ಅನುವಾದ APIಗಳಿಗೆ ಅನುವಾದಿಸುವ ಮೊದಲು ಪೂರೈಕೆದಾರರ ಸಂರಚನೆ ಅಗತ್ಯವಿದೆ:

- Markdown ಮತ್ತು ನೋಟ್‌ಬುಕ್ ಅನುವಾದಕ್ಕೆ LLM ಪೂರೈಕೆದಾರರ ಅಗತ್ಯವಿದೆ. Azure OpenAI, OpenAI ಅಥವಾ Anthropic ಅನ್ನು ಸಂರಚಿಸಿ.
- ಚಿತ್ರ ಅನುವಾದವು ಇದನ್ನು ಬಳಸುತ್ತದೆ [ಸಂರಚಿಸಲಾದ ಚಿತ್ರ ಪೂರೈಕೆದಾರ](configuration.md#azure-ai-vision).
- `run_translation` ಯೋಜನೆಯ ಅನುವಾದ ಪ್ರಾರಂಭವಾಗುವ ಮೊದಲು ಹಗುರವಾದ ಸಂಪರ್ಕ ಪರಿಶೀಲನೆಗಳನ್ನು ನಡೆಸುತ್ತದೆ.
- ಏಜೆಂಟ್-ಸಹಾಯಕ `start_*_agent_translation` ಮತ್ತು `finish_*_agent_translation` APIಗಳು Co-op Translator‌ನ LLM ಪೂರೈಕೆದಾರರನ್ನು ಕರೆಯುವುದಿಲ್ಲ. ಹೋಸ್ಟ್ ಅಪ್ಲಿಕೇಶನ್ ಅಥವಾ MCP ಏಜೆಂಟ್ ಸಿದ್ಧಪಡಿಸಿದ ತುಣುಕುಗಳನ್ನು ಅನುವಾದಿಸುತ್ತದೆ.
- `rewrite_markdown_paths`, `rewrite_notebook_paths`, ಮತ್ತು `run_review` ನಿರ್ಣಾಯಕವಾಗಿದ್ದು, ಪೂರೈಕೆದಾರರ ರುಜುವಾತುಗಳ ಅಗತ್ಯವಿಲ್ಲ.

ಅಗತ್ಯವಿರುವ Azure OpenAI ಪರಿಸರ ವೇರಿಯೇಬಲ್‌ಗಳು:

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

ಅಗತ್ಯವಿರುವ OpenAI ಪರಿಸರ ವೇರಿಯೇಬಲ್‌ಗಳು:

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

ಅಗತ್ಯವಿರುವ Anthropic ಪರಿಸರ ವೇರಿಯೇಬಲ್‌ಗಳು:

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` ಮತ್ತು `ANTHROPIC_MAX_TOKENS` ಐಚ್ಛಿಕವಾಗಿವೆ. Co-op Translator 0.22.0 ರಿಂದ ಎಲ್ಲ ಪೂರೈಕೆದಾರರಿಗೂ Microsoft Agent Framework ಡೀಫಾಲ್ಟ್ ಮಾದರಿ ಕ್ಲೈಂಟ್ ಆಗಿದೆ. Semantic Kernel ಅನ್ನು ತಾತ್ಕಾಲಿಕವಾಗಿ ಇನ್ನೂ ಆಯ್ಕೆ ಮಾಡಬಹುದು `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`, ಆದರೆ ಹಾಗೆ ಮಾಡಿದರೆ ಬಳಕೆಯಿಂದ ತೆಗೆದುಹಾಕುವ ಎಚ್ಚರಿಕೆ ಹೊರಡುತ್ತದೆ; ಹಂತ ಹಂತದ ತೆಗೆದುಹಾಕುವ ಯೋಜನೆಗಾಗಿ ನೋಡಿ [ಸಂರಚನೆ](configuration.md#model-client-backend) .

ಚಿತ್ರಗಳಿಗೆ ಡೀಫಾಲ್ಟ್ [Azure OpenAI ಮೇಲಿನ GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai). ಬದಲಿಗೆ ಪ್ರತ್ಯೇಕ OCR ಬಳಸಲು, Document Intelligence Read ಅನ್ನು ಈ ಕೆಳಗಿನಂತೆ ಸಂರಚಿಸಿ.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` ನಿರ್ಧಾರಾತ್ಮಕವಾಗಿದ್ದು, LLM ಅಥವಾ Azure AI Vision ಸಂರಚನೆಯ ಅಗತ್ಯವಿಲ್ಲ.

## ನಡವಳಿಕೆಯ ಟಿಪ್ಪಣಿಗಳು

- ವಿಷಯ ಅನುವಾದ APIಗಳು ಅನುವಾದವನ್ನು ಪ್ರಾಜೆಕ್ಟ್ ಪಥ ಮರುಬರಹದಿಂದ ಪ್ರತ್ಯೇಕವಾಗಿರಿಸುತ್ತವೆ. ಕರೆ ಮಾಡಿ `rewrite_markdown_paths` ಅಥವಾ `rewrite_notebook_paths` ಅನುವಾದಿತ ವಿಷಯಕ್ಕೆ ಗುರಿ ಸ್ಥಳಕ್ಕೆ ಅನುಗುಣವಾಗಿ ಪ್ರಾಜೆಕ್ಟ್-ಸಾಪೇಕ್ಷ ಲಿಂಕ್‌ಗಳನ್ನು ಹೊಂದಿಸಬೇಕಾದಾಗ ಸ್ಪಷ್ಟವಾಗಿ.
- ಪ್ರಾಜೆಕ್ಟ್ ಆರ್ಕೆಸ್ಟ್ರೇಶನ್ APIಗಳು ವಿಷಯ ಅನುವಾದದ ಸುತ್ತ ಪ್ರಾಜೆಕ್ಟ್ ನಡವಳಿಕೆಯನ್ನು ಸೇರಿಸುತ್ತವೆ; ಇದರಲ್ಲಿ ಫೈಲ್‌ಗಳ ಪತ್ತೆ, ಬರವಣಿಗೆ, ಪಥ ಮರುಬರಹ, ಮೆಟಾಡೇಟಾ, ಸ್ವಚ್ಛಗೊಳಿಸುವಿಕೆ ಮತ್ತು ಐಚ್ಛಿಕ ಹಕ್ಕುತ್ಯಾಗಗಳು ಸೇರಿವೆ.
- `run_translation` CLI ಬಳಸುವ ಅದೇ Rich-ಆಧಾರಿತ ವರದಿಗಾರ ಮೂಲಕ ಪ್ರಗತಿ ಮತ್ತು ಅಂದಾಜಿನ ಸಾರಾಂಶಗಳನ್ನು ಮುದ್ರಿಸುತ್ತದೆ. ಸಂವಾದಾತ್ಮಕವಲ್ಲದ ಔಟ್‌ಪುಟ್ ಸರಳ ಪಠ್ಯಕ್ಕೆ ಹಿಂತಿರುಗುತ್ತದೆ.
- `dry_run=True` ವರ್ಚುವಲ್ README ನವೀಕರಣಗಳನ್ನು ಬಳಸಿಕೊಂಡು ಅಂದಾಜುಗಳನ್ನು ಲೆಕ್ಕಹಾಕುತ್ತದೆ; ಆದರೆ README ಅಥವಾ ಅನುವಾದ ಫೈಲ್‌ಗಳನ್ನು ಬರೆಯುವುದಿಲ್ಲ.
- `groups` ಅನುಕ್ರಮವಾಗಿ ಪ್ರಕ್ರಿಯೆಗೊಳ್ಳುತ್ತವೆ. ಕೆಲಸ ಪ್ರಾರಂಭವಾಗುವ ಮೊದಲು ಒಟ್ಟು ಅಂದಾಜನ್ನು ಮುದ್ರಿಸಲಾಗುತ್ತದೆ.
- ಚಿತ್ರ ಅನುವಾದವನ್ನು ಆಯ್ಕೆ ಮಾಡಿದಾಗ, ಅನುವಾದ ಪ್ರಾರಂಭವಾಗುವ ಮೊದಲು Vision ಸಂರಚನೆ ಇಲ್ಲದಿದ್ದರೆ ದೋಷ ಉಂಟಾಗುತ್ತದೆ.
- ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ ಅಲಿಯಾಸ್-ಆಧಾರಿತ ಭಾಷಾ ಫೋಲ್ಡರ್‌ಗಳನ್ನು ಪತ್ತೆಹಚ್ಚಲಾಗುತ್ತದೆ ಮತ್ತು ರನ್‌ನ ಭಾಗವಾಗಿ ಅವುಗಳನ್ನು ಅಧಿಕೃತ ಭಾಷಾ ಫೋಲ್ಡರ್ ಹೆಸರುಗಳಿಗೆ ಸ್ಥಳಾಂತರಿಸಬಹುದು.
- `run_review` ಅನುವಾದಿತ ಫೈಲ್‌ಗಳು ಇಲ್ಲದಿದ್ದರೆ, ಅನುವಾದ ಮೆಟಾಡೇಟಾ ಇಲ್ಲದಿದ್ದರೆ ಅಥವಾ ಹಳೆಯದಾಗಿದ್ದರೆ, Markdown ಮುಂಭಾಗದ ವಿಷಯವು ತಪ್ಪಾಗಿ ರೂಪುಗೊಂಡಿದ್ದರೆ/ಕೋಡ್ ಫೆನ್ಸ್‌ಗಳು, ಮತ್ತು ಅನುವಾದಿತ ನೋಟ್‌ಬುಕ್ JSON ಅಮಾನ್ಯವಾಗಿದ್ದರೆ ವಿಫಲಗೊಳ್ಳುತ್ತದೆ.
- `run_review` ಸ್ಥಳೀಯ Markdown ಮತ್ತು ಚಿತ್ರ ಲಿಂಕ್‌ಗಳ ಗುರಿಗಳು ಇಲ್ಲದಿರುವುದನ್ನು ಪೂರ್ವನಿಯೋಜಿತವಾಗಿ ಎಚ್ಚರಿಕೆಗಳಾಗಿ ವರದಿ ಮಾಡುತ್ತದೆ.

## ಆಂತರಿಕ ಕರೆ ಮಾರ್ಗ

API, CLI ಬಳಸುವ ಅದೇ ಕೋರ್ ಅನುಷ್ಠಾನಕ್ಕೆ ಕಾರ್ಯವನ್ನು ಒಪ್ಪಿಸುತ್ತದೆ:

ಅನುವಾದ:

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`ಅಥವಾ `translate_image_content` ಮೆಮೊರಿಯಲ್ಲಿನ ಅನುವಾದಕ್ಕಾಗಿ.
2. `co_op_translator.api.translation.rewrite_markdown_paths` ಅಥವಾ `rewrite_notebook_paths` ಸ್ಪಷ್ಟ ಪಥದ ನಂತರದ ಪ್ರಕ್ರಿಯೆಗಾಗಿ.
3. `co_op_translator.api.translation.run_translation` ಸಂಪೂರ್ಣ ಪ್ರಾಜೆಕ್ಟ್ ಆರ್ಕೆಸ್ಟ್ರೇಶನ್‌ಗಾಗಿ.
4. `co_op_translator.config.Config`, `LLMConfig`ಮತ್ತು `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. Markdown, ನೋಟ್‌ಬುಕ್‌ಗಳು ಮತ್ತು ಚಿತ್ರಗಳಿಗಾಗಿ ಕೇಂದ್ರೀಕೃತ ಪ್ರಾಜೆಕ್ಟ್ ಅನುವಾದ ಮಿಕ್ಸಿನ್‌ಗಳು.
8. ಇದರ ಅಡಿಯಲ್ಲಿನ Markdown, ನೋಟ್‌ಬುಕ್, ಪಠ್ಯ ಮತ್ತು ಚಿತ್ರ ಅನುವಾದಕಗಳು `co_op_translator.core`.

ಪರಿಶೀಲನೆ:

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. ಇದರ ಅಡಿಯಲ್ಲಿನ ನಿರ್ಧಾರಾತ್ಮಕ ತಪಾಸಣೆಗಳು `co_op_translator.review.checks`

ನಿರ್ವಹಣೆಗಾರರಿಗೆ ಕೆಳಗಿನ ತರಗತಿಗಳು ಉಪಯುಕ್ತವಾಗಿವೆ, ಆದರೆ ಪ್ಯಾಕೇಜ್-ಮಟ್ಟದ ಸ್ಥಿರ APIಯ ಭಾಗವಾಗಿ ರಫ್ತು ಮಾಡಲಾಗುವುದಿಲ್ಲ.

| ತರಗತಿ | ಮಾಡ್ಯೂಲ್ | ಜವಾಬ್ದಾರಿ |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | ಪ್ರಾಜೆಕ್ಟ್-ಮಟ್ಟದ ಅನುವಾದ, ಡೈರೆಕ್ಟರಿ ನಿರ್ವಹಣೆ, ಪ್ರತಿ ಭಾಷೆಯ ಮೆಟಾಡೇಟಾ ಸಾಮಾನ್ಯೀಕರಣ ಮತ್ತು Markdown, ನೋಟ್‌ಬುಕ್ ಹಾಗೂ ಚಿತ್ರ ಅನುವಾದಕರಿಗೆ ಕಾರ್ಯಹಸ್ತಾಂತರವನ್ನು ಸಂಯೋಜಿಸುತ್ತದೆ. |
| `TranslationManager` | `co_op_translator.core.project.translation` | Markdown, ನೋಟ್‌ಬುಕ್‌ಗಳು, ಚಿತ್ರಗಳು, ಹಳೆಯದಾದವುಗಳ ಪತ್ತೆ ಮತ್ತು ಅನುವಾದ ಮೆಟಾಡೇಟಾ ನವೀಕರಣಗಳಿಗಾಗಿ ಅಸಿಂಕ್ ಫೈಲ್ ಪ್ರಕ್ರಿಯೆ ಕಾರ್ಯವನ್ನು ನಿರ್ವಹಿಸುತ್ತದೆ. |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | Markdown ಫೈಲ್‌ಗಳ ಓದುವಿಕೆ, ವಿಷಯ ಅನುವಾದ, ಪಥ ಮರುಬರಹ, ಮೆಟಾಡೇಟಾ, ಹಕ್ಕುತ್ಯಾಗಗಳು ಮತ್ತು ಬರವಣಿಗೆಯನ್ನು ಸಂಯೋಜಿಸುತ್ತದೆ. |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | ನೋಟ್‌ಬುಕ್ ಫೈಲ್‌ಗಳ ಓದುವಿಕೆ, Markdown ಸೆಲ್‌ಗಳ ಅನುವಾದ, ಪಥ ಮರುಬರಹ, ಮೆಟಾಡೇಟಾ, ಹಕ್ಕುತ್ಯಾಗಗಳು ಮತ್ತು ಬರವಣಿಗೆಯನ್ನು ಸಂಯೋಜಿಸುತ್ತದೆ. |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | ಮೂಲ ಚಿತ್ರಗಳ ಪತ್ತೆ, ಚಿತ್ರ ಅನುವಾದ, ಔಟ್‌ಪುಟ್ ಪಥಗಳು, ಮೆಟಾಡೇಟಾ ಮತ್ತು ಬರವಣಿಗೆಯನ್ನು ಸಂಯೋಜಿಸುತ್ತದೆ. |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | ಅನುವಾದಿತ Markdown ಜೋಡಿಗಳನ್ನು ಹುಡುಕುತ್ತದೆ, ಅನುವಾದದ ಗುಣಮಟ್ಟವನ್ನು ಮೌಲ್ಯಮಾಪನ ಮಾಡುತ್ತದೆ ಮತ್ತು ಕಡಿಮೆ ವಿಶ್ವಾಸಾರ್ಹತೆಯ ದುರಸ್ತಿ ಕಾರ್ಯಪ್ರವಾಹಗಳಿಗಾಗಿ ವಿಶ್ವಾಸಾರ್ಹತೆ ಮೆಟಾಡೇಟಾವನ್ನು ಓದುತ್ತದೆ. |
| `ReviewRunner` | `co_op_translator.review.runner` | ಮೂಲ ಫೈಲ್‌ಗಳು, ಗುರಿ ಭಾಷೆಗಳು ಮತ್ತು ಸಂರಚಿಸಿದ ಅನುವಾದ ಮೂಲಗಳಾದ್ಯಂತ ನಿರ್ಧಾರಾತ್ಮಕ ಪರಿಶೀಲನಾ ತಪಾಸಣೆಗಳನ್ನು ಸಂಯೋಜಿಸುತ್ತದೆ. |
| `ReviewTarget` | `co_op_translator.review.targets` | ಮೂಲ ರೂಟ್ ಮತ್ತು ಆ ರೂಟ್‌ಗಾಗಿ ಪರಿಶೀಲಿಸಲಾದ ಅನುವಾದ ಔಟ್‌ಪುಟ್ ಡೈರೆಕ್ಟರಿಯನ್ನು ವಿವರಿಸುತ್ತದೆ. |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | ಪರಂಪರೆಯ ಅಲಿಯಾಸ್ ಭಾಷಾ ಫೋಲ್ಡರ್‌ಗಳನ್ನು ಪತ್ತೆಹಚ್ಚಿ, ಅಧಿಕೃತ BCP 47 ಫೋಲ್ಡರ್ ಸ್ಥಳಾಂತರ ಯೋಜನೆಗಳನ್ನು ಸಿದ್ಧಪಡಿಸುತ್ತದೆ. |
| `Config` | `co_op_translator.config.base_config` | ಲೋಡ್ ಮಾಡುತ್ತದೆ `.env` ಫೈಲ್‌ಗಳನ್ನು ಲೋಡ್ ಮಾಡುತ್ತದೆ ಮತ್ತು ಅಗತ್ಯವಿರುವ LLM ಹಾಗೂ ಐಚ್ಛಿಕ Vision ಪೂರೈಕೆದಾರರು ಸಂರಚಿತರಾಗಿದ್ದಾರೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸುತ್ತದೆ. |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | Azure OpenAI, OpenAI ಅಥವಾ Anthropic ಅನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಪತ್ತೆಹಚ್ಚುತ್ತದೆ, ಅಗತ್ಯ ಪರಿಸರ ಚರಗಳನ್ನು ಮಾನ್ಯಗೊಳಿಸುತ್ತದೆ ಮತ್ತು ಪೂರೈಕೆದಾರರ ಸಂಪರ್ಕ ಪರಿಶೀಲನೆಗಳನ್ನು ನಡೆಸುತ್ತದೆ. |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | ಆಯ್ಕೆಮಾಡಿದ ಚಿತ್ರ ಪೂರೈಕೆದಾರರನ್ನು ಪತ್ತೆಹಚ್ಚಿ, ಚಿತ್ರ ಅನುವಾದಕ್ಕಾಗಿ ಸಂಪರ್ಕ ಪರಿಶೀಲನೆಗಳನ್ನು ನಡೆಸುತ್ತದೆ. |