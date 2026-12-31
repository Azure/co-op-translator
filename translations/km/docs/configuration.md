# ការកំណត់រចនាសម្ព័ន្ធ

Co-op Translator ត្រូវការអ្នកផ្តល់សេវាគំរូភាសាមួយ។ ការបកប្រែរូបភាពក៏ត្រូវការអ្នកផ្តល់សេវា [រូបភាព](#azure-ai-vision).

ការកំណត់រចនាសម្ព័ន្ធត្រូវបានអានពីអថេរបរិស្ថាន។ សម្រាប់គម្រោងក្នុងមូលដ្ឋាន សូមដាក់វានៅក្នុង `.env` ឯកសារមួយនៅថតឫសរបស់គម្រោង។

សម្រាប់ការដំឡើងធនធាន Azure សូមមើល [ការដំឡើង Azure AI](azure-ai-setup.md).

## ការដំឡើងបរិស្ថានពេលដំណើរការក្នុងមូលដ្ឋាន

ប្រើបរិស្ថាននិម្មិត មុនពេលដំណើរការ CLI ក្នុងមូលដ្ឋាន។ Co-op Translator គាំទ្រ Python ជំនាន់ 3.11 ដល់ 3.14។

សម្រាប់ការប្រើប្រាស់ CLI ធម្មតា សូមដំឡើងកញ្ចប់ដែលបានចេញផ្សាយនៅក្នុងបរិស្ថាននិម្មិត៖

### Windows (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install co-op-translator
translate --help
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install co-op-translator
translate --help
```

### ការអភិវឌ្ឍឃ្លាំងកូដ

សម្រាប់ការអភិវឌ្ឍឃ្លាំងកូដ សូមដំឡើងភាពអាស្រ័យពីថតឫសរបស់គម្រោងជំនួសវិញ៖

```bash
poetry install
poetry run translate --help
```

បន្ទាប់ពី CLI អាចប្រើបានហើយ សូមកំណត់រចនាសម្ព័ន្ធអ្នកផ្តល់សេវាគំរូភាសាមួយនៅក្នុង `.env`.

## ការជ្រើសរើសអ្នកផ្តល់សេវា

ឧបករណ៍រកឃើញអ្នកផ្តល់សេវាដោយស្វ័យប្រវត្តិតាមលំដាប់នេះ៖

1. Azure OpenAI
2. OpenAI
3. Anthropic

ការបកប្រែត្រូវការព័ត៌មានសម្គាល់អ្នកផ្តល់សេវា លើកលែងតែការមើលជាមុន ដូចជា `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`និង `run_review` គឺជាប្រតិបត្តិការថែទាំដែលមានលទ្ធផលកំណត់ជាក់លាក់ ហើយមិនត្រូវការព័ត៌មានសម្គាល់អ្នកផ្តល់សេវាទេ។

## បច្ចេកវិទ្យាខាងក្រោយរបស់ម៉ាស៊ីនភ្ញៀវគំរូ

ចាប់ពី Co-op Translator 0.22.0 តទៅ Azure OpenAI, OpenAI និង Anthropic ប្រើ Microsoft Agent Framework ជាលំនាំដើម។ មិនចាំបាច់កំណត់បច្ចេកវិទ្យាខាងក្រោយសម្រាប់ការប្រើប្រាស់ធម្មតាទេ។

Semantic Kernel នៅតែអាចប្រើបានជាបណ្តោះអាសន្ន ដើម្បីរក្សាភាពឆបគ្នា។ ដើម្បីជ្រើសរើសវាដោយច្បាស់ សូមកំណត់៖

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

ការប្រើ Semantic Kernel នឹងបង្ហាញការព្រមានអំពីការឈប់គាំទ្រ។ គ្រោងនឹងផ្លាស់ទី Semantic Kernel ទៅជាភាពអាស្រ័យជាជម្រើសក្នុងកញ្ចប់ជំនាន់ 0.23.0 ហើយលុបការរួមបញ្ចូលនេះក្នុងជំនាន់ 0.24.0 ដោយអាស្រ័យលើលទ្ធផលនៃការធ្វើតេស្តភាពឆបគ្នា និងមតិយោបល់របស់អ្នកប្រើ។ Anthropic ត្រូវការ `agent-framework`; ការជ្រើសរើស `semantic-kernel` ជាមួយ Anthropic ដោយច្បាស់នឹងបរាជ័យ ហើយបង្ហាញកំហុសក្នុងការកំណត់រចនាសម្ព័ន្ធ។ តម្លៃមិនត្រឹមត្រូវនឹងបង្កបរាជ័យក្នុងពេលចាប់ផ្តើមកម្មវិធីបកប្រែដែលប្រើអ្នកផ្តល់សេវា ជំនួសឱ្យការប្តូរទៅជម្រើសផ្សេងដោយស្ងាត់ៗ។ សូមតាមដានការដាក់ឱ្យប្រើ និងរាយការណ៍អ្វីដែលរារាំងនៅក្នុង [បញ្ហា GitHub #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

ប្រើ Azure OpenAI នៅពេលគំរូរបស់អ្នកត្រូវបានដាក់ឱ្យប្រើក្នុង Azure AI Foundry ឬ Azure OpenAI Service។

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

ការពិនិត្យការតភ្ជាប់ប្រើ endpoint, API key, API version និងឈ្មោះ deployment មុនពេលចាប់ផ្តើមបកប្រែ។

## OpenAI

ប្រើ OpenAI នៅពេលហៅ OpenAI API ដោយផ្ទាល់។

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` គឺចាំបាច់ ព្រោះកម្មវិធីបកប្រែត្រូវការគំរូជជែកដែលបានកំណត់ច្បាស់សម្រាប់ការហៅ API។

ទុក `OPENAI_ORG_ID` និង `OPENAI_BASE_URL` ដោយមិនកំណត់ ដើម្បីប្រើការដំឡើងលំនាំដើម។ បន្ថែមលេខសម្គាល់អង្គការ តែប្រសិនបើគណនីរបស់អ្នកត្រូវការវា ឬបន្ថែម URL មូលដ្ឋាន តែពេលប្រើ endpoint ផ្ទាល់ខ្លួនប៉ុណ្ណោះ។ កុំចម្លងតម្លៃកន្លែងដាក់សម្រាប់ការកំណត់ជាជម្រើស។

## Anthropic Claude

ប្រើ Anthropic នៅពេលហៅ Claude API ដោយផ្ទាល់។ បង្កើត [Anthropic API key](https://platform.claude.com/docs/en/get-started) ហើយជ្រើសរើស [Claude model ID](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` និង `ANTHROPIC_MODEL` គឺចាំបាច់។ អ្នកមិនចាំបាច់កំណត់ `CO_OP_TRANSLATOR_MODEL_CLIENT`ទេ ព្រោះ Agent Framework ជាបច្ចេកវិទ្យាខាងក្រោយលំនាំដើម។

ទុក `ANTHROPIC_BASE_URL` ដោយមិនកំណត់សម្រាប់ Anthropic API។ កំណត់វាតែពេលប្រើ endpoint ផ្ទាល់ខ្លួនប៉ុណ្ណោះ។

`ANTHROPIC_MAX_TOKENS` មានតម្លៃលំនាំដើមជា `8192`ដែលទុកទំហំសម្រាប់ស្គ្រីបដែលមានសញ្ញាសម្គាល់ច្រើនក្នុង token ដូចជា Meitei Mayek។ បន្ថយតម្លៃនេះ ប្រសិនបើគំរូរបស់អ្នក ឬ endpoint ដែលឆបគ្នាជាមួយ Anthropic កំណត់ទំហំលទ្ធផលអតិបរមាទាបជាងនេះ។

## Azure AI Vision

ការបកប្រែរូបភាពប្រើតាមលំនាំដើម [GPT-6.1 Terra លើ Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai)។ វាប្រើ Terra chat deployment ឬ ប្រសិនបើប្រើគំរូអត្ថបទផ្សេង deployment ដែលមានឈ្មោះ `gpt-6.1-terra`។ កំណត់ `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` សម្រាប់ deployment ផ្ទាល់ខ្លួន។ សោ OCR ដាច់ដោយឡែកមិនប្តូរលំនាំដើមទេ។

សម្រាប់ OCR ដាច់ដោយឡែក សូមកំណត់រចនាសម្ព័ន្ធ Document Intelligence Read រួមជាមួយអ្នកផ្តល់សេវាអត្ថបទដែលអ្នកមានស្រាប់ (Azure OpenAI, OpenAI ឬ Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

អ្នកផ្តល់សេវាចាស់ត្រូវការ `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`។ Microsoft នឹងបញ្ឈប់ Image Analysis 4.0 នៅថ្ងៃទី **25 ខែកញ្ញា ឆ្នាំ 2028**. [ពិនិត្យជំហានផ្លាស់ប្តូរ](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

ប្រសិនបើបានជ្រើសរើសការបកប្រែរូបភាពជាមួយ `-img`, `images=True`ឬគ្មានតម្រងប្រភេទមាតិកា ឧបករណ៍នឹងផ្ទៀងផ្ទាត់ការកំណត់ Vision មុនពេលចាប់ផ្តើមបកប្រែ។

## សំណុំព័ត៌មានសម្គាល់ច្រើន

ស្រទាប់កំណត់រចនាសម្ព័ន្ធគាំទ្រសំណុំព័ត៌មានសម្គាល់ច្រើន ដោយបន្ថែមលិបិក្រមដូចគ្នាទៅខាងចុងអថេរ៖

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"

AZURE_OPENAI_API_KEY_2="..."
AZURE_OPENAI_ENDPOINT_2="https://<resource-2>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_2="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_2="<deployment-2>"
AZURE_OPENAI_API_VERSION_2="2024-12-01-preview"
```

សំណុំនីមួយៗត្រូវតែពេញលេញ។ ការពិនិត្យសុខភាពជ្រើសរើសសំណុំដែលដំណើរការបាន មុននឹងបន្តការបកប្រែ។

OpenAI និង Anthropic គាំទ្ររបៀបប្រើបច្ច័យដូចគ្នា។ សូមរក្សាអថេរទាំងអស់ក្នុងសំណុំព័ត៌មានសម្គាល់ឱ្យមានបច្ច័យដូចគ្នា រួមទាំងតម្លៃជាជម្រើសដូចជា `OPENAI_BASE_URL_1` ឬ `ANTHROPIC_BASE_URL_1`.

## តម្រូវការតាមពាក្យបញ្ជា

| ពាក្យបញ្ជា ឬ API | ត្រូវការ LLM | ត្រូវការ Vision | កំណត់សម្គាល់ |
| --- | --- | --- | --- |
| `translate -md` | បាទ/ចាស | ទេ | បកប្រែតែ Markdown ប៉ុណ្ណោះ។ |
| `translate -nb` | បាទ/ចាស | ទេ | បកប្រែតែ notebook ប៉ុណ្ណោះ។ |
| `translate -img` | បាទ/ចាស | បាទ/ចាស | បកប្រែតែរូបភាពប៉ុណ្ណោះ។ |
| `translate` ដោយគ្មានទង់ប្រភេទ | បាទ/ចាស | បាទ/ចាស | របៀបលំនាំដើមរួមមាន Markdown, notebook និងរូបភាព។ |
| `evaluate` | បាទ/ចាស | ទេ | ប្រើការវាយតម្លៃដោយ LLM លុះត្រាតែ `--fast` ត្រូវបានជ្រើសរើស។ |
| `migrate-links` | ទេ | ទេ | អនុវត្តការផ្លាស់ទីតំណក្នុងមូលដ្ឋាន ដោយមិនហៅអ្នកផ្តល់សេវា។ |
| `co-op-review` | ទេ | ទេ | ដំណើរការការត្រួតពិនិត្យរចនាសម្ព័ន្ធការបកប្រែ ភាពថ្មីថ្មោង Markdown, notebook និងតំណក្នុងមូលដ្ឋាន ដែលមានលទ្ធផលកំណត់ជាក់លាក់។ |
| `run_translation(markdown=True)` | បាទ/ចាស | ទេ | ការបកប្រែ Markdown តាមកម្មវិធី។ |
| `run_translation(images=True)` | បាទ/ចាស | បាទ/ចាស | ការបកប្រែរូបភាពតាមកម្មវិធី។ |
| `run_review(...)` | ទេ | ទេ | ការពិនិត្យដែលមានលទ្ធផលកំណត់ជាក់លាក់តាមកម្មវិធី។ |

## ថតលទ្ធផល

លទ្ធផលលំនាំដើមនៃការបកប្រែអត្ថបទ៖

```text
translations/<language-code>/<source-relative-path>
```

លទ្ធផលលំនាំដើមនៃរូបភាពដែលបានបកប្រែ៖

```text
translated_images/<language-code>/<source-relative-path>
```

Python API អាចប្តូរថតទាំងនេះបានដោយប្រើ `translations_dir` និង `image_dir`.