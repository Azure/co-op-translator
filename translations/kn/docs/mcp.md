# MCP ಸರ್ವರ್

Co-op Translator ಏಜೆಂಟ್‌ಗಳು, ಎಡಿಟರ್‌ಗಳು ಮತ್ತು MCP-ಹೊಂದಾಣಿಕೆಯ ಕ್ಲೈಂಟ್‌ಗಳಿಗಾಗಿ Model Context Protocol ಸರ್ವರ್ ಅನ್ನು ಒಳಗೊಂಡಿದೆ.

ಡೀಫಾಲ್ಟ್ ಸ್ಥಳೀಯ ಸೆಟಪ್‌ನಲ್ಲಿ, ಬಳಕೆದಾರರು ಪ್ರತ್ಯೇಕ ಸರ್ವರ್ ಅನ್ನು ಕೈಯಾರೆ ಚಾಲನೆಯಲ್ಲಿಡುವುದಿಲ್ಲ. ಅವರು ತಮ್ಮ MCP ಕ್ಲೈಂಟ್ ಅನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡುತ್ತಾರೆ, ಮತ್ತು ಕ್ಲೈಂಟ್ ಅದನ್ನು `co-op-translator-mcp` ಸ್ವಯಂಚಾಲಿತವಾಗಿ `stdio` Co-op Translator ಪರಿಕರಗಳ ಅಗತ್ಯವಿರುವಾಗ ಪ್ರಾರಂಭಿಸುತ್ತದೆ.

CLI, Python API ಮತ್ತು MCP ಇವುಗಳಲ್ಲಿ ಯಾವುದನ್ನು ಆಯ್ಕೆಮಾಡಬೇಕೆಂದು ನಿರ್ಧರಿಸುತ್ತಿದ್ದರೆ, ಇದರಿಂದ ಪ್ರಾರಂಭಿಸಿ [ನಿಮ್ಮ ಕಾರ್ಯಪ್ರವಾಹವನ್ನು ಆರಿಸಿ](workflows.md).

ಏಜೆಂಟ್ ಅಥವಾ ಎಡಿಟರ್ Co-op Translator ಅನ್ನು ನೇರವಾಗಿ ಕರೆಯಬೇಕಾದಾಗ MCP ಬಳಸಿ:

| ಬಳಕೆದಾರರ ಗುರಿ | MCP ಪರಿಕರಗಳು |
| --- | --- |
| ಒಂದು Markdown ಡಾಕ್ಯುಮೆಂಟ್, ನೋಟ್‌ಬುಕ್ ಅಥವಾ ಚಿತ್ರವನ್ನು ಅನುವಾದಿಸಿ | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| ಹೋಸ್ಟ್ ಏಜೆಂಟ್ ಮಾದರಿಯೊಂದಿಗೆ Markdown ಅಥವಾ ನೋಟ್‌ಬುಕ್ ವಿಷಯವನ್ನು ಅನುವಾದಿಸಿ | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| ಔಟ್‌ಪುಟ್ ಮಾರ್ಗವನ್ನು ಆರಿಸಿದ ಬಳಿಕ ಅನುವಾದಿತ Markdown ಅಥವಾ ನೋಟ್‌ಬುಕ್ ಲಿಂಕ್‌ಗಳನ್ನು ಮರುಬರೆಯಿರಿ | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| CLIಯಂತೆ ಪೂರ್ಣ ರೆಪೊಸಿಟರಿಯನ್ನು ಅನುವಾದಿಸಿ | `run_translation`, `translate_project` |
| LLM ರುಜುವಾತುಗಳಿಲ್ಲದೆ ಅನುವಾದಿತ ಔಟ್‌ಪುಟ್ ಪರಿಶೀಲಿಸಿ | `run_review` |
| ಸಾಮರ್ಥ್ಯಗಳು ಮತ್ತು ಪರಿಸರದ ಸ್ಥಿತಿಯನ್ನು ಪರಿಶೀಲಿಸಿ | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

MCP ಸರ್ವರ್, ಇಲ್ಲಿ ದಾಖಲಿಸಿರುವ ಅದೇ ಸಾರ್ವಜನಿಕ Python API ಅನ್ನು ಸುತ್ತುವರಿದಿದೆ: [Python API](api.md). ಒದಗಿಸುವವರನ್ನು ಆಧರಿಸಿದ ಪರಿಕರಗಳು CLI ಮತ್ತು Python APIಯಂತೆಯೇ ಕಾನ್ಫಿಗರ್ ಮಾಡಲಾದ ಒದಗಿಸುವವರನ್ನು ಬಳಸುತ್ತವೆ. ಏಜೆಂಟ್-ಸಹಾಯಕ ಪರಿಕರಗಳು MCP ಹೋಸ್ಟ್ ಏಜೆಂಟ್ ಅನುವಾದಿಸಲು ತುಣುಕುಗಳನ್ನು ಸಿದ್ಧಪಡಿಸುತ್ತವೆ; ನಂತರ Co-op Translator ಅವುಗಳನ್ನು ಬಳಸಿ ಅಂತಿಮ Markdown ಅಥವಾ ನೋಟ್‌ಬುಕ್ ಅನ್ನು ಮರುರಚಿಸುತ್ತದೆ.

## ಹಂತ 1: Co-op Translator ಸ್ಥಾಪಿಸಿ ಮತ್ತು ಕಾನ್ಫಿಗರ್ ಮಾಡಿ

ನಿಮ್ಮ MCP ಕ್ಲೈಂಟ್ ಬಳಸುವ Python ಪರಿಸರದಲ್ಲಿ Co-op Translator ಅನ್ನು ಸ್ಥಾಪಿಸಿ:

```bash
pip install co-op-translator
```

ಈ ರೆಪೊಸಿಟರಿಯಿಂದ ಸ್ಥಳೀಯ ಅಭಿವೃದ್ಧಿಗಾಗಿ, ಪ್ಯಾಕೇಜ್ ಅನ್ನು editable mode ನಲ್ಲಿ ಸ್ಥಾಪಿಸಿ:

```bash
pip install -e .
```

ನಿಮ್ಮ MCP ಕ್ಲೈಂಟ್ ಬಳಸುವ ಅನುವಾದ ಮೋಡ್ ಆಯ್ಕೆಮಾಡಿ:

| ಮೋಡ್ | ಇದನ್ನು ಯಾವಾಗ ಬಳಸಬೇಕು | ರುಜುವಾತುಗಳು |
| --- | --- | --- |
| ಒದಗಿಸುವವರ-ಆಧಾರಿತ | Co-op Translator ಕರೆ ಮಾಡುತ್ತದೆ `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, ಅಥವಾ `run_translation`. | ಅನುವಾದಕ್ಕೆ Azure OpenAI, OpenAI ಅಥವಾ Anthropic ಅಗತ್ಯವಿದೆ. ಚಿತ್ರ ಅನುವಾದಕ್ಕೆ ಚಿತ್ರ ಒದಗಿಸುವವರೂ ಅಗತ್ಯವಿದ್ದಾರೆ. |
| ಏಜೆಂಟ್-ಸಹಾಯಕ | MCP ಹೋಸ್ಟ್ ಏಜೆಂಟ್, ಇವು ಹಿಂತಿರುಗಿಸಿದ ತುಣುಕುಗಳನ್ನು ಅನುವಾದಿಸುತ್ತದೆ: `start_markdown_agent_translation` ಅಥವಾ `start_notebook_agent_translation`. | Markdown ಅಥವಾ ನೋಟ್‌ಬುಕ್ ತುಣುಕುಗಳಿಗೆ Co-op Translator LLM ಒದಗಿಸುವವರ ರುಜುವಾತುಗಳ ಅಗತ್ಯವಿಲ್ಲ. ಚಿತ್ರ ಅನುವಾದಕ್ಕೆ ಏಜೆಂಟ್-ಸಹಾಯಕ ಮೋಡ್‌ನಲ್ಲಿ ಇನ್ನೂ ಬೆಂಬಲವಿಲ್ಲ. |

Codex ಅಥವಾ Claude Code ನಂತಹ ಏಜೆಂಟ್‌ನಲ್ಲಿ Markdown ಅಥವಾ ನೋಟ್‌ಬುಕ್ ಅನುವಾದದಿಂದ ಪ್ರಾರಂಭಿಸುತ್ತಿದ್ದರೆ, ಏಜೆಂಟ್-ಸಹಾಯಕ ಮೋಡ್ ಬಳಸಿ. Co-op Translator ಸ್ವತಃ ನಿಮ್ಮ ಕಾನ್ಫಿಗರ್ ಮಾಡಿರುವ ಒದಗಿಸುವವರನ್ನು ಕರೆಯಬೇಕೆಂದಿದ್ದರೆ, ಚಿತ್ರಗಳನ್ನು ಅನುವಾದಿಸುತ್ತಿದ್ದರೆ ಅಥವಾ CLIಯಂತೆ ರೆಪೊಸಿಟರಿ-ಮಟ್ಟದ ಅನುವಾದ ಮಾಡುತ್ತಿದ್ದರೆ, ಒದಗಿಸುವವರ-ಆಧಾರಿತ ಮೋಡ್ ಬಳಸಿ.

ಒದಗಿಸುವವರ-ಆಧಾರಿತ ಕಾರ್ಯಪ್ರವಾಹಗಳಿಗಾಗಿ ಒಂದು ಒದಗಿಸುವವರನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡಿ:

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

ಚಿತ್ರಗಳಿಗಾಗಿ ಡೀಫಾಲ್ಟ್ ಆಗಿ ಬಳಸುವುದು [Azure OpenAIಯಲ್ಲಿನ GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai). ಬದಲಾಗಿ ಪ್ರತ್ಯೇಕ OCR ಬಳಸಲು, Document Intelligence Read ಅನ್ನು ಈ ಕೆಳಗಿನಂತೆ ಕಾನ್ಫಿಗರ್ ಮಾಡಿ.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! ಸೂಚನೆ
    ಏಜೆಂಟ್-ಸಹಾಯಕ ಮೋಡ್ ಪ್ರಸ್ತುತ Markdown ಮತ್ತು ನೋಟ್‌ಬುಕ್‌ನ Markdown ಸೆಲ್‌ಗಳನ್ನು ಒಳಗೊಂಡಿದೆ. ಚಿತ್ರ ಅನುವಾದವು ಆಯ್ಕೆಮಾಡಿದ ಚಿತ್ರ ಒದಗಿಸುವವರನ್ನು ಬಳಸುವ ಒದಗಿಸುವವರ-ಆಧಾರಿತ ಚಿತ್ರ ಪೈಪ್‌ಲೈನ್‌ನಲ್ಲೇ ಮುಂದುವರಿಯುತ್ತದೆ.

## ಹಂತ 2: ನಿಮ್ಮ MCP ಕ್ಲೈಂಟ್ ಅನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡಿ

ಸಾಮಾನ್ಯ ಸ್ಥಳೀಯ `stdio` ಸೆಟಪ್‌ಗಾಗಿ, ನಿಮ್ಮ MCP ಕ್ಲೈಂಟ್ ಕಾನ್ಫಿಗರೇಶನ್‌ಗೆ Co-op Translator ಸೇರಿಸಿ. ಕ್ಲೈಂಟ್ ಪ್ರಕ್ರಿಯೆಯನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಪ್ರಾರಂಭಿಸಿ ನಿಲ್ಲಿಸುತ್ತದೆ.

ಸ್ಥಾಪಿತ ಪ್ಯಾಕೇಜ್ ಕಾನ್ಫಿಗರೇಶನ್:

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

Windows ನಲ್ಲಿ ಮೂಲ ಕೋಡ್ ಚೆಕ್‌ಔಟ್ ಕಾನ್ಫಿಗರೇಶನ್:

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

macOS ಅಥವಾ Linux ನಲ್ಲಿ ಮೂಲ ಕೋಡ್ ಚೆಕ್‌ಔಟ್ ಕಾನ್ಫಿಗರೇಶನ್:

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

MCP ಕ್ಲೈಂಟ್ ಕಾನ್ಫಿಗರೇಶನ್ ಬದಲಾಯಿಸಿದ ಬಳಿಕ, ಹೊಸ ಸರ್ವರ್ ಅನ್ನು ಪತ್ತೆಹಚ್ಚಲು ಕ್ಲೈಂಟ್ ಅನ್ನು ಮರುಪ್ರಾರಂಭಿಸಿ ಅಥವಾ ಮರುಲೋಡ್ ಮಾಡಿ.

## ಹಂತ 3: ಕ್ಲೈಂಟ್‌ನಲ್ಲಿ ಸರ್ವರ್ ಅನ್ನು ಪರಿಶೀಲಿಸಿ

ಲಭ್ಯವಿರುವ ಪರಿಕರಗಳ ಪಟ್ಟಿಯನ್ನು ನೀಡುವಂತೆ MCP ಕ್ಲೈಂಟ್‌ಗೆ ಕೇಳಿ, ಅಥವಾ ಮೊದಲು ಓದಲು ಮಾತ್ರ ಬಳಸುವ ಸಹಾಯಕಗಳಲ್ಲಿ ಒಂದನ್ನು ಕರೆ ಮಾಡಿ:

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

ಮೊದಲಿಗೆ ಪರಿಶೀಲಿಸಲು ಉಪಯುಕ್ತವಾದವುಗಳು:

| ಪರಿಕರ | ಏನನ್ನು ಪರಿಶೀಲಿಸಬೇಕು |
| --- | --- |
| `get_api_overview` | ಸರ್ವರ್ ಸಂಪರ್ಕಕ್ಕೆ ಲಭ್ಯವಿದೆ ಎಂಬುದನ್ನು ಖಚಿತಪಡಿಸಿ, ಲಭ್ಯವಿರುವ ಕಾರ್ಯಪ್ರವಾಹಗಳನ್ನು ತೋರಿಸುತ್ತದೆ. |
| `list_supported_languages` | ಪ್ಯಾಕೇಜ್ ಮಾಡಲಾದ ಭಾಷಾ ಡೇಟಾವನ್ನು ಲೋಡ್ ಮಾಡಬಹುದೇ ಎಂಬುದನ್ನು ಖಚಿತಪಡಿಸುತ್ತದೆ. |
| `get_configuration_status` | ರಹಸ್ಯ ಮೌಲ್ಯಗಳನ್ನು ಬಹಿರಂಗಪಡಿಸದೆ LLM ಮತ್ತು Vision ಒದಗಿಸುವವರ ಲಭ್ಯತೆಯನ್ನು ಖಚಿತಪಡಿಸುತ್ತದೆ. |

## ಹಂತ 4: ಕಾರ್ಯಪ್ರವಾಹವನ್ನು ಆರಿಸಿ

### ಪ್ರತ್ಯೇಕ ಫೈಲ್‌ಗಳು ಅಥವಾ ಡಾಕ್ಯುಮೆಂಟ್‌ಗಳನ್ನು ಅನುವಾದಿಸಿ

MCP ಕ್ಲೈಂಟ್‌ನಲ್ಲಿ ಈಗಾಗಲೇ ಡಾಕ್ಯುಮೆಂಟ್ ವಿಷಯ ಅಥವಾ ಚಿತ್ರದ ಮಾರ್ಗವಿದ್ದು, ಕಾನ್ಫಿಗರ್ ಮಾಡಲಾದ ಅನುವಾದ ಒದಗಿಸುವವರನ್ನು Co-op Translator ಕರೆಯಬೇಕಾದಾಗ, ಒದಗಿಸುವವರ-ಆಧಾರಿತ ವಿಷಯ ಪರಿಕರಗಳನ್ನು ಬಳಸಿ.

Markdown ಗಾಗಿ:

1. ಇದನ್ನು ಕರೆ ಮಾಡಿ `translate_markdown_content` ಇದರೊಂದಿಗೆ `document`, `language_code`, ಮತ್ತು ಐಚ್ಛಿಕವಾಗಿ `source_path`.
2. ಅನುವಾದಿತ ಫಲಿತಾಂಶವನ್ನು Co-op Translator ಔಟ್‌ಪುಟ್ ವಿನ್ಯಾಸದಲ್ಲಿ ಬರೆಯಬೇಕಿದ್ದರೆ, ಇದನ್ನು ಕರೆ ಮಾಡಿ `rewrite_markdown_paths`.
3. ಅಂತಿಮವನ್ನು ಬರೆಯಲು ಅಥವಾ ಹಿಂತಿರುಗಿಸಲು ಕ್ಲೈಂಟ್‌ಗೆ ಅವಕಾಶ ನೀಡಿ `content`.

ನೋಟ್‌ಬುಕ್‌ಗಳಿಗಾಗಿ:

1. ಇದನ್ನು ಕರೆ ಮಾಡಿ `translate_notebook_content` ನೋಟ್‌ಬುಕ್ JSON ಮತ್ತು `language_code`.
2. ಇದನ್ನು ಕರೆ ಮಾಡಿ `rewrite_notebook_paths` ಅನುವಾದಿತ ನೋಟ್‌ಬುಕ್ ಲಿಂಕ್‌ಗಳನ್ನು ಗುರಿ ಮಾರ್ಗಕ್ಕೆ ಹೊಂದಿಸಬೇಕಾದರೆ.
3. ಅಂತಿಮ ನೋಟ್‌ಬುಕ್ JSON ಅನ್ನು ಬರೆಯಿರಿ ಅಥವಾ ಹಿಂತಿರುಗಿಸಿ.

ಚಿತ್ರಗಳಿಗಾಗಿ:

1. ಇದನ್ನು ಕರೆ ಮಾಡಿ `translate_image_content` ಇದರೊಂದಿಗೆ `image_path`, `language_code`, ಮತ್ತು ಐಚ್ಛಿಕವಾಗಿ `root_dir` ಅಥವಾ `fast_mode`.
2. ಹಿಂತಿರುಗಿಸಿದುದನ್ನು ಓದಿ `data_base64` ಮತ್ತು `mime_type`.
3. ಒದಗಿಸಿದ್ದರೆ `output_path` , ಅನುವಾದಿತ ಚಿತ್ರವನ್ನೂ ಆ ಮಾರ್ಗದಲ್ಲಿ ಉಳಿಸಲಾಗುತ್ತದೆ.

ವಿಷಯ ಪರಿಕರಗಳು ಪ್ರಾಜೆಕ್ಟ್ ಪತ್ತೆ, ಮೆಟಾಡೇಟಾ ನವೀಕರಣಗಳು, ಹಕ್ಕುತ್ಯಾಗಗಳು ಅಥವಾ ಸ್ವಯಂಚಾಲಿತ ಮಾರ್ಗ ಮರುಬರವಣಿಗೆಯನ್ನು ಮಾಡುವುದಿಲ್ಲ. Co-op Translator LLM ಒದಗಿಸುವವರ ರುಜುವಾತುಗಳಿಲ್ಲದೆ Markdown ಅಥವಾ ನೋಟ್‌ಬುಕ್ ತುಣುಕುಗಳನ್ನು ಹೋಸ್ಟ್ ಏಜೆಂಟ್ ಅನುವಾದಿಸಬೇಕೆಂದಿದ್ದರೆ, ಕೆಳಗಿನ ಏಜೆಂಟ್-ಸಹಾಯಕ ಕಾರ್ಯಪ್ರವಾಹ ಬಳಸಿ.

### ಹೋಸ್ಟ್ ಏಜೆಂಟ್ ಮಾದರಿಯಿಂದ ಅನುವಾದಿಸಿ

Co-op Translator ಗಾಗಿ LLM ಒದಗಿಸುವವರನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡುವ ಬದಲು, ಕೋಡಿಂಗ್ ಸಹಾಯಕದಂತಹ MCP ಹೋಸ್ಟ್ ಏಜೆಂಟ್ ಅನುವಾದಿತ ಪಠ್ಯವನ್ನು ರಚಿಸಬೇಕೆಂದಿದ್ದರೆ ಏಜೆಂಟ್-ಸಹಾಯಕ ಪರಿಕರಗಳನ್ನು ಬಳಸಿ.

ಚಾಟ್ ಆಧಾರಿತ MCP ಕ್ಲೈಂಟ್‌ನಲ್ಲಿ, ಸಾಮಾನ್ಯವಾಗಿ ನೀವೇ ಪರಿಕರದ JSON ಬರೆಯಬೇಕಾಗಿಲ್ಲ. ಏಜೆಂಟ್‌ಗೆ ಏಜೆಂಟ್-ಸಹಾಯಕ ಕಾರ್ಯಪ್ರವಾಹ ಬಳಸಲು ಹೇಳಿ:

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

ನೋಟ್‌ಬುಕ್‌ಗಳಿಗಾಗಿ, ಇದೇ ಮಾದರಿಯನ್ನು ಬಳಸಿ:

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

ನಿಮ್ಮ MCP ಕ್ಲೈಂಟ್ ಸರ್ವರ್ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಬೆಂಬಲಿಸಿದರೆ, ಬಳಸಿ `agent_assisted_markdown_translation_prompt` ಅದೇ ಕಾರ್ಯಪ್ರವಾಹ ಸೂಚನೆಗಳನ್ನು ಕ್ಲೈಂಟ್ ಲೋಡ್ ಮಾಡಲು.

Markdown ಗಾಗಿ:

1. ಇದನ್ನು ಕರೆ ಮಾಡಿ `start_markdown_agent_translation` ಇದರೊಂದಿಗೆ `document`, `language_code`, ಮತ್ತು ಐಚ್ಛಿಕವಾಗಿ `source_path`.
2. ಹಿಂತಿರುಗಿಸಿದ ಪ್ರತಿಯೊಂದು ತುಣುಕನ್ನೂ, ಆ ತುಣುಕಿನ ಸೂಚನೆಗಳನ್ನು ಅನುಸರಿಸಿ ಹೋಸ್ಟ್ ಏಜೆಂಟ್‌ನಲ್ಲಿ ಅನುವಾದಿಸಿ `prompt`.
3. ಇದನ್ನು ಕರೆ ಮಾಡಿ `finish_markdown_agent_translation` ಮೂಲ `job` ಮತ್ತು ಅನುವಾದಿತ ತುಣುಕುಗಳನ್ನು ಬಳಸಿ `chunk_id` ಮತ್ತು `translated_text`.
4. ವಿಷಯವನ್ನು ಅನುವಾದಿತ ಗುರಿ ಮಾರ್ಗದಲ್ಲಿ ಬರೆಯಬೇಕಿದ್ದರೆ, ಇದನ್ನು ಕರೆ ಮಾಡಿ `rewrite_markdown_paths`.

ನೋಟ್‌ಬುಕ್‌ಗಳಿಗಾಗಿ:

1. ಇದನ್ನು ಕರೆ ಮಾಡಿ `start_notebook_agent_translation` ನೋಟ್‌ಬುಕ್ JSON ಮತ್ತು `language_code`.
2. ಹಿಂತಿರುಗಿಸಿದ ಪ್ರತಿಯೊಂದು ತುಣುಕನ್ನೂ ಹೋಸ್ಟ್ ಏಜೆಂಟ್‌ನಲ್ಲಿ ಅನುವಾದಿಸಿ.
3. ಇದನ್ನು ಕರೆ ಮಾಡಿ `finish_notebook_agent_translation` ಮೂಲ `job` ಮತ್ತು ಅನುವಾದಿತ ತುಣುಕುಗಳೊಂದಿಗೆ.
4. ಇದನ್ನು ಕರೆ ಮಾಡಿ `rewrite_notebook_paths` ಅನುವಾದಿತ ನೋಟ್‌ಬುಕ್ ಲಿಂಕ್‌ಗಳನ್ನು ಗುರಿ ಮಾರ್ಗಕ್ಕೆ ಹೊಂದಿಸಬೇಕಾದರೆ.

ಏಜೆಂಟ್-ಸಹಾಯಕ ಪರಿಕರಗಳು Co-op Translator ಮೂಲಕ ಕಾನ್ಫಿಗರ್ ಮಾಡಲಾದ LLM ಒದಗಿಸುವವರನ್ನು ಕರೆಯುವುದಿಲ್ಲ. ಹಿಂತಿರುಗಿಸಿದ ತುಣುಕುಗಳನ್ನು ಅನುವಾದಿಸುವ ಜವಾಬ್ದಾರಿ ಹೋಸ್ಟ್ ಏಜೆಂಟ್‌ನದು. Markdown ತುಣುಕುಗಳಾಗಿ ವಿಭಜಿಸುವುದು, ಪ್ಲೇಸ್‌ಹೋಲ್ಡರ್‌ಗಳನ್ನು ಉಳಿಸುವುದು, frontmatter ಮರುರಚಿಸುವುದು, ನೋಟ್‌ಬುಕ್ ಸೆಲ್‌ಗಳನ್ನು ಬದಲಿಸುವುದು ಮತ್ತು ಅನುವಾದದ ನಂತರ ಸಾಮಾನ್ಯೀಕರಿಸುವುದನ್ನು Co-op Translator ನಿರ್ವಹಿಸುತ್ತದೆ.

### ಪೂರ್ಣ ರೆಪೊಸಿಟರಿಯನ್ನು ಅನುವಾದಿಸಿ

ಇದನ್ನು ಬಳಸಿ `run_translation` ಬಳಕೆದಾರರು Co-op Translator ಅನ್ನು ಈ ರೀತಿಯಲ್ಲಿ ಕಾರ್ಯನಿರ್ವಹಿಸಬೇಕೆಂದಿದ್ದಾಗ `translate` CLI.

ರೆಪೊಸಿಟರಿ ಅನುವಾದವು ಡೀಫಾಲ್ಟ್ ಆಗಿ ಬಳಸುವುದು `dry_run=true` ಹೀಗಾಗಿ ಫೈಲ್‌ಗಳನ್ನು ಬದಲಾಯಿಸುವ ಮೊದಲು ಏಜೆಂಟ್ ವ್ಯಾಪ್ತಿಯನ್ನು ಪರಿಶೀಲಿಸಬಹುದು:

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

ಇದರ `run_translation` ಫಲಿತಾಂಶದಲ್ಲಿ ಒಂದು `events` ಆವೃತ್ತಿ ಗುರುತಿಸಲಾದ
`co-op.translation.event.v1` ಪ್ರಗತಿ ಈವೆಂಟ್‌ಗಳ ಅರೇ ಇರುತ್ತದೆ. MCP ಕ್ಲೈಂಟ್‌ಗಳು ಇಂತಹ ಫೀಲ್ಡ್‌ಗಳನ್ನು ಬಳಸಬೇಕು
ಉದಾಹರಣೆಗೆ `type`, `stage_key`, `completed`, `total`, ಮತ್ತು `current_path` ಬದಲಾಗಿ
ಸೆರೆಹಿಡಿದ ಕನ್ಸೋಲ್ ಪಠ್ಯವನ್ನು ಪಾರ್ಸ್ ಮಾಡುವುದು. ಈವೆಂಟ್‌ಗಳನ್ನು `json_events_path` ಇಲ್ಲಿಯೂ ಬರೆಯಲು
ಒಂದು NDJSON ಫೈಲ್‌ಗೆ.

ಬರೆಯಲು ಅನುಮತಿಸಲು, ಕರೆ ಮಾಡುವವರು ಎರಡನ್ನೂ ಹೊಂದಿಸಬೇಕು `dry_run=false` ಮತ್ತು `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` ಇದನ್ನು ಹೊಂದಾಣಿಕೆಯ ಉಪನಾಮವಾಗಿ ಒದಗಿಸಲಾಗಿದೆ `run_translation`.

### ಅನುವಾದಿತ ಔಟ್‌ಪುಟ್ ಪರಿಶೀಲಿಸಿ

ಇದನ್ನು ಬಳಸಿ `run_review` LLM ಅಥವಾ Vision ರುಜುವಾತುಗಳ ಅಗತ್ಯವಿಲ್ಲದ, ನಿರ್ಧಿಷ್ಟ ಫಲಿತಾಂಶ ನೀಡುವ ಪರಿಶೀಲನೆಗಳಿಗಾಗಿ:

!!! ಸೂಚನೆ "Beta"
    MCP ಬೀಟಾ `run_review` API ಅನ್ನು ಒದಗಿಸುತ್ತದೆ. ಓದಲು ಮಾತ್ರದ ಪರಿಶೀಲನಾ ಕಾರ್ಯಪ್ರವಾಹಗಳಿಗೆ ಇದು ಸುರಕ್ಷಿತವಾಗಿದೆ, ಆದರೆ ಪರಿಶೀಲನಾ ತಪಾಸಣೆಗಳು ಮತ್ತು ಸಮಸ್ಯೆಯ ಸ್ಕೀಮಾಗಳು ಬದಲಾಗಬಹುದು.

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

ಲಭ್ಯವಿದ್ದಾಗ, ಫಲಿತಾಂಶದಲ್ಲಿ ಸೆರೆಹಿಡಿದ ಪಠ್ಯ ಔಟ್‌ಪುಟ್ ಮತ್ತು ರಚನಾತ್ಮಕ ಪರಿಶೀಲನಾ ಸಾರಾಂಶ ಇರುತ್ತದೆ.

## ಸರ್ವರ್ ಅನ್ನು ಕೈಯಾರೆ ಚಾಲನೆ ಮಾಡುವುದು

ಕೈಯಾರೆ ಚಾಲನೆ ಮಾಡುವುದು ಮುಖ್ಯವಾಗಿ ಡೀಬಗ್ ಮಾಡಲು ಅಥವಾ ದೀರ್ಘಕಾಲ ಚಾಲನೆಯಲ್ಲಿರುವ ಸರ್ವರ್‌ಗಳಂತೆ ವರ್ತಿಸುವ ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್‌ಗಳಿಗಾಗಿ.

ಡೀಫಾಲ್ಟ್ stdio ಸರ್ವರ್ ಅನ್ನು ಡೀಬಗ್ ಮಾಡಿ:

```bash
co-op-translator-mcp
```

ಮೂಲ ಕೋಡ್ ಚೆಕ್‌ಔಟ್‌ನಿಂದ ಚಲಾಯಿಸಿ:

```bash
python -m co_op_translator.mcp.server
```

ದೀರ್ಘಕಾಲ ಚಾಲನೆಯಲ್ಲಿರುವ HTTP ಅಥವಾ SSE ಸರ್ವರ್ ಅನ್ನು ಚಲಾಯಿಸಿ:

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

ಸ್ಥಳೀಯ ಎಡಿಟರ್ ಮತ್ತು ಏಜೆಂಟ್ ಸಂಯೋಜನೆಗಳಿಗಾಗಿ, ಕ್ಲೈಂಟ್ ನಿರ್ವಹಿಸುವ `stdio` ಹಂತ 2ರ ಕಾನ್ಫಿಗರೇಶನ್‌ಗೆ ಆದ್ಯತೆ ನೀಡಿ.

## ಪರಿಕರಗಳು

| ಪರಿಕರ | ಉದ್ದೇಶ | ಫೈಲ್‌ಗಳನ್ನು ಬರೆಯುತ್ತದೆಯೇ |
| --- | --- | --- |
| `translate_markdown_content` | Markdown ಸ್ಟ್ರಿಂಗ್ ಅನ್ನು ಅನುವಾದಿಸಿ. | ಇಲ್ಲ |
| `translate_notebook_content` | ನೋಟ್‌ಬುಕ್ JSONನಲ್ಲಿನ Markdown ಸೆಲ್‌ಗಳನ್ನು ಅನುವಾದಿಸಿ. | ಇಲ್ಲ |
| `translate_image_content` | ಒಂದು ಚಿತ್ರದಲ್ಲಿನ ಪಠ್ಯವನ್ನು ಅನುವಾದಿಸಿ, base64 ಚಿತ್ರ ಡೇಟಾವನ್ನು ಹಿಂತಿರುಗಿಸಿ. | ಐಚ್ಛಿಕ, `output_path` ಒದಗಿಸಿದಾಗ ಮಾತ್ರ |
| `start_markdown_agent_translation` | Co-op Translator LLM ರುಜುವಾತುಗಳಿಲ್ಲದೆ ಹೋಸ್ಟ್ ಏಜೆಂಟ್ ಅನುವಾದಿಸಲು Markdown ತುಣುಕುಗಳನ್ನು ಸಿದ್ಧಪಡಿಸಿ. | ಇಲ್ಲ |
| `finish_markdown_agent_translation` | ಹೋಸ್ಟ್ ಏಜೆಂಟ್ ಅನುವಾದಿಸಿದ ತುಣುಕುಗಳಿಂದ Markdown ಅನ್ನು ಮರುರಚಿಸಿ. | ಇಲ್ಲ |
| `start_notebook_agent_translation` | ಹೋಸ್ಟ್ ಏಜೆಂಟ್ ಅನುವಾದಿಸಲು ನೋಟ್‌ಬುಕ್ Markdown-ಸೆಲ್ ತುಣುಕುಗಳನ್ನು ಸಿದ್ಧಪಡಿಸಿ. | ಇಲ್ಲ |
| `finish_notebook_agent_translation` | ಹೋಸ್ಟ್ ಏಜೆಂಟ್ ಅನುವಾದಿಸಿದ ತುಣುಕುಗಳಿಂದ ನೋಟ್‌ಬುಕ್ JSON ಅನ್ನು ಮರುರಚಿಸಿ. | ಇಲ್ಲ |
| `rewrite_markdown_paths` | ಅನುವಾದಿತ ಗುರಿಗಾಗಿ Markdown ಮುಖ್ಯಭಾಗ ಮತ್ತು frontmatter ಮಾರ್ಗಗಳನ್ನು ಮರುಬರೆಯಿರಿ. | ಇಲ್ಲ |
| `rewrite_notebook_paths` | ನೋಟ್‌ಬುಕ್ Markdown ಸೆಲ್‌ಗಳೊಳಗಿನ ಮಾರ್ಗಗಳನ್ನು ಮರುಬರೆಯಿರಿ. | ಇಲ್ಲ |
| `run_translation` | CLIಯಂತೆ ಪ್ರಾಜೆಕ್ಟ್-ಮಟ್ಟದ ಅನುವಾದವನ್ನು ನಡೆಸಿ. | ಹೌದು, `dry_run=false` ಮತ್ತು `confirm_write=true` |
| `translate_project` | ಇದರ ಹೊಂದಾಣಿಕೆಯ ಉಪನಾಮ `run_translation`. | ಹೌದು, `dry_run=false` ಮತ್ತು `confirm_write=true` |
| `run_review` | ನಿರ್ಧಿಷ್ಟ ಫಲಿತಾಂಶ ನೀಡುವ ಪರಿಶೀಲನೆಗಳನ್ನು ನಡೆಸಿ. | ಇಲ್ಲ |
| `get_configuration_status` | ರಹಸ್ಯಗಳನ್ನು ಬಹಿರಂಗಪಡಿಸದೆ ಕಾನ್ಫಿಗರ್ ಮಾಡಲಾದ LLM ಮತ್ತು Vision ಒದಗಿಸುವವರನ್ನು ವರದಿ ಮಾಡಿ. | ಇಲ್ಲ |
| `list_supported_languages` | ಬೆಂಬಲಿತ ಗುರಿ ಭಾಷಾ ಕೋಡ್‌ಗಳ ಪಟ್ಟಿಯನ್ನು ನೀಡಿ. | ಇಲ್ಲ |
| `get_api_overview` | ಲಭ್ಯವಿರುವ MCP ಕಾರ್ಯಪ್ರವಾಹಗಳು ಮತ್ತು ಪರಿಕರಗಳನ್ನು ವಿವರಿಸಿ. | ಇಲ್ಲ |

## ಸಂಪನ್ಮೂಲಗಳು

| ಸಂಪನ್ಮೂಲ URI | ಉದ್ದೇಶ |
| --- | --- |
| `co-op://api` | ಕಾರ್ಯಪ್ರವಾಹಗಳು ಮತ್ತು ಪರಿಕರಗಳ JSON ಅವಲೋಕನ. |
| `co-op://supported-languages` | ಬೆಂಬಲಿತ ಭಾಷಾ ಕೋಡ್‌ಗಳ JSON ಪಟ್ಟಿ. |
| `co-op://configuration` | ರಹಸ್ಯಗಳಿಲ್ಲದ ಒದಗಿಸುವವರ ಲಭ್ಯತೆಯ JSON ಸಾರಾಂಶ. |

## ಪ್ರಾಂಪ್ಟ್‌ಗಳು

| ಪ್ರಾಂಪ್ಟ್ | ಉದ್ದೇಶ |
| --- | --- |
| `translate_markdown_document_prompt` | ವಿಷಯ ಅನುವಾದ ಮತ್ತು ಐಚ್ಛಿಕ ಮಾರ್ಗ ಮರುಬರವಣಿಗೆಯ ಮೂಲಕ MCP ಕ್ಲೈಂಟ್‌ಗೆ ಮಾರ್ಗದರ್ಶನ ನೀಡಿ. |
| `agent_assisted_markdown_translation_prompt` | Co-op Translator LLM ಒದಗಿಸುವವರ ರುಜುವಾತುಗಳಿಲ್ಲದೆ ಹೋಸ್ಟ್ ಏಜೆಂಟ್ ಮೂಲಕ Markdown ಅನುವಾದಿಸಲು MCP ಕ್ಲೈಂಟ್‌ಗೆ ಮಾರ್ಗದರ್ಶನ ನೀಡಿ. |
| `translate_repository_prompt` | ಮೊದಲು ಡ್ರೈ-ರನ್ ಮಾಡುವ ರೆಪೊಸಿಟರಿ ಅನುವಾದದ ಮೂಲಕ MCP ಕ್ಲೈಂಟ್‌ಗೆ ಮಾರ್ಗದರ್ಶನ ನೀಡಿ. |

## ನಕಲಿಸಿ ಅಂಟಿಸುವ ಉದಾಹರಣೆಗಳು

Markdown ವಿಷಯವನ್ನು ಅನುವಾದಿಸಿ:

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

ಅನುವಾದಿತ Markdown ಲಿಂಕ್‌ಗಳನ್ನು ಮರುಬರೆಯಿರಿ:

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

ಹೋಸ್ಟ್ ಏಜೆಂಟ್ ಮಾದರಿಯೊಂದಿಗೆ Markdown ಅನ್ನು ಅನುವಾದಿಸಿ:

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

ಹೋಸ್ಟ್ ಏಜೆಂಟ್ ಹಿಂತಿರುಗಿಸಿದ ಪ್ರತಿಯೊಂದು ತುಣುಕನ್ನೂ ಅನುವಾದಿಸಿದ ಬಳಿಕ, ಪೂರ್ಣ `job` ವಸ್ತುವನ್ನು ಬಳಸಿ ಕೆಲಸವನ್ನು ಪೂರ್ಣಗೊಳಿಸಿ; ಇದನ್ನು ಹಿಂತಿರುಗಿಸಿದ್ದು `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

ರೆಪೊಸಿಟರಿ ಅನುವಾದದ ಪೂರ್ವವೀಕ್ಷಣೆ:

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

## ದೋಷನಿವಾರಣೆ

| ಸಮಸ್ಯೆ | ಏನು ಪ್ರಯತ್ನಿಸಬೇಕು |
| --- | --- |
| MCP ಕ್ಲೈಂಟ್‌ಗೆ ಇದನ್ನು ಕಂಡುಹಿಡಿಯಲಾಗುತ್ತಿಲ್ಲ `co-op-translator-mcp`. | Python ಕಾರ್ಯಗತಗೊಳಿಸಬಹುದಾದ ಫೈಲ್‌ನ ಸಂಪೂರ್ಣ ಮಾರ್ಗ ಮತ್ತು `["-m", "co_op_translator.mcp.server"]` ಮೂಲ ಕೋಡ್ ಚೆಕ್‌ಔಟ್ ಕಾನ್ಫಿಗರೇಶನ್ ಬಳಸಿ. |
| ಸರ್ವರ್ ಪಟ್ಟಿ ಮಾಡಲಾಗಿದೆ, ಆದರೆ ಅನುವಾದ ವಿಫಲವಾಗುತ್ತಿದೆ. | ಇದನ್ನು ಕರೆ ಮಾಡಿ `get_configuration_status` ಮತ್ತು LLM ಒದಗಿಸುವವರು ಲಭ್ಯವಿದ್ದಾರೆ ಎಂದು ಖಚಿತಪಡಿಸಿ. |
| ಒದಗಿಸುವವರ ರುಜುವಾತುಗಳಿಲ್ಲದೆ Markdown ಅಥವಾ ನೋಟ್‌ಬುಕ್ ಅನುವಾದ ಬೇಕಾಗಿದೆ. | ಇದನ್ನು ಬಳಸಿ `start_markdown_agent_translation` / `finish_markdown_agent_translation` ಅಥವಾ ನೋಟ್‌ಬುಕ್‌ಗೆ ಸಂಬಂಧಿಸಿದ ಸಮಾನ ಆಯ್ಕೆಗಳನ್ನು ಬಳಸಿ, ಇದರಿಂದ ಹೋಸ್ಟ್ ಏಜೆಂಟ್ ತುಣುಕುಗಳನ್ನು ಅನುವಾದಿಸುತ್ತದೆ. |
| ಚಿತ್ರ ಅನುವಾದ ವಿಫಲವಾಗುತ್ತಿದೆ. | ಆಯ್ಕೆಮಾಡಿದ ಚಿತ್ರ ಒದಗಿಸುವವರ ರುಜುವಾತುಗಳನ್ನು ಪರಿಶೀಲಿಸಿ ಮತ್ತು ಇದನ್ನು ಕರೆ ಮಾಡಿ `get_configuration_status`. |
| ರೆಪೊಸಿಟರಿ ಅನುವಾದವು ಫೈಲ್‌ಗಳನ್ನು ಬರೆಯುತ್ತಿಲ್ಲ. | ಇದನ್ನು ಹೊಂದಿಸಿ `dry_run=false` ಮತ್ತು `confirm_write=true` ಬಳಕೆದಾರರ ಸ್ಪಷ್ಟ ಅನುಮೋದನೆಯ ನಂತರ ಮಾತ್ರ. |
| ಕ್ಲೈಂಟ್ ಕಾನ್ಫಿಗರೇಶನ್‌ನ ಬದಲಾವಣೆಗಳು ಕಾಣಿಸುತ್ತಿಲ್ಲ. | MCP ಕ್ಲೈಂಟ್ ಅನ್ನು ಮರುಪ್ರಾರಂಭಿಸಿ ಅಥವಾ ಮರುಲೋಡ್ ಮಾಡಿ. |

## ಸುರಕ್ಷತಾ ಟಿಪ್ಪಣಿಗಳು

- MCP ಪರಿಕರ ಕರೆಗಳನ್ನು ಹೋಸ್ಟ್ ಅಪ್ಲಿಕೇಶನ್‌ನ ಮಾದರಿಯು ನಿಯಂತ್ರಿಸುತ್ತದೆ; ಆದ್ದರಿಂದ ರೆಪೊಸಿಟರಿ ಅನುವಾದವು ಡೀಫಾಲ್ಟ್ ಆಗಿ ಡ್ರೈ-ರನ್ ಆಗಿರುತ್ತದೆ.
- ಸಂಪೂರ್ಣ ರೆಪೊಸಿಟರಿಯನ್ನು ಅನುವಾದಿಸುವುದರಿಂದ ಅನೇಕ ಫೈಲ್‌ಗಳನ್ನು ರಚಿಸಬಹುದು, ನವೀಕರಿಸಬಹುದು ಅಥವಾ ತೆಗೆದುಹಾಕಬಹುದು. ಇದನ್ನು ಹೊಂದಿಸುವ ಮೊದಲು ಬಳಕೆದಾರರ ಸ್ಪಷ್ಟ ಅನುಮೋದನೆ ಪಡೆಯಿರಿ `confirm_write=true`.
- ಕಾನ್ಫಿಗರೇಶನ್ ಸ್ಥಿತಿ ಉಪಕರಣವು API ಕೀಗಳು, ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಳು ಅಥವಾ ಇತರ ರಹಸ್ಯ ಮೌಲ್ಯಗಳನ್ನು ಎಂದಿಗೂ ಹಿಂತಿರುಗಿಸುವುದಿಲ್ಲ.
- ಚಿತ್ರ ಅನುವಾದವು base64 ಚಿತ್ರ ಡೇಟಾವನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ. ದೊಡ್ಡ ಚಿತ್ರಗಳು ದೊಡ್ಡ ಉಪಕರಣ ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ಉಂಟುಮಾಡಬಹುದು.
- ಏಜೆಂಟ್-ಸಹಾಯಿತ ಉಪಕರಣಗಳು ಮೂಲ ಭಾಗಗಳು ಮತ್ತು ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು MCP ಹೋಸ್ಟ್‌ಗೆ ಕಳುಹಿಸುತ್ತವೆ. ಆ ಹೋಸ್ಟ್‌ನ ಏಜೆಂಟ್ ಮಾದರಿಗೆ ಕಳುಹಿಸಲು ಬಳಕೆದಾರರು ಒಪ್ಪುವ ವಿಷಯದೊಂದಿಗೆ ಮಾತ್ರ ಅವುಗಳನ್ನು ಬಳಸಿ.