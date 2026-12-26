# Konfigurácia

Co-op Translator vyžaduje jedného poskytovateľa jazykového modelu. Preklad obrázkov vyžaduje aj [poskytovateľa obrázkov](#azure-ai-vision).

Konfigurácia sa načítava z premenných prostredia. V lokálnych projektoch ich umiestnite do `.env` súboru v koreňovom adresári projektu.

Informácie o nastavení zdroja Azure nájdete v časti [Nastavenie Azure AI](azure-ai-setup.md).

## Nastavenie lokálneho prostredia

Pred lokálnym spustením CLI použite virtuálne prostredie. Co-op Translator podporuje Python 3.11 až 3.14.

Pri bežnom používaní CLI nainštalujte publikovaný balík do virtuálneho prostredia:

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

### Vývoj v repozitári

Pri vývoji v repozitári namiesto toho nainštalujte závislosti z koreňového adresára projektu:

```bash
poetry install
poetry run translate --help
```

Keď bude CLI dostupné, nakonfigurujte jedného poskytovateľa jazykového modelu v `.env`.

## Výber poskytovateľa

Nástroj automaticky zisťuje poskytovateľov v tomto poradí:

1. Azure OpenAI
2. OpenAI
3. Anthropic

Preklad vyžaduje prihlasovacie údaje poskytovateľa, s výnimkou ukážok, ako je napríklad `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`, a `run_review` sú deterministické údržbové operácie a nevyžadujú prihlasovacie údaje poskytovateľa.

## Backend klienta modelu

Od verzie Co-op Translator 0.22.0 používajú Azure OpenAI, OpenAI a Anthropic predvolene Microsoft Agent Framework. Pri bežnom používaní nie je potrebné nastaviť backend.

Semantic Kernel zostáva dočasne dostupný kvôli kompatibilite. Ak ho chcete explicitne vybrať, nastavte:

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

Použitie Semantic Kernel vyvolá upozornenie na zastaranie. Podľa výsledkov testov kompatibility a spätnej väzby používateľov sa plánuje presunúť Semantic Kernel do voliteľných závislostí vo verzii 0.23.0 a integráciu odstrániť vo verzii 0.24.0. Anthropic vyžaduje `agent-framework`; explicitný výber `semantic-kernel` pri použití Anthropic spôsobí chybu konfigurácie. Neplatné hodnoty spôsobia chybu počas inicializácie prekladača využívajúceho poskytovateľa, namiesto toho, aby sa potichu použila náhradná možnosť. Sledujte zavádzanie zmien a nahláste prekážky v [probléme na GitHube #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

Použite Azure OpenAI, ak je váš model nasadený v Azure AI Foundry alebo Azure OpenAI Service.

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Kontrola pripojenia pred začatím prekladu použije koncový bod, kľúč API, verziu API a názov nasadenia.

## OpenAI

Použite OpenAI pri priamom volaní rozhrania OpenAI API.

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` je povinné, pretože prekladateľ potrebuje na volania API explicitný chatovací model.

Ponechajte `OPENAI_ORG_ID` a `OPENAI_BASE_URL` nenastavené, ak chcete použiť predvolené nastavenie. ID organizácie pridajte, iba ak ho váš účet vyžaduje, a základnú URL iba pri použití vlastného koncového bodu. Nekopírujte zástupné hodnoty voliteľných nastavení.

## Anthropic Claude

Použite Anthropic pri priamom volaní rozhrania Claude API. Vytvorte si [kľúč API Anthropic](https://platform.claude.com/docs/en/get-started) a vyberte podporované [ID modelu Claude](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` a `ANTHROPIC_MODEL` sú povinné. Nemusíte nastavovať `CO_OP_TRANSLATOR_MODEL_CLIENT`; Agent Framework je predvolený backend.

Ponechajte `ANTHROPIC_BASE_URL` nenastavené pre Anthropic API. Nastavte ho iba pri použití vlastného koncového bodu.

`ANTHROPIC_MAX_TOKENS` predvolene má hodnotu `8192`, čo ponecháva priestor pre skripty s vysokou hustotou tokenov, napríklad Meitei Mayek. Znížte túto hodnotu, ak váš model alebo koncový bod kompatibilný s Anthropic obmedzuje výstup na nižšiu hodnotu.

## Azure AI Vision

Preklad obrázkov predvolene používa [GPT-6.1 Terra v Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Používa nasadenie chatu Terra alebo, v prípade iného textového modelu, nasadenie s názvom `gpt-6.1-terra`. Nastavte `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` pre vlastné nasadenie. Samostatné kľúče OCR predvolené nastavenie nemenia.

Ak chcete používať samostatné OCR, nakonfigurujte Document Intelligence Read spolu s existujúcim poskytovateľom textu (Azure OpenAI, OpenAI alebo Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

Starší poskytovateľ vyžaduje `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`. Spoločnosť Microsoft ukončí podporu Image Analysis 4.0 dňa **25. septembra 2028**. [Pozrite si kroky migrácie](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Ak je vybratý preklad obrázkov pomocou `-img`, `images=True`, alebo nie je nastavený filter typu obsahu, nástroj pred začatím prekladu overí konfiguráciu Vision.

## Viaceré súbory prihlasovacích údajov

Konfiguračná vrstva podporuje viacero súborov prihlasovacích údajov pridaním rovnakého indexu ako prípony k premenným:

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

Každý súbor musí byť úplný. Kontrola stavu pred pokračovaním prekladu vyberie funkčný súbor.

OpenAI a Anthropic podporujú rovnakú konvenciu prípon. Všetky premenné v jednom súbore prihlasovacích údajov ponechajte s rovnakou príponou vrátane voliteľných hodnôt, ako napríklad `OPENAI_BASE_URL_1` alebo `ANTHROPIC_BASE_URL_1`.

## Požiadavky príkazov

| Príkaz alebo API | Vyžaduje LLM | Vyžaduje Vision | Poznámky |
| --- | --- | --- | --- |
| `translate -md` | Áno | Nie | Prekladá iba Markdown. |
| `translate -nb` | Áno | Nie | Prekladá iba notebooky. |
| `translate -img` | Áno | Áno | Prekladá iba obrázky. |
| `translate` bez príznakov typu | Áno | Áno | Predvolený režim zahŕňa Markdown, notebooky a obrázky. |
| `evaluate` | Áno | Nie | Na hodnotenie používa LLM, pokiaľ nie je vybratá možnosť `--fast` je vybratá. |
| `migrate-links` | Nie | Nie | Vykonáva lokálnu migráciu odkazov bez volaní poskytovateľa. |
| `co-op-review` | Nie | Nie | Spúšťa deterministické kontroly štruktúry prekladu, aktuálnosti, Markdownu, notebookov a lokálnych odkazov. |
| `run_translation(markdown=True)` | Áno | Nie | Programový preklad Markdownu. |
| `run_translation(images=True)` | Áno | Áno | Programový preklad obrázkov. |
| `run_review(...)` | Nie | Nie | Programová deterministická kontrola. |

## Výstupné adresáre

Predvolený výstup prekladu textu:

```text
translations/<language-code>/<source-relative-path>
```

Predvolený výstup preložených obrázkov:

```text
translated_images/<language-code>/<source-relative-path>
```

Rozhranie Python API môže tieto adresáre prepísať pomocou `translations_dir` a `image_dir`.