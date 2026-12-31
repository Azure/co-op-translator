# ಕಾರ್ಯಪ್ರವಾಹ ಆಜ್ಞೆಗಳು

ಯೋಜನೆಯ Python ಪರಿಸರವನ್ನು ಬಳಸಿ ಮತ್ತು ಮೂಲ ರೂಟ್‌ನಿಂದ ಆಜ್ಞೆಗಳನ್ನು ಚಲಾಯಿಸಿ,
ಸ್ಪಷ್ಟವಾದ ರೂಟ್ ಒದಗಿಸದಿದ್ದರೆ. ಉದಾಹರಣೆಯ ಭಾಷೆಗಳ ಬದಲಿಗೆ
ಬಳಕೆದಾರರ ಆಯ್ಕೆಯನ್ನು ಬಳಸಿ.

## ರೆಪೊಸಿಟರಿ ಅನುವಾದ ಮತ್ತು ಸಿಂಕ್ರೊನೈಸೇಶನ್

ಡೀಫಾಲ್ಟ್ ಲೇಔಟ್‌ನಲ್ಲಿರುವ Markdown ಮತ್ತು ನೋಟ್‌ಬುಕ್‌ಗಳಿಗಾಗಿ `translations/<lang>/` ಲೇಔಟ್‌ನಲ್ಲಿ:

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

ಇದನ್ನು ಮಾತ್ರ ಬಳಸಿ `-md` ನೋಟ್‌ಬುಕ್‌ಗಳು ವ್ಯಾಪ್ತಿಯಲ್ಲಿಲ್ಲದಿದ್ದಾಗ. ವಿಷಯ-ಪ್ರಕಾರದ ಫ್ಲ್ಯಾಗ್ ಇಲ್ಲದಿದ್ದರೆ,
ಅನುವಾದದಲ್ಲಿ ಚಿತ್ರಗಳೂ ಸೇರಿರುತ್ತವೆ ಮತ್ತು Vision ಕಾನ್ಫಿಗರೇಶನ್ ಅಗತ್ಯವಿರುತ್ತದೆ.
ಪರಿಶೀಲನಾ CLI Markdown ಮತ್ತು ನೋಟ್‌ಬುಕ್‌ಗಳನ್ನು ಒಟ್ಟಿಗೆ ಪರಿಶೀಲಿಸುತ್ತದೆ; ಇದನ್ನು ಬಳಸಿ `run_review` ಇದರೊಂದಿಗೆ
ಹೆಚ್ಚು ಸೀಮಿತ ಪರಿಶೀಲನೆ ಅಗತ್ಯವಿದ್ದಾಗ ಸ್ಪಷ್ಟ ಪ್ರಕಾರಗಳನ್ನು ಬಳಸಿ. ದೋಷಗಳು ಕಂಡುಬಂದರೆ ಪರಿಶೀಲನೆಯು ಶೂನ್ಯವಲ್ಲದ ನಿರ್ಗಮನ
ಸ್ಥಿತಿಯನ್ನು ವರದಿ ಮಾಡುತ್ತದೆ ಅಥವಾ `RuntimeError` Python ಮೂಲಕ ಎತ್ತುತ್ತದೆ. ವರದಿಯಾದ
ಸಮಸ್ಯೆಗಳನ್ನು ಪರಿಶೀಲಿಸಿದ ನಂತರವೇ ಇದನ್ನು ಕಾರ್ಯಗತಗೊಳಿಸುವಿಕೆಯ ವೈಫಲ್ಯವೆಂದು ಪರಿಗಣಿಸಿ.

ಎರಡನೇ ಆಜ್ಞೆಯು ಪ್ರೊವೈಡರ್ ಕರೆಗಳನ್ನು ಮಾಡುತ್ತದೆ ಮತ್ತು ಫೈಲ್‌ಗಳನ್ನು ಬರೆಯುತ್ತದೆ. ಸಾಮಾನ್ಯ ಆರ್ಕೆಸ್ಟ್ರೇಶನ್
README ಭಾಷಾ ಕೋಷ್ಟಕಗಳನ್ನು ನವೀಕರಿಸಬಹುದು, ಹಳೆಯ ಭಾಷಾ ಫೋಲ್ಡರ್‌ಗಳನ್ನು ಸ್ಥಳಾಂತರಿಸಬಹುದು ಮತ್ತು
ಅನಾಥ ಅನುವಾದಗಳನ್ನು ಸ್ವಚ್ಛಗೊಳಿಸಬಹುದು. ಅಂತಿಮ diff ಪರಿಶೀಲಿಸಿ. `-y` ಸಂವಾದಾತ್ಮಕ
ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ತೆಗೆದುಹಾಕುತ್ತದೆ; ಇದು ಬಳಕೆದಾರರ ಅನುಮತಿಯನ್ನು ವಿಸ್ತರಿಸುವುದಿಲ್ಲ.

ರಚನಾತ್ಮಕ ಪ್ರಗತಿಯನ್ನು ಇದರಿಂದ ತೋರಿಸಲಾಗುತ್ತದೆ `co-op.translation.event.v1`. ಓದಿ `type`, `stage_key`,
`language`, `current_path`, `completed`, ಮತ್ತು `total` ಇದ್ದರೆ ಅದನ್ನೂ ಓದಿ. ಎಣಿಕೆಗಳು
ಹಂತಕ್ಕೆ ಅನುಗುಣವಾಗಿರುತ್ತವೆ. ಕೊನೆಯ ಈವೆಂಟ್ ಮಾತ್ರವಲ್ಲದೆ ದೋಷಗಳು ಮತ್ತು ಅಂತಿಮ ಪರಿಶೀಲನೆಯನ್ನೂ ಗಮನಿಸಿ.
`--dry-run` ಈವೆಂಟ್ ಫೈಲ್ ಬರೆಯುವುದಿಲ್ಲ.

ಕಸ್ಟಮ್ ಲೇಔಟ್‌ಗಳಿಗಾಗಿ ಸಾರ್ವಜನಿಕ API ಬಳಸಿ. ಇದು ಹೊಸ CLI ಔಟ್‌ಪುಟ್-ಡೈರೆಕ್ಟರಿ ಫ್ಲ್ಯಾಗ್‌ಗಳನ್ನು ಅವಲಂಬಿಸದೆ ಕೆಲಸ ಮಾಡುತ್ತದೆ:
ಕಸ್ಟಮ್ ಲೇಔಟ್‌ಗಳನ್ನು ಎಚ್ಚರಿಕೆಯಿಂದ ಪರಿಶೀಲಿಸಿ: ಒಂದು ಡಯಾಗ್ನೋಸ್ಟಿಕ್ ರಚಿತ ಅನುವಾದಗಳನ್ನು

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

ಮೂಲ ಫೈಲ್‌ಗಳೆಂದು ಪರಿಗಣಿಸಿದರೆ, ಎಣಿಕೆಯನ್ನು ಅರ್ಥೈಸುವ ಮೊದಲು ಫೈಲ್‌ಗಳ ಪತ್ತೆ ಮತ್ತು ಹೊರಗಿಡುವಿಕೆಗಳನ್ನು ಪರಿಶೀಲಿಸಿ.
ಪರಿಶೀಲನೆ ಯಶಸ್ವಿಯಾಗುವಂತೆ ಮಾಡಲು ಅನುವಾದಗಳನ್ನು ಅಳಿಸಬೇಡಿ ಅಥವಾ ಸಂಪೂರ್ಣ ಎಚ್ಚರಿಕೆ ವರ್ಗವನ್ನು ನಿಗ್ರಹಿಸಬೇಡಿ.
ಈಗಾಗಲೇ ಇರುವ MCP ಗಾಗಿ, ಇದನ್ನು ಕರೆ ಮಾಡಿ

ಅದೇ ಸೆಟ್ಟಿಂಗ್‌ಗಳೊಂದಿಗೆ ಮತ್ತು `run_translation` . ಈಗಾಗಲೇ ಅನುಮೋದಿಸಿದ ಕೆಲಸವನ್ನು ಕಾರ್ಯಗತಗೊಳಿಸಲು, ಇದನ್ನು ಹೊಂದಿಸಿ
`dry_run=true`ಮತ್ತು `dry_run=false` . ಪರಿಶೀಲಿಸಿ
`confirm_write=true`, ಮತ್ತು `ok`, `error`. ನಂತರ `events`ಬಳಸಿ. ಟೂಲ್ ಹೆಸರುಗಳು ಹೋಸ್ಟ್‌ಗೆ ಅನುಗುಣವಾದ ನೇಮ್‌ಸ್ಪೇಸ್ ಹೊಂದಿರಬಹುದು. `run_review`
ನಂತರ ಬಳಸಿ.

## ಏಜೆಂಟ್ ನೆರವಿನ Markdown

ಸಾರ್ವಜನಿಕ Python API ಮತ್ತು MCP ಒಂದೇ prepare/finish ಒಪ್ಪಂದವನ್ನು ಬಳಸುತ್ತವೆ. Python ಬಳಸುವಾಗ,
ಕೆಲಸ ಮತ್ತು ಅನುವಾದಿತ ತುಣುಕುಗಳನ್ನು UTF-8 JSON ಆಗಿ, ಮೂಲ ಸ್ಕ್ಯಾನ್‌ನ ಹೊರಗೆ ಉಳಿಸಿ
ಪ್ರತ್ಯೇಕ ಆಜ್ಞೆಗಳು ಸ್ಥಿತಿಯನ್ನು ಹಂಚಿಕೊಳ್ಳಬೇಕಾದರೆ. ಶೆಲ್ ಪ್ರಕ್ರಿಯೆಗಳ ನಡುವೆ ಕೆಲಸದ ಸ್ಥಿತಿಯನ್ನು ಕೇವಲ ಮೆಮೊರಿಯಲ್ಲಿ ಇರಿಸಬೇಡಿ.
ಮತ್ತು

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

`source_text` ಮೇಲಿನವು ಹೋಸ್ಟ್ ಏಜೆಂಟ್ ಒದಗಿಸಿದ ಮೂಲ ಮತ್ತು ನಿಜವಾದ `completed_translations` ಅನುವಾದಗಳಾಗಿವೆ. ಅವು ಸ್ವಯಂಚಾಲಿತ ಪ್ರೊವೈಡರ್ ಲೂಪ್ ಅಲ್ಲ. ಗಮ್ಯಸ್ಥಾನವು ಸಂಬಂಧಿತ ಪಥಗಳನ್ನು ಬದಲಾಯಿಸಿದರೆ,
ಉಳಿಸುವ ಮೊದಲು ಇದನ್ನು ಕರೆ ಮಾಡಿ ಮತ್ತು ಮರುಬರೆದ ಕೋಡ್ ಉದಾಹರಣೆಗಳನ್ನು ಪರಿಶೀಲಿಸಿ:
MCP ಬಳಸುವಾಗ, ಸಂಪೂರ್ಣ ಮೂಲ `rewrite_markdown_paths`
ಮತ್ತು ಅನುವಾದಿತ ತುಣುಕುಗಳನ್ನು ಇದಕ್ಕೆ ಕಳುಹಿಸಿ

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

, ನಂತರ ಹಿಂತಿರುಗಿಸಿದ `job` ಅನ್ನು ಬರೆಯಿರಿ
`finish_markdown_agent_translation`ಏಜೆಂಟ್ ನೆರವಿನ ನೋಟ್‌ಬುಕ್‌ಗಳು `content`.

## ಇದರ ಬದಲಿಗೆ ಇದನ್ನು ಬಳಸಿ

ಮತ್ತು `start_notebook_agent_translation(notebook, language_code, source_path)` ಬದಲಿಗೆ. ಹಿಂತಿರುಗಿಸಿದ
`finish_notebook_agent_translation(job, translated_chunks)` Markdown ಸೆಲ್ ತುಣುಕುಗಳನ್ನು ಅನುವಾದಿಸಿ. ಸೆಲ್ IDಗಳು, ಕೋಡ್, ಔಟ್‌ಪುಟ್‌ಗಳು, ಕಾರ್ಯಗತಗೊಳಿಸುವಿಕೆಯ ಎಣಿಕೆಗಳು ಮತ್ತು ನೋಟ್‌ಬುಕ್ ಮೆಟಾಡೇಟಾವನ್ನು ಹಾಗೆಯೇ ಉಳಿಸಿ. ಬದಲಾದ ಪಥಗಳಿಗಾಗಿ
ಬಳಸಿ.
finish ಫಲಿತಾಂಶವು JSON ಸ್ಟ್ರಿಂಗ್ ಅನ್ನು ಇದರಲ್ಲಿ ಸಂಗ್ರಹಿಸುತ್ತದೆ `rewrite_notebook_paths` ; Markdown
ಇದನ್ನು ಬಳಸುತ್ತದೆ `result["notebook"]`. ಪರಿಶೀಲಿಸಿ
, ನೋಟ್‌ಬುಕ್ JSON ಅನ್ನು ಪಾರ್ಸ್ ಮಾಡಿ `result["content"]`ಮತ್ತು ಮೂಲದಲ್ಲಿನ Markdown ಅಲ್ಲದ ಸೆಲ್‌ಗಳೊಂದಿಗೆ ಹೋಲಿಸಿ. `result["warnings"]`ಕಾನ್ಫಿಗರೇಶನ್ ಮತ್ತು ಪ್ರಸ್ತುತ ಉಲ್ಲೇಖ
ಈಗಿರುವ ಕಾನ್ಫಿಗರೇಶನ್ ಬಳಸಿ. ರೆಪೊಸಿಟರಿ ಬ್ಯಾಚ್‌ಗಳಿಗೆ Azure OpenAI, OpenAI ಅಥವಾ Anthropic ರುಜುವಾತುಗಳು ಅಗತ್ಯ; ಚಿತ್ರಗಳ ಪಠ್ಯಕ್ಕೆ ಹೆಚ್ಚುವರಿಯಾಗಿ Azure AI Vision ಅಗತ್ಯ. ಮೇಲಿನ ಹೋಸ್ಟ್ ಏಜೆಂಟ್ ಮೋಡ್‌ಗೆ ಆ ಪ್ರೊವೈಡರ್ ರುಜುವಾತುಗಳು ಬೇಕಾಗುವುದಿಲ್ಲ.

## ಪ್ರೊವೈಡರ್ ಕಾನ್ಫಿಗರೇಶನ್

Python API
MCP ಸೆಟಪ್ ಮತ್ತು ಟೂಲ್‌ಗಳು
CLI ಉಲ್ಲೇಖ

- [ನಡವಳಿಕೆ ಭಿನ್ನವಾಗಿದ್ದರೆ, ಸ್ಥಾಪಿತ ಆವೃತ್ತಿಯ ಸಹಾಯ ಮತ್ತು ಈ ಉಲ್ಲೇಖಗಳನ್ನು ನೋಡಿ.](https://azure.github.io/co-op-translator/configuration/)
- [ಹೆಚ್ಚುವರಿ](https://azure.github.io/co-op-translator/api/)
- [ಮಾಹಿತಿ](https://azure.github.io/co-op-translator/mcp/)
- [ಉಲ್ಲೇಖಗಳು](https://azure.github.io/co-op-translator/cli/)

ನಡವಳಿಕೆ ಭಿನ್ನವಾಗಿದ್ದರೆ, ಸ್ಥಾಪಿತ ಆವೃತ್ತಿಯ ಸಹಾಯ ಮತ್ತು ಈ ಉಲ್ಲೇಖಗಳನ್ನು ನೋಡಿ.