# Alegeți-vă fluxul de lucru

Co-op Translator poate fi folosit în trei moduri: CLI, API-ul Python și serverul MCP. Acestea oferă aceleași capabilități de traducere, dar fiecare se potrivește unui flux de lucru diferit.

Folosiți această pagină pentru a decide de unde să începeți.

**Dacă editați manual traducerile:** fluxurile de lucru CLI și Actions implicite traduc din nou integral fișierele sursă modificate, astfel că formulările din acele fișiere pot fi suprascrise. Verificați diferențele înainte de a accepta o actualizare. Pentru a păstra la nivel de bloc Markdown editările acceptate, utilizați opționalul [furnizor de stare pentru traduceri din API-ul Python](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Decizie rapidă

| Dacă doriți să... | Folosiți | Începeți aici |
| --- | --- | --- |
| Traduceți sau revizuiți un depozit din terminal | CLI | [Referința CLI](cli.md) |
| Adăugați traducerea într-un script Python, serviciu, notebook sau job CI | API-ul Python | [API-ul Python](api.md) |
| Permiteți unui agent AI să traducă sau să sincronizeze documentația depozitului | Competență pentru agenți | [Flux de lucru pentru agenți AI](agents.md) |
| Permiteți unui editor sau unui client compatibil cu MCP să apeleze instrumente de traducere | Serverul MCP | [Serverul MCP](mcp.md) |
| Traduceți un document Markdown, un notebook sau o imagine pe care aplicația dvs. a încărcat-o deja | API-ul Python sau serverul MCP | [API-ul Python](api.md) sau [Serverul MCP](mcp.md) |
| Traduceți un depozit întreg folosind directoare standard de ieșire și metadate | CLI sau `run_translation` | [Referința CLI](cli.md) sau [API-ul Python](api.md) |

## Folosiți CLI-ul atunci când

Alegeți CLI-ul atunci când o persoană sau un job CI coordonează traducerea depozitului dintr-un shell.

CLI-ul este calea cea mai directă atunci când doriți ca Co-op Translator să descopere fișierele proiectului, să creeze rezultate traduse, să păstreze structura proiectului, să actualizeze metadatele și să ruleze comenzi de revizuire.

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -md -nb
co-op-review -l "ko"
migrate-links -l "ko" --dry-run
```

Acest exemplu traduce Markdown și notebook-uri. Adăugați `-img` numai după configurarea [unui furnizor de imagini](configuration.md#azure-ai-vision). Pentru prima rulare doar cu Markdown, urmați [Prima dvs. traducere](first-translation.md).

Potrivit dacă:

- Traduceți un depozit din terminal.
- Doriți o comandă reproductibilă pentru fluxurile de lucru CI sau de lansare.
- Doriți funcții integrate pentru descoperirea proiectului, căile de ieșire, metadate, curățare și revizuire.
- Preferați o interfață de comandă în loc să scrieți cod Python.

## Folosiți API-ul Python atunci când

Alegeți API-ul Python atunci când doriți ca propriul cod să controleze fluxul de lucru.

API-ul este util pentru aplicații, scripturi de automatizare, notebook-uri, servicii și fluxuri de lucru personalizate. Vă permite să apelați API-uri de nivel inferior pentru traducerea conținutului din fișiere individuale sau să rulați aceeași orchestrare la nivel de depozit folosită de CLI.

Traduceți un document Markdown și alegeți unde să-l salvați:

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

Rulați o traducere a unui depozit din Python:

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

Potrivit dacă:

- Aplicația dvs. citește deja fișiere, buffere, notebook-uri sau octeți de imagine.
- Aveți nevoie de validare, stocare, jurnalizare, reîncercări sau fluxuri de aprobare personalizate.
- Doriți să traduceți un singur document, notebook sau imagine fără a procesa un depozit întreg.
- Doriți să traduceți un depozit, dar folosind automatizarea Python în locul unei comenzi shell.

## Folosiți serverul MCP atunci când

Alegeți serverul MCP atunci când un agent, un editor sau un client compatibil cu MCP trebuie să apeleze instrumentele Co-op Translator.

În configurația locală obișnuită, utilizatorul nu trebuie să mențină manual un server în funcțiune. Clientul MCP îl pornește `co-op-translator-mcp` prin `stdio` atunci când are nevoie de instrumente.

Exemple de solicitări pe care le-ar putea gestiona un agent:

- „Tradu acest fișier Markdown în coreeană și păstrează corectitudinea linkurilor.”
- „Tradu acest fișier Markdown în coreeană folosind fluxul MCP asistat de agent și propriul tău model pentru fragmentele traduse.”
- „Tradu acest notebook în coreeană, păstrează celulele de cod și folosește MCP Co-op Translator pentru a reconstrui notebook-ul.”
- „Tradu textul din această imagine în japoneză și salvează rezultatul.”
- „Simulează traducerea unui depozit în spaniolă și spune-mi ce s-ar modifica.”
- „Verifică dacă rezultatul traducerii în coreeană este actualizat.”

Pentru Markdown și notebook-uri, MCP poate funcționa în două moduri:

| Mod | Folosiți când | Instrumente principale |
| --- | --- | --- |
| Asistat de agent | Agentul gazdă MCP ar trebui să traducă fragmentele folosind propriul model, fără acreditări pentru furnizorul LLM Co-op Translator. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Bazat pe furnizor | Co-op Translator ar trebui să apeleze direct Azure OpenAI, OpenAI sau Anthropic. | `translate_markdown_content`, `translate_notebook_content` |

Structura apelului instrumentului MCP pentru Markdown, cu furnizor:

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

Structura apelului instrumentului MCP pentru imagini:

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

În mod implicit, traducerea depozitului prin MCP este simulată:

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

Potrivit dacă:

- Doriți fluxuri de lucru de traducere în limbaj natural într-un agent sau editor.
- Doriți traducerea fișierelor Markdown sau a notebook-urilor, în care modelul agentului gazdă traduce fragmentele pregătite.
- Doriți ca agentul să traducă un anumit conținut, nu un depozit întreg.
- Doriți un pas de aprobare înainte de modificările la nivelul întregului depozit.
- Doriți o singură interfață care oferă instrumente pentru Markdown, notebook-uri, imagini, revizuire și rescrierea căilor.

## Cum se completează reciproc

CLI-ul este alegerea implicită optimă pentru persoanele care traduc depozite. API-ul Python este cel mai potrivit atunci când codul dvs. controlează fluxul de lucru. Serverul MCP este cel mai potrivit atunci când un agent sau un editor controlează fluxul de lucru.

Toate cele trei opțiuni folosesc același API public Co-op Translator, astfel încât puteți începe cu CLI-ul, puteți automatiza ulterior cu Python și puteți expune aceleași capabilități clienților MCP atunci când aveți nevoie de fluxuri de lucru coordonate de agenți.