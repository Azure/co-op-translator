# MCP ਸਰਵਰ

Co-op Translator ਵਿੱਚ ਏਜੰਟਾਂ, ਐਡੀਟਰਾਂ ਅਤੇ MCP-ਅਨੁਕੂਲ ਕਲਾਇੰਟਾਂ ਲਈ Model Context Protocol ਸਰਵਰ ਸ਼ਾਮਲ ਹੈ।

ਮੂਲ ਲੋਕਲ ਸੈੱਟਅੱਪ ਵਿੱਚ, ਵਰਤੋਂਕਾਰਾਂ ਨੂੰ ਵੱਖਰਾ ਸਰਵਰ ਹੱਥੀਂ ਚਾਲੂ ਰੱਖਣ ਦੀ ਲੋੜ ਨਹੀਂ ਹੁੰਦੀ। ਉਹ ਆਪਣਾ MCP ਕਲਾਇੰਟ ਕੌਂਫਿਗਰ ਕਰਦੇ ਹਨ ਅਤੇ ਕਲਾਇੰਟ ਇਸਨੂੰ ਚਾਲੂ ਕਰਦਾ ਹੈ `co-op-translator-mcp` ਲੋੜ ਪੈਣ 'ਤੇ ਆਪਣੇ ਆਪ `stdio` ਜਦੋਂ ਇਸਨੂੰ Co-op Translator ਦੇ ਟੂਲਾਂ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ।

ਜੇ ਤੁਸੀਂ CLI, Python API ਅਤੇ MCP ਵਿੱਚੋਂ ਚੋਣ ਕਰ ਰਹੇ ਹੋ, ਤਾਂ ਸ਼ੁਰੂ ਕਰੋ [ਆਪਣਾ ਕਾਰਜ-ਪ੍ਰਵਾਹ ਚੁਣੋ](workflows.md).

MCP ਦੀ ਵਰਤੋਂ ਉਦੋਂ ਕਰੋ ਜਦੋਂ ਕੋਈ ਏਜੰਟ ਜਾਂ ਐਡੀਟਰ ਸਿੱਧੇ Co-op Translator ਨੂੰ ਕਾਲ ਕਰੇ:

| ਵਰਤੋਂਕਾਰ ਦਾ ਟੀਚਾ | MCP ਟੂਲ |
| --- | --- |
| ਇੱਕ Markdown ਦਸਤਾਵੇਜ਼, ਨੋਟਬੁੱਕ ਜਾਂ ਚਿੱਤਰ ਦਾ ਅਨੁਵਾਦ ਕਰੋ | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| ਹੋਸਟ ਏਜੰਟ ਮਾਡਲ ਨਾਲ Markdown ਜਾਂ ਨੋਟਬੁੱਕ ਸਮੱਗਰੀ ਦਾ ਅਨੁਵਾਦ ਕਰੋ | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| ਆਉਟਪੁੱਟ ਪਾਥ ਚੁਣਨ ਤੋਂ ਬਾਅਦ ਅਨੁਵਾਦ ਕੀਤੇ Markdown ਜਾਂ ਨੋਟਬੁੱਕ ਦੇ ਲਿੰਕ ਮੁੜ ਲਿਖੋ | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| CLI ਵਾਂਗ ਪੂਰੀ ਰਿਪੋਜ਼ਟਰੀ ਦਾ ਅਨੁਵਾਦ ਕਰੋ | `run_translation`, `translate_project` |
| LLM ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਤੋਂ ਬਿਨਾਂ ਅਨੁਵਾਦ ਕੀਤੇ ਆਉਟਪੁੱਟ ਦੀ ਸਮੀਖਿਆ ਕਰੋ | `run_review` |
| ਸਮਰੱਥਾਵਾਂ ਅਤੇ ਵਾਤਾਵਰਣ ਦੀ ਸਥਿਤੀ ਵੇਖੋ | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

MCP ਸਰਵਰ ਉਸੇ ਜਨਤਕ Python API ਨੂੰ ਵਰਤਦਾ ਹੈ ਜਿਸਦਾ ਦਸਤਾਵੇਜ਼ੀਕਰਨ ਇੱਥੇ ਕੀਤਾ ਗਿਆ ਹੈ [Python API](api.md). ਪ੍ਰਦਾਤਾ-ਅਧਾਰਿਤ ਟੂਲ CLI ਅਤੇ Python API ਵਾਂਗ ਹੀ ਕੌਂਫਿਗਰ ਕੀਤੇ ਪ੍ਰਦਾਤਾ ਵਰਤਦੇ ਹਨ। ਏਜੰਟ-ਸਹਾਇਤਾ ਵਾਲੇ ਟੂਲ MCP ਹੋਸਟ ਏਜੰਟ ਵੱਲੋਂ ਅਨੁਵਾਦ ਲਈ ਭਾਗ ਤਿਆਰ ਕਰਦੇ ਹਨ, ਫਿਰ ਅੰਤਿਮ Markdown ਜਾਂ ਨੋਟਬੁੱਕ ਮੁੜ ਬਣਾਉਣ ਲਈ Co-op Translator ਵਰਤਦੇ ਹਨ।

## ਕਦਮ 1: Co-op Translator ਇੰਸਟਾਲ ਅਤੇ ਕੌਂਫਿਗਰ ਕਰੋ

Co-op Translator ਨੂੰ ਉਸ Python ਵਾਤਾਵਰਣ ਵਿੱਚ ਇੰਸਟਾਲ ਕਰੋ ਜਿਸਦੀ ਵਰਤੋਂ ਤੁਹਾਡਾ MCP ਕਲਾਇੰਟ ਕਰੇਗਾ:

```bash
pip install co-op-translator
```

ਇਸ ਰਿਪੋਜ਼ਟਰੀ ਤੋਂ ਲੋਕਲ ਵਿਕਾਸ ਲਈ, ਪੈਕੇਜ ਨੂੰ editable ਮੋਡ ਵਿੱਚ ਇੰਸਟਾਲ ਕਰੋ:

```bash
pip install -e .
```

ਉਹ ਅਨੁਵਾਦ ਮੋਡ ਚੁਣੋ ਜਿਸਦੀ ਵਰਤੋਂ ਤੁਹਾਡਾ MCP ਕਲਾਇੰਟ ਕਰੇਗਾ:

| ਮੋਡ | ਇਸ ਲਈ ਵਰਤੋ | ਪ੍ਰਮਾਣ-ਪੱਤਰ |
| --- | --- | --- |
| ਪ੍ਰਦਾਤਾ-ਅਧਾਰਿਤ | Co-op Translator ਦੀਆਂ ਕਾਲਾਂ `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`ਜਾਂ `run_translation`. | ਅਨੁਵਾਦ ਲਈ Azure OpenAI, OpenAI ਜਾਂ Anthropic ਲੋੜੀਂਦੇ ਹਨ। ਚਿੱਤਰ ਅਨੁਵਾਦ ਲਈ ਇੱਕ ਚਿੱਤਰ ਪ੍ਰਦਾਤਾ ਵੀ ਲੋੜੀਂਦਾ ਹੈ। |
| ਏਜੰਟ-ਸਹਾਇਤਾ ਵਾਲਾ | MCP ਹੋਸਟ ਏਜੰਟ ਵੱਲੋਂ ਵਾਪਸ ਕੀਤੇ ਭਾਗਾਂ ਦਾ ਅਨੁਵਾਦ ਕੀਤਾ ਜਾਂਦਾ ਹੈ `start_markdown_agent_translation` ਜਾਂ `start_notebook_agent_translation`. | Markdown ਜਾਂ ਨੋਟਬੁੱਕ ਦੇ ਭਾਗਾਂ ਲਈ Co-op Translator ਦੇ LLM ਪ੍ਰਦਾਤਾ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਲੋੜੀਂਦੇ ਨਹੀਂ ਹਨ। ਚਿੱਤਰ ਅਨੁਵਾਦ ਹਾਲੇ ਏਜੰਟ-ਸਹਾਇਤਾ ਵਾਲੇ ਮੋਡ ਵਿੱਚ ਸ਼ਾਮਲ ਨਹੀਂ ਹੈ। |

ਜੇ ਤੁਸੀਂ Codex ਜਾਂ Claude Code ਵਰਗੇ ਏਜੰਟ ਦੇ ਅੰਦਰ Markdown ਜਾਂ ਨੋਟਬੁੱਕ ਅਨੁਵਾਦ ਨਾਲ ਸ਼ੁਰੂਆਤ ਕਰ ਰਹੇ ਹੋ, ਤਾਂ ਏਜੰਟ-ਸਹਾਇਤਾ ਵਾਲੇ ਮੋਡ ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ। ਜਦੋਂ ਤੁਸੀਂ ਚਾਹੁੰਦੇ ਹੋ ਕਿ Co-op Translator ਖੁਦ ਤੁਹਾਡੇ ਕੌਂਫਿਗਰ ਕੀਤੇ ਪ੍ਰਦਾਤਿਆਂ ਨੂੰ ਕਾਲ ਕਰੇ, ਚਿੱਤਰਾਂ ਦਾ ਅਨੁਵਾਦ ਕਰ ਰਹੇ ਹੋਵੋ ਜਾਂ CLI ਵਾਂਗ ਰਿਪੋਜ਼ਟਰੀ-ਪੱਧਰੀ ਅਨੁਵਾਦ ਚਲਾ ਰਹੇ ਹੋਵੋ, ਤਾਂ ਪ੍ਰਦਾਤਾ-ਅਧਾਰਿਤ ਮੋਡ ਵਰਤੋ।

ਪ੍ਰਦਾਤਾ-ਅਧਾਰਿਤ ਕਾਰਜ-ਪ੍ਰਵਾਹਾਂ ਲਈ ਇੱਕ ਪ੍ਰਦਾਤਾ ਕੌਂਫਿਗਰ ਕਰੋ:

```bash
# Azure OpenAI
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"

# Or OpenAI
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"

# Or Anthropic
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

ਚਿੱਤਰਾਂ ਲਈ ਮੂਲ ਰੂਪ ਵਿੱਚ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ [Azure OpenAI 'ਤੇ GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai). ਇਸ ਦੀ ਥਾਂ ਵੱਖਰਾ OCR ਵਰਤਣ ਲਈ, Document Intelligence Read ਨੂੰ ਹੇਠਾਂ ਦਿੱਤੇ ਤਰੀਕੇ ਨਾਲ ਕੌਂਫਿਗਰ ਕਰੋ।

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! ਨੋਟ
    ਏਜੰਟ-ਸਹਾਇਤਾ ਵਾਲਾ ਮੋਡ ਇਸ ਵੇਲੇ Markdown ਅਤੇ ਨੋਟਬੁੱਕ ਦੇ Markdown ਸੈੱਲਾਂ ਨੂੰ ਸ਼ਾਮਲ ਕਰਦਾ ਹੈ। ਚਿੱਤਰ ਅਨੁਵਾਦ ਹਾਲੇ ਵੀ ਚੁਣੇ ਹੋਏ ਚਿੱਤਰ ਪ੍ਰਦਾਤਾ ਨਾਲ ਪ੍ਰਦਾਤਾ-ਅਧਾਰਿਤ ਚਿੱਤਰ ਪਾਈਪਲਾਈਨ ਵਰਤਦਾ ਹੈ।

## ਕਦਮ 2: ਆਪਣਾ MCP ਕਲਾਇੰਟ ਕੌਂਫਿਗਰ ਕਰੋ

ਆਮ ਲੋਕਲ `stdio` ਸੈੱਟਅੱਪ ਲਈ, ਆਪਣੇ MCP ਕਲਾਇੰਟ ਦੀ ਕੌਂਫਿਗਰੇਸ਼ਨ ਵਿੱਚ Co-op Translator ਸ਼ਾਮਲ ਕਰੋ। ਕਲਾਇੰਟ ਪ੍ਰਕਿਰਿਆ ਨੂੰ ਆਪਣੇ ਆਪ ਚਾਲੂ ਅਤੇ ਬੰਦ ਕਰੇਗਾ।

ਇੰਸਟਾਲ ਕੀਤੇ ਪੈਕੇਜ ਦੀ ਕੌਂਫਿਗਰੇਸ਼ਨ:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "co-op-translator-mcp",
      "args": []
    }
  }
}
```

Windows 'ਤੇ ਸਰੋਤ ਚੈੱਕਆਉਟ ਦੀ ਕੌਂਫਿਗਰੇਸ਼ਨ:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "C:\\Users\\you\\dev\\co-op-translator\\.venv\\Scripts\\python.exe",
      "args": ["-m", "co_op_translator.mcp.server"],
      "cwd": "C:\\Users\\you\\dev\\co-op-translator"
    }
  }
}
```

macOS ਜਾਂ Linux 'ਤੇ ਸਰੋਤ ਚੈੱਕਆਉਟ ਦੀ ਕੌਂਫਿਗਰੇਸ਼ਨ:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "/Users/you/dev/co-op-translator/.venv/bin/python",
      "args": ["-m", "co_op_translator.mcp.server"],
      "cwd": "/Users/you/dev/co-op-translator"
    }
  }
}
```

MCP ਕਲਾਇੰਟ ਦੀ ਕੌਂਫਿਗਰੇਸ਼ਨ ਬਦਲਣ ਤੋਂ ਬਾਅਦ, ਨਵਾਂ ਸਰਵਰ ਲੱਭਣ ਲਈ ਕਲਾਇੰਟ ਨੂੰ ਮੁੜ ਚਾਲੂ ਜਾਂ ਰੀਲੋਡ ਕਰੋ।

## ਕਦਮ 3: ਕਲਾਇੰਟ ਵਿੱਚ ਸਰਵਰ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ

MCP ਕਲਾਇੰਟ ਨੂੰ ਉਪਲਬਧ ਟੂਲਾਂ ਦੀ ਸੂਚੀ ਦੇਣ ਲਈ ਕਹੋ, ਜਾਂ ਪਹਿਲਾਂ ਸਿਰਫ਼-ਪੜ੍ਹਨ ਵਾਲੇ ਸਹਾਇਕਾਂ ਵਿੱਚੋਂ ਕਿਸੇ ਇੱਕ ਨੂੰ ਕਾਲ ਕਰੋ:

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

ਸ਼ੁਰੂਆਤੀ ਜਾਂਚਾਂ ਲਈ ਲਾਭਦਾਇਕ:

| ਟੂਲ | ਕੀ ਜਾਂਚਣਾ ਹੈ |
| --- | --- |
| `get_api_overview` | ਪੁਸ਼ਟੀ ਕਰਦਾ ਹੈ ਕਿ ਸਰਵਰ ਪਹੁੰਚਯੋਗ ਹੈ ਅਤੇ ਉਪਲਬਧ ਕਾਰਜ-ਪ੍ਰਵਾਹ ਦਿਖਾਉਂਦਾ ਹੈ। |
| `list_supported_languages` | ਪੁਸ਼ਟੀ ਕਰਦਾ ਹੈ ਕਿ ਪੈਕੇਜ ਕੀਤਾ ਭਾਸ਼ਾ ਡਾਟਾ ਲੋਡ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ। |
| `get_configuration_status` | ਗੁਪਤ ਮੁੱਲ ਦਿਖਾਏ ਬਿਨਾਂ LLM ਅਤੇ Vision ਪ੍ਰਦਾਤਿਆਂ ਦੀ ਉਪਲਬਧਤਾ ਦੀ ਪੁਸ਼ਟੀ ਕਰਦਾ ਹੈ। |

## ਕਦਮ 4: ਕਾਰਜ-ਪ੍ਰਵਾਹ ਚੁਣੋ

### ਵੱਖਰੀਆਂ ਫ਼ਾਈਲਾਂ ਜਾਂ ਦਸਤਾਵੇਜ਼ਾਂ ਦਾ ਅਨੁਵਾਦ ਕਰੋ

ਜਦੋਂ MCP ਕਲਾਇੰਟ ਕੋਲ ਪਹਿਲਾਂ ਹੀ ਦਸਤਾਵੇਜ਼ ਦੀ ਸਮੱਗਰੀ ਜਾਂ ਚਿੱਤਰ ਦਾ ਪਾਥ ਹੋਵੇ ਅਤੇ Co-op Translator ਵੱਲੋਂ ਕੌਂਫਿਗਰ ਕੀਤੇ ਅਨੁਵਾਦ ਪ੍ਰਦਾਤਿਆਂ ਨੂੰ ਕਾਲ ਕਰਨਾ ਹੋਵੇ, ਤਾਂ ਪ੍ਰਦਾਤਾ-ਅਧਾਰਿਤ ਸਮੱਗਰੀ ਟੂਲ ਵਰਤੋ।

Markdown ਲਈ:

1. ਕਾਲ ਕਰੋ `translate_markdown_content` ਨਾਲ `document`, `language_code`ਅਤੇ ਚਾਹੋ ਤਾਂ `source_path`.
2. ਜੇ ਅਨੁਵਾਦ ਕੀਤਾ ਨਤੀਜਾ Co-op Translator ਦੇ ਆਉਟਪੁੱਟ ਲੇਆਉਟ ਵਿੱਚ ਲਿਖਿਆ ਜਾਣਾ ਹੈ, ਤਾਂ ਕਾਲ ਕਰੋ `rewrite_markdown_paths`.
3. ਕਲਾਇੰਟ ਨੂੰ ਅੰਤਿਮ ਨਤੀਜਾ ਲਿਖਣ ਜਾਂ ਵਾਪਸ ਕਰਨ ਦਿਓ `content`.

ਨੋਟਬੁੱਕਾਂ ਲਈ:

1. ਕਾਲ ਕਰੋ `translate_notebook_content` ਨੋਟਬੁੱਕ JSON ਅਤੇ `language_code`.
2. ਨਾਲ ਕਾਲ ਕਰੋ `rewrite_notebook_paths` ਜੇ ਅਨੁਵਾਦ ਕੀਤੇ ਨੋਟਬੁੱਕ ਲਿੰਕਾਂ ਨੂੰ ਟੀਚਾ ਪਾਥ ਮੁਤਾਬਕ ਬਦਲਣ ਦੀ ਲੋੜ ਹੈ।
3. ਅੰਤਿਮ ਨੋਟਬੁੱਕ JSON ਲਿਖੋ ਜਾਂ ਵਾਪਸ ਕਰੋ।

ਚਿੱਤਰਾਂ ਲਈ:

1. ਕਾਲ ਕਰੋ `translate_image_content` ਨਾਲ `image_path`, `language_code`ਅਤੇ ਚਾਹੋ ਤਾਂ `root_dir` ਜਾਂ `fast_mode`.
2. ਵਾਪਸ ਕੀਤਾ ਹੋਇਆ ਪੜ੍ਹੋ `data_base64` ਅਤੇ `mime_type`.
3. ਜੇ `output_path` ਦਿੱਤਾ ਗਿਆ ਹੈ, ਤਾਂ ਅਨੁਵਾਦ ਕੀਤਾ ਚਿੱਤਰ ਵੀ ਉਸ ਪਾਥ 'ਤੇ ਸੰਭਾਲਿਆ ਜਾਂਦਾ ਹੈ।

ਸਮੱਗਰੀ ਟੂਲ ਪ੍ਰੋਜੈਕਟ ਦੀ ਖੋਜ, ਮੈਟਾਡਾਟਾ ਅੱਪਡੇਟ, ਬੇਦਾਅਵੇ ਜਾਂ ਪਾਥ ਨੂੰ ਆਪਣੇ ਆਪ ਮੁੜ ਲਿਖਣ ਦਾ ਕੰਮ ਨਹੀਂ ਕਰਦੇ। ਜੇ ਤੁਸੀਂ ਚਾਹੁੰਦੇ ਹੋ ਕਿ ਹੋਸਟ ਏਜੰਟ Co-op Translator ਦੇ LLM ਪ੍ਰਦਾਤਾ ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਤੋਂ ਬਿਨਾਂ Markdown ਜਾਂ ਨੋਟਬੁੱਕ ਦੇ ਭਾਗਾਂ ਦਾ ਅਨੁਵਾਦ ਕਰੇ, ਤਾਂ ਹੇਠਾਂ ਦਿੱਤਾ ਏਜੰਟ-ਸਹਾਇਤਾ ਵਾਲਾ ਕਾਰਜ-ਪ੍ਰਵਾਹ ਵਰਤੋ।

### ਹੋਸਟ ਏਜੰਟ ਮਾਡਲ ਨਾਲ ਅਨੁਵਾਦ ਕਰੋ

ਏਜੰਟ-ਸਹਾਇਤਾ ਵਾਲੇ ਟੂਲ ਉਦੋਂ ਵਰਤੋ ਜਦੋਂ ਤੁਸੀਂ ਚਾਹੁੰਦੇ ਹੋ ਕਿ MCP ਹੋਸਟ ਏਜੰਟ, ਜਿਵੇਂ ਕਿ ਕੋਈ ਕੋਡਿੰਗ ਸਹਾਇਕ, Co-op Translator ਲਈ LLM ਪ੍ਰਦਾਤਾ ਕੌਂਫਿਗਰ ਕਰਨ ਦੀ ਬਜਾਏ ਅਨੁਵਾਦਿਤ ਲਿਖਤ ਤਿਆਰ ਕਰੇ।

ਚੈਟ-ਅਧਾਰਿਤ MCP ਕਲਾਇੰਟ ਵਿੱਚ, ਆਮ ਤੌਰ 'ਤੇ ਤੁਹਾਨੂੰ ਖੁਦ ਟੂਲ JSON ਲਿਖਣ ਦੀ ਲੋੜ ਨਹੀਂ ਹੁੰਦੀ। ਏਜੰਟ ਨੂੰ ਏਜੰਟ-ਸਹਾਇਤਾ ਵਾਲਾ ਕਾਰਜ-ਪ੍ਰਵਾਹ ਵਰਤਣ ਲਈ ਕਹੋ:

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

ਨੋਟਬੁੱਕਾਂ ਲਈ ਵੀ ਇਹੀ ਤਰੀਕਾ ਵਰਤੋ:

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

ਜੇ ਤੁਹਾਡਾ MCP ਕਲਾਇੰਟ ਸਰਵਰ ਪ੍ਰੌੰਪਟਾਂ ਦਾ ਸਮਰਥਨ ਕਰਦਾ ਹੈ, ਤਾਂ ਵਰਤੋ `agent_assisted_markdown_translation_prompt` ਤਾਂ ਜੋ ਕਲਾਇੰਟ ਉਹੀ ਕਾਰਜ-ਪ੍ਰਵਾਹ ਹਦਾਇਤਾਂ ਲੋਡ ਕਰ ਸਕੇ।

Markdown ਲਈ:

1. ਕਾਲ ਕਰੋ `start_markdown_agent_translation` ਨਾਲ `document`, `language_code`ਅਤੇ ਚਾਹੋ ਤਾਂ `source_path`.
2. ਹੋਸਟ ਏਜੰਟ ਵਿੱਚ ਹਰ ਵਾਪਸ ਕੀਤੇ ਭਾਗ ਦਾ ਅਨੁਵਾਦ, ਭਾਗ ਦੀਆਂ ਹਦਾਇਤਾਂ ਦੀ ਪਾਲਣਾ ਕਰਦਿਆਂ ਕਰੋ `prompt`.
3. ਕਾਲ ਕਰੋ `finish_markdown_agent_translation` ਮੂਲ `job` ਅਤੇ ਅਨੁਵਾਦ ਕੀਤੇ ਭਾਗਾਂ ਨਾਲ, ਇਹ ਵਰਤਦਿਆਂ `chunk_id` ਅਤੇ `translated_text`.
4. ਜੇ ਸਮੱਗਰੀ ਅਨੁਵਾਦ ਕੀਤੇ ਟੀਚਾ ਪਾਥ 'ਤੇ ਲਿਖੀ ਜਾਣੀ ਹੈ, ਤਾਂ ਕਾਲ ਕਰੋ `rewrite_markdown_paths`.

ਨੋਟਬੁੱਕਾਂ ਲਈ:

1. ਕਾਲ ਕਰੋ `start_notebook_agent_translation` ਨੋਟਬੁੱਕ JSON ਅਤੇ `language_code`.
2. ਹੋਸਟ ਏਜੰਟ ਵਿੱਚ ਹਰ ਵਾਪਸ ਕੀਤੇ ਭਾਗ ਦਾ ਅਨੁਵਾਦ ਕਰੋ।
3. ਕਾਲ ਕਰੋ `finish_notebook_agent_translation` ਮੂਲ `job` ਅਤੇ ਅਨੁਵਾਦ ਕੀਤੇ ਭਾਗਾਂ ਨਾਲ।
4. ਕਾਲ ਕਰੋ `rewrite_notebook_paths` ਜੇ ਅਨੁਵਾਦ ਕੀਤੇ ਨੋਟਬੁੱਕ ਲਿੰਕਾਂ ਨੂੰ ਟੀਚਾ ਪਾਥ ਮੁਤਾਬਕ ਬਦਲਣ ਦੀ ਲੋੜ ਹੈ।

ਏਜੰਟ-ਸਹਾਇਤਾ ਵਾਲੇ ਟੂਲ Co-op Translator ਵੱਲੋਂ ਕੌਂਫਿਗਰ ਕੀਤੇ LLM ਪ੍ਰਦਾਤਾ ਨੂੰ ਕਾਲ ਨਹੀਂ ਕਰਦੇ। ਵਾਪਸ ਕੀਤੇ ਭਾਗਾਂ ਦਾ ਅਨੁਵਾਦ ਕਰਨ ਦੀ ਜ਼ਿੰਮੇਵਾਰੀ ਹੋਸਟ ਏਜੰਟ ਦੀ ਹੁੰਦੀ ਹੈ। Co-op Translator Markdown ਦੇ ਭਾਗ ਬਣਾਉਣ, ਪਲੇਸਹੋਲਡਰਾਂ ਨੂੰ ਜਿਉਂ ਦਾ ਤਿਉਂ ਰੱਖਣ, frontmatter ਮੁੜ ਬਣਾਉਣ, ਨੋਟਬੁੱਕ ਸੈੱਲ ਬਦਲਣ ਅਤੇ ਅਨੁਵਾਦ ਤੋਂ ਬਾਅਦ ਸਧਾਰਨਕਰਨ ਦਾ ਕੰਮ ਕਰਦਾ ਹੈ।

### ਪੂਰੀ ਰਿਪੋਜ਼ਟਰੀ ਦਾ ਅਨੁਵਾਦ ਕਰੋ

ਵਰਤੋ `run_translation` ਜਦੋਂ ਵਰਤੋਂਕਾਰ ਚਾਹੁੰਦਾ ਹੋਵੇ ਕਿ Co-op Translator ਇਸ ਤਰ੍ਹਾਂ ਕੰਮ ਕਰੇ ਜਿਵੇਂ `translate` CLI।

ਰਿਪੋਜ਼ਟਰੀ ਅਨੁਵਾਦ ਦਾ ਮੂਲ ਵਿਕਲਪ ਹੈ `dry_run=true` ਤਾਂ ਜੋ ਏਜੰਟ ਫ਼ਾਈਲਾਂ ਵਿੱਚ ਤਬਦੀਲੀਆਂ ਤੋਂ ਪਹਿਲਾਂ ਦਾਇਰਾ ਵੇਖ ਸਕੇ:

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

ਨਤੀਜੇ ਵਿੱਚ `run_translation` ਇੱਕ ਐਰੇ ਸ਼ਾਮਲ ਹੁੰਦਾ ਹੈ, ਜਿਸ ਵਿੱਚ ਵਰਜਨ-ਸਮੇਤ `events` ਪ੍ਰਗਤੀ ਇਵੈਂਟ ਹੁੰਦੇ ਹਨ। MCP ਕਲਾਇੰਟਾਂ ਨੂੰ ਅਜਿਹੇ ਖੇਤਰ ਵਰਤਣੇ ਚਾਹੀਦੇ ਹਨ ਜਿਵੇਂ
`co-op.translation.event.v1` ਜਿਵੇਂ
ਅਤੇ `type`, `stage_key`, `completed`, `total`, ਅਤੇ `current_path` ਦੀ ਬਜਾਏ
ਇਕੱਠੇ ਕੀਤੇ ਕੰਸੋਲ ਟੈਕਸਟ ਨੂੰ ਪਾਰਸ ਕਰਨ। ਉਹ ਇਵੈਂਟ ਵੀ ਲਿਖਣ ਲਈ ਪਾਸ ਕਰੋ `json_events_path` ਨੂੰ ਵੀ
ਇੱਕ NDJSON ਫ਼ਾਈਲ ਵਿੱਚ।

ਲਿਖਣ ਦੀ ਇਜਾਜ਼ਤ ਦੇਣ ਲਈ, ਕਾਲਰ ਨੂੰ ਦੋਵੇਂ ਸੈੱਟ ਕਰਨੇ ਲਾਜ਼ਮੀ ਹਨ `dry_run=false` ਅਤੇ `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` ਨੂੰ `run_translation`.

### ਦੇ ਅਨੁਕੂਲਤਾ ਉਪਨਾਮ ਵਜੋਂ ਉਪਲਬਧ ਕਰਵਾਇਆ ਗਿਆ ਹੈ

ਵਰਤੋ `run_review` ਅਜਿਹੀਆਂ ਨਿਰਧਾਰਤ ਜਾਂਚਾਂ ਲਈ ਜਿਨ੍ਹਾਂ ਨੂੰ LLM ਜਾਂ Vision ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਦੀ ਲੋੜ ਨਹੀਂ ਹੁੰਦੀ:

!!! ਨੋਟ "ਬੀਟਾ"
    MCP ਬੀਟਾ `run_review` API ਉਪਲਬਧ ਕਰਵਾਉਂਦਾ ਹੈ। ਇਹ ਸਿਰਫ਼-ਪੜ੍ਹਨ ਵਾਲੇ ਸਮੀਖਿਆ ਕਾਰਜ-ਪ੍ਰਵਾਹਾਂ ਲਈ ਸੁਰੱਖਿਅਤ ਹੈ, ਪਰ ਸਮੀਖਿਆ ਜਾਂਚਾਂ ਅਤੇ ਮੁੱਦਿਆਂ ਦੀਆਂ ਸਕੀਮਾਵਾਂ ਬਦਲ ਸਕਦੀਆਂ ਹਨ।

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

ਨਤੀਜੇ ਵਿੱਚ ਇਕੱਠਾ ਕੀਤਾ ਟੈਕਸਟ ਆਉਟਪੁੱਟ ਅਤੇ ਉਪਲਬਧ ਹੋਣ 'ਤੇ ਸੰਰਚਿਤ ਸਮੀਖਿਆ ਸਾਰ ਸ਼ਾਮਲ ਹੁੰਦਾ ਹੈ।

## ਸਰਵਰ ਨੂੰ ਹੱਥੀਂ ਚਲਾਉਣਾ

ਹੱਥੀਂ ਚਲਾਉਣਾ ਮੁੱਖ ਤੌਰ 'ਤੇ ਡੀਬੱਗਿੰਗ ਜਾਂ ਲੰਬੇ ਸਮੇਂ ਤੱਕ ਚੱਲਣ ਵਾਲੇ ਸਰਵਰਾਂ ਵਾਂਗ ਵਰਤਾਅ ਕਰਨ ਵਾਲੇ ਟ੍ਰਾਂਸਪੋਰਟਾਂ ਲਈ ਹੈ।

ਮੂਲ stdio ਸਰਵਰ ਨੂੰ ਡੀਬੱਗ ਕਰੋ:

```bash
co-op-translator-mcp
```

ਸਰੋਤ ਚੈੱਕਆਉਟ ਤੋਂ ਚਲਾਓ:

```bash
python -m co_op_translator.mcp.server
```

ਲੰਬੇ ਸਮੇਂ ਤੱਕ ਚੱਲਣ ਵਾਲਾ HTTP ਜਾਂ SSE ਸਰਵਰ ਚਲਾਓ:

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

ਲੋਕਲ ਐਡੀਟਰ ਅਤੇ ਏਜੰਟ ਇੰਟੀਗ੍ਰੇਸ਼ਨਾਂ ਲਈ, ਕਲਾਇੰਟ-ਪ੍ਰਬੰਧਿਤ `stdio` ਕਦਮ 2 ਵਾਲੀ ਕੌਂਫਿਗਰੇਸ਼ਨ ਨੂੰ ਤਰਜੀਹ ਦਿਓ।

## ਟੂਲ

| ਟੂਲ | ਮਕਸਦ | ਫ਼ਾਈਲਾਂ ਲਿਖਦਾ ਹੈ |
| --- | --- | --- |
| `translate_markdown_content` | ਇੱਕ Markdown ਸਤਰ ਦਾ ਅਨੁਵਾਦ ਕਰਦਾ ਹੈ। | ਨਹੀਂ |
| `translate_notebook_content` | ਨੋਟਬੁੱਕ JSON ਵਿੱਚ Markdown ਸੈੱਲਾਂ ਦਾ ਅਨੁਵਾਦ ਕਰਦਾ ਹੈ। | ਨਹੀਂ |
| `translate_image_content` | ਇੱਕ ਚਿੱਤਰ ਵਿੱਚ ਟੈਕਸਟ ਦਾ ਅਨੁਵਾਦ ਕਰਦਾ ਹੈ ਅਤੇ base64 ਚਿੱਤਰ ਡਾਟਾ ਵਾਪਸ ਕਰਦਾ ਹੈ। | ਵਿਕਲਪਿਕ, ਸਿਰਫ਼ ਜਦੋਂ `output_path` ਦਿੱਤਾ ਗਿਆ ਹੋਵੇ |
| `start_markdown_agent_translation` | Co-op Translator ਦੇ LLM ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਤੋਂ ਬਿਨਾਂ ਹੋਸਟ ਏਜੰਟ ਵੱਲੋਂ ਅਨੁਵਾਦ ਕਰਨ ਲਈ Markdown ਦੇ ਭਾਗ ਤਿਆਰ ਕਰਦਾ ਹੈ। | ਨਹੀਂ |
| `finish_markdown_agent_translation` | ਹੋਸਟ ਏਜੰਟ ਵੱਲੋਂ ਅਨੁਵਾਦ ਕੀਤੇ ਭਾਗਾਂ ਤੋਂ Markdown ਮੁੜ ਬਣਾਉਂਦਾ ਹੈ। | ਨਹੀਂ |
| `start_notebook_agent_translation` | ਹੋਸਟ ਏਜੰਟ ਵੱਲੋਂ ਅਨੁਵਾਦ ਕਰਨ ਲਈ ਨੋਟਬੁੱਕ ਦੇ Markdown-ਸੈੱਲ ਭਾਗ ਤਿਆਰ ਕਰਦਾ ਹੈ। | ਨਹੀਂ |
| `finish_notebook_agent_translation` | ਹੋਸਟ ਏਜੰਟ ਵੱਲੋਂ ਅਨੁਵਾਦ ਕੀਤੇ ਭਾਗਾਂ ਤੋਂ ਨੋਟਬੁੱਕ JSON ਮੁੜ ਬਣਾਉਂਦਾ ਹੈ। | ਨਹੀਂ |
| `rewrite_markdown_paths` | ਅਨੁਵਾਦ ਕੀਤੇ ਟੀਚਾ ਪਾਥ ਲਈ Markdown ਬਾਡੀ ਅਤੇ frontmatter ਪਾਥ ਮੁੜ ਲਿਖਦਾ ਹੈ। | ਨਹੀਂ |
| `rewrite_notebook_paths` | ਨੋਟਬੁੱਕ ਦੇ Markdown ਸੈੱਲਾਂ ਦੇ ਅੰਦਰਲੇ ਪਾਥ ਮੁੜ ਲਿਖਦਾ ਹੈ। | ਨਹੀਂ |
| `run_translation` | CLI ਵਾਂਗ ਪ੍ਰੋਜੈਕਟ-ਪੱਧਰੀ ਅਨੁਵਾਦ ਚਲਾਉਂਦਾ ਹੈ। | ਹਾਂ, ਜਦੋਂ `dry_run=false` ਅਤੇ `confirm_write=true` |
| `translate_project` | ਇਸ ਦਾ ਅਨੁਕੂਲਤਾ ਉਪਨਾਮ `run_translation`. | ਹਾਂ, ਜਦੋਂ `dry_run=false` ਅਤੇ `confirm_write=true` |
| `run_review` | ਨਿਰਧਾਰਤ ਸਮੀਖਿਆ ਜਾਂਚਾਂ ਚਲਾਉਂਦਾ ਹੈ। | ਨਹੀਂ |
| `get_configuration_status` | ਗੁਪਤ ਜਾਣਕਾਰੀ ਦਿਖਾਏ ਬਿਨਾਂ ਕੌਂਫਿਗਰ ਕੀਤੇ LLM ਅਤੇ Vision ਪ੍ਰਦਾਤਿਆਂ ਦੀ ਰਿਪੋਰਟ ਕਰਦਾ ਹੈ। | ਨਹੀਂ |
| `list_supported_languages` | ਸਮਰਥਿਤ ਟੀਚਾ ਭਾਸ਼ਾ ਕੋਡਾਂ ਦੀ ਸੂਚੀ ਦਿੰਦਾ ਹੈ। | ਨਹੀਂ |
| `get_api_overview` | ਉਪਲਬਧ MCP ਕਾਰਜ-ਪ੍ਰਵਾਹਾਂ ਅਤੇ ਟੂਲਾਂ ਦਾ ਵੇਰਵਾ ਦਿੰਦਾ ਹੈ। | ਨਹੀਂ |

## ਸਰੋਤ

| ਸਰੋਤ URI | ਮਕਸਦ |
| --- | --- |
| `co-op://api` | ਕਾਰਜ-ਪ੍ਰਵਾਹਾਂ ਅਤੇ ਟੂਲਾਂ ਦੀ JSON ਸੰਖੇਪ ਜਾਣਕਾਰੀ। |
| `co-op://supported-languages` | ਸਮਰਥਿਤ ਭਾਸ਼ਾ ਕੋਡਾਂ ਦੀ JSON ਸੂਚੀ। |
| `co-op://configuration` | ਗੁਪਤ ਜਾਣਕਾਰੀ ਤੋਂ ਬਿਨਾਂ ਪ੍ਰਦਾਤਿਆਂ ਦੀ ਉਪਲਬਧਤਾ ਦਾ JSON ਸਾਰ। |

## ਪ੍ਰੌੰਪਟ

| ਪ੍ਰੌੰਪਟ | ਮਕਸਦ |
| --- | --- |
| `translate_markdown_document_prompt` | ਸਮੱਗਰੀ ਦੇ ਅਨੁਵਾਦ ਅਤੇ ਵਿਕਲਪਿਕ ਪਾਥ ਮੁੜ ਲਿਖਣ ਲਈ MCP ਕਲਾਇੰਟ ਨੂੰ ਮਾਰਗਦਰਸ਼ਨ ਦਿੰਦਾ ਹੈ। |
| `agent_assisted_markdown_translation_prompt` | Co-op Translator ਦੇ LLM ਪ੍ਰਦਾਤਾ ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਤੋਂ ਬਿਨਾਂ ਹੋਸਟ-ਏਜੰਟ ਰਾਹੀਂ Markdown ਅਨੁਵਾਦ ਕਰਨ ਲਈ MCP ਕਲਾਇੰਟ ਨੂੰ ਮਾਰਗਦਰਸ਼ਨ ਦਿੰਦਾ ਹੈ। |
| `translate_repository_prompt` | ਪਹਿਲਾਂ ਡਰਾਈ-ਰਨ ਕਰਕੇ ਰਿਪੋਜ਼ਟਰੀ ਅਨੁਵਾਦ ਕਰਨ ਲਈ MCP ਕਲਾਇੰਟ ਨੂੰ ਮਾਰਗਦਰਸ਼ਨ ਦਿੰਦਾ ਹੈ। |

## ਕਾਪੀ-ਪੇਸਟ ਉਦਾਹਰਨਾਂ

Markdown ਸਮੱਗਰੀ ਦਾ ਅਨੁਵਾਦ ਕਰੋ:

```json
{
  "tool": "translate_markdown_content",
  "arguments": {
    "document": "# Hello\n\nWelcome to the course.",
    "language_code": "ko",
    "source_path": "docs/guide.md"
  }
}
```

ਅਨੁਵਾਦ ਕੀਤੇ Markdown ਲਿੰਕ ਮੁੜ ਲਿਖੋ:

```json
{
  "tool": "rewrite_markdown_paths",
  "arguments": {
    "content": "[Setup](../setup.md)\n\n![Hero](images/hero.png)",
    "source_path": "docs/guide.md",
    "target_path": "translations/ko/docs/guide.md",
    "policy": {
      "language_code": "ko",
      "root_dir": ".",
      "translations_dir": "translations",
      "translated_images_dir": "translated_images",
      "translation_types": ["markdown", "images"]
    }
  }
}
```

ਹੋਸਟ ਏਜੰਟ ਮਾਡਲ ਨਾਲ Markdown ਦਾ ਅਨੁਵਾਦ ਕਰੋ:

```json
{
  "tool": "start_markdown_agent_translation",
  "arguments": {
    "document": "# Hello\n\nUse `pip install` to get started.",
    "language_code": "ko",
    "source_path": "docs/guide.md"
  }
}
```

ਹੋਸਟ ਏਜੰਟ ਵੱਲੋਂ ਵਾਪਸ ਕੀਤੇ ਹਰ ਭਾਗ ਦਾ ਅਨੁਵਾਦ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਕੰਮ ਪੂਰਾ ਕਰਨ ਲਈ ਪੂਰਾ `job` ਆਬਜੈਕਟ ਵਰਤੋ ਜੋ ਇਸ ਵੱਲੋਂ ਵਾਪਸ ਕੀਤਾ ਗਿਆ ਹੈ `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

ਰਿਪੋਜ਼ਟਰੀ ਅਨੁਵਾਦ ਦੀ ਝਲਕ ਵੇਖੋ:

```json
{
  "tool": "run_translation",
  "arguments": {
    "language_codes": "ko",
    "root_dir": ".",
    "markdown": true,
    "dry_run": true
  }
}
```

## ਸਮੱਸਿਆ-ਨਿਵਾਰਨ

| ਸਮੱਸਿਆ | ਕੀ ਕੋਸ਼ਿਸ਼ ਕਰਨੀ ਹੈ |
| --- | --- |
| MCP ਕਲਾਇੰਟ ਨੂੰ ਇਹ ਨਹੀਂ ਮਿਲ ਰਿਹਾ `co-op-translator-mcp`. | Python ਐਗਜ਼ਿਕਿਊਟੇਬਲ ਦਾ ਪੂਰਾ ਪਾਥ ਵਰਤੋ ਅਤੇ `["-m", "co_op_translator.mcp.server"]` ਸਰੋਤ ਚੈੱਕਆਉਟ ਦੀ ਕੌਂਫਿਗਰੇਸ਼ਨ। |
| ਸਰਵਰ ਸੂਚੀ ਵਿੱਚ ਹੈ ਪਰ ਅਨੁਵਾਦ ਅਸਫਲ ਹੁੰਦਾ ਹੈ। | ਕਾਲ ਕਰੋ `get_configuration_status` ਅਤੇ ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ ਇੱਕ LLM ਪ੍ਰਦਾਤਾ ਉਪਲਬਧ ਹੈ। |
| ਤੁਸੀਂ ਪ੍ਰਦਾਤਾ ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਤੋਂ ਬਿਨਾਂ Markdown ਜਾਂ ਨੋਟਬੁੱਕ ਦਾ ਅਨੁਵਾਦ ਚਾਹੁੰਦੇ ਹੋ। | ਵਰਤੋ `start_markdown_agent_translation` / `finish_markdown_agent_translation` ਜਾਂ ਨੋਟਬੁੱਕ ਵਾਲੇ ਸਮਾਨ ਟੂਲ, ਤਾਂ ਜੋ ਹੋਸਟ ਏਜੰਟ ਭਾਗਾਂ ਦਾ ਅਨੁਵਾਦ ਕਰੇ। |
| ਚਿੱਤਰ ਅਨੁਵਾਦ ਅਸਫਲ ਹੁੰਦਾ ਹੈ। | ਚੁਣੇ ਹੋਏ ਚਿੱਤਰ ਪ੍ਰਦਾਤਾ ਦੇ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਜਾਂਚੋ ਅਤੇ ਕਾਲ ਕਰੋ `get_configuration_status`. |
| ਰਿਪੋਜ਼ਟਰੀ ਅਨੁਵਾਦ ਫ਼ਾਈਲਾਂ ਨਹੀਂ ਲਿਖਦਾ। | ਸੈੱਟ ਕਰੋ `dry_run=false` ਅਤੇ `confirm_write=true` ਸਿਰਫ਼ ਵਰਤੋਂਕਾਰ ਦੀ ਸਪਸ਼ਟ ਮਨਜ਼ੂਰੀ ਤੋਂ ਬਾਅਦ। |
| ਕਲਾਇੰਟ ਕੌਂਫਿਗਰੇਸ਼ਨ ਵਿੱਚ ਤਬਦੀਲੀਆਂ ਦਿਖਾਈ ਨਹੀਂ ਦਿੰਦੀਆਂ। | MCP ਕਲਾਇੰਟ ਨੂੰ ਮੁੜ ਚਾਲੂ ਜਾਂ ਰੀਲੋਡ ਕਰੋ। |

## ਸੁਰੱਖਿਆ ਨੋਟ

- MCP ਟੂਲ ਕਾਲਾਂ ਹੋਸਟ ਐਪਲੀਕੇਸ਼ਨ ਵੱਲੋਂ ਮਾਡਲ-ਨਿਯੰਤਰਿਤ ਹੁੰਦੀਆਂ ਹਨ, ਇਸ ਲਈ ਰਿਪੋਜ਼ਟਰੀ ਅਨੁਵਾਦ ਮੂਲ ਰੂਪ ਵਿੱਚ ਡਰਾਈ-ਰਨ ਹੁੰਦਾ ਹੈ।
- ਸੈੱਟ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਉਪਭੋਗਤਾ ਦੀ ਸਪਸ਼ਟ ਮਨਜ਼ੂਰੀ ਲਾਜ਼ਮੀ ਕਰੋ `confirm_write=true`.
- ਕੌਂਫਿਗਰੇਸ਼ਨ ਸਥਿਤੀ ਟੂਲ ਕਦੇ ਵੀ API ਕੁੰਜੀਆਂ, ਐਂਡਪੌਇੰਟਾਂ ਜਾਂ ਹੋਰ ਗੁਪਤ ਮੁੱਲਾਂ ਨੂੰ ਵਾਪਸ ਨਹੀਂ ਕਰਦਾ।
- ਚਿੱਤਰ ਅਨੁਵਾਦ ਬੇਸ64 ਚਿੱਤਰ ਡੇਟਾ ਵਾਪਸ ਕਰਦਾ ਹੈ। ਵੱਡੇ ਚਿੱਤਰਾਂ ਨਾਲ ਟੂਲ ਦੇ ਜਵਾਬ ਵੱਡੇ ਹੋ ਸਕਦੇ ਹਨ।
- ਏਜੰਟ-ਸਹਾਇਤਾ ਵਾਲੇ ਟੂਲ ਸਰੋਤ ਦੇ ਹਿੱਸੇ ਅਤੇ ਪ੍ਰੌਂਪਟ MCP ਹੋਸਟ ਨੂੰ ਭੇਜਦੇ ਹਨ। ਇਹਨਾਂ ਦੀ ਵਰਤੋਂ ਸਿਰਫ਼ ਉਸ ਸਮੱਗਰੀ ਨਾਲ ਕਰੋ ਜੋ ਵਰਤੋਂਕਾਰ ਉਸ ਹੋਸਟ ਦੇ ਏਜੰਟ ਮਾਡਲ ਨੂੰ ਭੇਜਣ ਵਿੱਚ ਸਹਿਜ ਮਹਿਸੂਸ ਕਰਦਾ ਹੋਵੇ।