# Co-op Translator

ನಿಮ್ಮ ಮೂಲ ವಿಷಯ ಬದಲಾದಂತೆ ಬಹುಭಾಷಾ GitHub ದಸ್ತಾವೇಜುಗಳನ್ನು ನವೀಕೃತವಾಗಿರಿಸಿ.

Co-op Translator ಬದಲಾಗಿರುವ ಮೂಲ ವಿಷಯವನ್ನು ಪತ್ತೆಹಚ್ಚಿ, ಹಳೆಯ ಅನುವಾದಗಳನ್ನು ನವೀಕರಿಸುತ್ತದೆ ಮತ್ತು Markdown, Jupyter ನೋಟ್‌ಬುಕ್‌ಗಳು ಹಾಗೂ ಚಿತ್ರಗಳ ಲಿಂಕ್‌ಗಳು ಮತ್ತು ರಚನೆಯನ್ನು ಹಾಗೆಯೇ ಉಳಿಸುತ್ತದೆ.

**AI ಏಜೆಂಟ್ ಬಳಸುವುದು?** ಸ್ಥಾಪಿಸಿ [Co-op Translator ಕೌಶಲ್ಯವನ್ನು](./docs/agents.md) ರೆಪೊಸಿಟರಿ ದಸ್ತಾವೇಜುಗಳನ್ನು ಅನುವಾದಿಸಲು, ಬದಲಾಗಿರುವ ಫೈಲ್‌ಗಳನ್ನು ಸಿಂಕ್ ಮಾಡಲು ಮತ್ತು ಫಲಿತಾಂಶಗಳನ್ನು ಪರಿಶೀಲಿಸಲು. ಬಹು ಭಾಷೆಗಳು, ಲಿಂಕ್ ಮಾಡಲಾದ ದಾಖಲೆಗಳು ಅಥವಾ ಪುನರಾವರ್ತಿತ ನವೀಕರಣಗಳಿಗೆ ಪುನರಾವರ್ತಿಸಬಹುದಾದ ಕಾರ್ಯವಿಧಾನ ಬೇಕಾದಾಗ ಇದನ್ನು ಬಳಸಿ.

ಇದರೊಂದಿಗೆ Markdown ಮತ್ತು ನೋಟ್‌ಬುಕ್‌ಗಳನ್ನು ಅನುವಾದಿಸಿ **Azure OpenAI, OpenAI ಅಥವಾ Anthropic**. ಚಿತ್ರ ಅನುವಾದಕ್ಕೆ ಪೂರ್ವನಿಯೋಜಿತವಾಗಿ ಬಳಸುವುದು **Azure OpenAIಯಲ್ಲಿನ GPT-6.1 Terra**. ಇದು ಒಂದೇ ವಿನಂತಿಯಲ್ಲಿ ಪಠ್ಯವನ್ನು ಓದಿ ಅನುವಾದಿಸುತ್ತದೆ; ನಂತರ ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ ರೆಂಡರರ್ ಅದನ್ನು ಮೂಲ ಚಿತ್ರದ ಮೇಲೆ ಇರಿಸುತ್ತದೆ. [Terra ಅನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡಿ ಅಥವಾ Document Intelligence Read ಆಯ್ಕೆಮಾಡಿ](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Document Intelligence ರುಜುವಾತುಗಳನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡಿದಾಗ, ಅಮಾನ್ಯ Azure OpenAI ಚಿತ್ರ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಆ ಚಿತ್ರ ಮತ್ತು ಭಾಷೆಗೆ ಪ್ರತ್ಯೇಕ OCR ಹಾಗೂ ಪಠ್ಯ ಅನುವಾದ ಬಳಸಿ ಮತ್ತೆ ಪ್ರಯತ್ನಿಸಲಾಗುತ್ತದೆ.

> [!WARNING]
> **0.24.x ನಿಂದ ಅಪ್‌ಗ್ರೇಡ್ ಮಾಡುವುದು** — ಯಾವುದೇ ಚಿತ್ರ ಪೂರೈಕೆದಾರರನ್ನು ಆಯ್ಕೆ ಮಾಡದಿದ್ದರೆ, ಚಿತ್ರ ಕಾರ್ಯಾಚರಣೆಗಳು ಈಗ ಸಂಪೂರ್ಣ ಚಿತ್ರವನ್ನು Azure OpenAIಗೆ ಕಳುಹಿಸುತ್ತವೆ. ಅಪ್‌ಗ್ರೇಡ್ ಮಾಡುವ ಮೊದಲು ನಿಮ್ಮ Terra ನಿಯೋಜನೆಯನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡಿ, ಇಲ್ಲವೇ ಪ್ರತ್ಯೇಕ OCRಗಾಗಿ `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` ಹೊಂದಿಸಿ. ಹಿಂದಿನ ಪೂರೈಕೆದಾರವನ್ನು ತಾತ್ಕಾಲಿಕವಾಗಿ ಉಳಿಸಿಕೊಳ್ಳಲು, ಇದನ್ನು `azure_computer_vision` ಸ್ಪಷ್ಟವಾಗಿ ಹೊಂದಿಸಿ. Microsoft [Image Analysis 4.0 ಅನ್ನು 2028ರ ಸೆಪ್ಟೆಂಬರ್ 25ರಂದು ಸ್ಥಗಿತಗೊಳಿಸಲಿದೆ](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options). ಪಠ್ಯ-ಮಾತ್ರ ಕಾರ್ಯಾಚರಣೆಗಳ ಮೇಲೆ ಪರಿಣಾಮವಿಲ್ಲ.

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![Python ಪ್ಯಾಕೇಜ್](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![ಕಂಟೇನರ್: GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![ಪರವಾನಗಿ: MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![ಮಾಸಿಕ ಡೌನ್‌ಲೋಡ್‌ಗಳು](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[ಪ್ರಾರಂಭಿಸಿ](#get-started)** · **[ನೈಜ ರೆಪೊಸಿಟರಿಗಳನ್ನು ನೋಡಿ](#see-co-op-translator-in-real-repositories)** · **[ದಸ್ತಾವೇಜನ್ನು ಓದಿ](https://azure.github.io/co-op-translator/)**

## ಫಲಿತಾಂಶವನ್ನು ನೋಡಿ, ನಂತರ ಪ್ರಯತ್ನಿಸಿ

Co-op Translator ಅನ್ನು ಇಲ್ಲಿ ಬಳಸಿರುವುದನ್ನು ನೋಡಿ **ಆರಂಭಿಕರಿಗಾಗಿ AI ಏಜೆಂಟ್‌ಗಳು**: ಇಂಗ್ಲಿಷ್ ಮತ್ತು ಕೊರಿಯನ್ ಭಾಷೆಗಳಲ್ಲಿನ ಅದೇ README ವಿಭಾಗ.

| ಇಂಗ್ಲಿಷ್ | ಕೊರಿಯನ್ |
| --- | --- |
| [![ಇಂಗ್ಲಿಷ್ README: ಪ್ರಾರಂಭಿಸುವುದು](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![ಕೊರಿಯನ್ README: ಪ್ರಾರಂಭಿಸುವುದು](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[ಇಂಗ್ಲಿಷ್ ಮೂಲ](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [ಕೊರಿಯನ್ ಅನುವಾದ](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[ಸಣ್ಣ ಅನುವಾದದ ಉದಾಹರಣೆಯನ್ನು ಪ್ರಯತ್ನಿಸಿ](./docs/first-translation.md)**: ರುಜುವಾತುಗಳಿಲ್ಲದೆ ಎರಡು Markdown ಫೈಲ್‌ಗಳನ್ನು ಪೂರ್ವವೀಕ್ಷಿಸಿ, ಅವುಗಳನ್ನು ಅನುವಾದಿಸಿ, ಮೂಲವನ್ನು ಸಂಪಾದಿಸಿ, ನಂತರ ಅನುವಾದದ ವ್ಯತ್ಯಾಸ ಮತ್ತು ಪರಿಶೀಲನಾ ಫಲಿತಾಂಶಗಳನ್ನು ನೋಡಿ.

CLI ಬದಲಾಗಿರುವ ಫೈಲ್‌ಗಳನ್ನು ನವೀಕರಿಸುತ್ತದೆ ಮತ್ತು ಬದಲಾಗದ ಅನುವಾದಗಳನ್ನು ಬಿಟ್ಟುಬಿಡುತ್ತದೆ.

**ಅನುವಾದಗಳನ್ನು ಕೈಯಾರೆ ಸಂಪಾದಿಸುವುದು?** ಮೂಲ ಬದಲಾದಾಗ, ಪೂರ್ವನಿಯೋಜಿತ CLI ಮತ್ತು Actions ಕಾರ್ಯವಿಧಾನಗಳು ಪರಿಣಾಮಿತ ಸಂಪೂರ್ಣ ಫೈಲ್ ಅನ್ನು ಮತ್ತೆ ಅನುವಾದಿಸುತ್ತವೆ ಮತ್ತು ನಿಮ್ಮ ಪದಪ್ರಯೋಗವನ್ನು ತಿದ್ದಿಬರೆಯಬಹುದು. ವಿಲೀನಗೊಳಿಸುವ ಮೊದಲು ಪ್ರತಿ ನವೀಕರಣವನ್ನು ಪರಿಶೀಲಿಸಿ. Markdown ಬ್ಲಾಕ್ ಮಟ್ಟದಲ್ಲಿ ಅಂಗೀಕರಿಸಿದ ಮಾನವ ಸಂಪಾದನೆಗಳನ್ನು ಉಳಿಸಲು ಐಚ್ಛಿಕ [Python API ಅನುವಾದ ಸ್ಥಿತಿ ಪೂರೈಕೆದಾರ](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

Python ಏಕೀಕರಣಗಳು ಪ್ರತ್ಯೇಕವಾದುದನ್ನು ಆಯ್ಕೆಮಾಡಬಹುದು [Markdown ಮರುಪಡೆಯುವಿಕೆಗಾಗಿ Azure ನಿಯೋಜನೆ](./docs/api.md#configure-markdown-recovery-models).

## Co-op Translator ಏಕೆ?

ಮಾದರಿ ಪಠ್ಯವನ್ನು ಹಿಂತಿರುಗಿಸಿದಾಗ ಅನುವಾದ ಮುಗಿಯುವುದಿಲ್ಲ. ರೆಪೊಸಿಟರಿ ಮಟ್ಟದ ದಸ್ತಾವೇಜುಗಳು ಪ್ರತಿ ಮೂಲ ಬದಲಾವಣೆಯ ನಂತರವೂ ಸಂಪೂರ್ಣವಾಗಿ, ಸುಲಭವಾಗಿ ನ್ಯಾವಿಗೇಟ್ ಮಾಡಬಹುದಾಗಿ ಮತ್ತು ಸಿಂಕ್ ಆಗಿ ಉಳಿಯಬೇಕು.

| ಸಮಸ್ಯೆ | Co-op Translator ಹೇಗೆ ನೆರವಾಗುತ್ತದೆ |
| --- | --- |
| ಮೂಲ ವಿಷಯ ನಿರಂತರವಾಗಿ ಬದಲಾಗುತ್ತದೆ | ಮೂಲದ ಹ್ಯಾಶ್‌ಗಳು ಮತ್ತು ಭಾಷೆ-ನಿರ್ದಿಷ್ಟ ಮೆಟಾಡೇಟಾ ಹಳೆಯ ಫೈಲ್‌ಗಳನ್ನು ಗುರುತಿಸಿ, ಬದಲಾಗದ ಅನುವಾದಗಳನ್ನು ಬಿಟ್ಟುಬಿಡುತ್ತವೆ. |
| ದೀರ್ಘ ದಸ್ತಾವೇಜುಗಳು ವಿಶ್ವಾಸಾರ್ಹವಾದ ಒಂದೇ ಮಾದರಿ ಪ್ರತಿಕ್ರಿಯೆಯಲ್ಲಿ ಹೊಂದುವುದಿಲ್ಲ | Markdown ಅನ್ನು ನಿರ್ವಹಿಸಬಹುದಾದ ಭಾಗಗಳಾಗಿ ವಿಭಜಿಸಲಾಗುತ್ತದೆ; ವಿಫಲ ವಿಭಾಗಗಳನ್ನು ಮತ್ತೆ ಪ್ರಯತ್ನಿಸಿ ಮರು-ವಿಭಜಿಸಲಾಗುತ್ತದೆ. |
| ಮಾದರಿಗಳು Markdown ರಚನೆ ಅಥವಾ ಗಮ್ಯಸ್ಥಾನಗಳನ್ನು ಬದಲಾಯಿಸಬಹುದು | ರಚನಾ ಪರಿಶೀಲನೆಗಳು ಮತ್ತು ಪಾರ್ಸರ್-ಆಧಾರಿತ ರಕ್ಷಣೆ Markdown URLಗಳು, ಕೋಡ್ ಮತ್ತು Markdown ರಚನೆಯನ್ನು ಉಳಿಸುತ್ತವೆ. |
| ಲಿಂಕ್‌ಗಳು ಅನುವಾದಿತ ರೆಪೊಸಿಟರಿ ಮರವನ್ನು ಅನುಸರಿಸಬೇಕು | Markdown, ನೋಟ್‌ಬುಕ್‌ಗಳು, ಚಿತ್ರಗಳು ಮತ್ತು README ಫೈಲ್‌ಗಳ ಸಂಬಂಧಿತ ಲಿಂಕ್‌ಗಳನ್ನು ಇದಕ್ಕಾಗಿ ಮರುಬರೆಯಲಾಗುತ್ತದೆ `translations/<lang>/...`. |
| ರೆಪೊಸಿಟರಿಯಲ್ಲಿ ಗದ್ಯಕ್ಕಿಂತ ಹೆಚ್ಚಿನ ವಿಷಯವಿರುತ್ತದೆ | ಒಂದೇ ಕಾರ್ಯವಿಧಾನ Markdown, Jupyter ನೋಟ್‌ಬುಕ್‌ಗಳು, ಚಿತ್ರ ಪಠ್ಯ ಮತ್ತು ರೆಪೊಸಿಟರಿ ಮಟ್ಟದ ಪರಿಶೀಲನೆಯನ್ನು ನಿರ್ವಹಿಸಬಹುದು. |

## ನೈಜ ರೆಪೊಸಿಟರಿಗಳಲ್ಲಿ Co-op Translator ಬಳಸಿರುವುದನ್ನು ನೋಡಿ

ಪಾಠಗಳು, ಕೋಡ್ ಮಾದರಿಗಳು, ಲಿಂಕ್‌ಗಳು, ನೋಟ್‌ಬುಕ್‌ಗಳು ಮತ್ತು ಪೂರಕ ಸಂಪನ್ಮೂಲಗಳನ್ನು ಒಳಗೊಂಡಿರುವ Microsoft ಮುಕ್ತ-ಮೂಲ ಕಲಿಕಾ ರೆಪೊಸಿಟರಿಗಳಲ್ಲಿ Co-op Translator ಅನ್ನು ಬಳಸಲಾಗಿದೆ.

| ರೆಪೊಸಿಟರಿ | ಅನುವಾದಗಳು |
| --- | --- |
| [ಆರಂಭಿಕರಿಗಾಗಿ AI ಏಜೆಂಟ್‌ಗಳು](https://github.com/microsoft/ai-agents-for-beginners) | [ಅನುವಾದಗಳನ್ನು ವೀಕ್ಷಿಸಿ](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [ಆರಂಭಿಕರಿಗಾಗಿ ಜನರೇಟಿವ್ AI](https://github.com/microsoft/generative-ai-for-beginners) | [ಅನುವಾದಗಳನ್ನು ವೀಕ್ಷಿಸಿ](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [ಆರಂಭಿಕರಿಗಾಗಿ MCP](https://github.com/microsoft/mcp-for-beginners) | [ಅನುವಾದಗಳನ್ನು ವೀಕ್ಷಿಸಿ](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>ಬಹುಭಾಷಾ Microsoft ಕಲಿಕಾ ರೆಪೊಸಿಟರಿಗಳನ್ನು ಇನ್ನಷ್ಟು ಅನ್ವೇಷಿಸಿ</summary>

- [ಆರಂಭಿಕರಿಗಾಗಿ LangChain4j](https://github.com/microsoft/LangChain4j-for-Beginners)
- [ಆರಂಭಿಕರಿಗಾಗಿ AZD](https://github.com/microsoft/AZD-for-beginners)
- [ಆರಂಭಿಕರಿಗಾಗಿ Edge AI](https://github.com/microsoft/edgeai-for-beginners)
- [ಶೂನ್ಯದಿಂದ ಉತ್ಪಾದನೆವರೆಗಿನ AI ಏಜೆಂಟ್‌ಗಳ ನಿರ್ಮಾಣ](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)
- [MCP Server ಮತ್ತು PostgreSQL ಮಾದರಿ - ಚಿಲ್ಲರೆ ಮಾರಾಟ ವಿಶ್ಲೇಷಣೆ](https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail)
- [.NET ಬಳಸಿ ಆರಂಭಿಕರಿಗಾಗಿ ಜನರೇಟಿವ್ AI](https://github.com/microsoft/Generative-AI-for-beginners-dotnet)
- [Java ಬಳಸಿ ಆರಂಭಿಕರಿಗಾಗಿ ಜನರೇಟಿವ್ AI](https://github.com/microsoft/generative-ai-for-beginners-java)
- [ಆರಂಭಿಕರಿಗಾಗಿ ML](https://aka.ms/ml-beginners)
- [ಆರಂಭಿಕರಿಗಾಗಿ ಡೇಟಾ ಸೈನ್ಸ್](https://aka.ms/datascience-beginners)
- [ಆರಂಭಿಕರಿಗಾಗಿ AI](https://aka.ms/ai-beginners)
- [ಆರಂಭಿಕರಿಗಾಗಿ ಸೈಬರ್‌ಸುರಕ್ಷತೆ](https://github.com/microsoft/Security-101)
- [ಆರಂಭಿಕರಿಗಾಗಿ ವೆಬ್ ಅಭಿವೃದ್ಧಿ](https://aka.ms/webdev-beginners)
- [ಆರಂಭಿಕರಿಗಾಗಿ IoT](https://aka.ms/iot-beginners)
- [PhiCookBook](https://github.com/microsoft/PhiCookBook)

</details>

## ಪ್ರಾರಂಭಿಸಿ

Co-op Translator ಅನ್ನು ಸ್ಥಾಪಿಸಿ ಮತ್ತು ಪೂರೈಕೆದಾರರ ರುಜುವಾತುಗಳನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡದೆಯೇ ಕಾರ್ಯವನ್ನು ಪೂರ್ವವೀಕ್ಷಿಸಿ:

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

ಕಾನ್ಫಿಗರ್ ಮಾಡಿ [Azure OpenAI, OpenAI ಅಥವಾ Anthropic ರುಜುವಾತುಗಳನ್ನು](./docs/configuration.md), ನಂತರ ಅನುವಾದ ಮತ್ತು ನಿರ್ಧಾರಾತ್ಮಕ ಪರಿಶೀಲನೆಯನ್ನು ನಡೆಸಿ:

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

ಮೊದಲ ಬಾರಿಗೆ ನಡೆಸುವಾಗ, ಇದರಿಂದ ಪ್ರಾರಂಭಿಸಿ [ನಿಮ್ಮ ಕಾರ್ಯವಿಧಾನವನ್ನು ಆಯ್ಕೆಮಾಡಿ](./docs/workflows.md). ಇದು ಸ್ಥಳೀಯ ಅನುವಾದ, Python ಸ್ವಯಂಚಾಲನೆ, GitHub Actions, ಕಂಟೇನರ್‌ಗಳು ಮತ್ತು ಏಜೆಂಟ್ ಅಥವಾ ಎಡಿಟರ್ ಏಕೀಕರಣವನ್ನು ಹೋಲಿಸುತ್ತದೆ.

ಕಸ್ಟಮ್ ಅನುವಾದ ಫೋಲ್ಡರ್ ಹೊಂದಿರುವ ದಸ್ತಾವೇಜು ಸೈಟ್‌ಗಳಿಗಾಗಿ, ಇದನ್ನು ಬಳಸಿ
`translate -r docs --translations-dir i18n -l "ko" -md` ಇಲ್ಲಿ ಬರೆಯಲು
`docs/i18n/ko/`. ಮಾರ್ಗ ನಿಯಮಗಳಿಗಾಗಿ ನೋಡಿ [CLI ಉಲ್ಲೇಖ](./docs/cli.md#common-examples) .

ದೊಡ್ಡ ಪಠ್ಯ ಬ್ಯಾಚ್‌ಗಳಿಗಾಗಿ, ಇದನ್ನು ಬಳಸಿ `translate -l "ko ja" -md --concurrency 4` ಒಂದೇ ಸಮಯದಲ್ಲಿ ನಾಲ್ಕು ಫೈಲ್‌ಗಳ/ಭಾಷಾ ಅನುವಾದಗಳನ್ನು ಪ್ರಕ್ರಿಯೆಗೊಳಿಸಲು. ಪೂರ್ವನಿಯೋಜಿತ ಸಂಖ್ಯೆ ಒಂದು. ಇದರ ಬಗ್ಗೆ ನೋಡಿ [ಪಠ್ಯ ಸಮಕಾಲೀನತೆ](./docs/cli.md#text-concurrency) ವ್ಯಾಪ್ತಿ ಮತ್ತು ಬಳಕೆಗೆ.

ಮೊದಲು ಅನುವಾದದ ಪುಲ್ ರಿಕ್ವೆಸ್ಟ್ ಬೇಕೇ? ಇದನ್ನು ಅನುಸರಿಸಿ [ನಿಮ್ಮ ಮೊದಲ README ಅನುವಾದ PR](./docs/github-actions.md#your-first-readme-translation-pr): ಒಂದು ಭಾಷೆಯನ್ನು ಆಯ್ಕೆಮಾಡಿ, ಕಾರ್ಯವನ್ನು ಪೂರ್ವವೀಕ್ಷಿಸಿ, ನಂತರ ವಿಲೀನಗೊಳಿಸುವ ಮೊದಲು README ಅನುವಾದವನ್ನು ರಚಿಸಿ ಪರಿಶೀಲಿಸಿ. ಚಿತ್ರ ಸೇವೆಯನ್ನು ಹೊಂದಿಸುವ ಅಗತ್ಯವಿಲ್ಲ.

## ಇದು ಹೇಗೆ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ

1. **ಯೋಜಿಸಿ:** ರೆಪೊಸಿಟರಿಯನ್ನು ಸ್ಕ್ಯಾನ್ ಮಾಡಿ, ಭಾಷಾ ಕೋಡ್‌ಗಳನ್ನು ಸಾಮಾನ್ಯೀಕರಿಸಿ, ಹೊಸ ಅಥವಾ ಹಳೆಯ ಮೂಲ ವಿಷಯವನ್ನು ಗುರುತಿಸಿ.
2. **ಅನುವಾದಿಸಿ:** ಕಾನ್ಫಿಗರ್ ಮಾಡಲಾದ ಪೂರೈಕೆದಾರರೊಂದಿಗೆ Markdown, ನೋಟ್‌ಬುಕ್ ಸೆಲ್‌ಗಳು ಮತ್ತು ಚಿತ್ರ ಪಠ್ಯವನ್ನು ಪ್ರಕ್ರಿಯೆಗೊಳಿಸಿ. MCP ಹೋಸ್ಟ್ ಏಜೆಂಟ್‌ಗಳು Markdown ಮತ್ತು ನೋಟ್‌ಬುಕ್ ಭಾಗಗಳನ್ನು ಅನುವಾದಿಸಬಹುದು.
3. **ರಚನೆಯನ್ನು ಉಳಿಸಿ:** ಕೋಡ್ ಮತ್ತು URL ಗಮ್ಯಸ್ಥಾನಗಳನ್ನು ರಕ್ಷಿಸಿ, ನಂತರ ಅನುವಾದಿತ ರೆಪೊಸಿಟರಿ ಮರಕ್ಕೆ ಸಂಬಂಧಿತ ಮಾರ್ಗಗಳನ್ನು ಮರುಬರೆಯಿರಿ.
4. **ಟ್ರ್ಯಾಕ್ ಮಾಡಿ ಮತ್ತು ಪರಿಶೀಲಿಸಿ:** ಭಾಷೆ-ನಿರ್ದಿಷ್ಟ ಮೆಟಾಡೇಟಾವನ್ನು ಉಳಿಸಿ; ಇದರಿಂದ ಮುಂದಿನ ಕಾರ್ಯಾಚರಣೆಗಳು ಬದಲಾಗದ ಫೈಲ್‌ಗಳನ್ನು ಬಿಟ್ಟುಬಿಡಬಹುದು ಮತ್ತು ಕಾಣೆಯಾದ, ಹಳೆಯ ಅಥವಾ ರಚನಾತ್ಮಕವಾಗಿ ಅಪೂರ್ಣ ಅನುವಾದಗಳನ್ನು ವರದಿ ಮಾಡಬಹುದು.

ಅನುವಾದಿತ ವಿಷಯವು ರೆಪೊಸಿಟರಿಯಲ್ಲೇ ಉಳಿಯುತ್ತದೆ; ಅಲ್ಲಿ ಅದನ್ನು ಪರಿಶೀಲಿಸಬಹುದು, ಆವೃತ್ತಿ ನಿಯಂತ್ರಣದಲ್ಲಿಡಬಹುದು ಮತ್ತು ಮೂಲದೊಂದಿಗೆ ನವೀಕರಿಸಬಹುದು.

ಮೂಲ ಫೈಲ್‌ಗಳು ಮತ್ತು ನೋಟ್‌ಬುಕ್ ಸೆಲ್‌ಗಳು ಈಗ SHA-256 ಬಳಸುತ್ತವೆ. ಅಪ್‌ಗ್ರೇಡ್ ಮಾಡುವಾಗ, ಹಳೆಯ MD5 ಮೆಟಾಡೇಟಾ ಅನುವಾದಗಳನ್ನು ಒಮ್ಮೆ ಹಳೆಯದಾಗಿ ಗುರುತಿಸುತ್ತದೆ. ಪಾವತಿಸುವ ಅನುವಾದ ಬ್ಯಾಚ್ ನಡೆಸುವ ಮೊದಲು ಪರಿಣಾಮಿತ ಫೈಲ್‌ಗಳನ್ನು ಇದರೊಂದಿಗೆ ಪೂರ್ವವೀಕ್ಷಿಸಿ `translate -l "ko" -md --dry-run` ಪಾವತಿಸುವ ಅನುವಾದ ಬ್ಯಾಚ್ ನಡೆಸುವ ಮೊದಲು.

ಭಾಷೆ-ನಿರ್ದಿಷ್ಟ ಮೆಟಾಡೇಟಾ ಅನುವಾದದ ನವೀನತೆಯನ್ನು ಟ್ರ್ಯಾಕ್ ಮಾಡುತ್ತದೆ; ಇದರ ಬಗ್ಗೆ ಇನ್ನಷ್ಟು ಓದಿ [ಅನುವಾದಗಳನ್ನು ಆವೃತ್ತಿ ನಿಯಂತ್ರಿತ ಸಾಫ್ಟ್‌ವೇರ್ ಕಲಾಕೃತಿಗಳಾಗಿ ನಿರ್ವಹಿಸುವುದು](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## ನಿಮ್ಮ ಇಂಟರ್‌ಫೇಸ್ ಆಯ್ಕೆಮಾಡಿ

| ಇಂಟರ್‌ಫೇಸ್ | ಯಾರಿಗೆ ಸೂಕ್ತ | ಮಾರ್ಗದರ್ಶಿ |
| --- | --- | --- |
| CLI | ಸ್ಥಳೀಯ ರೆಪೊಸಿಟರಿ ಕೆಲಸ ಮತ್ತು ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳು | [CLI ಉಲ್ಲೇಖ](./docs/cli.md) |
| Python API | ಅನ್ವಯಗಳು ಮತ್ತು ಕಸ್ಟಮ್ ಸ್ವಯಂಚಾಲನೆ | [Python API](./docs/api.md) |
| MCP ಸರ್ವರ್ | Markdown ಮತ್ತು ನೋಟ್‌ಬುಕ್ ಭಾಗಗಳ ಹೋಸ್ಟ್-ಏಜೆಂಟ್ ಅನುವಾದ ಸೇರಿದಂತೆ, ಏಜೆಂಟ್ ಮತ್ತು ಎಡಿಟರ್ ಕಾರ್ಯವಿಧಾನಗಳು | [MCP ಸರ್ವರ್](./docs/mcp.md) |
| GitHub Actions | CIಯಲ್ಲಿ ರೆಪೊಸಿಟರಿ ಅನುವಾದ | [GitHub Actions](./docs/github-actions.md) |
| ಕಂಟೇನರ್ | ಪ್ರತ್ಯೇಕಿತ ಅಥವಾ ಪುನರಾವರ್ತಿಸಬಹುದಾದ CLI ಕಾರ್ಯಾಚರಣೆಗಳು | [ತ್ವರಿತ ಕಾರ್ಯಾಚರಣೆ](#container) |

### ಕಂಟೇನರ್

Bash ಅಥವಾ Zsh ಬಳಸಿ ಕಂಟೇನರ್‌ನಲ್ಲಿ ತ್ವರಿತವಾಗಿ ಕಾರ್ಯಗತಗೊಳಿಸುವುದು:

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

PowerShell ಬಳಸಿ ಕಂಟೇನರ್‌ನಲ್ಲಿ ತ್ವರಿತವಾಗಿ ಕಾರ್ಯಗತಗೊಳಿಸುವುದು:

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## Microsoftನಿಂದ ವೈಶಿಷ್ಟ್ಯಗೊಂಡಿದೆ

- **Microsoftನ The Future of AI ಸರಣಿ:** [Co-op Translator ಮೂಲಕ ಜಾಗತಿಕ ಸಹಯೋಗವನ್ನು ಸಕ್ರಿಯಗೊಳಿಸಿ: Azure AI Foundry ಬಳಸಿ Markdown ಮತ್ತು ಚಿತ್ರಗಳ ಅನುವಾದವನ್ನು ಸ್ವಯಂಚಾಲಿತಗೊಳಿಸಿ](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **Microsoftನಲ್ಲಿ ತೆರೆಯಿರಿ:** [Co-op Translator ಮೂಲಕ ಬಹುಭಾಷಾ ಪ್ರವೇಶಾರ್ಹತೆಯನ್ನು ಸಕ್ರಿಯಗೊಳಿಸುವುದು: Phi-3 Cookbook ಕುರಿತ ಅಧ್ಯಯನ](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [ಬಹುಭಾಷಾ ಪರಿಣತಿಯನ್ನು ಅನಾವರಣಗೊಳಿಸಿ: Azure ಮೂಲಕ Co-op Translator ಅನ್ನು ಅನ್ವೇಷಿಸಿ](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![Microsoftನಲ್ಲಿ ತೆರೆಯಿರಿ: Co-op Translator ಮತ್ತು Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## ಪ್ರಕರಣ ಅಧ್ಯಯನಗಳು ಮತ್ತು ಎಂಜಿನಿಯರಿಂಗ್‌ನ ಆಳವಾದ ವಿಶ್ಲೇಷಣೆಗಳು

### ಪ್ರಕರಣ ಅಧ್ಯಯನಗಳು

- [Co-op Translator ಬಳಸಿ Markdown ಮತ್ತು ಚಿತ್ರಗಳ ಅನುವಾದವನ್ನು ಸ್ವಯಂಚಾಲಿತಗೊಳಿಸಿ: Phi-3 Cookbook ಪ್ರಕರಣ ಅಧ್ಯಯನ](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [ಆರಂಭಿಕರಿಗಾಗಿ AI ಮತ್ತು ML ಪಠ್ಯಕ್ರಮಗಳನ್ನು ಒಂದೇ ದಿನಕ್ಕಿಂತ ಕಡಿಮೆ ಅವಧಿಯಲ್ಲಿ ಅನುವಾದಿಸುವುದು](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### ಎಂಜಿನಿಯರಿಂಗ್‌ನ ಆಳವಾದ ವಿಶ್ಲೇಷಣೆಗಳು

- [ದಸ್ತಾವೇಜುಗಳ ಅನುವಾದವನ್ನು ಮರುಚಿಂತಿಸುವುದು: ಅನುವಾದಗಳನ್ನು ಆವೃತ್ತಿ ನಿಯಂತ್ರಿತ ಸಾಫ್ಟ್‌ವೇರ್ ಸಂಪನ್ಮೂಲಗಳಾಗಿ ಪರಿಗಣಿಸುವುದು](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [AI ಅನುವಾದದಲ್ಲಿನ ಮುರಿದ Markdown ಸರಿಪಡಿಸುವುದು: ಉತ್ಪಾದನಾ ಪೈಪ್‌ಲೈನ್ ಅನ್ನು ಬಲಪಡಿಸುವುದು](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## ದಸ್ತಾವೇಜುಗಳು

- [ದಸ್ತಾವೇಜುಗಳ ಸೈಟ್](https://azure.github.io/co-op-translator/)
- [ನಿಮ್ಮ ಕಾರ್ಯವಿಧಾನವನ್ನು ಆಯ್ಕೆಮಾಡಿ](./docs/workflows.md)
- [ಕಾನ್ಫಿಗರೇಶನ್](./docs/configuration.md)
- [Azure AI ಹೊಂದಿಸುವುದು](./docs/azure-ai-setup.md)
- [CLI ಉಲ್ಲೇಖ](./docs/cli.md)
- [Python API](./docs/api.md)
- [MCP ಸರ್ವರ್](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [README ಭಾಷೆಗಳ ಟೆಂಪ್ಲೇಟ್](./docs/readme-languages-template.md)
- [ಬೆಂಬಲಿತ ಭಾಷೆಗಳು](./docs/supported-languages.md)
- [ದೋಷನಿವಾರಣೆ](./docs/troubleshooting.md)

### Microsoft-ನಿರ್ದಿಷ್ಟ ಮಾರ್ಗದರ್ಶಿ

> [!NOTE]
> Microsoft “For Beginners” ರೆಪೊಸಿಟರಿಗಳ ನಿರ್ವಹಣಾಕಾರರಿಗೆ ಮಾತ್ರ.

- [“ಇತರ ಕೋರ್ಸ್‌ಗಳು” ಪಟ್ಟಿಯನ್ನು ನವೀಕರಿಸುವುದು](./docs/microsoft-beginners.md)

## ಬೆಂಬಲಿತ ಭಾಷೆಗಳು ಮತ್ತು ಕ್ಲೋನಿಂಗ್

Co-op Translator 50ಕ್ಕೂ ಹೆಚ್ಚು ಭಾಷೆ ಮತ್ತು ಸ್ಥಳೀಯ ರೂಪದ ಕೋಡ್‌ಗಳನ್ನು ಬೆಂಬಲಿಸುತ್ತದೆ. ಅನುವಾದಿತ README ಫೈಲ್‌ಗಳನ್ನು ವೀಕ್ಷಿಸಲು ಮತ್ತು ಅನುವಾದ ಸಂಪನ್ಮೂಲಗಳಿಲ್ಲದೆ ರೆಪೊಸಿಟರಿಯನ್ನು ಕ್ಲೋನ್ ಮಾಡುವ ವಿಧಾನ ತಿಳಿಯಲು ಈ ವಿಭಾಗವನ್ನು ವಿಸ್ತರಿಸಿ.

<details>
<summary>ಬೆಂಬಲಿತ ಭಾಷೆಗಳು ಮತ್ತು sparse-checkout ಸೂಚನೆಗಳನ್ನು ವೀಕ್ಷಿಸಿ</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[ಅರೇಬಿಕ್](../ar/README.md) | [ಬಂಗಾಳಿ](../bn/README.md) | [ಬಲ್ಗೇರಿಯನ್](../bg/README.md) | [ಬರ್ಮೀಸ್ (ಮ್ಯಾನ್ಮಾರ್)](../my/README.md) | [ಚೈನೀಸ್ (ಸರಳೀಕೃತ)](../zh-CN/README.md) | [ಚೈನೀಸ್ (ಸಾಂಪ್ರದಾಯಿಕ, ಹಾಂಗ್ ಕಾಂಗ್)](../zh-HK/README.md) | [ಚೈನೀಸ್ (ಸಾಂಪ್ರದಾಯಿಕ, ಮಕಾವು)](../zh-MO/README.md) | [ಚೈನೀಸ್ (ಸಾಂಪ್ರದಾಯಿಕ, ತೈವಾನ್)](../zh-TW/README.md) | [ಕ್ರೊಯೇಷಿಯನ್](../hr/README.md) | [ಜೆಕ್](../cs/README.md) | [ಡ್ಯಾನಿಷ್](../da/README.md) | [ಡಚ್](../nl/README.md) | [ಎಸ್ಟೋನಿಯನ್](../et/README.md) | [ಫಿನ್ನಿಷ್](../fi/README.md) | [ಫ್ರೆಂಚ್](../fr/README.md) | [ಜರ್ಮನ್](../de/README.md) | [ಗ್ರೀಕ್](../el/README.md) | [ಹೀಬ್ರೂ](../he/README.md) | [ಹಿಂದಿ](../hi/README.md) | [ಹಂಗೇರಿಯನ್](../hu/README.md) | [ಇಂಡೋನೇಷಿಯನ್](../id/README.md) | [ಇಟಾಲಿಯನ್](../it/README.md) | [ಜಪಾನೀಸ್](../ja/README.md) | [ಕನ್ನಡ](./README.md) | [ಖಮೇರ್](../km/README.md) | [ಕೊರಿಯನ್](../ko/README.md) | [ಲಿಥುವೇನಿಯನ್](../lt/README.md) | [ಮಲಯ್](../ms/README.md) | [ಮಲಯಾಳಂ](../ml/README.md) | [ಮರಾಠಿ](../mr/README.md) | [ನೇಪಾಳಿ](../ne/README.md) | [ನೈಜೀರಿಯನ್ ಪಿಡ್ಜಿನ್](../pcm/README.md) | [ನಾರ್ವೇಜಿಯನ್](../no/README.md) | [ಪರ್ಷಿಯನ್ (ಫಾರ್ಸಿ)](../fa/README.md) | [ಪೋಲಿಷ್](../pl/README.md) | [ಪೋರ್ಚುಗೀಸ್ (ಬ್ರೆಜಿಲ್)](../pt-BR/README.md) | [ಪೋರ್ಚುಗೀಸ್ (ಪೋರ್ಚುಗಲ್)](../pt-PT/README.md) | [ಪಂಜಾಬಿ (ಗುರುಮುಖಿ)](../pa/README.md) | [ರೊಮೇನಿಯನ್](../ro/README.md) | [ರಷ್ಯನ್](../ru/README.md) | [ಸರ್ಬಿಯನ್ (ಸಿರಿಲಿಕ್)](../sr/README.md) | [ಸ್ಲೋವಾಕ್](../sk/README.md) | [ಸ್ಲೊವೇನಿಯನ್](../sl/README.md) | [ಸ್ಪ್ಯಾನಿಷ್](../es/README.md) | [ಸ್ವಾಹಿಲಿ](../sw/README.md) | [ಸ್ವೀಡಿಷ್](../sv/README.md) | [ಟಗಾಲೋಗ್ (ಫಿಲಿಪಿನೋ)](../tl/README.md) | [ತಮಿಳು](../ta/README.md) | [ತೆಲುಗು](../te/README.md) | [ಥಾಯ್](../th/README.md) | [ಟರ್ಕಿಶ್](../tr/README.md) | [ಉಕ್ರೇನಿಯನ್](../uk/README.md) | [ಉರ್ದು](../ur/README.md) | [ವಿಯೆಟ್ನಾಮೀಸ್](../vi/README.md)

> **ಸ್ಥಳೀಯವಾಗಿ ಕ್ಲೋನ್ ಮಾಡಲು ಆದ್ಯತೆ ಇದೆಯೇ?**
>
> ಈ ರೆಪೊಸಿಟರಿಯಲ್ಲಿ 50ಕ್ಕೂ ಹೆಚ್ಚು ಭಾಷೆಗಳ ಅನುವಾದಗಳಿವೆ; ಇದರಿಂದ ಡೌನ್‌ಲೋಡ್ ಗಾತ್ರ ಗಣನೀಯವಾಗಿ ಹೆಚ್ಚುತ್ತದೆ. ಅನುವಾದಗಳಿಲ್ಲದೆ ಕ್ಲೋನ್ ಮಾಡಲು, sparse checkout ಬಳಸಿ:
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
> ಇದರಿಂದ ಕೋರ್ಸ್ ಪೂರ್ಣಗೊಳಿಸಲು ಬೇಕಾದ ಎಲ್ಲವೂ ಹೆಚ್ಚು ವೇಗವಾಗಿ ಡೌನ್‌ಲೋಡ್ ಆಗುತ್ತದೆ.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## ಕೊಡುಗೆ ನೀಡುವುದು

ನಿಮಗೆ ಯಾವುದಾದರೂ ಭಾಷೆ ಗೊತ್ತಿದೆಯೇ ಮತ್ತು ಅನುವಾದದಲ್ಲಿ ಸಮಸ್ಯೆ ಗಮನಿಸಿದ್ದೀರಾ? [ಕೋಡಿಂಗ್ ಮಾಡದೆ ನಿಮ್ಮ ಮೊದಲ ಕೊಡುಗೆ ನೀಡಿ](./CONTRIBUTING.md#your-first-contribution-no-coding-required) ಉದಾಹರಣೆಯನ್ನು ಹಂಚಿಕೊಳ್ಳುವ ಮೂಲಕ ಅಥವಾ ಸೂಚಿಸಿದ ತಿದ್ದುಪಡಿಯನ್ನು ಪರಿಶೀಲಿಸುವ ಮೂಲಕ.

ಅಭಿವೃದ್ಧಿ ಪರಿಸರದ ಸಿದ್ಧತೆ, ಕೋಡಿಂಗ್ ಸಂಪ್ರದಾಯಗಳು ಮತ್ತು ಪುಲ್ ರಿಕ್ವೆಸ್ಟ್ ಮಾರ್ಗದರ್ಶನಕ್ಕಾಗಿ [CONTRIBUTING.md](./CONTRIBUTING.md) ನೋಡಿ.

[![co-op-translator ಕೊಡುಗೆದಾರರು](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## ನಡವಳಿಕೆ ಸಂಹಿತೆ

ಈ ಯೋಜನೆಯು [Microsoft ಮುಕ್ತ ಮೂಲ ನಡವಳಿಕೆ ಸಂಹಿತೆಯನ್ನು](https://opensource.microsoft.com/codeofconduct/).
ಅಳವಡಿಸಿಕೊಂಡಿದೆ. ಹೆಚ್ಚಿನ ಮಾಹಿತಿಗಾಗಿ, [ನಡವಳಿಕೆ ಸಂಹಿತೆಯ FAQ](https://opensource.microsoft.com/codeofconduct/faq/) ಅಥವಾ [opencode@microsoft.com](mailto:opencode@microsoft.com) ನಲ್ಲಿ ಹೆಚ್ಚುವರಿ ಪ್ರಶ್ನೆಗಳು ಅಥವಾ ಅಭಿಪ್ರಾಯಗಳೊಂದಿಗೆ ಸಂಪರ್ಕಿಸಿ.

## ಜವಾಬ್ದಾರಿಯುತ AI

ನಮ್ಮ ಗ್ರಾಹಕರು ನಮ್ಮ AI ಉತ್ಪನ್ನಗಳನ್ನು ಜವಾಬ್ದಾರಿಯುತವಾಗಿ ಬಳಸಲು ನೆರವಾಗಲು, ನಮ್ಮ ಅನುಭವಗಳನ್ನು ಹಂಚಿಕೊಳ್ಳಲು ಮತ್ತು ಪಾರದರ್ಶಕತೆ ಟಿಪ್ಪಣಿಗಳು ಹಾಗೂ ಪರಿಣಾಮ ಮೌಲ್ಯಮಾಪನಗಳಂತಹ ಸಾಧನಗಳ ಮೂಲಕ ನಂಬಿಕೆ ಆಧಾರಿತ ಪಾಲುದಾರಿಕೆಗಳನ್ನು ನಿರ್ಮಿಸಲು Microsoft ಬದ್ಧವಾಗಿದೆ. ಈ ಸಂಪನ್ಮೂಲಗಳಲ್ಲಿ ಹಲವು ಇಲ್ಲಿ ಲಭ್ಯವಿವೆ [https://aka.ms/RAI](https://aka.ms/RAI).
ಜವಾಬ್ದಾರಿಯುತ AIಗೆ Microsoftನ ವಿಧಾನವು ನ್ಯಾಯಸಮ್ಮತತೆ, ವಿಶ್ವಾಸಾರ್ಹತೆ ಮತ್ತು ಸುರಕ್ಷತೆ, ಗೌಪ್ಯತೆ ಮತ್ತು ಭದ್ರತೆ, ಒಳಗೊಳ್ಳುವಿಕೆ, ಪಾರದರ್ಶಕತೆ ಹಾಗೂ ಹೊಣೆಗಾರಿಕೆ ಎಂಬ ನಮ್ಮ AI ತತ್ವಗಳ ಮೇಲೆ ಆಧಾರಿತವಾಗಿದೆ.

ಈ ಮಾದರಿಯಲ್ಲಿ ಬಳಸಿದಂತಹ ದೊಡ್ಡ ಪ್ರಮಾಣದ ನೈಸರ್ಗಿಕ ಭಾಷೆ, ಚಿತ್ರ ಮತ್ತು ಧ್ವನಿ ಮಾದರಿಗಳು ಅನ್ಯಾಯಕರ, ವಿಶ್ವಾಸಾರ್ಹವಲ್ಲದ ಅಥವಾ ಆಕ್ಷೇಪಾರ್ಹ ರೀತಿಯಲ್ಲಿ ವರ್ತಿಸುವ ಸಾಧ್ಯತೆಯಿದೆ; ಇದರಿಂದ ಹಾನಿ ಉಂಟಾಗಬಹುದು. ಅಪಾಯಗಳು ಮತ್ತು ಮಿತಿಗಳ ಕುರಿತು ತಿಳಿದುಕೊಳ್ಳಲು, ದಯವಿಟ್ಟು [Azure OpenAI ಸೇವೆಯ ಪಾರದರ್ಶಕತೆ ಟಿಪ್ಪಣಿಯನ್ನು](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) ಪರಿಶೀಲಿಸಿ.

ಈ ಅಪಾಯಗಳನ್ನು ತಗ್ಗಿಸಲು ಶಿಫಾರಸು ಮಾಡಲಾದ ವಿಧಾನವೆಂದರೆ, ಹಾನಿಕಾರಕ ವರ್ತನೆಯನ್ನು ಪತ್ತೆಹಚ್ಚಿ ತಡೆಯಬಲ್ಲ ಸುರಕ್ಷತಾ ವ್ಯವಸ್ಥೆಯನ್ನು ನಿಮ್ಮ ಆರ್ಕಿಟೆಕ್ಚರ್‌ನಲ್ಲಿ ಸೇರಿಸುವುದು. [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) ಅಪ್ಲಿಕೇಶನ್‌ಗಳು ಮತ್ತು ಸೇವೆಗಳಲ್ಲಿ ಬಳಕೆದಾರರು ರಚಿಸಿದ ಹಾಗೂ AI ರಚಿಸಿದ ಹಾನಿಕಾರಕ ವಿಷಯವನ್ನು ಪತ್ತೆಹಚ್ಚಬಲ್ಲ ಸ್ವತಂತ್ರ ರಕ್ಷಣೆಯ ಪದರವನ್ನು ಒದಗಿಸುತ್ತದೆ. Azure AI Content Safetyಯಲ್ಲಿ ಹಾನಿಕಾರಕ ವಿಷಯವನ್ನು ಪತ್ತೆಹಚ್ಚಲು ನೆರವಾಗುವ ಪಠ್ಯ ಮತ್ತು ಚಿತ್ರ APIಗಳು ಸೇರಿವೆ. ವಿಭಿನ್ನ ಮಾಧ್ಯಮಗಳಲ್ಲಿ ಹಾನಿಕಾರಕ ವಿಷಯವನ್ನು ಪತ್ತೆಹಚ್ಚಲು ಮಾದರಿ ಕೋಡ್ ಅನ್ನು ವೀಕ್ಷಿಸಲು, ಅನ್ವೇಷಿಸಲು ಮತ್ತು ಪ್ರಯತ್ನಿಸಲು ನೆರವಾಗುವ ಸಂವಾದಾತ್ಮಕ Content Safety Studio ಕೂಡ ನಮ್ಮಲ್ಲಿದೆ. ಕೆಳಗಿನ [ತ್ವರಿತ ಪ್ರಾರಂಭದ ದಸ್ತಾವೇಜು](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) ಸೇವೆಗೆ ವಿನಂತಿಗಳನ್ನು ಹೇಗೆ ಕಳುಹಿಸಬೇಕು ಎಂಬುದನ್ನು ನಿಮಗೆ ತಿಳಿಸುತ್ತದೆ.

ಪರಿಗಣಿಸಬೇಕಾದ ಇನ್ನೊಂದು ಅಂಶವೆಂದರೆ ಒಟ್ಟಾರೆ ಅಪ್ಲಿಕೇಶನ್ ಕಾರ್ಯಕ್ಷಮತೆ. ಬಹುಮಾಧ್ಯಮ ಮತ್ತು ಬಹುಮಾದರಿ ಅಪ್ಲಿಕೇಶನ್‌ಗಳಲ್ಲಿ, ಹಾನಿಕಾರಕ ಔಟ್‌ಪುಟ್‌ಗಳನ್ನು ಸೃಷ್ಟಿಸದಿರುವುದೂ ಸೇರಿದಂತೆ, ನೀವು ಮತ್ತು ನಿಮ್ಮ ಬಳಕೆದಾರರು ನಿರೀಕ್ಷಿಸುವಂತೆ ವ್ಯವಸ್ಥೆಯು ಕಾರ್ಯನಿರ್ವಹಿಸುವುದನ್ನೇ ಕಾರ್ಯಕ್ಷಮತೆ ಎಂದು ನಾವು ಪರಿಗಣಿಸುತ್ತೇವೆ. ನಿಮ್ಮ ಒಟ್ಟಾರೆ ಅಪ್ಲಿಕೇಶನ್‌ನ ಕಾರ್ಯಕ್ಷಮತೆಯನ್ನು ಮೌಲ್ಯಮಾಪನ ಮಾಡಲು, [ರಚನೆಯ ಗುಣಮಟ್ಟ ಹಾಗೂ ಅಪಾಯ ಮತ್ತು ಸುರಕ್ಷತಾ ಮಾನದಂಡಗಳನ್ನು](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

ಬಳಸಿ ನಿಮ್ಮ ಅಭಿವೃದ್ಧಿ ಪರಿಸರದಲ್ಲಿ ನಿಮ್ಮ AI ಅಪ್ಲಿಕೇಶನ್ ಅನ್ನು ಮೌಲ್ಯಮಾಪನ ಮಾಡಬಹುದು. ಇದಕ್ಕಾಗಿ [prompt flow SDK](https://microsoft.github.io/promptflow/index.html)ಅನ್ನು ಬಳಸಬಹುದು. ಪರೀಕ್ಷಾ ಡೇಟಾಸೆಟ್ ಅಥವಾ ಗುರಿಯನ್ನು ನೀಡಿದಾಗ, ಅಂತರ್ನಿರ್ಮಿತ ಮೌಲ್ಯಮಾಪಕಗಳು ಅಥವಾ ನೀವು ಆಯ್ಕೆಮಾಡಿದ ಕಸ್ಟಮ್ ಮೌಲ್ಯಮಾಪಕಗಳನ್ನು ಬಳಸಿ ನಿಮ್ಮ ಜನರೇಟಿವ್ AI ಅಪ್ಲಿಕೇಶನ್‌ನ ರಚನೆಗಳನ್ನು ಪರಿಮಾಣಾತ್ಮಕವಾಗಿ ಅಳೆಯಲಾಗುತ್ತದೆ. ನಿಮ್ಮ ವ್ಯವಸ್ಥೆಯನ್ನು ಮೌಲ್ಯಮಾಪನ ಮಾಡಲು prompt flow SDK ಬಳಸಲು ಪ್ರಾರಂಭಿಸಲು, ಈ ಮಾರ್ಗದರ್ಶಿಯನ್ನು [ತ್ವರಿತ ಪ್ರಾರಂಭದ ಮಾರ್ಗದರ್ಶಿಯನ್ನು](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk)ಅನುಸರಿಸಬಹುದು. ಮೌಲ್ಯಮಾಪನ ಕಾರ್ಯಾಚರಣೆಯನ್ನು ಪೂರ್ಣಗೊಳಿಸಿದ ನಂತರ, ಫಲಿತಾಂಶಗಳನ್ನು [Azure AI Studioದಲ್ಲಿ ದೃಶ್ಯೀಕರಿಸಬಹುದು](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## ಟ್ರೇಡ್‌ಮಾರ್ಕ್‌ಗಳು

ಈ ಯೋಜನೆಯಲ್ಲಿ ಯೋಜನೆಗಳು, ಉತ್ಪನ್ನಗಳು ಅಥವಾ ಸೇವೆಗಳ ಟ್ರೇಡ್‌ಮಾರ್ಕ್‌ಗಳು ಅಥವಾ ಲೋಗೊಗಳು ಇರಬಹುದು. Microsoftನ ಟ್ರೇಡ್‌ಮಾರ್ಕ್‌ಗಳು ಅಥವಾ
ಲೋಗೊಗಳ ಅಧಿಕೃತ ಬಳಕೆಯು
[Microsoftನ ಟ್ರೇಡ್‌ಮಾರ್ಕ್ ಮತ್ತು ಬ್ರ್ಯಾಂಡ್ ಮಾರ್ಗಸೂಚಿಗಳಿಗೆ](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
ಒಳಪಟ್ಟಿರುತ್ತದೆ ಮತ್ತು ಅವುಗಳನ್ನು ಪಾಲಿಸಬೇಕು. ಈ ಯೋಜನೆಯ ಮಾರ್ಪಡಿಸಿದ ಆವೃತ್ತಿಗಳಲ್ಲಿ Microsoftನ ಟ್ರೇಡ್‌ಮಾರ್ಕ್‌ಗಳು ಅಥವಾ ಲೋಗೊಗಳನ್ನು ಬಳಸುವುದರಿಂದ ಗೊಂದಲ ಉಂಟಾಗಬಾರದು ಅಥವಾ Microsoftನ ಪ್ರಾಯೋಜಕತ್ವವಿದೆ ಎಂಬ ಭಾವನೆ ಮೂಡಬಾರದು.
ಮೂರನೇ ವ್ಯಕ್ತಿಗಳ ಟ್ರೇಡ್‌ಮಾರ್ಕ್‌ಗಳು ಅಥವಾ ಲೋಗೊಗಳ ಬಳಕೆಯು ಆ ಮೂರನೇ ವ್ಯಕ್ತಿಗಳ ನೀತಿಗಳಿಗೆ ಒಳಪಟ್ಟಿರುತ್ತದೆ.

## ಸಹಾಯ ಪಡೆಯುವುದು

ಯೋಜನೆಗೆ ಸಂಬಂಧಿಸಿದ ಸಮಸ್ಯೆಗಳಿಗಾಗಿ, [GitHub ಇಶ್ಯೂ](https://github.com/Azure/co-op-translator/issues)ತೆರೆಯಿರಿ. AI ಅಪ್ಲಿಕೇಶನ್‌ಗಳನ್ನು ನಿರ್ಮಿಸುವ ಕುರಿತು ಪ್ರಶ್ನೆಗಳಿದ್ದರೆ, Microsoft Foundry ಸಮುದಾಯ ಚಾನೆಲ್‌ಗಳನ್ನು ಬಳಸಿ:

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Microsoft Foundry ಡೆವಲಪರ್ ಫೋರಂ](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)