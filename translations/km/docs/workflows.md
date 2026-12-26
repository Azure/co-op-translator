# ជ្រើសរើសលំហូរការងាររបស់អ្នក

Co-op Translator អាចប្រើបានបីរបៀប៖ CLI, Python API និង MCP server។ ពួកវាមានសមត្ថភាពបកប្រែដូចគ្នា ប៉ុន្តែរបៀបនីមួយៗសមនឹងលំហូរការងារផ្សេងៗគ្នា។

ប្រើទំព័រនេះនៅពេលអ្នកកំពុងសម្រេចថាត្រូវចាប់ផ្តើមពីណា។

**ប្រសិនបើអ្នកកែការបកប្រែដោយដៃ:** លំហូរការងារ CLI និង Actions លំនាំដើមនឹងបកប្រែឯកសារប្រភពដែលបានផ្លាស់ប្តូរឡើងវិញទាំងស្រុង ដូច្នេះអត្ថបទដែលអ្នកបានកែសម្រួលក្នុងឯកសារទាំងនោះអាចត្រូវបានសរសេរជាន់ពីលើ។ ពិនិត្យមើលភាពខុសគ្នាមុនពេលទទួលយកការធ្វើបច្ចុប្បន្នភាព។ ដើម្បីរក្សាទុកការកែសម្រួលដែលបានទទួលយកតាមកម្រិតប្លុក Markdown សូមប្រើជម្រើសបន្ថែម [អ្នកផ្តល់ស្ថានភាពការបកប្រែរបស់ Python API](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## ការសម្រេចចិត្តរហ័ស

| ប្រសិនបើអ្នកចង់... | ប្រើ | ចាប់ផ្តើមទីនេះ |
| --- | --- | --- |
| បកប្រែ ឬពិនិត្យឃ្លាំងពីស្ថានីយ | CLI | [ឯកសារយោង CLI](cli.md) |
| បន្ថែមការបកប្រែទៅក្នុងស្គ្រីប Python សេវាកម្ម notebook ឬការងារ CI | Python API | [Python API](api.md) |
| ឱ្យភ្នាក់ងារ AI បកប្រែ ឬធ្វើសមកាលកម្មឯកសាររបស់ឃ្លាំង | ជំនាញភ្នាក់ងារ | [លំហូរការងារភ្នាក់ងារ AI](agents.md) |
| ឱ្យកម្មវិធីកែសម្រួល ឬកម្មវិធី client ដែលឆបគ្នាជាមួយ MCP ហៅឧបករណ៍បកប្រែ | MCP Server | [MCP Server](mcp.md) |
| បកប្រែឯកសារ Markdown, notebook ឬរូបភាពមួយដែលកម្មវិធីរបស់អ្នកបានផ្ទុករួចហើយ | Python API ឬ MCP Server | [Python API](api.md) ឬ [MCP Server](mcp.md) |
| បកប្រែឃ្លាំងទាំងមូលដោយប្រើថតលទ្ធផល និងទិន្នន័យមេតាស្តង់ដារ | CLI ឬ `run_translation` | [ឯកសារយោង CLI](cli.md) ឬ [Python API](api.md) |

## ប្រើ CLI នៅពេល

ជ្រើសរើស CLI នៅពេលមនុស្ស ឬការងារ CI ជាអ្នកដំណើរការការបកប្រែឃ្លាំងពីសែល។

CLI គឺជាវិធីផ្ទាល់បំផុត នៅពេលអ្នកចង់ឱ្យ Co-op Translator ស្វែងរកឯកសារគម្រោង បង្កើតលទ្ធផលដែលបានបកប្រែ រក្សាប្លង់គម្រោង ធ្វើបច្ចុប្បន្នភាពទិន្នន័យមេតា និងដំណើរការពាក្យបញ្ជាពិនិត្យ។

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -md -nb
co-op-review -l "ko"
migrate-links -l "ko" --dry-run
```

ឧទាហរណ៍នេះបកប្រែ Markdown និង notebook។ បន្ថែម `-img` តែបន្ទាប់ពីកំណត់រចនាសម្ព័ន្ធ [អ្នកផ្តល់សេវារូបភាព](configuration.md#azure-ai-vision). សម្រាប់ការដំណើរការលើកដំបូងដែលប្រើតែ Markdown សូមអនុវត្តតាម [ការបកប្រែដំបូងរបស់អ្នក](first-translation.md).

សមស្របសម្រាប់៖

- អ្នកកំពុងបកប្រែឃ្លាំងពីស្ថានីយរបស់អ្នក។
- អ្នកចង់បានពាក្យបញ្ជាដែលអាចប្រើឡើងវិញបានសម្រាប់ CI ឬលំហូរការងារចេញផ្សាយ។
- អ្នកចង់បានការស្វែងរកគម្រោង ផ្លូវលទ្ធផល ទិន្នន័យមេតា ការសម្អាត និងការពិនិត្យដែលមានស្រាប់។
- អ្នកចូលចិត្តចំណុចប្រទាក់ពាក្យបញ្ជា ជាងការសរសេរកូដ Python។

## ប្រើ Python API នៅពេល

ជ្រើសរើស Python API នៅពេលអ្នកចង់ឱ្យកូដផ្ទាល់ខ្លួនរបស់អ្នកគ្រប់គ្រងលំហូរការងារ។

API មានប្រយោជន៍សម្រាប់កម្មវិធី ស្គ្រីបស្វ័យប្រវត្តិកម្ម notebook សេវាកម្ម និងបំពង់ដំណើរការផ្ទាល់ខ្លួន។ វាអនុញ្ញាតឱ្យអ្នកហៅ API បកប្រែខ្លឹមសារកម្រិតទាបសម្រាប់ឯកសារនីមួយៗ ឬដំណើរការការរៀបចំកម្រិតឃ្លាំងដូចគ្នានឹងដែល CLI ប្រើ។

បកប្រែឯកសារ Markdown មួយ ហើយសម្រេចថាត្រូវរក្សាទុកវានៅទីណា៖

```python
import asyncio
from pathlib import Path

from co_op_translator.api import rewrite_markdown_paths, translate_markdown_content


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
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten, encoding="utf-8")


asyncio.run(main())
```

ដំណើរការការបកប្រែឃ្លាំងពី Python៖

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    notebook=True,
    images=False,
    dry_run=True,
)
```

សមស្របសម្រាប់៖

- កម្មវិធីរបស់អ្នកអានឯកសារ ប៊ូហ្វ័រ notebook ឬទិន្នន័យបៃរូបភាពរួចហើយ។
- អ្នកត្រូវការការផ្ទៀងផ្ទាត់ផ្ទាល់ខ្លួន ការរក្សាទុក ការកត់ត្រា ការសាកល្បងម្តងទៀត ឬលំហូរការអនុម័ត។
- អ្នកចង់បកប្រែឯកសារ notebook ឬរូបភាពមួយ ដោយមិនដំណើរការឃ្លាំងទាំងមូល។
- អ្នកចង់បកប្រែឃ្លាំង ប៉ុន្តែតាមរយៈស្វ័យប្រវត្តិកម្ម Python ជំនួសឱ្យពាក្យបញ្ជាសែល។

## ប្រើ MCP Server នៅពេល

ជ្រើសរើស MCP server នៅពេលអ្នកចង់ឱ្យភ្នាក់ងារ កម្មវិធីកែសម្រួល ឬកម្មវិធី client ដែលឆបគ្នាជាមួយ MCP ហៅឧបករណ៍ Co-op Translator។

ក្នុងការរៀបចំមូលដ្ឋានធម្មតា អ្នកប្រើមិនចាំបាច់បើក server ឱ្យដំណើរការដោយដៃទេ។ MCP client នឹងចាប់ផ្តើម `co-op-translator-mcp` វា `stdio` នៅពេលត្រូវការឧបករណ៍ទាំងនោះ។

ឧទាហរណ៍សំណើរបស់អ្នកប្រើដែលភ្នាក់ងារអាចដោះស្រាយបាន៖

- "បកប្រែឯកសារ Markdown នេះទៅជាភាសាកូរ៉េ ហើយរក្សាតំណឱ្យត្រឹមត្រូវ។"
- "បកប្រែឯកសារ Markdown នេះទៅជាភាសាកូរ៉េ ដោយប្រើលំហូរការងារ MCP ដែលមានជំនួយពីភ្នាក់ងារ ហើយប្រើម៉ូដែលផ្ទាល់ខ្លួនរបស់អ្នកសម្រាប់ផ្នែកដែលត្រូវបកប្រែ។"
- "បកប្រែ notebook នេះទៅជាភាសាកូរ៉េ រក្សាក្រឡាកូដ ហើយប្រើ Co-op Translator MCP ដើម្បីបង្កើត notebook ឡើងវិញ។"
- "បកប្រែអត្ថបទក្នុងរូបភាពនេះទៅជាភាសាជប៉ុន ហើយរក្សាទុកលទ្ធផល។"
- "សាកល្បងដំណើរការបកប្រែឃ្លាំងទៅជាភាសាអេស្ប៉ាញដោយមិនអនុវត្តការផ្លាស់ប្តូរ ហើយប្រាប់ខ្ញុំថានឹងមានអ្វីផ្លាស់ប្តូរ។"
- "ពិនិត្យថាលទ្ធផលការបកប្រែជាភាសាកូរ៉េមានបច្ចុប្បន្នភាពឬអត់។"

សម្រាប់ Markdown និង notebook, MCP អាចដំណើរការបានពីររបៀប៖

| របៀប | ប្រើនៅពេល | ឧបករណ៍សំខាន់ៗ |
| --- | --- | --- |
| មានជំនួយពីភ្នាក់ងារ | ភ្នាក់ងារនៅក្នុង MCP host គួរបកប្រែផ្នែកនានាដោយប្រើម៉ូដែលផ្ទាល់ខ្លួន ដោយមិនប្រើព័ត៌មានសម្គាល់របស់អ្នកផ្តល់សេវា LLM របស់ Co-op Translator។ | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| ភ្ជាប់ជាមួយអ្នកផ្តល់សេវា | Co-op Translator គួរហៅ Azure OpenAI, OpenAI ឬ Anthropic ដោយផ្ទាល់។ | `translate_markdown_content`, `translate_notebook_content` |

ទម្រង់ការហៅឧបករណ៍ Markdown របស់ MCP ដែលភ្ជាប់ជាមួយអ្នកផ្តល់សេវា៖

```json
{
  "tool": "translate_markdown_content",
  "arguments": {
    "document": "# Setup\n\nInstall Co-op Translator first.",
    "language_code": "ko",
    "options": {
      "source_path": "docs/setup.md"
    }
  }
}
```

ទម្រង់ការហៅឧបករណ៍រូបភាព MCP៖

```json
{
  "tool": "translate_image_content",
  "arguments": {
    "image_path": "assets/architecture.png",
    "language_code": "ko",
    "output_path": "translated_images/ko/assets/architecture.png"
  }
}
```

តាមរយៈ MCP ការបកប្រែឃ្លាំងត្រូវបានសាកល្បងដោយមិនអនុវត្តការផ្លាស់ប្តូរជាលំនាំដើម៖

```json
{
  "tool": "run_translation",
  "arguments": {
    "language_codes": ["ko"],
    "translate_markdown": true,
    "translate_notebooks": true,
    "translate_images": false,
    "dry_run": true
  }
}
```

សមស្របសម្រាប់៖

- អ្នកចង់បានលំហូរការងារបកប្រែដោយភាសាធម្មជាតិនៅក្នុងភ្នាក់ងារ ឬកម្មវិធីកែសម្រួល។
- អ្នកចង់បកប្រែ Markdown ឬ notebook ដែលម៉ូដែលភ្នាក់ងាររបស់ host បកប្រែផ្នែកដែលបានរៀបចំរួច។
- អ្នកចង់ឱ្យភ្នាក់ងារបកប្រែខ្លឹមសារដែលបានជ្រើសរើស ជំនួសឱ្យឃ្លាំងទាំងមូល។
- អ្នកចង់មានជំហានអនុម័ត មុនពេលសរសេរទៅកាន់ឃ្លាំងទាំងមូល។
- អ្នកចង់បានចំណុចប្រទាក់តែមួយដែលផ្តល់ឧបករណ៍សម្រាប់ Markdown, notebook, រូបភាព ការពិនិត្យ និងការកែសម្រួលផ្លូវ។

## របៀបដែលវាធ្វើការរួមគ្នា

CLI គឺជាជម្រើសលំនាំដើមដ៏ល្អបំផុតសម្រាប់មនុស្សដែលបកប្រែឃ្លាំង។ Python API ល្អបំផុតនៅពេលកូដរបស់អ្នកគ្រប់គ្រងលំហូរការងារ។ MCP server ល្អបំផុតនៅពេលភ្នាក់ងារ ឬកម្មវិធីកែសម្រួលគ្រប់គ្រងលំហូរការងារ។

ផ្លូវទាំងបីប្រើ Co-op Translator API សាធារណៈដូចគ្នា ដូច្នេះអ្នកអាចចាប់ផ្តើមជាមួយ CLI បន្ទាប់មកធ្វើស្វ័យប្រវត្តិកម្មដោយប្រើ Python ហើយផ្តល់សមត្ថភាពដូចគ្នាដល់ MCP clients នៅពេលអ្នកត្រូវការលំហូរការងារដែលដំណើរការដោយភ្នាក់ងារ។