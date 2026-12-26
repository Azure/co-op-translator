# Konfiguracija

Co-op Translator zahtijeva jednog davatelja jezičnog modela. Za prijevod slika potreban je i [davatelj slika](#azure-ai-vision).

Konfiguracija se čita iz varijabli okruženja. Za lokalne projekte smjestite ih u `.env` datoteku u korijenu projekta.

Za postavljanje resursa Azurea pogledajte [Postavljanje Azure AI-ja](azure-ai-setup.md).

## Postavljanje lokalnog okruženja

Prije lokalnog pokretanja CLI-ja upotrijebite virtualno okruženje. Co-op Translator podržava Python od verzije 3.11 do 3.14.

Za uobičajeno korištenje CLI-ja instalirajte objavljeni paket u virtualno okruženje:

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

### Razvoj repozitorija

Za razvoj repozitorija umjesto toga instalirajte ovisnosti iz korijena projekta:

```bash
poetry install
poetry run translate --help
```

Nakon što CLI bude dostupan, konfigurirajte jednog davatelja jezičnog modela u `.env`.

## Odabir davatelja

Alat automatski otkriva davatelje ovim redoslijedom:

1. Azure OpenAI
2. OpenAI
3. Anthropic

Za prijevod su potrebne vjerodajnice davatelja, osim za pretpreglede kao što je `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`, dok su `run_review` determinističke operacije održavanja i ne zahtijevaju vjerodajnice davatelja.

## Pozadinski sustav klijenta modela

Počevši od Co-op Translatora 0.22.0, Azure OpenAI, OpenAI i Anthropic prema zadanim postavkama upotrebljavaju Microsoft Agent Framework. Za uobičajeno korištenje nije potrebno postaviti pozadinski sustav.

Semantic Kernel privremeno je i dalje dostupan radi kompatibilnosti. Da biste ga izričito odabrali, postavite:

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

Korištenje Semantic Kernela prikazuje upozorenje o zastarjelosti. Plan je da paket u verziji 0.23.0 premjesti Semantic Kernel u neobaveznu ovisnost, a u verziji 0.24.0 ukloni integraciju, ovisno o rezultatima kompatibilnosti i povratnim informacijama korisnika. Anthropic zahtijeva `agent-framework`; izričit odabir `semantic-kernel` uz Anthropic uzrokuje pogrešku konfiguracije. Nevažeće vrijednosti uzrokuju pogrešku tijekom inicijalizacije prevoditelja koji upotrebljava davatelja, umjesto neprimjetnog povratka na zadanu vrijednost. Pratite uvođenje promjena i prijavite prepreke u [problemu na GitHubu #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

Upotrijebite Azure OpenAI kada je vaš model implementiran u Azure AI Foundryju ili Azure OpenAI Serviceu.

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Prije početka prijevoda provjerom povezivosti provjeravaju se krajnja točka, API ključ, verzija API-ja i naziv implementacije.

## OpenAI

Upotrijebite OpenAI za izravno pozivanje API-ja OpenAI.

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` je obavezno jer prevoditelj za pozive API-ja zahtijeva izričito naveden model za chat.

Ostavite `OPENAI_ORG_ID` i `OPENAI_BASE_URL` nespecificiranima za zadano postavljanje. Dodajte ID tvrtke samo ako ga vaš račun zahtijeva, a osnovni URL samo ako upotrebljavate prilagođenu krajnju točku. Nemojte kopirati vrijednosti rezerviranih mjesta za neobavezne postavke.

## Anthropic Claude

Upotrijebite Anthropic za izravno pozivanje API-ja Claude. Izradite [API ključ za Anthropic](https://platform.claude.com/docs/en/get-started) i odaberite podržani [ID modela Claude](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` i `ANTHROPIC_MODEL` su obavezni. Nije potrebno postaviti `CO_OP_TRANSLATOR_MODEL_CLIENT`; Agent Framework zadani je pozadinski sustav.

Ostavite `ANTHROPIC_BASE_URL` nespecificiranim za API Anthropic. Postavite ga samo ako upotrebljavate prilagođenu krajnju točku.

`ANTHROPIC_MAX_TOKENS` zadana je vrijednost `8192`, čime ostaje prostora za skripte s velikom gustoćom tokena, kao što je Meitei Mayek. Smanjite je ako vaš model ili krajnja točka kompatibilna s Anthropicom ograničava izlaz na manju vrijednost.

## Azure AI Vision

Prijevod slika prema zadanim postavkama upotrebljava [GPT-6.1 Terra u usluzi Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Upotrebljava implementaciju chata Terra ili, za neki drugi tekstni model, implementaciju pod nazivom `gpt-6.1-terra`. Postavite `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` za prilagođenu implementaciju. Zasebni OCR ključevi ne mijenjaju zadanu vrijednost.

Za zasebni OCR konfigurirajte Document Intelligence Read uz postojećeg davatelja teksta (Azure OpenAI, OpenAI ili Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

Zastarjeli davatelj zahtijeva `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`. Microsoft će ukinuti Image Analysis 4.0 dana **25. rujna 2028.**. [Pregledajte korake migracije](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Ako je odabran prijevod slika uz `-img`, `images=True`, ili bez filtra vrste sadržaja, alat provjerava konfiguraciju usluge Vision prije početka prijevoda.

## Više skupova vjerodajnica

Sloj konfiguracije podržava više skupova vjerodajnica dodavanjem istog indeksa kao sufiksa varijablama:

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

Svaki skup mora biti potpun. Prije nastavka prijevoda provjerom ispravnosti odabire se funkcionalni skup.

OpenAI i Anthropic podržavaju istu konvenciju sufiksa. Sve varijable u skupu vjerodajnica moraju imati isti sufiks, uključujući neobavezne vrijednosti kao što su `OPENAI_BASE_URL_1` ili `ANTHROPIC_BASE_URL_1`.

## Preduvjeti naredbi

| Naredba ili API | Potreban LLM | Potreban Vision | Napomene |
| --- | --- | --- | --- |
| `translate -md` | Da | Ne | Prevodi samo Markdown. |
| `translate -nb` | Da | Ne | Prevodi samo bilježnice. |
| `translate -img` | Da | Da | Prevodi samo slike. |
| `translate` bez zastavica vrste | Da | Da | Zadani način rada uključuje Markdown, bilježnice i slike. |
| `evaluate` | Da | Ne | Upotrebljava LLM procjenu osim ako je odabran `--fast` . |
| `migrate-links` | Ne | Ne | Obavlja lokalnu migraciju poveznica bez pozivanja davatelja. |
| `co-op-review` | Ne | Ne | Pokreće determinističke provjere strukture prijevoda, ažurnosti, Markdowna, bilježnica i lokalnih poveznica. |
| `run_translation(markdown=True)` | Da | Ne | Programski prijevod Markdowna. |
| `run_translation(images=True)` | Da | Da | Programski prijevod slika. |
| `run_review(...)` | Ne | Ne | Programski deterministički pregled. |

## Izlazni direktoriji

Zadani izlaz za prijevod teksta:

```text
translations/<language-code>/<source-relative-path>
```

Zadani izlaz za prevedene slike:

```text
translated_images/<language-code>/<source-relative-path>
```

Python API može nadjačati te direktorije pomoću `translations_dir` i `image_dir`.