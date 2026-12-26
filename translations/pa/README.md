# Co-op Translator

ਜਿਵੇਂ ਤੁਹਾਡਾ ਸਰੋਤ ਵਿਕਸਿਤ ਹੁੰਦਾ ਹੈ, ਬਹੁਭਾਸ਼ੀ GitHub ਦਸਤਾਵੇਜ਼ਾਂ ਨੂੰ ਅੱਪ-ਟੂ-ਡੇਟ ਰੱਖੋ।

Co-op Translator ਸਰੋਤ ਵਿੱਚ ਹੋਈਆਂ ਤਬਦੀਲੀਆਂ ਪਛਾਣਦਾ ਹੈ, ਪੁਰਾਣੇ ਅਨੁਵਾਦਾਂ ਨੂੰ ਅੱਪਡੇਟ ਕਰਦਾ ਹੈ ਅਤੇ Markdown, Jupyter ਨੋਟਬੁੱਕਾਂ ਤੇ ਚਿੱਤਰਾਂ ਦੇ ਲਿੰਕਾਂ ਅਤੇ ਬਣਤਰ ਨੂੰ ਬਰਕਰਾਰ ਰੱਖਦਾ ਹੈ।

**AI ਏਜੰਟ ਦੀ ਵਰਤੋਂ?** ਇੰਸਟਾਲ ਕਰੋ [Co-op Translator ਸਕਿੱਲ](./docs/agents.md) ਰਿਪੋਜ਼ਟਰੀ ਦਸਤਾਵੇਜ਼ਾਂ ਦਾ ਅਨੁਵਾਦ ਕਰਨ, ਬਦਲੀਆਂ ਫ਼ਾਈਲਾਂ ਨੂੰ ਸਿੰਕ ਕਰਨ ਅਤੇ ਨਤੀਜਿਆਂ ਦੀ ਸਮੀਖਿਆ ਲਈ। ਜਦੋਂ ਕਈ ਭਾਸ਼ਾਵਾਂ, ਲਿੰਕ ਕੀਤੇ ਦਸਤਾਵੇਜ਼ਾਂ ਜਾਂ ਵਾਰ-ਵਾਰ ਅੱਪਡੇਟਾਂ ਲਈ ਦੁਹਰਾਉਣਯੋਗ ਵਰਕਫਲੋ ਦੀ ਲੋੜ ਹੋਵੇ ਤਾਂ ਇਸਦੀ ਵਰਤੋਂ ਕਰੋ।

Markdown ਅਤੇ ਨੋਟਬੁੱਕਾਂ ਦਾ ਅਨੁਵਾਦ ਕਰੋ **Azure OpenAI, OpenAI ਜਾਂ Anthropic ਨਾਲ**. ਚਿੱਤਰ ਅਨੁਵਾਦ ਲਈ ਡਿਫ਼ਾਲਟ ਹੈ **Azure OpenAI ਉੱਤੇ GPT-6.1 Terra**. ਇਹ ਇੱਕੋ ਬੇਨਤੀ ਵਿੱਚ ਲਿਖਤ ਨੂੰ ਪੜ੍ਹਦਾ ਅਤੇ ਅਨੁਵਾਦ ਕਰਦਾ ਹੈ, ਫਿਰ ਮੌਜੂਦਾ ਰੈਂਡਰਰ ਇਸਨੂੰ ਮੂਲ ਚਿੱਤਰ ਉੱਤੇ ਰੱਖਦਾ ਹੈ। [Terra ਨੂੰ ਕੌਂਫਿਗਰ ਕਰੋ ਜਾਂ Document Intelligence Read ਚੁਣੋ](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Document Intelligence ਪ੍ਰਮਾਣ-ਪੱਤਰ ਕੌਂਫਿਗਰ ਹੋਣ 'ਤੇ, Azure OpenAI ਵੱਲੋਂ ਆਇਆ ਅਵੈਧ ਚਿੱਤਰ ਜਵਾਬ ਉਸ ਚਿੱਤਰ ਅਤੇ ਭਾਸ਼ਾ ਲਈ ਵੱਖਰੇ OCR ਅਤੇ ਲਿਖਤ ਅਨੁਵਾਦ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਕੀਤਾ ਜਾਂਦਾ ਹੈ।

> [!WARNING]
> **0.24.x ਤੋਂ ਅੱਪਗ੍ਰੇਡ ਕਰਨਾ** — ਜੇ ਕੋਈ ਚਿੱਤਰ ਪ੍ਰਦਾਤਾ ਚੁਣਿਆ ਨਾ ਹੋਵੇ, ਤਾਂ ਚਿੱਤਰ ਰਨ ਹੁਣ ਪੂਰਾ ਚਿੱਤਰ Azure OpenAI ਨੂੰ ਭੇਜਦੇ ਹਨ। ਅੱਪਗ੍ਰੇਡ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਆਪਣੀ Terra ਡਿਪਲੋਇਮੈਂਟ ਕੌਂਫਿਗਰ ਕਰੋ, ਜਾਂ ਇਹ ਸੈੱਟ ਕਰੋ `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` ਵੱਖਰੇ OCR ਲਈ। ਪੁਰਾਣੇ ਪ੍ਰਦਾਤਾ ਨੂੰ ਅਸਥਾਈ ਤੌਰ 'ਤੇ ਜਾਰੀ ਰੱਖਣ ਲਈ ਇਹ ਸੈੱਟ ਕਰੋ `azure_computer_vision` ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ। Microsoft [25 ਸਤੰਬਰ, 2028 ਨੂੰ Image Analysis 4.0 ਬੰਦ ਕਰ ਦੇਵੇਗਾ](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options)ਸਿਰਫ਼ ਲਿਖਤ ਵਾਲੇ ਰਨਾਂ 'ਤੇ ਕੋਈ ਅਸਰ ਨਹੀਂ ਪਵੇਗਾ।

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![Python ਪੈਕੇਜ](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![ਕੰਟੇਨਰ: GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![ਲਾਇਸੈਂਸ: MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![ਮਹੀਨਾਵਾਰ ਡਾਊਨਲੋਡ](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[ਸ਼ੁਰੂ ਕਰੋ](#get-started)** · **[ਅਸਲ ਰਿਪੋਜ਼ਟਰੀਆਂ ਵੇਖੋ](#see-co-op-translator-in-real-repositories)** · **[ਦਸਤਾਵੇਜ਼ ਪੜ੍ਹੋ](https://azure.github.io/co-op-translator/)**

## ਨਤੀਜਾ ਵੇਖੋ, ਫਿਰ ਇਸਨੂੰ ਅਜ਼ਮਾਓ

Co-op Translator ਦੀ ਵਰਤੋਂ ਇੱਥੇ ਵੇਖੋ: **ਸ਼ੁਰੂਆਤ ਕਰਨ ਵਾਲਿਆਂ ਲਈ AI ਏਜੰਟ**: ਇੱਕੋ README ਭਾਗ ਅੰਗਰੇਜ਼ੀ ਅਤੇ ਕੋਰੀਆਈ ਵਿੱਚ।

| ਅੰਗਰੇਜ਼ੀ | ਕੋਰੀਆਈ |
| --- | --- |
| [![ਅੰਗਰੇਜ਼ੀ README: ਸ਼ੁਰੂਆਤ](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![ਕੋਰੀਆਈ README: ਸ਼ੁਰੂਆਤ](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[ਅੰਗਰੇਜ਼ੀ ਸਰੋਤ](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [ਕੋਰੀਆਈ ਅਨੁਵਾਦ](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[ਛੋਟੀ ਅਨੁਵਾਦ ਉਦਾਹਰਨ ਅਜ਼ਮਾਓ](./docs/first-translation.md)**: ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਤੋਂ ਬਿਨਾਂ ਦੋ Markdown ਫ਼ਾਈਲਾਂ ਦੀ ਝਲਕ ਵੇਖੋ, ਉਨ੍ਹਾਂ ਦਾ ਅਨੁਵਾਦ ਕਰੋ, ਸਰੋਤ ਸੰਪਾਦਿਤ ਕਰੋ ਅਤੇ ਅਨੁਵਾਦ ਦੇ ਫ਼ਰਕ ਤੇ ਸਮੀਖਿਆ ਨਤੀਜੇ ਵੇਖੋ।

CLI ਬਦਲੀਆਂ ਫ਼ਾਈਲਾਂ ਅੱਪਡੇਟ ਕਰਦਾ ਹੈ ਅਤੇ ਬਿਨਾਂ ਬਦਲਾਅ ਵਾਲੇ ਅਨੁਵਾਦ ਛੱਡ ਦਿੰਦਾ ਹੈ।

**ਅਨੁਵਾਦਾਂ ਨੂੰ ਹੱਥੀਂ ਸੰਪਾਦਿਤ ਕਰਨਾ?** ਸਰੋਤ ਬਦਲਣ 'ਤੇ, ਡਿਫ਼ਾਲਟ CLI ਅਤੇ Actions ਵਰਕਫਲੋ ਪ੍ਰਭਾਵਿਤ ਪੂਰੀ ਫ਼ਾਈਲ ਦਾ ਮੁੜ ਅਨੁਵਾਦ ਕਰਦੇ ਹਨ ਅਤੇ ਤੁਹਾਡੇ ਸ਼ਬਦਾਂ ਨੂੰ ਬਦਲ ਸਕਦੇ ਹਨ। ਮਰਜ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਹਰ ਅੱਪਡੇਟ ਦੀ ਸਮੀਖਿਆ ਕਰੋ। Markdown ਬਲਾਕ ਪੱਧਰ 'ਤੇ ਮਨਜ਼ੂਰ ਕੀਤੀਆਂ ਮਨੁੱਖੀ ਸੋਧਾਂ ਨੂੰ ਬਰਕਰਾਰ ਰੱਖਣ ਲਈ ਇੱਕ ਵਿਕਲਪਿਕ [Python API ਅਨੁਵਾਦ ਸਥਿਤੀ ਪ੍ਰਦਾਤਾ](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

Python ਇੰਟੀਗ੍ਰੇਸ਼ਨ ਇੱਕ ਵੱਖਰਾ ਚੁਣ ਸਕਦੇ ਹਨ [Markdown ਰਿਕਵਰੀ ਲਈ Azure ਡਿਪਲੋਇਮੈਂਟ](./docs/api.md#configure-markdown-recovery-models).

## Co-op Translator ਕਿਉਂ?

ਮਾਡਲ ਵੱਲੋਂ ਲਿਖਤ ਵਾਪਸ ਕਰਨ ਨਾਲ ਅਨੁਵਾਦ ਪੂਰਾ ਨਹੀਂ ਹੁੰਦਾ। ਰਿਪੋਜ਼ਟਰੀ ਪੱਧਰ ਦੇ ਦਸਤਾਵੇਜ਼ ਹਰ ਸਰੋਤ ਤਬਦੀਲੀ ਤੋਂ ਬਾਅਦ ਵੀ ਸੰਪੂਰਨ, ਆਸਾਨੀ ਨਾਲ ਵਰਤਣਯੋਗ ਅਤੇ ਸਿੰਕ ਰਹਿਣੇ ਚਾਹੀਦੇ ਹਨ।

| ਸਮੱਸਿਆ | Co-op Translator ਕਿਵੇਂ ਮਦਦ ਕਰਦਾ ਹੈ |
| --- | --- |
| ਸਰੋਤ ਸਮੱਗਰੀ ਲਗਾਤਾਰ ਬਦਲਦੀ ਰਹਿੰਦੀ ਹੈ | ਸਰੋਤ ਹੈਸ਼ ਅਤੇ ਭਾਸ਼ਾ-ਅਧਾਰਿਤ ਮੈਟਾਡਾਟਾ ਪੁਰਾਣੀਆਂ ਫ਼ਾਈਲਾਂ ਦੀ ਪਛਾਣ ਕਰਦੇ ਹਨ ਅਤੇ ਬਿਨਾਂ ਬਦਲਾਅ ਵਾਲੇ ਅਨੁਵਾਦ ਛੱਡ ਦਿੰਦੇ ਹਨ। |
| ਲੰਮੇ ਦਸਤਾਵੇਜ਼ ਇੱਕ ਭਰੋਸੇਯੋਗ ਮਾਡਲ ਜਵਾਬ ਵਿੱਚ ਸਮਾ ਨਹੀਂ ਸਕਦੇ | Markdown ਨੂੰ ਸੰਭਾਲਣਯੋਗ ਹਿੱਸਿਆਂ ਵਿੱਚ ਵੰਡਿਆ ਜਾਂਦਾ ਹੈ; ਅਸਫਲ ਭਾਗਾਂ ਲਈ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਅਤੇ ਮੁੜ-ਖੰਡਨ ਕੀਤਾ ਜਾਂਦਾ ਹੈ। |
| ਮਾਡਲ Markdown ਦੀ ਬਣਤਰ ਜਾਂ ਮੰਜ਼ਿਲਾਂ ਬਦਲ ਸਕਦੇ ਹਨ | ਬਣਤਰ ਜਾਂਚਾਂ ਅਤੇ ਪਾਰਸਰ-ਅਧਾਰਿਤ ਸੁਰੱਖਿਆ Markdown URL, ਕੋਡ ਅਤੇ Markdown ਦੀ ਬਣਤਰ ਨੂੰ ਬਰਕਰਾਰ ਰੱਖਦੀਆਂ ਹਨ। |
| ਲਿੰਕਾਂ ਨੂੰ ਅਨੁਵਾਦ ਕੀਤੀ ਰਿਪੋਜ਼ਟਰੀ ਦੀ ਬਣਤਰ ਅਨੁਸਾਰ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ | Markdown, ਨੋਟਬੁੱਕਾਂ, ਚਿੱਤਰਾਂ ਅਤੇ README ਫ਼ਾਈਲਾਂ ਦੇ ਸਾਪੇਖ ਲਿੰਕ ਇਸ ਲਈ ਮੁੜ ਲਿਖੇ ਜਾਂਦੇ ਹਨ `translations/<lang>/...`. |
| ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ ਸਿਰਫ਼ ਲਿਖਤ ਹੀ ਨਹੀਂ ਹੁੰਦੀ | ਇੱਕ ਵਰਕਫਲੋ Markdown, Jupyter ਨੋਟਬੁੱਕਾਂ, ਚਿੱਤਰਾਂ ਦੀ ਲਿਖਤ ਅਤੇ ਰਿਪੋਜ਼ਟਰੀ-ਪੱਧਰੀ ਸਮੀਖਿਆ ਸੰਭਾਲ ਸਕਦਾ ਹੈ। |

## ਅਸਲ ਰਿਪੋਜ਼ਟਰੀਆਂ ਵਿੱਚ Co-op Translator ਵੇਖੋ

Co-op Translator ਦੀ ਵਰਤੋਂ Microsoft ਦੀਆਂ ਓਪਨ-ਸੋਰਸ ਸਿੱਖਿਆ ਰਿਪੋਜ਼ਟਰੀਆਂ ਵਿੱਚ ਕੀਤੀ ਗਈ ਹੈ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਪਾਠ, ਕੋਡ ਨਮੂਨੇ, ਲਿੰਕ, ਨੋਟਬੁੱਕਾਂ ਅਤੇ ਸਹਾਇਕ ਸਮੱਗਰੀ ਸ਼ਾਮਲ ਹਨ।

| ਰਿਪੋਜ਼ਟਰੀ | ਅਨੁਵਾਦ |
| --- | --- |
| [ਸ਼ੁਰੂਆਤ ਕਰਨ ਵਾਲਿਆਂ ਲਈ AI ਏਜੰਟ](https://github.com/microsoft/ai-agents-for-beginners) | [ਅਨੁਵਾਦ ਵੇਖੋ](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [ਸ਼ੁਰੂਆਤ ਕਰਨ ਵਾਲਿਆਂ ਲਈ ਜਨਰੇਟਿਵ AI](https://github.com/microsoft/generative-ai-for-beginners) | [ਅਨੁਵਾਦ ਵੇਖੋ](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [ਸ਼ੁਰੂਆਤ ਕਰਨ ਵਾਲਿਆਂ ਲਈ MCP](https://github.com/microsoft/mcp-for-beginners) | [ਅਨੁਵਾਦ ਵੇਖੋ](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>Microsoft ਦੀਆਂ ਹੋਰ ਬਹੁਭਾਸ਼ੀ ਸਿੱਖਿਆ ਰਿਪੋਜ਼ਟਰੀਆਂ ਵੇਖੋ</summary>

- [ਸ਼ੁਰੂਆਤ ਕਰਨ ਵਾਲਿਆਂ ਲਈ LangChain4j](https://github.com/microsoft/LangChain4j-for-Beginners)
- [ਸ਼ੁਰੂਆਤ ਕਰਨ ਵਾਲਿਆਂ ਲਈ AZD](https://github.com/microsoft/AZD-for-beginners)
- [ਸ਼ੁਰੂਆਤ ਕਰਨ ਵਾਲਿਆਂ ਲਈ Edge AI](https://github.com/microsoft/edgeai-for-beginners)
- [AI ਏਜੰਟਾਂ ਨੂੰ ਸਿਫ਼ਰ ਤੋਂ ਉਤਪਾਦਨ ਤੱਕ ਬਣਾਉਣਾ](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)
- [MCP ਸਰਵਰ ਅਤੇ PostgreSQL ਨਮੂਨਾ - ਪ੍ਰਚੂਨ ਵਿਕਰੀ ਵਿਸ਼ਲੇਸ਼ਣ](https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail)
- [.NET ਦੀ ਵਰਤੋਂ ਨਾਲ ਸ਼ੁਰੂਆਤ ਕਰਨ ਵਾਲਿਆਂ ਲਈ ਜਨਰੇਟਿਵ AI](https://github.com/microsoft/Generative-AI-for-beginners-dotnet)
- [Java ਦੀ ਵਰਤੋਂ ਨਾਲ ਸ਼ੁਰੂਆਤ ਕਰਨ ਵਾਲਿਆਂ ਲਈ ਜਨਰੇਟਿਵ AI](https://github.com/microsoft/generative-ai-for-beginners-java)
- [ਸ਼ੁਰੂਆਤ ਕਰਨ ਵਾਲਿਆਂ ਲਈ ML](https://aka.ms/ml-beginners)
- [ਸ਼ੁਰੂਆਤ ਕਰਨ ਵਾਲਿਆਂ ਲਈ ਡਾਟਾ ਸਾਇੰਸ](https://aka.ms/datascience-beginners)
- [ਸ਼ੁਰੂਆਤ ਕਰਨ ਵਾਲਿਆਂ ਲਈ AI](https://aka.ms/ai-beginners)
- [ਸ਼ੁਰੂਆਤ ਕਰਨ ਵਾਲਿਆਂ ਲਈ ਸਾਈਬਰ ਸੁਰੱਖਿਆ](https://github.com/microsoft/Security-101)
- [ਸ਼ੁਰੂਆਤ ਕਰਨ ਵਾਲਿਆਂ ਲਈ ਵੈੱਬ ਵਿਕਾਸ](https://aka.ms/webdev-beginners)
- [ਸ਼ੁਰੂਆਤ ਕਰਨ ਵਾਲਿਆਂ ਲਈ IoT](https://aka.ms/iot-beginners)
- [PhiCookBook](https://github.com/microsoft/PhiCookBook)

</details>

## ਸ਼ੁਰੂ ਕਰੋ

Co-op Translator ਇੰਸਟਾਲ ਕਰੋ ਅਤੇ ਪ੍ਰਦਾਤਾ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਕੌਂਫਿਗਰ ਕੀਤੇ ਬਿਨਾਂ ਕੰਮ ਦੀ ਝਲਕ ਵੇਖੋ:

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

ਕੌਂਫਿਗਰ ਕਰੋ [Azure OpenAI, OpenAI ਜਾਂ Anthropic ਪ੍ਰਮਾਣ-ਪੱਤਰ](./docs/configuration.md), ਫਿਰ ਅਨੁਵਾਦ ਅਤੇ ਨਿਰਧਾਰਤ ਸਮੀਖਿਆ ਚਲਾਓ:

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

ਪਹਿਲੀ ਵਾਰ ਚਲਾਉਣ ਲਈ, ਇੱਥੋਂ ਸ਼ੁਰੂ ਕਰੋ [ਆਪਣਾ ਵਰਕਫਲੋ ਚੁਣੋ](./docs/workflows.md)। ਇਹ ਸਥਾਨਕ ਅਨੁਵਾਦ, Python ਆਟੋਮੇਸ਼ਨ, GitHub Actions, ਕੰਟੇਨਰਾਂ ਅਤੇ ਏਜੰਟ ਜਾਂ ਐਡੀਟਰ ਇੰਟੀਗ੍ਰੇਸ਼ਨ ਦੀ ਤੁਲਨਾ ਕਰਦਾ ਹੈ।

ਕਸਟਮ ਅਨੁਵਾਦ ਫੋਲਡਰ ਵਾਲੀਆਂ ਦਸਤਾਵੇਜ਼ੀ ਸਾਈਟਾਂ ਲਈ, ਇਸਦੀ ਵਰਤੋਂ ਕਰੋ
`translate -r docs --translations-dir i18n -l "ko" -md` ਇਸ ਵਿੱਚ ਲਿਖਣ ਲਈ
`docs/i18n/ko/`। ਵੇਖੋ [CLI ਹਵਾਲਾ](./docs/cli.md#common-examples) ਪਾਥ ਨਿਯਮਾਂ ਲਈ।

ਵੱਡੇ ਲਿਖਤ ਬੈਚਾਂ ਲਈ, ਵਰਤੋਂ ਕਰੋ `translate -l "ko ja" -md --concurrency 4` ਇੱਕ ਵਾਰ ਵਿੱਚ ਵੱਧ ਤੋਂ ਵੱਧ ਚਾਰ ਫ਼ਾਈਲ/ਭਾਸ਼ਾ ਅਨੁਵਾਦਾਂ ਦੀ ਪ੍ਰਕਿਰਿਆ ਲਈ। ਡਿਫ਼ਾਲਟ ਇੱਕ ਹੈ। ਵੇਖੋ [ਲਿਖਤ ਸਮਕਾਲੀਤਾ](./docs/cli.md#text-concurrency) ਦਾਇਰੇ ਅਤੇ ਵਰਤੋਂ ਲਈ।

ਕੀ ਪਹਿਲਾਂ ਅਨੁਵਾਦ ਦੀ ਪੁੱਲ ਬੇਨਤੀ ਚਾਹੀਦੀ ਹੈ? ਪਾਲਣਾ ਕਰੋ [ਤੁਹਾਡੀ ਪਹਿਲੀ README ਅਨੁਵਾਦ PR](./docs/github-actions.md#your-first-readme-translation-pr): ਇੱਕ ਭਾਸ਼ਾ ਚੁਣੋ, ਕੰਮ ਦੀ ਝਲਕ ਵੇਖੋ, ਫਿਰ ਮਰਜ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ README ਅਨੁਵਾਦ ਬਣਾਓ ਅਤੇ ਉਸਦੀ ਸਮੀਖਿਆ ਕਰੋ। ਚਿੱਤਰ ਸੇਵਾ ਸੈੱਟਅੱਪ ਦੀ ਲੋੜ ਨਹੀਂ ਹੈ।

## ਇਹ ਕਿਵੇਂ ਕੰਮ ਕਰਦਾ ਹੈ

1. **ਯੋਜਨਾ ਬਣਾਓ:** ਰਿਪੋਜ਼ਟਰੀ ਸਕੈਨ ਕਰੋ, ਭਾਸ਼ਾ ਕੋਡ ਮਿਆਰੀ ਬਣਾਓ ਅਤੇ ਨਵੀਂ ਜਾਂ ਪੁਰਾਣੀ ਸਰੋਤ ਸਮੱਗਰੀ ਦੀ ਪਛਾਣ ਕਰੋ।
2. **ਅਨੁਵਾਦ ਕਰੋ:** ਕੌਂਫਿਗਰ ਕੀਤੇ ਪ੍ਰਦਾਤਾਵਾਂ ਨਾਲ Markdown, ਨੋਟਬੁੱਕ ਸੈੱਲਾਂ ਅਤੇ ਚਿੱਤਰਾਂ ਦੀ ਲਿਖਤ ਦੀ ਪ੍ਰਕਿਰਿਆ ਕਰੋ। MCP ਹੋਸਟ ਏਜੰਟ Markdown ਅਤੇ ਨੋਟਬੁੱਕ ਦੇ ਹਿੱਸਿਆਂ ਦਾ ਅਨੁਵਾਦ ਕਰ ਸਕਦੇ ਹਨ।
3. **ਬਣਤਰ ਬਰਕਰਾਰ ਰੱਖੋ:** ਕੋਡ ਅਤੇ URL ਮੰਜ਼ਿਲਾਂ ਨੂੰ ਸੁਰੱਖਿਅਤ ਰੱਖੋ, ਫਿਰ ਅਨੁਵਾਦ ਕੀਤੀ ਰਿਪੋਜ਼ਟਰੀ ਦੀ ਬਣਤਰ ਅਨੁਸਾਰ ਸਾਪੇਖ ਪਾਥ ਮੁੜ ਲਿਖੋ।
4. **ਟ੍ਰੈਕ ਕਰੋ ਅਤੇ ਸਮੀਖਿਆ ਕਰੋ:** ਭਾਸ਼ਾ-ਅਧਾਰਿਤ ਮੈਟਾਡਾਟਾ ਸੰਭਾਲੋ ਤਾਂ ਜੋ ਅਗਲੀਆਂ ਵਾਰੀਆਂ ਵਿੱਚ ਬਿਨਾਂ ਬਦਲਾਅ ਵਾਲੀਆਂ ਫ਼ਾਈਲਾਂ ਛੱਡੀਆਂ ਜਾ ਸਕਣ ਅਤੇ ਗੁੰਮ, ਪੁਰਾਣੇ ਜਾਂ ਬਣਤਰ ਪੱਖੋਂ ਅਧੂਰੇ ਅਨੁਵਾਦਾਂ ਦੀ ਰਿਪੋਰਟ ਕੀਤੀ ਜਾ ਸਕੇ।

ਅਨੁਵਾਦ ਕੀਤੀ ਸਮੱਗਰੀ ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ ਹੀ ਰਹਿੰਦੀ ਹੈ, ਜਿੱਥੇ ਇਸਦੀ ਸਮੀਖਿਆ, ਵਰਜਨ ਨਿਯੰਤਰਣ ਅਤੇ ਸਰੋਤ ਨਾਲ ਅੱਪਡੇਟ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ।

ਸਰੋਤ ਫ਼ਾਈਲਾਂ ਅਤੇ ਨੋਟਬੁੱਕ ਸੈੱਲ ਹੁਣ SHA-256 ਵਰਤਦੇ ਹਨ। ਅੱਪਗ੍ਰੇਡ ਕਰਨ 'ਤੇ, ਪੁਰਾਣਾ MD5 ਮੈਟਾਡਾਟਾ ਅਨੁਵਾਦਾਂ ਨੂੰ ਇੱਕ ਵਾਰ ਪੁਰਾਣਾ ਦਰਸਾਉਂਦਾ ਹੈ। ਪ੍ਰਭਾਵਿਤ ਫ਼ਾਈਲਾਂ ਦੀ ਝਲਕ ਵੇਖੋ `translate -l "ko" -md --dry-run` ਭੁਗਤਾਨ ਵਾਲਾ ਅਨੁਵਾਦ ਬੈਚ ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ।

ਭਾਸ਼ਾ-ਅਧਾਰਿਤ ਮੈਟਾਡਾਟਾ ਅਨੁਵਾਦ ਦੀ ਤਾਜ਼ਗੀ ਟ੍ਰੈਕ ਕਰਦਾ ਹੈ; ਇਸ ਬਾਰੇ ਹੋਰ ਪੜ੍ਹੋ [ਅਨੁਵਾਦਾਂ ਨੂੰ ਵਰਜਨ-ਨਿਯੰਤਰਿਤ ਸੌਫ਼ਟਵੇਅਰ ਆਰਟੀਫੈਕਟਾਂ ਵਜੋਂ ਸੰਭਾਲਣਾ](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## ਆਪਣਾ ਇੰਟਰਫੇਸ ਚੁਣੋ

| ਇੰਟਰਫੇਸ | ਇਸ ਲਈ ਸਭ ਤੋਂ ਵਧੀਆ | ਗਾਈਡ |
| --- | --- | --- |
| CLI | ਸਥਾਨਕ ਰਿਪੋਜ਼ਟਰੀ ਕੰਮ ਅਤੇ ਸਕ੍ਰਿਪਟਾਂ | [CLI ਹਵਾਲਾ](./docs/cli.md) |
| Python API | ਐਪਲੀਕੇਸ਼ਨਾਂ ਅਤੇ ਕਸਟਮ ਆਟੋਮੇਸ਼ਨ | [Python API](./docs/api.md) |
| MCP ਸਰਵਰ | ਏਜੰਟ ਅਤੇ ਐਡੀਟਰ ਵਰਕਫਲੋ, ਜਿਸ ਵਿੱਚ ਹੋਸਟ-ਏਜੰਟ ਵੱਲੋਂ Markdown ਅਤੇ ਨੋਟਬੁੱਕ ਹਿੱਸਿਆਂ ਦਾ ਅਨੁਵਾਦ ਸ਼ਾਮਲ ਹੈ | [MCP ਸਰਵਰ](./docs/mcp.md) |
| GitHub Actions | CI ਵਿੱਚ ਰਿਪੋਜ਼ਟਰੀ ਅਨੁਵਾਦ | [GitHub Actions](./docs/github-actions.md) |
| ਕੰਟੇਨਰ | ਅਲੱਗ-ਥਲੱਗ ਜਾਂ ਦੁਹਰਾਉਣਯੋਗ CLI ਰਨ | [ਤੁਰੰਤ ਚਲਾਉਣਾ](#container) |

### ਕੰਟੇਨਰ

Bash ਜਾਂ Zsh ਨਾਲ ਕੰਟੇਨਰ ਤੁਰੰਤ ਚਲਾਉਣਾ:

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

PowerShell ਨਾਲ ਕੰਟੇਨਰ ਤੁਰੰਤ ਚਲਾਉਣਾ:

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## Microsoft ਵੱਲੋਂ ਪ੍ਰਦਰਸ਼ਿਤ

- **Microsoft ਦੀ The Future of AI ਲੜੀ:** [Co-op Translator ਨਾਲ ਵਿਸ਼ਵ ਪੱਧਰੀ ਸਹਿਯੋਗ ਨੂੰ ਖੋਲ੍ਹੋ: Azure AI Foundry ਦੀ ਵਰਤੋਂ ਨਾਲ Markdown ਅਤੇ ਚਿੱਤਰ ਅਨੁਵਾਦ ਸਵੈਚਾਲਿਤ ਕਰੋ](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **Microsoft 'ਤੇ ਖੋਲ੍ਹੋ:** [Co-op Translator ਨਾਲ ਬਹੁਭਾਸ਼ੀ ਪਹੁੰਚਯੋਗਤਾ: Phi-3 Cookbook ਬਾਰੇ ਕੇਸ ਅਧਿਐਨ](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [ਬਹੁਭਾਸ਼ੀ ਮੁਹਾਰਤ ਹਾਸਲ ਕਰੋ: Azure ਨਾਲ Co-op Translator ਨੂੰ ਜਾਣੋ](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![Microsoft 'ਤੇ ਖੋਲ੍ਹੋ: Co-op Translator ਅਤੇ Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## ਕੇਸ ਅਧਿਐਨ ਅਤੇ ਇੰਜੀਨੀਅਰਿੰਗ ਦੀਆਂ ਵਿਸਤ੍ਰਿਤ ਜਾਣਕਾਰੀਆਂ

### ਕੇਸ ਅਧਿਐਨ

- [Co-op Translator ਨਾਲ Markdown ਅਤੇ ਚਿੱਤਰ ਅਨੁਵਾਦ ਸਵੈਚਾਲਿਤ ਕਰੋ: Phi-3 Cookbook ਕੇਸ ਅਧਿਐਨ](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [ਸ਼ੁਰੂਆਤ ਕਰਨ ਵਾਲਿਆਂ ਲਈ AI ਅਤੇ ML ਪਾਠਕ੍ਰਮਾਂ ਦਾ ਇੱਕ ਦਿਨ ਤੋਂ ਵੀ ਘੱਟ ਸਮੇਂ ਵਿੱਚ ਅਨੁਵਾਦ](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### ਇੰਜੀਨੀਅਰਿੰਗ ਦੀਆਂ ਵਿਸਤ੍ਰਿਤ ਜਾਣਕਾਰੀਆਂ

- [ਦਸਤਾਵੇਜ਼ ਅਨੁਵਾਦ ਬਾਰੇ ਨਵੀਂ ਸੋਚ: ਅਨੁਵਾਦਾਂ ਨੂੰ ਵਰਜਨ-ਨਿਯੰਤਰਿਤ ਸੌਫ਼ਟਵੇਅਰ ਸੰਪਤੀਆਂ ਵਜੋਂ ਦੇਖਣਾ](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [AI ਅਨੁਵਾਦ ਵਿੱਚ ਟੁੱਟੇ Markdown ਨੂੰ ਠੀਕ ਕਰਨਾ: ਉਤਪਾਦਨ ਪਾਈਪਲਾਈਨ ਨੂੰ ਮਜ਼ਬੂਤ ਕਰਨਾ](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## ਦਸਤਾਵੇਜ਼

- [ਦਸਤਾਵੇਜ਼ੀ ਸਾਈਟ](https://azure.github.io/co-op-translator/)
- [ਆਪਣਾ ਵਰਕਫਲੋ ਚੁਣੋ](./docs/workflows.md)
- [ਕੌਂਫਿਗਰੇਸ਼ਨ](./docs/configuration.md)
- [Azure AI ਸੈੱਟਅੱਪ](./docs/azure-ai-setup.md)
- [CLI ਹਵਾਲਾ](./docs/cli.md)
- [Python API](./docs/api.md)
- [MCP ਸਰਵਰ](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [README ਭਾਸ਼ਾਵਾਂ ਟੈਂਪਲੇਟ](./docs/readme-languages-template.md)
- [ਸਮਰਥਿਤ ਭਾਸ਼ਾਵਾਂ](./docs/supported-languages.md)
- [ਸਮੱਸਿਆ ਨਿਵਾਰਣ](./docs/troubleshooting.md)

### Microsoft-ਵਿਸ਼ੇਸ਼ ਗਾਈਡ

> [!NOTE]
> ਸਿਰਫ਼ Microsoft “For Beginners” ਰਿਪੋਜ਼ਟਰੀਆਂ ਦੇ ਰੱਖ-ਰਖਾਅ ਕਰਨ ਵਾਲਿਆਂ ਲਈ।

- [“ਹੋਰ ਕੋਰਸਾਂ” ਦੀ ਸੂਚੀ ਅੱਪਡੇਟ ਕਰਨਾ](./docs/microsoft-beginners.md)

## ਸਮਰਥਿਤ ਭਾਸ਼ਾਵਾਂ ਅਤੇ ਕਲੋਨ ਕਰਨਾ

Co-op Translator 50 ਤੋਂ ਵੱਧ ਭਾਸ਼ਾ ਅਤੇ ਲੋਕਲ ਕੋਡਾਂ ਦਾ ਸਮਰਥਨ ਕਰਦਾ ਹੈ। ਅਨੁਵਾਦ ਕੀਤੀਆਂ README ਫ਼ਾਈਲਾਂ ਵੇਖਣ ਅਤੇ ਅਨੁਵਾਦ ਸੰਪਤੀਆਂ ਤੋਂ ਬਿਨਾਂ ਰਿਪੋਜ਼ਟਰੀ ਕਲੋਨ ਕਰਨ ਦਾ ਤਰੀਕਾ ਜਾਣਨ ਲਈ ਇਹ ਭਾਗ ਖੋਲ੍ਹੋ।

<details>
<summary>ਸਮਰਥਿਤ ਭਾਸ਼ਾਵਾਂ ਅਤੇ sparse-checkout ਹਦਾਇਤਾਂ ਵੇਖੋ</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[ਅਰਬੀ](../ar/README.md) | [ਬੰਗਾਲੀ](../bn/README.md) | [ਬੁਲਗਾਰੀਆਈ](../bg/README.md) | [ਬਰਮੀ (ਮਿਆਂਮਾਰ)](../my/README.md) | [ਚੀਨੀ (ਸਰਲ)](../zh-CN/README.md) | [ਚੀਨੀ (ਰਵਾਇਤੀ, ਹਾਂਗਕਾਂਗ)](../zh-HK/README.md) | [ਚੀਨੀ (ਰਵਾਇਤੀ, ਮਕਾਊ)](../zh-MO/README.md) | [ਚੀਨੀ (ਰਵਾਇਤੀ, ਤਾਈਵਾਨ)](../zh-TW/README.md) | [ਕ੍ਰੋਏਸ਼ੀਆਈ](../hr/README.md) | [ਚੈੱਕ](../cs/README.md) | [ਡੈਨਿਸ਼](../da/README.md) | [ਡੱਚ](../nl/README.md) | [ਇਸਤੋਨੀਅਨ](../et/README.md) | [ਫਿਨਿਸ਼](../fi/README.md) | [ਫ਼ਰਾਂਸੀਸੀ](../fr/README.md) | [ਜਰਮਨ](../de/README.md) | [ਯੂਨਾਨੀ](../el/README.md) | [ਇਬਰਾਨੀ](../he/README.md) | [ਹਿੰਦੀ](../hi/README.md) | [ਹੰਗਰੀਆਈ](../hu/README.md) | [ਇੰਡੋਨੇਸ਼ੀਆਈ](../id/README.md) | [ਇਤਾਲਵੀ](../it/README.md) | [ਜਪਾਨੀ](../ja/README.md) | [ਕੰਨੜ](../kn/README.md) | [ਖਮੇਰ](../km/README.md) | [ਕੋਰੀਆਈ](../ko/README.md) | [ਲਿਥੁਆਨੀਆਈ](../lt/README.md) | [ਮਲਯ](../ms/README.md) | [ਮਲਿਆਲਮ](../ml/README.md) | [ਮਰਾਠੀ](../mr/README.md) | [ਨੇਪਾਲੀ](../ne/README.md) | [ਨਾਈਜੀਰੀਆਈ ਪਿਜਿਨ](../pcm/README.md) | [ਨਾਰਵੇਈ](../no/README.md) | [ਫ਼ਾਰਸੀ (ਫ਼ਾਰਸੀ)](../fa/README.md) | [ਪੋਲਿਸ਼](../pl/README.md) | [ਪੁਰਤਗਾਲੀ (ਬ੍ਰਾਜ਼ੀਲ)](../pt-BR/README.md) | [ਪੁਰਤਗਾਲੀ (ਪੁਰਤਗਾਲ)](../pt-PT/README.md) | [ਪੰਜਾਬੀ (ਗੁਰਮੁਖੀ)](./README.md) | [ਰੋਮਾਨੀਆਈ](../ro/README.md) | [ਰੂਸੀ](../ru/README.md) | [ਸਰਬੀਆਈ (ਸਿਰਿਲਿਕ)](../sr/README.md) | [ਸਲੋਵਾਕ](../sk/README.md) | [ਸਲੋਵੇਨੀਅਨ](../sl/README.md) | [ਸਪੇਨੀ](../es/README.md) | [ਸਵਾਹਿਲੀ](../sw/README.md) | [ਸਵੀਡਿਸ਼](../sv/README.md) | [ਟੈਗਾਲੋਗ (ਫਿਲੀਪੀਨੋ)](../tl/README.md) | [ਤਮਿਲ](../ta/README.md) | [ਤੇਲਗੂ](../te/README.md) | [ਥਾਈ](../th/README.md) | [ਤੁਰਕੀ](../tr/README.md) | [ਯੂਕਰੇਨੀ](../uk/README.md) | [ਉਰਦੂ](../ur/README.md) | [ਵੀਅਤਨਾਮੀ](../vi/README.md)

> **ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਕਲੋਨ ਕਰਨਾ ਪਸੰਦ ਕਰੋ?**
>
> ਇਸ ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ 50 ਤੋਂ ਵੱਧ ਭਾਸ਼ਾਵਾਂ ਦੇ ਅਨੁਵਾਦ ਸ਼ਾਮਲ ਹਨ, ਜਿਸ ਨਾਲ ਡਾਊਨਲੋਡ ਦਾ ਆਕਾਰ ਕਾਫ਼ੀ ਵੱਧ ਜਾਂਦਾ ਹੈ। ਅਨੁਵਾਦਾਂ ਤੋਂ ਬਿਨਾਂ ਕਲੋਨ ਕਰਨ ਲਈ, sparse checkout ਵਰਤੋ:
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
> ਇਸ ਨਾਲ ਤੁਹਾਨੂੰ ਕੋਰਸ ਪੂਰਾ ਕਰਨ ਲਈ ਲੋੜੀਂਦੀ ਹਰ ਚੀਜ਼ ਬਹੁਤ ਤੇਜ਼ ਡਾਊਨਲੋਡ ਨਾਲ ਮਿਲ ਜਾਵੇਗੀ।
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## ਯੋਗਦਾਨ ਦੇਣਾ

ਕੀ ਤੁਸੀਂ ਕੋਈ ਭਾਸ਼ਾ ਜਾਣਦੇ ਹੋ ਅਤੇ ਅਨੁਵਾਦ ਵਿੱਚ ਕੋਈ ਸਮੱਸਿਆ ਦੇਖੀ ਹੈ? [ਕੋਡ ਲਿਖੇ ਬਿਨਾਂ ਆਪਣਾ ਪਹਿਲਾ ਯੋਗਦਾਨ ਦਿਓ](./CONTRIBUTING.md#your-first-contribution-no-coding-required) ਕੋਈ ਉਦਾਹਰਨ ਸਾਂਝੀ ਕਰਕੇ ਜਾਂ ਸੁਝਾਏ ਗਏ ਸੁਧਾਰ ਦੀ ਸਮੀਖਿਆ ਕਰਕੇ।

ਦੇਖੋ [CONTRIBUTING.md](./CONTRIBUTING.md) ਵਿਕਾਸ ਸੈੱਟਅੱਪ, ਕੋਡਿੰਗ ਦੇ ਨਿਯਮਾਂ ਅਤੇ ਪੁੱਲ ਰਿਕਵੈਸਟ ਲਈ ਮਾਰਗਦਰਸ਼ਨ ਵਾਸਤੇ।

[![co-op-translator ਦੇ ਯੋਗਦਾਨਕਰਤਾ](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## ਆਚਾਰ ਸੰਹਿਤਾ

ਇਸ ਪ੍ਰੋਜੈਕਟ ਨੇ ਅਪਣਾਈ ਹੈ [Microsoft ਓਪਨ ਸੋਰਸ ਆਚਾਰ ਸੰਹਿਤਾ](https://opensource.microsoft.com/codeofconduct/).
ਹੋਰ ਜਾਣਕਾਰੀ ਲਈ, ਵੇਖੋ [ਆਚਾਰ ਸੰਹਿਤਾ ਬਾਰੇ ਅਕਸਰ ਪੁੱਛੇ ਜਾਂਦੇ ਸਵਾਲ](https://opensource.microsoft.com/codeofconduct/faq/) ਜਾਂ ਸੰਪਰਕ ਕਰੋ [opencode@microsoft.com](mailto:opencode@microsoft.com) ਹੋਰ ਸਵਾਲਾਂ ਜਾਂ ਟਿੱਪਣੀਆਂ ਲਈ।

## ਜ਼ਿੰਮੇਵਾਰ AI

Microsoft ਸਾਡੇ ਗਾਹਕਾਂ ਨੂੰ ਸਾਡੇ AI ਉਤਪਾਦਾਂ ਦੀ ਜ਼ਿੰਮੇਵਾਰੀ ਨਾਲ ਵਰਤੋਂ ਕਰਨ ਵਿੱਚ ਮਦਦ ਦੇਣ, ਆਪਣੇ ਸਿੱਖੇ ਸਬਕ ਸਾਂਝੇ ਕਰਨ ਅਤੇ Transparency Notes ਅਤੇ Impact Assessments ਵਰਗੇ ਸਾਧਨਾਂ ਰਾਹੀਂ ਭਰੋਸੇ-ਅਧਾਰਿਤ ਸਾਂਝੇਦਾਰੀਆਂ ਬਣਾਉਣ ਲਈ ਵਚਨਬੱਧ ਹੈ। ਇਨ੍ਹਾਂ ਵਿੱਚੋਂ ਕਈ ਸਰੋਤ ਇੱਥੇ ਮਿਲ ਸਕਦੇ ਹਨ [https://aka.ms/RAI](https://aka.ms/RAI).
ਜ਼ਿੰਮੇਵਾਰ AI ਬਾਰੇ Microsoft ਦੀ ਪਹੁੰਚ ਨਿਰਪੱਖਤਾ, ਭਰੋਸੇਯੋਗਤਾ ਅਤੇ ਸੁਰੱਖਿਆ, ਗੋਪਨੀਯਤਾ ਅਤੇ ਸੁਰੱਖਿਆ, ਸਮਾਵੇਸ਼ਤਾ, ਪਾਰਦਰਸ਼ਤਾ ਅਤੇ ਜਵਾਬਦੇਹੀ ਦੇ ਸਾਡੇ AI ਸਿਧਾਂਤਾਂ 'ਤੇ ਆਧਾਰਿਤ ਹੈ।

ਵੱਡੇ ਪੱਧਰ ਦੇ ਕੁਦਰਤੀ ਭਾਸ਼ਾ, ਚਿੱਤਰ ਅਤੇ ਬੋਲੀ ਦੇ ਮਾਡਲ—ਜਿਵੇਂ ਕਿ ਇਸ ਨਮੂਨੇ ਵਿੱਚ ਵਰਤੇ ਗਏ ਮਾਡਲ—ਸੰਭਾਵੀ ਤੌਰ 'ਤੇ ਅਨੁਚਿਤ, ਅਭਰੋਸੇਯੋਗ ਜਾਂ ਅਪਮਾਨਜਨਕ ਢੰਗ ਨਾਲ ਵਰਤਾਅ ਕਰ ਸਕਦੇ ਹਨ, ਜਿਸ ਨਾਲ ਨੁਕਸਾਨ ਹੋ ਸਕਦਾ ਹੈ। ਕਿਰਪਾ ਕਰਕੇ ਵੇਖੋ [Azure OpenAI ਸੇਵਾ ਦਾ ਪਾਰਦਰਸ਼ਤਾ ਨੋਟ](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) ਤਾਂ ਜੋ ਤੁਹਾਨੂੰ ਜੋਖਮਾਂ ਅਤੇ ਸੀਮਾਵਾਂ ਬਾਰੇ ਜਾਣਕਾਰੀ ਹੋਵੇ।

ਇਨ੍ਹਾਂ ਜੋਖਮਾਂ ਨੂੰ ਘਟਾਉਣ ਲਈ ਸਿਫ਼ਾਰਸ਼ੀ ਤਰੀਕਾ ਇਹ ਹੈ ਕਿ ਆਪਣੇ ਆਰਕੀਟੈਕਚਰ ਵਿੱਚ ਅਜਿਹਾ ਸੁਰੱਖਿਆ ਸਿਸਟਮ ਸ਼ਾਮਲ ਕਰੋ ਜੋ ਨੁਕਸਾਨਦੇਹ ਵਰਤਾਅ ਦਾ ਪਤਾ ਲਗਾ ਕੇ ਉਸਨੂੰ ਰੋਕ ਸਕੇ। [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) ਐਪਲੀਕੇਸ਼ਨਾਂ ਅਤੇ ਸੇਵਾਵਾਂ ਵਿੱਚ ਵਰਤੋਂਕਾਰਾਂ ਵੱਲੋਂ ਬਣਾਈ ਅਤੇ AI ਵੱਲੋਂ ਤਿਆਰ ਕੀਤੀ ਨੁਕਸਾਨਦੇਹ ਸਮੱਗਰੀ ਦਾ ਪਤਾ ਲਗਾਉਣ ਲਈ ਸੁਰੱਖਿਆ ਦੀ ਇੱਕ ਸੁਤੰਤਰ ਪਰਤ ਪ੍ਰਦਾਨ ਕਰਦਾ ਹੈ। Azure AI Content Safety ਵਿੱਚ ਟੈਕਸਟ ਅਤੇ ਚਿੱਤਰ API ਸ਼ਾਮਲ ਹਨ, ਜੋ ਨੁਕਸਾਨਦੇਹ ਸਮੱਗਰੀ ਦਾ ਪਤਾ ਲਗਾਉਣ ਦੀ ਸਹੂਲਤ ਦਿੰਦੇ ਹਨ। ਸਾਡੇ ਕੋਲ ਇੱਕ ਇੰਟਰਐਕਟਿਵ Content Safety Studio ਵੀ ਹੈ, ਜਿਸ ਵਿੱਚ ਤੁਸੀਂ ਵੱਖ-ਵੱਖ ਮਾਧਿਅਮਾਂ ਵਿੱਚ ਨੁਕਸਾਨਦੇਹ ਸਮੱਗਰੀ ਦੀ ਪਛਾਣ ਕਰਨ ਲਈ ਨਮੂਨਾ ਕੋਡ ਦੇਖ, ਖੋਜ ਅਤੇ ਅਜ਼ਮਾ ਸਕਦੇ ਹੋ। ਹੇਠਾਂ ਦਿੱਤੇ [ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ ਸੰਬੰਧੀ ਦਸਤਾਵੇਜ਼](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) ਤੁਹਾਨੂੰ ਸੇਵਾ ਨੂੰ ਬੇਨਤੀਆਂ ਭੇਜਣ ਦੀ ਪ੍ਰਕਿਰਿਆ ਬਾਰੇ ਦੱਸਦੇ ਹਨ।

ਧਿਆਨ ਵਿੱਚ ਰੱਖਣ ਵਾਲਾ ਇੱਕ ਹੋਰ ਪੱਖ ਐਪਲੀਕੇਸ਼ਨ ਦੀ ਸਮੁੱਚੀ ਕਾਰਗੁਜ਼ਾਰੀ ਹੈ। ਮਲਟੀਮੋਡਲ ਅਤੇ ਬਹੁ-ਮਾਡਲ ਐਪਲੀਕੇਸ਼ਨਾਂ ਵਿੱਚ, ਕਾਰਗੁਜ਼ਾਰੀ ਦਾ ਮਤਲਬ ਹੈ ਕਿ ਸਿਸਟਮ ਤੁਹਾਡੀਆਂ ਅਤੇ ਤੁਹਾਡੇ ਵਰਤੋਂਕਾਰਾਂ ਦੀਆਂ ਉਮੀਦਾਂ ਅਨੁਸਾਰ ਕੰਮ ਕਰੇ, ਜਿਸ ਵਿੱਚ ਨੁਕਸਾਨਦੇਹ ਨਤੀਜੇ ਤਿਆਰ ਨਾ ਕਰਨਾ ਵੀ ਸ਼ਾਮਲ ਹੈ। ਆਪਣੀ ਸਮੁੱਚੀ ਐਪਲੀਕੇਸ਼ਨ ਦੀ ਕਾਰਗੁਜ਼ਾਰੀ ਦਾ ਮੁਲਾਂਕਣ ਇਨ੍ਹਾਂ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕਰਨਾ ਮਹੱਤਵਪੂਰਨ ਹੈ [ਜਨਰੇਸ਼ਨ ਦੀ ਗੁਣਵੱਤਾ ਅਤੇ ਜੋਖਮ ਤੇ ਸੁਰੱਖਿਆ ਮਾਪਦੰਡ](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

ਤੁਸੀਂ ਆਪਣੇ ਵਿਕਾਸ ਵਾਤਾਵਰਣ ਵਿੱਚ ਆਪਣੀ AI ਐਪਲੀਕੇਸ਼ਨ ਦਾ ਮੁਲਾਂਕਣ ਇਸਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕਰ ਸਕਦੇ ਹੋ [prompt flow SDK](https://microsoft.github.io/promptflow/index.html)। ਟੈਸਟ ਡੇਟਾਸੈੱਟ ਜਾਂ ਕਿਸੇ ਟੀਚੇ ਦੇ ਆਧਾਰ 'ਤੇ, ਤੁਹਾਡੀ ਜਨਰੇਟਿਵ AI ਐਪਲੀਕੇਸ਼ਨ ਵੱਲੋਂ ਤਿਆਰ ਕੀਤੇ ਨਤੀਜਿਆਂ ਨੂੰ ਪਹਿਲਾਂ ਤੋਂ ਸ਼ਾਮਲ ਮੁਲਾਂਕਣਕਰਤਿਆਂ ਜਾਂ ਤੁਹਾਡੀ ਪਸੰਦ ਦੇ ਕਸਟਮ ਮੁਲਾਂਕਣਕਰਤਿਆਂ ਰਾਹੀਂ ਮਾਤਰਾਤਮਕ ਤੌਰ 'ਤੇ ਮਾਪਿਆ ਜਾਂਦਾ ਹੈ। ਆਪਣੇ ਸਿਸਟਮ ਦਾ ਮੁਲਾਂਕਣ ਕਰਨ ਲਈ prompt flow sdk ਨਾਲ ਸ਼ੁਰੂਆਤ ਕਰਨ ਵਾਸਤੇ, ਤੁਸੀਂ ਇਹ ਵਰਤ ਸਕਦੇ ਹੋ [ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ ਲਈ ਗਾਈਡ](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk)। ਮੁਲਾਂਕਣ ਚਲਾਉਣ ਤੋਂ ਬਾਅਦ, ਤੁਸੀਂ [ਨਤੀਜਿਆਂ ਨੂੰ Azure AI Studio ਵਿੱਚ ਦ੍ਰਿਸ਼ਮਾਨ ਕਰ ਸਕਦੇ ਹੋ](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## ਟ੍ਰੇਡਮਾਰਕ

ਇਸ ਪ੍ਰੋਜੈਕਟ ਵਿੱਚ ਪ੍ਰੋਜੈਕਟਾਂ, ਉਤਪਾਦਾਂ ਜਾਂ ਸੇਵਾਵਾਂ ਦੇ ਟ੍ਰੇਡਮਾਰਕ ਜਾਂ ਲੋਗੋ ਹੋ ਸਕਦੇ ਹਨ। Microsoft ਦੇ ਅਧਿਕਾਰਤ
ਟ੍ਰੇਡਮਾਰਕਾਂ ਜਾਂ ਲੋਗੋ ਦੀ ਵਰਤੋਂ ਇਨ੍ਹਾਂ ਦੇ ਅਧੀਨ ਹੈ ਅਤੇ ਇਸ ਦੀ ਪਾਲਣਾ ਕਰਨੀ ਲਾਜ਼ਮੀ ਹੈ
[Microsoft ਦੇ ਟ੍ਰੇਡਮਾਰਕ ਅਤੇ ਬ੍ਰਾਂਡ ਦਿਸ਼ਾ-ਨਿਰਦੇਸ਼](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
ਇਸ ਪ੍ਰੋਜੈਕਟ ਦੇ ਸੋਧੇ ਹੋਏ ਰੂਪਾਂ ਵਿੱਚ Microsoft ਦੇ ਟ੍ਰੇਡਮਾਰਕਾਂ ਜਾਂ ਲੋਗੋ ਦੀ ਵਰਤੋਂ ਨਾਲ ਕੋਈ ਭੁਲੇਖਾ ਨਹੀਂ ਪੈਣਾ ਚਾਹੀਦਾ ਅਤੇ ਨਾ ਹੀ Microsoft ਦੀ ਸਪਾਂਸਰਸ਼ਿਪ ਦਾ ਸੰਕੇਤ ਮਿਲਣਾ ਚਾਹੀਦਾ ਹੈ।
ਤੀਜੀ ਧਿਰ ਦੇ ਟ੍ਰੇਡਮਾਰਕਾਂ ਜਾਂ ਲੋਗੋ ਦੀ ਕੋਈ ਵੀ ਵਰਤੋਂ ਉਨ੍ਹਾਂ ਤੀਜੀਆਂ ਧਿਰਾਂ ਦੀਆਂ ਨੀਤੀਆਂ ਦੇ ਅਧੀਨ ਹੈ।

## ਮਦਦ ਪ੍ਰਾਪਤ ਕਰੋ

ਪ੍ਰੋਜੈਕਟ ਨਾਲ ਸੰਬੰਧਿਤ ਸਮੱਸਿਆਵਾਂ ਲਈ, ਇੱਕ [GitHub ਇਸ਼ੂ](https://github.com/Azure/co-op-translator/issues)ਖੋਲ੍ਹੋ। AI ਐਪਲੀਕੇਸ਼ਨਾਂ ਬਣਾਉਣ ਬਾਰੇ ਸਵਾਲਾਂ ਲਈ, Microsoft Foundry ਦੇ ਕਮਿਊਨਿਟੀ ਚੈਨਲ ਵਰਤੋ:

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Microsoft Foundry Developer Forum](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)