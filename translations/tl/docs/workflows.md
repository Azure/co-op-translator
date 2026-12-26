# Piliin ang Iyong Daloy ng Trabaho

Maaaring gamitin ang Co-op Translator sa tatlong paraan: CLI, Python API, at MCP server. Magkakapareho ang mga kakayahan nila sa pagsasalin, ngunit ang bawat isa ay angkop sa magkakaibang daloy ng trabaho.

Gamitin ang pahinang ito kapag nagpapasya ka kung saan magsisimula.

**Kung mano-mano mong ine-edit ang mga pagsasalin:** muling isinasalin nang buo ng mga default na workflow ng CLI at Actions ang mga binagong source file, kaya maaaring mapalitan ang mga salitang pinili mo sa mga file na iyon. Suriin ang diff bago tanggapin ang update. Para mapanatili sa antas ng Markdown block ang mga tinanggap mong pagbabago, gamitin ang opsyonal na [provider ng estado ng pagsasalin ng Python API](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Mabilisang Pagpapasya

| Kung gusto mong... | Gamitin ang | Magsimula rito |
| --- | --- | --- |
| Magsalin o magsuri ng repository mula sa terminal | CLI | [Sanggunian ng CLI](cli.md) |
| Magdagdag ng pagsasalin sa isang Python script, serbisyo, notebook, o CI job | Python API | [Python API](api.md) |
| Magpasalin o magpa-synchronize ng dokumentasyon ng repository sa isang AI agent | Kasanayan ng agent | [Workflow ng AI agent](agents.md) |
| Tumawag ng mga tool sa pagsasalin mula sa isang editor o kliyenteng tugma sa MCP | MCP Server | [MCP Server](mcp.md) |
| Magsalin ng iisang Markdown na dokumento, notebook, o larawan na na-load na ng iyong app | Python API o MCP Server | [Python API](api.md) o [MCP Server](mcp.md) |
| Magsalin ng buong repository gamit ang mga karaniwang output folder at metadata | CLI o `run_translation` | [Sanggunian ng CLI](cli.md) o [Python API](api.md) |

## Gamitin ang CLI kapag

Piliin ang CLI kapag tao o CI job ang nagpapatakbo ng pagsasalin ng repository mula sa shell.

Ang CLI ang pinakadirektang paraan kapag gusto mong tuklasin ng Co-op Translator ang mga file ng proyekto, gumawa ng mga isinaling output, panatilihin ang layout ng proyekto, mag-update ng metadata, at magpatakbo ng mga command para sa pagsusuri.

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -md -nb
co-op-review -l "ko"
migrate-links -l "ko" --dry-run
```

Isinasalin ng halimbawang ito ang Markdown at mga notebook. Idagdag ang `-img` lamang pagkatapos mag-configure ng [image provider](configuration.md#azure-ai-vision). Para sa unang pagpapatakbo na Markdown lang ang isinasalin, sundin ang [Una Mong Pagsasalin](first-translation.md).

Mga angkop na gamit:

- Nagsasalin ka ng repository mula sa terminal.
- Gusto mo ng nauulit na command para sa mga workflow ng CI o release.
- Gusto mo ng built-in na pagtuklas ng proyekto, mga output path, metadata, paglilinis, at pagsusuri.
- Mas gusto mo ang command interface kaysa magsulat ng Python code.

## Gamitin ang Python API kapag

Piliin ang Python API kapag gusto mong kontrolin ng sarili mong code ang workflow.

Kapaki-pakinabang ang API para sa mga application, automation script, notebook, serbisyo, at custom na pipeline. Hinahayaan ka nitong tumawag ng mga low-level na API para sa pagsasalin ng nilalaman ng mga indibidwal na file, o magpatakbo ng parehong orkestrasyong antas-repository na ginagamit ng CLI.

Magsalin ng isang Markdown na dokumento at magpasya kung saan ito ise-save:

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

Magpatakbo ng pagsasalin ng repository mula sa Python:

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

Mga angkop na gamit:

- Nagbabasa na ang iyong application ng mga file, buffer, notebook, o byte ng larawan.
- Kailangan mo ng custom na validation, storage, logging, retries, o mga proseso ng pag-apruba.
- Gusto mong magsalin ng isang dokumento, notebook, o larawan nang hindi pinoproseso ang buong repository.
- Gusto mong magsalin ng repository, ngunit mula sa Python automation sa halip na shell command.

## Gamitin ang MCP Server kapag

Piliin ang MCP server kapag dapat tumawag sa mga tool ng Co-op Translator ang isang agent, editor, o kliyenteng tugma sa MCP.

Sa karaniwang lokal na setup, hindi kailangang panatilihing manu-manong tumatakbo ng user ang server. Sinisimulan ng MCP client ang `co-op-translator-mcp` sa pamamagitan ng `stdio` kapag kailangan nito ang mga tool.

Mga halimbawang kahilingan ng user na kayang asikasuhin ng isang agent:

- "Isalin ang Markdown file na ito sa Korean at tiyaking tama ang mga link."
- "Isalin ang Markdown file na ito sa Korean gamit ang workflow ng MCP na tinutulungan ng agent, at gamitin ang sarili mong modelo para sa mga isasaling bahagi."
- "Isalin ang notebook na ito sa Korean, panatilihin ang mga code cell, at gamitin ang Co-op Translator MCP para buuing muli ang notebook."
- "Isalin sa Japanese ang teksto sa larawang ito at i-save ang resulta."
- "Magsagawa ng dry run ng pagsasalin ng repository sa Spanish at sabihin sa akin kung ano ang magbabago."
- "Suriin kung napapanahon na ang output ng salin sa Korean."

Para sa Markdown at mga notebook, maaaring gumana ang MCP sa dalawang mode:

| Mode | Gamitin kapag | Mga pangunahing tool |
| --- | --- | --- |
| Tinutulungan ng agent | Dapat magsalin ng mga bahagi ang MCP host agent gamit ang sarili nitong modelo, nang walang mga kredensyal ng LLM provider ng Co-op Translator. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Nakabatay sa provider | Dapat direktang tumawag ang Co-op Translator sa Azure OpenAI, OpenAI, o Anthropic. | `translate_markdown_content`, `translate_notebook_content` |

Anyo ng tawag sa Markdown tool ng MCP na nakabatay sa provider:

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

Anyo ng tawag sa image tool ng MCP:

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

Bilang default, dry run ang pagsasalin ng repository sa pamamagitan ng MCP:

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

Mga angkop na gamit:

- Gusto mo ng mga workflow ng pagsasalin sa natural na wika sa loob ng isang agent o editor.
- Gusto mo ng pagsasalin ng Markdown o notebook kung saan isinasalin ng modelo ng host agent ang mga inihandang bahagi.
- Gusto mong ang agent ang magsalin ng piniling nilalaman sa halip na buong repository.
- Gusto mo ng hakbang ng pag-apruba bago magsulat sa buong repository.
- Gusto mo ng iisang interface na nag-aalok ng mga tool para sa Markdown, notebook, larawan, pagsusuri, at muling pagsulat ng path.

## Paano Sila Nagtutulungan

Ang CLI ang pinakamainam na default para sa mga taong nagsasalin ng mga repository. Pinakamainam ang Python API kapag code mo ang namamahala sa workflow. Pinakamainam ang MCP server kapag agent o editor ang namamahala sa workflow.

Ginagamit ng tatlong paraang ito ang iisang pampublikong Co-op Translator API, kaya maaari kang magsimula sa CLI, mag-automate gamit ang Python sa hinaharap, at ilantad ang parehong mga kakayahan sa mga kliyente ng MCP kapag kailangan mo ng mga workflow na pinapatakbo ng agent.