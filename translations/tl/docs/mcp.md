# Server ng MCP

May Model Context Protocol server ang Co-op Translator para sa mga agent, editor, at kliyenteng tugma sa MCP.

Para sa default na lokal na setup, hindi kailangang patuloy na paandarin nang mano-mano ng mga user ang hiwalay na server. Kino-configure nila ang kanilang MCP client, at sinisimulan ng client ang `co-op-translator-mcp` nang kusa sa pamamagitan ng `stdio` kapag kailangan nito ang mga tool ng Co-op Translator.

Kung pinag-iisipan mo kung CLI, Python API, o MCP ang gagamitin, magsimula sa [Piliin ang Workflow Mo](workflows.md).

Gamitin ang MCP kapag dapat direktang tumawag ang isang agent o editor sa Co-op Translator:

| Layunin ng user | Mga tool ng MCP |
| --- | --- |
| Magsalin ng isang Markdown na dokumento, notebook, o larawan | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| Magsalin ng Markdown o nilalaman ng notebook gamit ang modelong agent ng host | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Muling isulat ang mga link sa isinaling Markdown o notebook matapos piliin ang output path | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Magsalin ng buong repository gaya ng CLI | `run_translation`, `translate_project` |
| Suriin ang isinaling output nang walang mga kredensyal ng LLM | `run_review` |
| Siyasatin ang mga kakayahan at katayuan ng environment | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

Ibinabalot ng MCP server ang parehong pampublikong Python API na dokumentado sa [Python API](api.md). Gumagamit ang mga tool na nakadepende sa provider ng parehong mga provider na na-configure para sa CLI at Python API. Inihahanda ng mga tool na tinutulungan ng agent ang mga chunk para isalin ng host agent ng MCP, pagkatapos ay ginagamit ang Co-op Translator upang buuin muli ang pinal na Markdown o notebook.

## Hakbang 1: I-install at I-configure ang Co-op Translator

I-install ang Co-op Translator sa Python environment na gagamitin ng MCP client mo:

```bash
pip install co-op-translator
```

Para sa lokal na development mula sa repository na ito, i-install ang package sa editable mode:

```bash
pip install -e .
```

Piliin ang translation mode na gagamitin ng MCP client mo:

| Mode | Gamitin ito para sa | Mga kredensyal |
| --- | --- | --- |
| Nakadepende sa provider | Tumatawag ang Co-op Translator `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, o `run_translation`. | Nangangailangan ang pagsasalin ng Azure OpenAI, OpenAI, o Anthropic. Nangangailangan din ng image provider ang pagsasalin ng larawan. |
| Tinulungan ng agent | Isinasalin ng host agent ng MCP ang mga chunk na ibinalik ng `start_markdown_agent_translation` o `start_notebook_agent_translation`. | Hindi kailangan ang mga kredensyal para sa LLM provider ng Co-op Translator para sa mga chunk ng Markdown o notebook. Hindi pa sinasaklaw ng mode na tinutulungan ng agent ang pagsasalin ng larawan. |

Kung magsisimula ka sa pagsasalin ng Markdown o notebook sa loob ng agent gaya ng Codex o Claude Code, magsimula sa mode na tinutulungan ng agent. Gamitin ang mode na nakadepende sa provider kapag gusto mong Co-op Translator mismo ang tumawag sa mga na-configure mong provider, kapag nagsasalin ka ng mga larawan, o kapag nagsasalin ka sa antas ng repository gaya ng CLI.

I-configure ang isang provider para sa mga workflow na nakadepende sa provider:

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

Ang default para sa mga larawan ay [GPT-6.1 Terra sa Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Para gumamit ng hiwalay na OCR, i-configure ang Document Intelligence Read gaya ng sumusunod.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! tala
    Kasalukuyang sinasaklaw ng mode na tinutulungan ng agent ang Markdown at mga Markdown cell ng notebook. Ginagamit pa rin ng pagsasalin ng larawan ang pipeline ng larawan na nakadepende sa provider, gamit ang napiling image provider.

## Hakbang 2: I-configure ang MCP Client Mo

Para sa karaniwang lokal na `stdio` setup, idagdag ang Co-op Translator sa configuration ng MCP client mo. Awtomatikong sisimulan at ihihinto ng client ang proseso.

Configuration ng naka-install na package:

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

Configuration ng source checkout sa Windows:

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

Configuration ng source checkout sa macOS o Linux:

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

Pagkatapos baguhin ang configuration ng MCP client, i-restart o i-reload ang client para matukoy nito ang bagong server.

## Hakbang 3: I-verify ang Server sa Client

Hilingin sa MCP client na ilista ang mga available na tool, o tawagin muna ang isa sa mga helper na read-only:

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

Mga kapaki-pakinabang na unang pagsusuri:

| Tool | Ano ang susuriin |
| --- | --- |
| `get_api_overview` | Kinukumpirma nitong naaabot ang server at ipinapakita ang mga available na workflow. |
| `list_supported_languages` | Kinukumpirma nitong mai-load ang naka-package na data ng wika. |
| `get_configuration_status` | Kinukumpirma nitong available ang mga LLM at Vision provider nang hindi inilalantad ang mga lihim na value. |

## Hakbang 4: Pumili ng Workflow

### Magsalin ng mga Indibidwal na File o Dokumento

Gamitin ang mga tool para sa nilalamang nakadepende sa provider kapag hawak na ng MCP client ang nilalaman ng dokumento o path ng larawan at dapat tawagin ng Co-op Translator ang mga na-configure na translation provider.

Para sa Markdown:

1. Tawagin ang `translate_markdown_content` kasama ang `document`, `language_code`, at opsyonal na `source_path`.
2. Kung isusulat ang isinaling resulta sa output layout ng Co-op Translator, tawagin ang `rewrite_markdown_paths`.
3. Hayaang isulat o ibalik ng client ang pinal na `content`.

Para sa mga notebook:

1. Tawagin ang `translate_notebook_content` kasama ang notebook JSON at `language_code`.
2. Tawagin ang `rewrite_notebook_paths` kung kailangang iangkop ang mga link sa isinaling notebook sa target path.
3. Isulat o ibalik ang pinal na notebook JSON.

Para sa mga larawan:

1. Tawagin ang `translate_image_content` kasama ang `image_path`, `language_code`, at opsyonal na `root_dir` o `fast_mode`.
2. Basahin ang ibinalik na `data_base64` at `mime_type`.
3. Kung `output_path` ibinigay, ise-save din ang isinaling larawan sa path na iyon.

Hindi nagsasagawa ang mga tool para sa nilalaman ng pagtuklas ng proyekto, pag-update ng metadata, mga disclaimer, o awtomatikong muling pagsulat ng path. Kung gusto mong isalin ng host agent ang mga chunk ng Markdown o notebook nang walang mga kredensyal para sa LLM provider ng Co-op Translator, gamitin ang workflow na tinutulungan ng agent sa ibaba.

### Magsalin Gamit ang Modelo ng Host Agent

Gamitin ang mga tool na tinutulungan ng agent kapag gusto mong ang host agent ng MCP, gaya ng coding assistant, ang gumawa ng isinaling teksto sa halip na mag-configure ng LLM provider para sa Co-op Translator.

Sa MCP client na nakabatay sa chat, karaniwan ay hindi mo kailangang ikaw mismo ang magsulat ng tool JSON. Hilingin sa agent na gamitin ang workflow na tinutulungan ng agent:

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

Para sa mga notebook, gamitin ang parehong pattern:

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

Kung sinusuportahan ng MCP client mo ang mga server prompt, gamitin ang `agent_assisted_markdown_translation_prompt` para mai-load ng client ang parehong mga tagubilin sa workflow.

Para sa Markdown:

1. Tawagin ang `start_markdown_agent_translation` kasama ang `document`, `language_code`, at opsyonal na `source_path`.
2. Isalin ang bawat ibinalik na chunk sa host agent ayon sa mga tagubilin ng chunk `prompt`.
3. Tawagin ang `finish_markdown_agent_translation` gamit ang orihinal na `job` at mga isinaling chunk sa pamamagitan ng `chunk_id` at `translated_text`.
4. Kung isusulat ang nilalaman sa isinaling target path, tawagin ang `rewrite_markdown_paths`.

Para sa mga notebook:

1. Tawagin ang `start_notebook_agent_translation` kasama ang notebook JSON at `language_code`.
2. Isalin ang bawat ibinalik na chunk sa host agent.
3. Tawagin ang `finish_notebook_agent_translation` gamit ang orihinal na `job` at mga isinaling chunk.
4. Tawagin ang `rewrite_notebook_paths` kung kailangang iangkop sa target path ang mga link sa isinaling notebook.

Hindi tinatawag ng mga tool na tinutulungan ng agent ang na-configure na LLM provider mula sa Co-op Translator. Ang host agent ang may pananagutan sa pagsasalin ng mga ibinalik na chunk. Pinangangasiwaan ng Co-op Translator ang paghahati ng Markdown sa mga chunk, pagpapanatili ng mga placeholder, muling pagbuo ng frontmatter, pagpapalit ng mga cell ng notebook, at normalisasyon pagkatapos ng pagsasalin.

### Magsalin ng Buong Repository

Gamitin ang `run_translation` kapag gusto ng user na gumana ang Co-op Translator gaya ng `translate` CLI.

Bilang default, ang pagsasalin ng repository ay `dry_run=true` upang masuri muna ng agent ang saklaw bago baguhin ang mga file:

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

Kasama sa resulta ng `run_translation` ang isang array na `events` may mga event ng pag-usad na may bersyon. Dapat gamitin ng mga MCP client ang mga field gaya ng
`co-op.translation.event.v1` at
sa halip na `type`, `stage_key`, `completed`, `total`, at `current_path` sa halip na
basahin mula sa nakuhang teksto sa console. Ipasa ang `json_events_path` para maisulat din ang mga event na iyon
sa isang NDJSON file.

Para pahintulutan ang pagsusulat, kailangang itakda ng tumatawag ang parehong `dry_run=false` at `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` Inilalantad ang bilang compatibility alias para sa `run_translation`.

### Suriin ang Isinaling Output

Gamitin ang `run_review` para sa mga deterministikong pagsusuring hindi nangangailangan ng mga kredensyal para sa LLM o Vision:

!!! tala "Beta"
    Inilalantad ng MCP ang beta na `run_review` API. Ligtas ito para sa mga workflow na read-only na pagsusuri, ngunit maaaring magbago ang mga pagsusuri at schema ng isyu.

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

Kasama sa resulta ang nakuhang text output at isang nakaayos na buod ng pagsusuri kapag mayroon nito.

## Manu-manong Pagpapatakbo ng Server

Pangunahing para sa pag-debug o mga transport na kumikilos gaya ng mga server na matagal na tumatakbo ang manu-manong pagpapatakbo.

I-debug ang default na stdio server:

```bash
co-op-translator-mcp
```

Patakbuhin mula sa source checkout:

```bash
python -m co_op_translator.mcp.server
```

Patakbuhin ang HTTP o SSE server na matagal na tumatakbo:

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

Para sa mga lokal na pagsasama sa editor at agent, mas mainam ang configuration na pinamamahalaan ng client na `stdio` nasa Hakbang 2.

## Mga Tool

| Tool | Layunin | Nagsusulat ng mga file |
| --- | --- | --- |
| `translate_markdown_content` | Magsalin ng string na Markdown. | Hindi |
| `translate_notebook_content` | Magsalin ng mga Markdown cell sa notebook JSON. | Hindi |
| `translate_image_content` | Magsalin ng teksto sa isang larawan at ibalik ang data ng larawan na base64. | Opsyonal, kapag lamang `output_path` ang ibinigay |
| `start_markdown_agent_translation` | Ihanda ang mga chunk ng Markdown para isalin ng host agent nang walang mga kredensyal para sa LLM ng Co-op Translator. | Hindi |
| `finish_markdown_agent_translation` | Muling buuin ang Markdown mula sa mga chunk na isinalin ng host agent. | Hindi |
| `start_notebook_agent_translation` | Ihanda ang mga chunk ng Markdown cell ng notebook para isalin ng host agent. | Hindi |
| `finish_notebook_agent_translation` | Muling buuin ang notebook JSON mula sa mga chunk na isinalin ng host agent. | Hindi |
| `rewrite_markdown_paths` | Muling isulat ang mga path sa katawan ng Markdown at frontmatter para sa isinaling target. | Hindi |
| `rewrite_notebook_paths` | Muling isulat ang mga path sa loob ng mga Markdown cell ng notebook. | Hindi |
| `run_translation` | Patakbuhin ang pagsasalin sa antas ng proyekto gaya ng CLI. | Oo, kapag `dry_run=false` at `confirm_write=true` |
| `translate_project` | Compatibility alias para sa `run_translation`. | Oo, kapag `dry_run=false` at `confirm_write=true` |
| `run_review` | Patakbuhin ang mga deterministikong pagsusuri. | Hindi |
| `get_configuration_status` | Iulat ang mga na-configure na LLM at Vision provider nang hindi inilalantad ang mga lihim. | Hindi |
| `list_supported_languages` | Ilista ang mga sinusuportahang code ng target na wika. | Hindi |
| `get_api_overview` | Ilarawan ang mga available na workflow at tool ng MCP. | Hindi |

## Mga Resource

| URI ng resource | Layunin |
| --- | --- |
| `co-op://api` | JSON na pangkalahatang-ideya ng mga workflow at tool. |
| `co-op://supported-languages` | JSON na listahan ng mga sinusuportahang code ng wika. |
| `co-op://configuration` | JSON na buod ng availability ng provider na walang inilalantad na lihim. |

## Mga Prompt

| Prompt | Layunin |
| --- | --- |
| `translate_markdown_document_prompt` | Gabayan ang MCP client sa pagsasalin ng nilalaman at opsyonal na muling pagsulat ng mga path. |
| `agent_assisted_markdown_translation_prompt` | Gabayan ang MCP client sa pagsasalin ng Markdown ng host agent nang walang mga kredensyal para sa LLM provider ng Co-op Translator. |
| `translate_repository_prompt` | Gabayan ang MCP client sa pagsasalin ng repository na inuuna ang dry run. |

## Mga Halimbawang Maaaring Kopyahin at Idikit

Magsalin ng nilalamang Markdown:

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

Muling isulat ang mga link sa isinaling Markdown:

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

Magsalin ng Markdown gamit ang modelo ng host agent:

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

Pagkatapos isalin ng host agent ang bawat ibinalik na chunk, tapusin ang gawain gamit ang kumpletong `job` object na ibinalik ng `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

Silipin ang pagsasalin ng repository:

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

## Pag-troubleshoot

| Problema | Subukang gawin ito |
| --- | --- |
| Hindi mahanap ng MCP client ang `co-op-translator-mcp`. | Gamitin ang ganap na path ng Python executable at ang `["-m", "co_op_translator.mcp.server"]` configuration ng source checkout. |
| Nakalista ang server pero pumapalya ang pagsasalin. | Tawagin ang `get_configuration_status` at tiyaking may available na LLM provider. |
| Gusto mong magsalin ng Markdown o notebook nang walang mga kredensyal ng provider. | Gamitin ang `start_markdown_agent_translation` / `finish_markdown_agent_translation` o ang mga katumbas nito para sa notebook upang maisalin ng host agent ang mga chunk. |
| Pumapalya ang pagsasalin ng larawan. | Suriin ang mga kredensyal ng napiling image provider at tawagin ang `get_configuration_status`. |
| Hindi nagsusulat ng mga file ang pagsasalin ng repository. | Itakda ang `dry_run=false` at `confirm_write=true` pagkatapos lamang ng tahasang pag-apruba ng user. |
| Hindi lumalabas ang mga pagbabago sa configuration ng client. | I-restart o i-reload ang MCP client. |

## Mga Tala sa Kaligtasan

- Kontrolado ng modelo ng host application ang mga tawag sa tool ng MCP, kaya naka-dry-run bilang default ang pagsasalin ng repository.
- Maaaring gumawa, mag-update, o mag-alis ng maraming file ang pagsasalin sa buong repository. Kailangan ng tahasang pag-apruba ng user bago itakda ang `confirm_write=true`.
- Hindi kailanman nagbabalik ang tool ng status ng configuration ng mga API key, endpoint, o iba pang lihim na value.
- Nagbabalik ang pagsasalin ng larawan ng data ng larawan na naka-base64. Maaaring magresulta sa malalaking tugon ng tool ang malalaking larawan.
- Ipinapadala ng mga tool na tinutulungan ng agent ang mga source chunk at prompt sa MCP host. Gamitin lang ang mga ito sa content na komportable ang user na ipadala sa modelo ng agent ng host na iyon.