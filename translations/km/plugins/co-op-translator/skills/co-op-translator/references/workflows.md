# ពាក្យបញ្ជា Workflow

ដំណើរការពាក្យបញ្ជាដោយប្រើបរិស្ថាន Python របស់គម្រោង និងពីថតឫសនៃកូដប្រភព
លុះត្រាតែបានផ្ដល់ថតឫសជាក់លាក់។ ជំនួសភាសាក្នុងឧទាហរណ៍ដោយ
ជម្រើសរបស់អ្នកប្រើ។

## ការបកប្រែ និងធ្វើសមកាលកម្មឃ្លាំងកូដ

សម្រាប់ Markdown និង notebooks ក្នុងប្លង់ `translations/<lang>/` លំនាំដើម៖

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

ប្រើតែ `-md` នៅពេល notebooks ស្ថិតក្រៅវិសាលភាពប៉ុណ្ណោះ។ បើគ្មានទង់កំណត់ប្រភេទមាតិកា
ការបកប្រែនឹងរួមបញ្ចូលរូបភាព ហើយតម្រូវឱ្យកំណត់រចនាសម្ព័ន្ធ Vision។
CLI សម្រាប់ពិនិត្យ ពិនិត្យ Markdown និង notebooks ជាមួយគ្នា។ ប្រើ `run_review` ជាមួយ
ប្រភេទជាក់លាក់ នៅពេលត្រូវការពិនិត្យក្នុងវិសាលភាពតូចជាងនេះ។ ការពិនិត្យរាយការណ៍ពីស្ថានភាពចាកចេញមិនមែនសូន្យ
ឬបង្កឱ្យមានកំហុស `RuntimeError` តាមរយៈ Python នៅពេលរកឃើញកំហុស។ ពិនិត្យ
បញ្ហាដែលបានរាយការណ៍ មុននឹងចាត់ទុកវាថាជាកំហុសពេលដំណើរការ។

ពាក្យបញ្ជាទីពីរហៅទៅកាន់អ្នកផ្ដល់សេវា និងសរសេរឯកសារ។ ការរៀបចំដំណើរការធម្មតា
ក៏អាចធ្វើបច្ចុប្បន្នភាពតារាងភាសាក្នុង README ផ្លាស់ប្ដូរថតភាសាចាស់ៗ និង
សម្អាតការបកប្រែដែលគ្មានឯកសារដើម។ ពិនិត្យ diff ចុងក្រោយ។ `-y` លុបប្រអប់សួរបញ្ជាក់អន្តរកម្មចេញ
វាមិនពង្រីកការអនុញ្ញាតរបស់អ្នកប្រើទេ។

វឌ្ឍនភាពដែលមានរចនាសម្ព័ន្ធប្រើ `co-op.translation.event.v1`។ អាន `type`, `stage_key`,
`language`, `current_path`, `completed`និង `total` នៅពេលមាន។ ចំនួនគឺ
ជាក់លាក់តាមដំណាក់កាល។ ពិនិត្យកំហុស និងលទ្ធផលពិនិត្យចុងក្រោយ មិនមែនត្រឹមតែព្រឹត្តិការណ៍ចុងក្រោយប៉ុណ្ណោះទេ។
`--dry-run` មិនសរសេរឯកសារព្រឹត្តិការណ៍ទេ។

សម្រាប់ប្លង់ផ្ទាល់ខ្លួន សូមប្រើ API សាធារណៈ។ វាដំណើរការដោយមិនពឹងផ្អែកលើ
ទង់ CLI សម្រាប់ថតលទ្ធផលដែលថ្មីជាងនេះ៖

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

ពិនិត្យប្លង់ផ្ទាល់ខ្លួនដោយប្រុងប្រយ័ត្ន៖ ប្រសិនបើការវិនិច្ឆ័យចាត់ទុកការបកប្រែដែលបានបង្កើត
ថាជាឯកសារកូដប្រភព សូមពិនិត្យការស្វែងរកឯកសារ និងការដកចេញ មុនបកស្រាយចំនួន។
កុំលុបការបកប្រែ ឬបិទការព្រមានជាក្រុមទាំងមូល ដើម្បីធ្វើឱ្យការពិនិត្យឆ្លងកាត់។

សម្រាប់ MCP ដែលមានស្រាប់ សូមហៅ `run_translation` ដោយប្រើការកំណត់ដូចគ្នា និង
`dry_run=true`។ ដើម្បីប្រតិបត្តិការងារដែលបានអនុញ្ញាតរួចហើយ សូមកំណត់ `dry_run=false` និង
`confirm_write=true`។ ពិនិត្យ `ok`, `error`និង `events`។ ប្រើ `run_review`
បន្ទាប់មក។ ឈ្មោះឧបករណ៍អាចមាន namespace ជាក់លាក់តាម host។

## Markdown ដែលមានជំនួយពីភ្នាក់ងារ

API Python សាធារណៈ និង MCP ប្រើកិច្ចសន្យា prepare ដូចគ្នា/និង finish។ នៅពេលប្រើ Python
សូមរក្សាទុក job និងផ្នែកអត្ថបទដែលបានបកប្រែជាឯកសារ JSON ដែលប្រើ UTF-8 នៅខាងក្រៅការស្កេនកូដប្រភព ប្រសិនបើ
ពាក្យបញ្ជាដាច់ដោយឡែកត្រូវចែករំលែកស្ថានភាព។ កុំរក្សាស្ថានភាព job តែក្នុងអង្គចងចាំ
រវាងដំណើរការ shell នីមួយៗ។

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

`source_text` និង `completed_translations` ខាងលើ គឺជាកូដប្រភព និងការបកប្រែជាក់ស្ដែងដែលផ្ដល់ដោយភ្នាក់ងារ host។ វាមិនមែនជាវដ្តហៅអ្នកផ្ដល់សេវាដោយស្វ័យប្រវត្តិទេ។
វដ្តហៅអ្នកផ្ដល់សេវាដោយស្វ័យប្រវត្តិទេ។ ប្រសិនបើទីតាំងគោលដៅផ្លាស់ប្ដូរផ្លូវដែលទាក់ទង សូមហៅ
មុនពេលរក្សាទុក ហើយពិនិត្យឧទាហរណ៍កូដដែលបានសរសេរឡើងវិញ៖ `rewrite_markdown_paths`
មុនពេលរក្សាទុក ហើយពិនិត្យឧទាហរណ៍កូដដែលបានសរសេរឡើងវិញ៖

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

ជាមួយ MCP សូមផ្ញើអត្ថបទដើមពេញលេញ `job` និងផ្នែកអត្ថបទដែលបានបកប្រែទៅកាន់
`finish_markdown_agent_translation`បន្ទាប់មកសរសេរឯកសារដែលបានត្រឡប់មកវិញ `content`.

## Notebooks ដែលមានជំនួយពីភ្នាក់ងារ

ប្រើ `start_notebook_agent_translation(notebook, language_code, source_path)` និង
`finish_notebook_agent_translation(job, translated_chunks)` ជំនួសវិញ។ បកប្រែ
ផ្នែកអត្ថបទ Markdown របស់ក្រឡាដែលបានត្រឡប់មកវិញ។ រក្សា cell IDs កូដ លទ្ធផល ចំនួនដងប្រតិបត្តិ និងទិន្នន័យមេតារបស់ notebook ឱ្យនៅដដែល។ ប្រើ
ប្រើ `rewrite_notebook_paths` សម្រាប់ផ្លូវដែលបានផ្លាស់ប្ដូរ។
លទ្ធផល finish រក្សាទុកខ្សែអក្សរ JSON នៅក្នុង `result["notebook"]`; Markdown
ប្រើ `result["content"]`។ ពិនិត្យ `result["warnings"]`បកស្រាយ JSON របស់ notebook
ហើយប្រៀបធៀបក្រឡាដែលមិនមែនជា Markdown ជាមួយកូដប្រភព។

## ការកំណត់រចនាសម្ព័ន្ធ និងឯកសារយោងបច្ចុប្បន្ន

ប្រើការកំណត់រចនាសម្ព័ន្ធដែលមានស្រាប់។ ការដំណើរការជាក្រុមក្នុងឃ្លាំងកូដត្រូវការព័ត៌មានសម្ងាត់ Azure OpenAI, OpenAI ឬ
Anthropic; អត្ថបទក្នុងរូបភាពក៏ត្រូវការ Azure AI Vision ផងដែរ។ របៀបប្រើភ្នាក់ងារ host
ដែលបានរៀបរាប់ខាងលើ មិនប្រើព័ត៌មានសម្ងាត់របស់អ្នកផ្ដល់សេវាទាំងនោះទេ។

- [ការកំណត់រចនាសម្ព័ន្ធអ្នកផ្ដល់សេវា](https://azure.github.io/co-op-translator/configuration/)
- [Python API](https://azure.github.io/co-op-translator/api/)
- [ការដំឡើង និងឧបករណ៍ MCP](https://azure.github.io/co-op-translator/mcp/)
- [ឯកសារយោង CLI](https://azure.github.io/co-op-translator/cli/)

សូមមើលជំនួយរបស់កំណែដែលបានដំឡើង និងឯកសារយោងទាំងនេះ នៅពេលឥរិយាបថខុសគ្នា។