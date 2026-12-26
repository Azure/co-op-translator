# Co-op Translator

Mek GitHub documentation wey dey different languages stay current as source dey change.

Co-op Translator dey detect source content wey don change, update translations wey don old, and preserve links and Markdown structure, Jupyter notebooks, and images.

**Use AI agent?** Install di [Co-op Translator skill](./docs/agents.md) to translate repository documentation, sync files wey don change, and check di results. Use am when plenty languages, linked documents, or regular updates need workflow wey you fit repeat.

Translate Markdown and notebooks wit **Azure OpenAI, OpenAI, or Anthropic**. By default, image translation dey use **GPT-6.1 Terra for Azure OpenAI**. E dey read and translate text wit one request, then di renderer wey dey already dey put am for di original image. [Set up Terra or choose Document Intelligence Read](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

When you don configure Document Intelligence credentials, if Azure OpenAI return invalid image response, e go try again for dat image and language, using OCR and text translation separately.

> [!WARNING]
> **Upgrade from 0.24.x** — If you no choose image provider, image runs go now send di full image to Azure OpenAI. Configure your Terra deployment before you upgrade, or set `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` for separate OCR. To keep di previous provider for small time, set `azure_computer_vision` am by yourself. Microsoft go [stop Image Analysis 4.0 on September 25, 2028](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options). E no go affect text-only runs.

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![Python package](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![Container: GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![License: MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![Downloads every month](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[Start here](#get-started)** · **[See real repositories](#see-co-op-translator-in-real-repositories)** · **[Read di documentation](https://azure.github.io/co-op-translator/)**

## See di result, then try am

See how dem dey use Co-op Translator for **AI Agents for Beginners**: di same README section for English and Korean.

| English | Korean |
| --- | --- |
| [![English README: Getting Started](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![Korean README: Getting Started](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[English source](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [Korean translation](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[Try di small translation example](./docs/first-translation.md)**: preview two Markdown files without credentials, translate dem, edit di source, and check di translation diff and review results.

Di CLI dey update files wey don change and skip translations wey no change.

**Edit translations by hand?** When di source change, di default CLI and Actions workflows go translate di whole affected file again and fit overwrite wetin you write. Check each update before you merge am. To preserve human edits wey don get approval at Markdown block level, you need optional [Python API translation state provider](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

Python integrations fit choose another [Azure deployment for Markdown recovery](./docs/api.md#configure-markdown-recovery-models).

## Why Co-op Translator?

Translation no finish when model return text. Documentation for repository level need stay complete, easy to navigate, and in sync after every source change.

| Problem | How Co-op Translator dey help |
| --- | --- |
| Source content dey change all di time | Source hashes and metadata for each language dey identify files wey don old and skip translations wey no change. |
| Long documents no fit inside one model response wey you fit trust | Dem dey split Markdown into chunks wey easy to handle, and retry or split again sections wey fail. |
| Models fit change Markdown structure or link destinations | Structure checks and parser-based protection dey preserve Markdown URLs, code, and Markdown structure. |
| Links suppose follow di translated repository tree | Dem dey rewrite relative links for Markdown, notebooks, images, and README files to match `translations/<lang>/...`. |
| Repository get more dan prose | One workflow fit handle Markdown, Jupyter notebooks, text inside images, and review for di whole repository. |

## See Co-op Translator for real repositories

Microsoft open-source learning repositories wey combine lessons, code samples, links, notebooks, and supporting files don use Co-op Translator.

| Repository | Translations |
| --- | --- |
| [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) | [Browse translations](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) | [Browse translations](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [MCP for Beginners](https://github.com/microsoft/mcp-for-beginners) | [Browse translations](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>Explore more Microsoft learning repositories wey get plenty languages</summary>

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

## Start here

Install Co-op Translator and preview di work without setting up provider credentials:

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

Set up [Azure OpenAI, OpenAI, or Anthropic credentials](./docs/configuration.md), then run di translation and automatic review:

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

For your first run, start wit [Choose your workflow](./docs/workflows.md). E dey compare local translation, Python automation, GitHub Actions, containers, and integration wit agents or editors.

For documentation sites wey get custom translation folder, use
`translate -r docs --translations-dir i18n -l "ko" -md` to write inside
`docs/i18n/ko/`. Check di [CLI reference](./docs/cli.md#common-examples) for path rules.

For bigger text batches, use `translate -l "ko ja" -md --concurrency 4` to process up to four file/translations for different languages at once. Di default na one. Check [text concurrency](./docs/cli.md#text-concurrency) for scope and how to use am.

You want translation pull request first? Follow [Your first README translation PR](./docs/github-actions.md#your-first-readme-translation-pr): choose one language, preview di work, then create and review README translation before merging. You no need set up image service.

## How e dey work

1. **Plan:** scan di repository, make language codes consistent, and find new source content or content wey don old.
2. **Translate:** process Markdown, notebook cells, and text inside images wit configured providers. MCP host agents fit translate Markdown and notebook chunks.
3. **Preserve structure:** protect code and URL destinations, then rewrite relative paths to match di translated repository tree.
4. **Track and review:** save metadata for each language so later runs fit skip files wey no change and report translations wey dey missing, old, or no complete for structure.

Translated content dey remain for di repository, where people fit review am, track versions, and update am together wit di source.

Source files and notebook cells dey use SHA-256 now. When you upgrade, old MD5 metadata go mark translations as old one time. Preview di files wey go affect wit `translate -l "ko" -md --dry-run` before you run translation batch wey you go pay for.

Metadata for each language dey track whether translation still fresh; read more about [managing translations as versioned software artifacts](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## Choose your interface

| Interface | Best for | Guide |
| --- | --- | --- |
| CLI | Local repository work and scripts | [CLI reference](./docs/cli.md) |
| Python API | Applications and custom automation | [Python API](./docs/api.md) |
| MCP server | Workflows for agents and editors, including host-agent translation of Markdown and notebook chunks | [MCP server](./docs/mcp.md) |
| GitHub Actions | Repository translation for CI | [GitHub Actions](./docs/github-actions.md) |
| Container | CLI runs wey dey isolated or easy to repeat | [Quick run](#container) |

### Container

Quick run for container wit Bash or Zsh:

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

Quick run for container wit PowerShell:

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## Microsoft feature

- **Microsoft's The Future of AI series:** [Unlock Global Collaboration with Co-op Translator: Automate Markdown and Image Translations Using Azure AI Foundry](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **Open am for Microsoft:** [Unlocking Multilingual Accessibility with Co-op Translator: A Case Study on Phi-3 Cookbook](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [Unlocking Multilingual Mastery: Dive into Co-op Translator with Azure](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![Open am for Microsoft: Co-op Translator and Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## Case studies and engineering deep dives

### Case studies

- [Automate Markdown and Image Translations Using Co-op Translator: Phi-3 Cookbook Case Study](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [Translate AI and ML for Beginners curriculums in less than one day](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### Engineering deep dives

- [Rethinking Documentation Translation: Treating Translations as Versioned Software Assets](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [Fixing Broken Markdown in AI Translation: Hardening a Production Pipeline](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## Documentation

- [Documentation site](https://azure.github.io/co-op-translator/)
- [Choose your workflow](./docs/workflows.md)
- [Configuration](./docs/configuration.md)
- [Azure AI setup](./docs/azure-ai-setup.md)
- [CLI reference](./docs/cli.md)
- [Python API](./docs/api.md)
- [MCP server](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [README languages template](./docs/readme-languages-template.md)
- [Supported languages](./docs/supported-languages.md)
- [Troubleshooting](./docs/troubleshooting.md)

### Guide for Microsoft repositories

> [!NOTE]
> Na only people wey dey maintain Microsoft “For Beginners” repositories suppose use am.

- [Updating di “other courses” list](./docs/microsoft-beginners.md)

## Supported languages and cloning

Co-op Translator dey support more dan 50 language and locale codes. Open dis section to browse translated README files and see how to clone di repository without translation files.

<details>
<summary>View supported languages and sparse-checkout instructions</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabic](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarian](../bg/README.md) | [Burmese (Myanmar)](../my/README.md) | [Chinese (Simplified)](../zh-CN/README.md) | [Chinese (Traditional, Hong Kong)](../zh-HK/README.md) | [Chinese (Traditional, Macau)](../zh-MO/README.md) | [Chinese (Traditional, Taiwan)](../zh-TW/README.md) | [Croatian](../hr/README.md) | [Czech](../cs/README.md) | [Danish](../da/README.md) | [Dutch](../nl/README.md) | [Estonian](../et/README.md) | [Finnish](../fi/README.md) | [French](../fr/README.md) | [German](../de/README.md) | [Greek](../el/README.md) | [Hebrew](../he/README.md) | [Hindi](../hi/README.md) | [Hungarian](../hu/README.md) | [Indonesian](../id/README.md) | [Italian](../it/README.md) | [Japanese](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korean](../ko/README.md) | [Lithuanian](../lt/README.md) | [Malay](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigerian Pidgin](./README.md) | [Norwegian](../no/README.md) | [Persian (Farsi)](../fa/README.md) | [Polish](../pl/README.md) | [Portuguese (Brazil)](../pt-BR/README.md) | [Portuguese (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romanian](../ro/README.md) | [Russian](../ru/README.md) | [Serbian (Cyrillic)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenian](../sl/README.md) | [Spanish](../es/README.md) | [Swahili](../sw/README.md) | [Swedish](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turkish](../tr/README.md) | [Ukrainian](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamese](../vi/README.md)

> **Prefer make clone for your own computer?**
>
> Dis repository get more than 50 language translations wey dey make download size plenty bigger. To clone am without translations, use sparse checkout:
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
> Dis one go give you everything wey you need to complete the course, and the download go fast well-well.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## Contributing

You sabi any language and don notice problem for translation? [Make your first contribution without coding](./CONTRIBUTING.md#your-first-contribution-no-coding-required) by sharing example or checking correction wey person suggest.

See [CONTRIBUTING.md](./CONTRIBUTING.md) for how to set up development, coding rules, and guidance for pull request.

[![people wey contribute to co-op-translator](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## Code of Conduct

Dis project don adopt the [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/).
For more information, check the [Code of Conduct FAQ](https://opensource.microsoft.com/codeofconduct/faq/) or contact [opencode@microsoft.com](mailto:opencode@microsoft.com) if you get more questions or comments.

## Responsible AI

Microsoft dey committed to helping our customers use our AI products responsibly, sharing wetin we don learn, and building partnerships wey get trust through tools like Transparency Notes and Impact Assessments. You fit find plenty of dis resources for [https://aka.ms/RAI](https://aka.ms/RAI).
Microsoft approach to responsible AI dey based on our AI principles: fairness, reliability and safety, privacy and security, inclusiveness, transparency, and accountability.

Large-scale natural language, image, and speech models—like the ones wey dem use for dis sample—fit behave in ways wey no fair, no reliable, or offensive, and cause harm. Abeg check the [Azure OpenAI service Transparency note](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) make you understand the risks and limitations.

The recommended way to reduce these risks na to include safety system for your architecture wey fit detect and stop harmful behavior. [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) dey provide independent protection layer wey fit detect harmful content wey users or AI generate for applications and services. Azure AI Content Safety get text and image APIs wey help you detect harmful material. We also get interactive Content Safety Studio wey let you view, explore, and try sample code to detect harmful content across different modalities. The following [quickstart documentation](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) go guide you through how to send requests to the service.

Another thing to consider na the overall performance of the application. For applications wey use multiple modalities and models, we consider performance to mean say the system dey work as you and your users expect, including say e no dey generate harmful outputs. E important to check the performance of your overall application with [generation quality and risk and safety metrics](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

You fit evaluate your AI application for your development environment with the [prompt flow SDK](https://microsoft.github.io/promptflow/index.html). Whether you get test dataset or target, built-in evaluators or custom evaluators wey you choose go measure your generative AI application outputs with numbers. To start using the prompt flow sdk to evaluate your system, follow the [quickstart guide](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk). After you run an evaluation, you fit [visualize the results in Azure AI Studio](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## Trademarks

Dis project fit contain trademarks or logos for projects, products, or services. Any approved use of Microsoft
trademarks or logos must follow
[Microsoft's Trademark & Brand Guidelines](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
If you use Microsoft trademarks or logos for modified versions of dis project, e no suppose cause confusion or suggest say Microsoft sponsor am.
Any use of trademarks or logos from other parties must follow their policies.

## Getting help

If you get problem with the project, open one [GitHub issue](https://github.com/Azure/co-op-translator/issues). If you get questions about building AI applications, use the Microsoft Foundry community channels:

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Microsoft Foundry Developer Forum](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)