# Co-op Translator

រក្សាឯកសារ GitHub ជាច្រើនភាសាឱ្យទាន់សម័យ នៅពេលប្រភពរបស់អ្នកវិវឌ្ឍ។

Co-op Translator រកឃើញខ្លឹមសារប្រភពដែលបានផ្លាស់ប្តូរ ធ្វើបច្ចុប្បន្នភាពការបកប្រែដែលហួសសម័យ និងរក្សាតំណភ្ជាប់និងរចនាសម្ព័ន្ធរបស់ Markdown សៀវភៅកត់ត្រា Jupyter និងរូបភាព។

**ការប្រើភ្នាក់ងារ AI?** ដំឡើង [ជំនាញ Co-op Translator](./docs/agents.md) ដើម្បីបកប្រែឯកសារក្នុងឃ្លាំង ធ្វើសមកាលកម្មឯកសារដែលបានផ្លាស់ប្តូរ និងពិនិត្យលទ្ធផល។ ប្រើវានៅពេលត្រូវការលំហូរការងារដែលអាចធ្វើឡើងវិញបាន សម្រាប់ភាសាច្រើន ឯកសារដែលមានតំណភ្ជាប់ ឬការធ្វើបច្ចុប្បន្នភាពជាប្រចាំ។

បកប្រែ Markdown និងសៀវភៅកត់ត្រាដោយប្រើ **Azure OpenAI, OpenAI ឬ Anthropic**. តាមលំនាំដើម ការបកប្រែរូបភាពប្រើ **GPT-6.1 Terra លើ Azure OpenAI**. វាអាននិងបកប្រែអត្ថបទក្នុងសំណើតែមួយ បន្ទាប់មកកម្មវិធីបង្ហាញរូបភាពដែលមានស្រាប់ដាក់អត្ថបទលើរូបភាពដើម។ [កំណត់រចនាសម្ព័ន្ធ Terra ឬជ្រើសរើស Document Intelligence Read](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

នៅពេលបានកំណត់រចនាសម្ព័ន្ធព័ត៌មានសម្គាល់អត្តសញ្ញាណ Document Intelligence រួច ប្រសិនបើការឆ្លើយតបរូបភាពពី Azure OpenAI មិនត្រឹមត្រូវ នោះវានឹងព្យាយាមម្តងទៀតសម្រាប់រូបភាពនិងភាសានោះ ដោយប្រើ OCR និងការបកប្រែអត្ថបទដាច់ដោយឡែកពីគ្នា។

> [!WARNING]
> **ការធ្វើបច្ចុប្បន្នភាពពី 0.24.x** — នៅពេលមិនបានជ្រើសរើសអ្នកផ្តល់សេវារូបភាព ការដំណើរការរូបភាពឥឡូវនេះនឹងផ្ញើរូបភាពទាំងមូលទៅ Azure OpenAI។ កំណត់ការដាក់ពង្រាយ Terra របស់អ្នកមុនពេលធ្វើបច្ចុប្បន្នភាព ឬកំណត់ `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` សម្រាប់ OCR ដាច់ដោយឡែក។ ដើម្បីរក្សាអ្នកផ្តល់សេវាមុននេះជាបណ្តោះអាសន្ន សូមកំណត់ `azure_computer_vision` ឱ្យបានច្បាស់លាស់។ Microsoft នឹង [បញ្ឈប់ការផ្តល់ Image Analysis 4.0 នៅថ្ងៃទី 25 ខែកញ្ញា ឆ្នាំ 2028](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options)។ ការដំណើរការតែអត្ថបទមិនរងផលប៉ះពាល់ទេ។

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![កញ្ចប់ Python](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![កុងតឺន័រ៖ GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![អាជ្ញាបណ្ណ៖ MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![ចំនួនទាញយកប្រចាំខែ](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[ចាប់ផ្តើម](#get-started)** · **[មើលឃ្លាំងពិត](#see-co-op-translator-in-real-repositories)** · **[អានឯកសារណែនាំ](https://azure.github.io/co-op-translator/)**

## មើលលទ្ធផល រួចសាកល្បង

មើល Co-op Translator កំពុងប្រើនៅក្នុង **AI Agents for Beginners**: ផ្នែក README ដូចគ្នា ជាភាសាអង់គ្លេសនិងកូរ៉េ។

| ភាសាអង់គ្លេស | ភាសាកូរ៉េ |
| --- | --- |
| [![README ភាសាអង់គ្លេស៖ ចាប់ផ្តើម](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![README ភាសាកូរ៉េ៖ ចាប់ផ្តើម](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[ប្រភពជាភាសាអង់គ្លេស](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [ការបកប្រែជាភាសាកូរ៉េ](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[សាកល្បងឧទាហរណ៍បកប្រែខ្លី](./docs/first-translation.md)**: មើលជាមុននូវឯកសារ Markdown ពីរដោយមិនចាំបាច់មានព័ត៌មានសម្គាល់អត្តសញ្ញាណ បកប្រែវា កែសម្រួលប្រភព ហើយពិនិត្យមើលភាពខុសគ្នានៃការបកប្រែ និងលទ្ធផលនៃការពិនិត្យ។

CLI ធ្វើបច្ចុប្បន្នភាពឯកសារដែលបានផ្លាស់ប្តូរ និងរំលងការបកប្រែដែលមិនបានផ្លាស់ប្តូរ។

**កែសម្រួលការបកប្រែដោយដៃ?** នៅពេលប្រភពផ្លាស់ប្តូរ លំហូរការងារ CLI និង Actions តាមលំនាំដើមនឹងបកប្រែឯកសារដែលរងផលប៉ះពាល់ទាំងមូលឡើងវិញ ហើយអាចសរសេរជំនួសពាក្យដែលអ្នកបានកែ។ ពិនិត្យការធ្វើបច្ចុប្បន្នភាពនីមួយៗមុនពេលបញ្ចូលបញ្ចូលគ្នា។ ការរក្សាការកែសម្រួលដែលមនុស្សបានទទួលយកនៅកម្រិតប្លុក Markdown តម្រូវឱ្យមានជម្រើសបន្ថែម [អ្នកផ្តល់សេវាស្ថានភាពការបកប្រែ Python API](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

ការរួមបញ្ចូល Python អាចជ្រើសរើស [ការដាក់ពង្រាយ Azure ដាច់ដោយឡែកសម្រាប់ការស្តារ Markdown](./docs/api.md#configure-markdown-recovery-models).

## ហេតុអ្វីត្រូវប្រើ Co-op Translator?

ការបកប្រែមិនទាន់ចប់ទេនៅពេលម៉ូដែលត្រឡប់អត្ថបទមក។ ឯកសារក្នុងឃ្លាំងទ្រង់ទ្រាយធំត្រូវនៅតែពេញលេញ ងាយស្រួលរុករក និងធ្វើសមកាលកម្មបន្ទាប់ពីរាល់ការផ្លាស់ប្តូរប្រភព។

| បញ្ហា | របៀបដែល Co-op Translator ជួយ |
| --- | --- |
| ខ្លឹមសារប្រភពផ្លាស់ប្តូរជានិច្ច | ហាសប្រភពនិងទិន្នន័យមេតាដែលកំណត់តាមភាសា កំណត់អត្តសញ្ញាណឯកសារហួសសម័យ និងរំលងការបកប្រែដែលមិនបានផ្លាស់ប្តូរ។ |
| ឯកសារវែងៗមិនអាចដាក់ក្នុងការឆ្លើយតបរបស់ម៉ូដែលតែមួយដែលអាចទុកចិត្តបានទេ | Markdown ត្រូវបានបំបែកជាផ្នែកៗដែលអាចគ្រប់គ្រងបាន ហើយអាចព្យាយាមម្តងទៀតនិងបំបែកឡើងវិញសម្រាប់ផ្នែកដែលបរាជ័យ។ |
| ម៉ូដែលអាចកែប្រែរចនាសម្ព័ន្ធ Markdown ឬគោលដៅតំណ | ការត្រួតពិនិត្យរចនាសម្ព័ន្ធនិងការការពារដោយប្រើកម្មវិធីញែក រក្សា URL កូដ និងរចនាសម្ព័ន្ធ Markdown ឱ្យនៅដដែល។ |
| តំណភ្ជាប់ត្រូវតែស្របតាមរចនាសម្ព័ន្ធឃ្លាំងដែលបានបកប្រែ | តំណភ្ជាប់ទាក់ទងសម្រាប់ Markdown សៀវភៅកត់ត្រា រូបភាព និងឯកសារ README ត្រូវបានកែសម្រួលសម្រាប់ `translations/<lang>/...`. |
| ឃ្លាំងមានច្រើនជាងអត្ថបទធម្មតា | លំហូរការងារតែមួយអាចដោះស្រាយ Markdown សៀវភៅកត់ត្រា Jupyter អត្ថបទក្នុងរូបភាព និងការពិនិត្យកម្រិតឃ្លាំង។ |

## មើល Co-op Translator នៅក្នុងឃ្លាំងពិត

Co-op Translator ត្រូវបានប្រើក្នុងឃ្លាំងសិក្សាប្រភពបើកចំហរបស់ Microsoft ដែលរួមមានមេរៀន គំរូកូដ តំណភ្ជាប់ សៀវភៅកត់ត្រា និងធនធានជំនួយ។

| ឃ្លាំង | ការបកប្រែ |
| --- | --- |
| [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) | [រកមើលការបកប្រែ](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) | [រកមើលការបកប្រែ](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [MCP for Beginners](https://github.com/microsoft/mcp-for-beginners) | [រកមើលការបកប្រែ](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>ស្វែងយល់បន្ថែមអំពីឃ្លាំងសិក្សាច្រើនភាសារបស់ Microsoft</summary>

- [LangChain4j for Beginners](https://github.com/microsoft/LangChain4j-for-Beginners)
- [AZD for Beginners](https://github.com/microsoft/AZD-for-beginners)
- [Edge AI for Beginners](https://github.com/microsoft/edgeai-for-beginners)
- [Building AI Agents from Zero to Production](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)
- [MCP Server and PostgreSQL Sample - Retail Sales Analysis](https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail)
- [Generative AI for Beginners using .NET](https://github.com/microsoft/Generative-AI-for-beginners-dotnet)
- [Generative AI for Beginners using Java](https://github.com/microsoft/generative-ai-for-beginners-java)
- [ML for Beginners](https://aka.ms/ml-beginners)
- [Data Science for Beginners](https://aka.ms/datascience-beginners)
- [AI for Beginners](https://aka.ms/ai-beginners)
- [Cybersecurity for Beginners](https://github.com/microsoft/Security-101)
- [Web Dev for Beginners](https://aka.ms/webdev-beginners)
- [IoT for Beginners](https://aka.ms/iot-beginners)
- [PhiCookBook](https://github.com/microsoft/PhiCookBook)

</details>

## ចាប់ផ្តើម

ដំឡើង Co-op Translator ហើយមើលជាមុនដោយមិនចាំបាច់កំណត់រចនាសម្ព័ន្ធព័ត៌មានសម្គាល់អត្តសញ្ញាណអ្នកផ្តល់សេវា៖

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

កំណត់រចនាសម្ព័ន្ធ [ព័ត៌មានសម្គាល់អត្តសញ្ញាណ Azure OpenAI, OpenAI ឬ Anthropic](./docs/configuration.md)បន្ទាប់មកដំណើរការការបកប្រែនិងការពិនិត្យដែលអាចធ្វើឡើងវិញបាន៖

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

សម្រាប់ការដំណើរការលើកដំបូង សូមចាប់ផ្តើមជាមួយ [ជ្រើសរើសលំហូរការងាររបស់អ្នក](./docs/workflows.md)។ វាប្រៀបធៀបការបកប្រែក្នុងមូលដ្ឋាន ស្វ័យប្រវត្តិកម្ម Python GitHub Actions កុងតឺន័រ និងការរួមបញ្ចូលភ្នាក់ងារ ឬកម្មវិធីកែសម្រួល។

សម្រាប់គេហទំព័រឯកសារដែលមានថតបកប្រែផ្ទាល់ខ្លួន សូមប្រើ
`translate -r docs --translations-dir i18n -l "ko" -md` ដើម្បីសរសេរទៅកាន់
`docs/i18n/ko/`។ សូមមើល [ឯកសារយោង CLI](./docs/cli.md#common-examples) សម្រាប់ច្បាប់កំណត់ផ្លូវ។

សម្រាប់ការបកប្រែជាបាច់អត្ថបទធំៗ សូមប្រើ `translate -l "ko ja" -md --concurrency 4` ដើម្បីដំណើរការការបកប្រែឯកសាររហូតដល់បួន/ភាសាក្នុងពេលតែមួយ។ តាមលំនាំដើមគឺមួយ។ សូមមើល [ការដំណើរការអត្ថបទស្របគ្នា](./docs/cli.md#text-concurrency) សម្រាប់វិសាលភាពនិងការប្រើប្រាស់។

ចង់បានសំណើទាញយកការបកប្រែមកពិនិត្យជាមុនមែនទេ? អនុវត្តតាម [សំណើ PR បកប្រែ README លើកដំបូងរបស់អ្នក](./docs/github-actions.md#your-first-readme-translation-pr)៖ ជ្រើសរើសភាសាមួយ មើលការងារជាមុន រួចបង្កើតនិងពិនិត្យការបកប្រែ README មុនពេលបញ្ចូលបញ្ចូលគ្នា។ មិនចាំបាច់ដំឡើងសេវារូបភាពទេ។

## របៀបដំណើរការ

1. **រៀបចំផែនការ:** ស្កេនឃ្លាំង ធ្វើឱ្យកូដភាសាមានទម្រង់ស្តង់ដារ និងកំណត់អត្តសញ្ញាណខ្លឹមសារប្រភពថ្មី ឬហួសសម័យ។
2. **បកប្រែ:** ដំណើរការ Markdown ក្រឡាសៀវភៅកត់ត្រា និងអត្ថបទក្នុងរូបភាព ដោយប្រើអ្នកផ្តល់សេវាដែលបានកំណត់រចនាសម្ព័ន្ធ។ ភ្នាក់ងារម៉ាស៊ីន MCP អាចបកប្រែ Markdown និងផ្នែកៗនៃសៀវភៅកត់ត្រា។
3. **រក្សារចនាសម្ព័ន្ធ:** ការពារកូដនិងគោលដៅ URL បន្ទាប់មកសរសេរផ្លូវទាក់ទងឡើងវិញឱ្យស្របតាមរចនាសម្ព័ន្ធឃ្លាំងដែលបានបកប្រែ។
4. **តាមដាននិងពិនិត្យ:** រក្សាទុកទិន្នន័យមេតាដែលកំណត់តាមភាសា ដើម្បីឱ្យការដំណើរការបន្ទាប់អាចរំលងឯកសារដែលមិនបានផ្លាស់ប្តូរ និងរាយការណ៍ការបកប្រែដែលបាត់ ហួសសម័យ ឬមានរចនាសម្ព័ន្ធមិនពេញលេញ។

ខ្លឹមសារដែលបានបកប្រែនៅតែស្ថិតក្នុងឃ្លាំង ដែលអាចពិនិត្យ កំណត់ជាកំណែ និងធ្វើបច្ចុប្បន្នភាពជាមួយប្រភពបាន។

ឥឡូវនេះឯកសារប្រភពនិងក្រឡាសៀវភៅកត់ត្រាប្រើ SHA-256។ នៅពេលធ្វើបច្ចុប្បន្នភាព ទិន្នន័យមេតា MD5 ចាស់នឹងធ្វើឱ្យការបកប្រែត្រូវបានសម្គាល់ថាហួសសម័យតែម្តង។ មើលជាមុននូវឯកសារដែលរងផលប៉ះពាល់ដោយប្រើ `translate -l "ko" -md --dry-run` មុនពេលដំណើរការបកប្រែជាបាច់ដែលត្រូវចំណាយប្រាក់។

ទិន្នន័យមេតាដែលកំណត់តាមភាសាតាមដានភាពទាន់សម័យនៃការបកប្រែ។ អានបន្ថែមអំពី [ការគ្រប់គ្រងការបកប្រែជាវត្ថុសូហ្វវែរដែលមានកំណែ](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## ជ្រើសរើសចំណុចប្រទាក់របស់អ្នក

| ចំណុចប្រទាក់ | សាកសមសម្រាប់ | សេចក្តីណែនាំ |
| --- | --- | --- |
| CLI | ការងារនិងស្គ្រីបក្នុងឃ្លាំងមូលដ្ឋាន | [ឯកសារយោង CLI](./docs/cli.md) |
| Python API | កម្មវិធីនិងស្វ័យប្រវត្តិកម្មផ្ទាល់ខ្លួន | [Python API](./docs/api.md) |
| ម៉ាស៊ីនមេ MCP | លំហូរការងារភ្នាក់ងារនិងកម្មវិធីកែសម្រួល រួមទាំងការបកប្រែផ្នែកៗនៃ Markdown និងសៀវភៅកត់ត្រាដោយភ្នាក់ងារម៉ាស៊ីន | [ម៉ាស៊ីនមេ MCP](./docs/mcp.md) |
| GitHub Actions | ការបកប្រែឃ្លាំងក្នុង CI | [GitHub Actions](./docs/github-actions.md) |
| កុងតឺន័រ | ការដំណើរការ CLI ដែលដាច់ដោយឡែក ឬអាចធ្វើឡើងវិញបាន | [ដំណើរការរហ័ស](#container) |

### កុងតឺន័រ

ដំណើរការកុងតឺន័ររហ័សដោយប្រើ Bash ឬ Zsh៖

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

ដំណើរការកុងតឺន័ររហ័សដោយប្រើ PowerShell៖

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## បានចុះផ្សាយដោយ Microsoft

- **ស៊េរី The Future of AI របស់ Microsoft:** [បើកការសហការទូទាំងសកលលោកដោយប្រើ Co-op Translator៖ ស្វ័យប្រវត្តិកម្មការបកប្រែ Markdown និងរូបភាពដោយប្រើ Azure AI Foundry](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **បើកនៅ Microsoft:** [បើកលទ្ធភាពប្រើប្រាស់ច្រើនភាសាឱ្យកាន់តែទូលំទូលាយដោយប្រើ Co-op Translator៖ ករណីសិក្សាលើ Phi-3 Cookbook](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [ស្ទាត់ជំនាញច្រើនភាសា៖ ស្វែងយល់ពី Co-op Translator ជាមួយ Azure](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![បើកនៅ Microsoft៖ Co-op Translator និង Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## ករណីសិក្សានិងការស្វែងយល់ស៊ីជម្រៅផ្នែកវិស្វកម្ម

### ករណីសិក្សា

- [ស្វ័យប្រវត្តិកម្មការបកប្រែ Markdown និងរូបភាពដោយប្រើ Co-op Translator៖ ករណីសិក្សា Phi-3 Cookbook](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [បកប្រែកម្មវិធីសិក្សា AI និង ML for Beginners ក្នុងរយៈពេលតិចជាងមួយថ្ងៃ](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### ការស្វែងយល់ស៊ីជម្រៅផ្នែកវិស្វកម្ម

- [គិតឡើងវិញអំពីការបកប្រែឯកសារ៖ ចាត់ទុកការបកប្រែជាទ្រព្យសម្បត្តិសូហ្វវែរដែលមានកំណែ](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [ដោះស្រាយ Markdown ដែលខូចក្នុងការបកប្រែ AI៖ ពង្រឹងបំពង់ដំណើរការផលិតកម្ម](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## ឯកសារណែនាំ

- [គេហទំព័រឯកសារណែនាំ](https://azure.github.io/co-op-translator/)
- [ជ្រើសរើសលំហូរការងារ](./docs/workflows.md)
- [ការកំណត់រចនាសម្ព័ន្ធ](./docs/configuration.md)
- [ការរៀបចំ Azure AI](./docs/azure-ai-setup.md)
- [ឯកសារយោង CLI](./docs/cli.md)
- [Python API](./docs/api.md)
- [ម៉ាស៊ីនមេ MCP](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [គំរូភាសា README](./docs/readme-languages-template.md)
- [ភាសាដែលគាំទ្រ](./docs/supported-languages.md)
- [ការដោះស្រាយបញ្ហា](./docs/troubleshooting.md)

### សេចក្តីណែនាំជាក់លាក់របស់ Microsoft

> [!NOTE]
> សម្រាប់តែអ្នកថែទាំឃ្លាំង Microsoft «For Beginners» ប៉ុណ្ណោះ។

- [ធ្វើបច្ចុប្បន្នភាពបញ្ជី «វគ្គសិក្សាផ្សេងទៀត»](./docs/microsoft-beginners.md)

## ភាសាដែលគាំទ្រ និងការក្លូន

Co-op Translator គាំទ្រកូដភាសានិងតំបន់ជាង 50។ បើកផ្នែកនេះដើម្បីរកមើលឯកសារ README ដែលបានបកប្រែ និងមើលរបៀបក្លូនឃ្លាំងដោយមិនរួមបញ្ចូលធនធានបកប្រែ។

<details>
<summary>មើលភាសាដែលគាំទ្រ និងសេចក្តីណែនាំអំពី sparse-checkout</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[ភាសាអារ៉ាប់](../ar/README.md) | [ភាសាបេងហ្គាល់](../bn/README.md) | [ភាសាប៊ុលហ្គារី](../bg/README.md) | [ភាសាភូមា (មីយ៉ាន់ម៉ា)](../my/README.md) | [ភាសាចិន (អក្សរសាមញ្ញ)](../zh-CN/README.md) | [ភាសាចិន (អក្សរបុរាណ ហុងកុង)](../zh-HK/README.md) | [ភាសាចិន (អក្សរបុរាណ ម៉ាកាវ)](../zh-MO/README.md) | [ភាសាចិន (អក្សរបុរាណ តៃវ៉ាន់)](../zh-TW/README.md) | [ភាសាក្រូអាត](../hr/README.md) | [ភាសាឆេក](../cs/README.md) | [ភាសាដាណឺម៉ាក](../da/README.md) | [ភាសាហូឡង់](../nl/README.md) | [ភាសាអេស្តូនី](../et/README.md) | [ភាសាហ្វាំងឡង់](../fi/README.md) | [ភាសាបារាំង](../fr/README.md) | [ភាសាអាល្លឺម៉ង់](../de/README.md) | [ភាសាក្រិក](../el/README.md) | [ភាសាហេព្រើរ](../he/README.md) | [ភាសាហិណ្ឌី](../hi/README.md) | [ភាសាហុងគ្រី](../hu/README.md) | [ភាសាឥណ្ឌូណេស៊ី](../id/README.md) | [ភាសាអ៊ីតាលី](../it/README.md) | [ភាសាជប៉ុន](../ja/README.md) | [ភាសាកណ្ណដា](../kn/README.md) | [ភាសាខ្មែរ](./README.md) | [ភាសាកូរ៉េ](../ko/README.md) | [ភាសាលីទុយអានី](../lt/README.md) | [ភាសាម៉ាឡេ](../ms/README.md) | [ភាសាម៉ាឡាយ៉ាឡាំ](../ml/README.md) | [ភាសាម៉ារ៉ាធី](../mr/README.md) | [ភាសានេប៉ាល់](../ne/README.md) | [ភាសាភីដជីននីហ្សេរីយ៉ា](../pcm/README.md) | [ភាសាន័រវែស](../no/README.md) | [ភាសាពែរ្ស (ហ្វាស៊ី)](../fa/README.md) | [ភាសាប៉ូឡូញ](../pl/README.md) | [ភាសាព័រទុយហ្គាល់ (ប្រេស៊ីល)](../pt-BR/README.md) | [ភាសាព័រទុយហ្គាល់ (ព័រទុយហ្គាល់)](../pt-PT/README.md) | [ភាសាពុនចាប៊ី (អក្សរគួរមុខី)](../pa/README.md) | [ភាសារ៉ូម៉ានី](../ro/README.md) | [ភាសារុស្ស៊ី](../ru/README.md) | [ភាសាស៊ែប៊ី (អក្សរស៊ីរីលីក)](../sr/README.md) | [ភាសាស្លូវ៉ាគី](../sk/README.md) | [ភាសាស្លូវេនី](../sl/README.md) | [ភាសាអេស្ប៉ាញ](../es/README.md) | [ភាសាស្វាហ៊ីលី](../sw/README.md) | [ភាសាស៊ុយអែត](../sv/README.md) | [ភាសាតាហ្គាឡុក (ហ្វីលីពីន)](../tl/README.md) | [ភាសាតាមីល](../ta/README.md) | [ភាសាតេលូគូ](../te/README.md) | [ភាសាថៃ](../th/README.md) | [ភាសាទួរគី](../tr/README.md) | [ភាសាអ៊ុយក្រែន](../uk/README.md) | [ភាសាអ៊ូឌូ](../ur/README.md) | [ភាសាវៀតណាម](../vi/README.md)

> **ចូលចិត្តក្លូនទៅក្នុងម៉ាស៊ីនផ្ទាល់ខ្លួនមែនទេ??**
>
> ឃ្លាំងកូដនេះមានការបកប្រែជាង ៥០ ភាសា ដែលធ្វើឱ្យទំហំទាញយកកើនឡើងយ៉ាងច្រើន។ ដើម្បីក្លូនដោយមិនទាញយកការបកប្រែ សូមប្រើ sparse checkout៖
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/Azure/co-op-translator.git
> cd co-op-translator
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/Azure/co-op-translator.git
> cd co-op-translator
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> វិធីនេះនឹងផ្តល់ឱ្យអ្នកនូវអ្វីៗគ្រប់យ៉ាងដែលត្រូវការដើម្បីបញ្ចប់វគ្គសិក្សា ដោយទាញយកបានលឿនជាងមុនច្រើន។
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## ការចូលរួមចំណែក

ចេះភាសាមួយ ហើយបានប្រទះឃើញបញ្ហាក្នុងការបកប្រែមែនទេ? [ចូលរួមចំណែកលើកដំបូងដោយមិនចាំបាច់សរសេរកូដ](./CONTRIBUTING.md#your-first-contribution-no-coding-required) ដោយចែករំលែកឧទាហរណ៍ ឬពិនិត្យមើលការកែតម្រូវដែលបានស្នើ។

សូមមើល [CONTRIBUTING.md](./CONTRIBUTING.md) សម្រាប់ការរៀបចំបរិស្ថានអភិវឌ្ឍន៍ អនុសញ្ញាសរសេរកូដ និងការណែនាំអំពី pull request។

[![អ្នករួមចំណែករបស់ co-op-translator](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## ក្រមសីលធម៌

គម្រោងនេះបានអនុម័ត [ក្រមសីលធម៌កម្មវិធីប្រភពបើកចំហរបស់ Microsoft](https://opensource.microsoft.com/codeofconduct/).
សម្រាប់ព័ត៌មានបន្ថែម សូមមើល [សំណួរដែលសួរញឹកញាប់អំពីក្រមសីលធម៌](https://opensource.microsoft.com/codeofconduct/faq/) ឬទាក់ទង [opencode@microsoft.com](mailto:opencode@microsoft.com) ប្រសិនបើមានសំណួរ ឬមតិយោបល់បន្ថែម។

## AI ប្រកបដោយទំនួលខុសត្រូវ

Microsoft ប្តេជ្ញាជួយអតិថិជនឱ្យប្រើផលិតផល AI របស់យើងដោយមានទំនួលខុសត្រូវ ចែករំលែកអ្វីដែលយើងបានរៀន និងកសាងភាពជាដៃគូផ្អែកលើទំនុកចិត្ត តាមរយៈឧបករណ៍ដូចជា Transparency Notes និង Impact Assessments។ ធនធានទាំងនេះជាច្រើនអាចរកបាននៅ [https://aka.ms/RAI](https://aka.ms/RAI).
វិធីសាស្ត្ររបស់ Microsoft ចំពោះ AI ប្រកបដោយទំនួលខុសត្រូវ មានមូលដ្ឋានលើគោលការណ៍ AI របស់យើង រួមមាន ភាពយុត្តិធម៌ ភាពអាចទុកចិត្តបាន និងសុវត្ថិភាព ភាពឯកជន និងសន្តិសុខ ភាពរួមបញ្ចូល តម្លាភាព និងការទទួលខុសត្រូវ។

ម៉ូដែលភាសាធម្មជាតិ រូបភាព និងសំឡេងទ្រង់ទ្រាយធំ ដូចជាម៉ូដែលដែលប្រើក្នុងគំរូនេះ អាចមានឥរិយាបថមិនយុត្តិធម៌ មិនអាចទុកចិត្តបាន ឬប្រមាថមើលងាយ ហើយអាចបង្កគ្រោះថ្នាក់ជាលទ្ធផល។ សូមពិនិត្យមើល [កំណត់សម្គាល់តម្លាភាពរបស់សេវា Azure OpenAI](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) ដើម្បីយល់ដឹងអំពីហានិភ័យ និងដែនកំណត់។

វិធីសាស្ត្រដែលបានណែនាំសម្រាប់កាត់បន្ថយហានិភ័យទាំងនេះ គឺបញ្ចូលប្រព័ន្ធសុវត្ថិភាពទៅក្នុងស្ថាបត្យកម្មរបស់អ្នក ដើម្បីអាចរកឃើញ និងទប់ស្កាត់ឥរិយាបថបង្កគ្រោះថ្នាក់។ [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) ផ្តល់ជូនស្រទាប់ការពារដាច់ដោយឡែកមួយ ដែលអាចរកឃើញមាតិកាបង្កគ្រោះថ្នាក់ដែលបង្កើតដោយអ្នកប្រើប្រាស់ និង AI នៅក្នុងកម្មវិធី និងសេវាកម្ម។ Azure AI Content Safety រួមមាន API សម្រាប់អត្ថបទ និងរូបភាព ដែលអនុញ្ញាតឱ្យអ្នករកឃើញសម្ភារៈបង្កគ្រោះថ្នាក់។ យើងក៏មាន Content Safety Studio អន្តរកម្ម ដែលអនុញ្ញាតឱ្យអ្នកមើល ស្វែងយល់ និងសាកល្បងកូដគំរូសម្រាប់រកឃើញមាតិកាបង្កគ្រោះថ្នាក់ក្នុងទម្រង់ផ្សេងៗគ្នា។ ឯកសារខាងក្រោម [ឯកសារណែនាំរហ័ស](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) នឹងណែនាំអ្នកអំពីការផ្ញើសំណើទៅកាន់សេវាកម្ម។

ចំណុចមួយទៀតដែលត្រូវពិចារណា គឺដំណើរការរួមរបស់កម្មវិធី។ សម្រាប់កម្មវិធីពហុម៉ូឌុល និងពហុម៉ូដែល យើងចាត់ទុកថាដំណើរការល្អ គឺប្រព័ន្ធដំណើរការដូចការរំពឹងទុករបស់អ្នក និងអ្នកប្រើប្រាស់ រួមទាំងការមិនបង្កើតលទ្ធផលបង្កគ្រោះថ្នាក់ផងដែរ។ ការវាយតម្លៃដំណើរការរបស់កម្មវិធីទាំងមូលដោយប្រើ [រង្វាស់គុណភាពនៃការបង្កើត និងហានិភ័យ ព្រមទាំងសុវត្ថិភាព](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

អ្នកអាចវាយតម្លៃកម្មវិធី AI របស់អ្នកក្នុងបរិស្ថានអភិវឌ្ឍន៍ ដោយប្រើ [prompt flow SDK](https://microsoft.github.io/promptflow/index.html). ប្រសិនបើមានសំណុំទិន្នន័យសាកល្បង ឬគោលដៅណាមួយ លទ្ធផលដែលកម្មវិធី AI បង្កើតនឹងត្រូវបានវាស់វែងជាបរិមាណ ដោយប្រើឧបករណ៍វាយតម្លៃដែលមានស្រាប់ ឬឧបករណ៍វាយតម្លៃផ្ទាល់ខ្លួនតាមជម្រើសរបស់អ្នក។ ដើម្បីចាប់ផ្តើមប្រើ prompt flow SDK សម្រាប់វាយតម្លៃប្រព័ន្ធរបស់អ្នក អ្នកអាចអនុវត្តតាម [មគ្គុទ្ទេសក៍ចាប់ផ្តើមរហ័ស](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk). បន្ទាប់ពីដំណើរការការវាយតម្លៃរួច អ្នកអាច [បង្ហាញជារូបភាពនូវលទ្ធផលនៅក្នុង Azure AI Studio](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## ពាណិជ្ជសញ្ញា

គម្រោងនេះអាចមានពាណិជ្ជសញ្ញា ឬឡូហ្គោសម្រាប់គម្រោង ផលិតផល ឬសេវាកម្មផ្សេងៗ។ ការប្រើប្រាស់ពាណិជ្ជសញ្ញា ឬឡូហ្គោរបស់ Microsoft ដែលបានអនុញ្ញាត
គឺស្ថិតក្រោមលក្ខខណ្ឌ និងត្រូវអនុវត្តតាម
[គោលការណ៍ពាណិជ្ជសញ្ញា និងម៉ាកយីហោរបស់ Microsoft](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
ការប្រើប្រាស់ពាណិជ្ជសញ្ញា ឬឡូហ្គោរបស់ Microsoft នៅក្នុងកំណែដែលបានកែប្រែនៃគម្រោងនេះ មិនត្រូវបង្កឱ្យមានការភាន់ច្រឡំ ឬបញ្ជាក់ថា Microsoft ជាអ្នកឧបត្ថម្ភឡើយ។
ការប្រើប្រាស់ពាណិជ្ជសញ្ញា ឬឡូហ្គោរបស់ភាគីទីបី ស្ថិតក្រោមគោលការណ៍របស់ភាគីទីបីនោះ។

## ស្នើសុំជំនួយ

ប្រសិនបើមានបញ្ហាជាមួយគម្រោង សូមបើក [បញ្ហា GitHub](https://github.com/Azure/co-op-translator/issues). ប្រសិនបើមានសំណួរអំពីការបង្កើតកម្មវិធី AI សូមប្រើបណ្តាញសហគមន៍ Microsoft Foundry៖

[![Discord របស់ Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![វេទិកាអ្នកអភិវឌ្ឍន៍ Microsoft Foundry](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)