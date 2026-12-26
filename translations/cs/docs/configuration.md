# Konfigurace

Co-op Translator vyžaduje jednoho poskytovatele jazykového modelu. Překlad obrázků navíc vyžaduje [poskytovatele obrázků](#azure-ai-vision).

Konfigurace se načítá z proměnných prostředí. U místních projektů je uložte do `.env` souboru v kořenovém adresáři projektu.

Informace o nastavení prostředků Azure najdete v [Nastavení Azure AI](azure-ai-setup.md).

## Nastavení místního běhového prostředí

Před místním spuštěním CLI použijte virtuální prostředí. Co-op Translator podporuje Python 3.11 až 3.14.

Pro běžné používání CLI nainstalujte publikovaný balíček do virtuálního prostředí:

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

### Vývoj v repozitáři

Při vývoji v repozitáři místo toho nainstalujte závislosti z kořenového adresáře projektu:

```bash
poetry install
poetry run translate --help
```

Jakmile bude CLI dostupné, nakonfigurujte jednoho poskytovatele jazykového modelu v `.env`.

## Výběr poskytovatele

Nástroj automaticky detekuje poskytovatele v tomto pořadí:

1. Azure OpenAI
2. OpenAI
3. Anthropic

Překlad vyžaduje přihlašovací údaje poskytovatele, s výjimkou náhledů, jako je `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`, a `run_review` jsou deterministické operace údržby a nevyžadují přihlašovací údaje poskytovatele.

## Backend klienta modelu

Od verze Co-op Translator 0.22.0 používají Azure OpenAI, OpenAI a Anthropic ve výchozím nastavení Microsoft Agent Framework. Pro běžné použití není třeba nastavovat backend.

Semantic Kernel zůstává dočasně k dispozici kvůli kompatibilitě. Chcete-li jej vybrat výslovně, nastavte:

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

Použití Semantic Kernel vyvolá upozornění na zastaralost. Podle výsledků testování kompatibility a zpětné vazby uživatelů se plánuje přesunout Semantic Kernel do volitelných závislostí ve verzi 0.23.0 a integraci odebrat ve verzi 0.24.0. Anthropic vyžaduje `agent-framework`; výslovný výběr `semantic-kernel` s Anthropic skončí chybou konfigurace. Neplatné hodnoty způsobí chybu při inicializaci překladače využívajícího poskytovatele, namísto tichého návratu k výchozímu nastavení. Sledujte zavádění změn a hlaste překážky v [problému na GitHubu #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

Azure OpenAI použijte, pokud je váš model nasazený v Azure AI Foundry nebo Azure OpenAI Service.

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Kontrola připojení před zahájením překladu ověří koncový bod, klíč rozhraní API, verzi rozhraní API a název nasazení.

## OpenAI

OpenAI použijte, pokud voláte přímo rozhraní API OpenAI.

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` je povinné, protože překladač pro volání rozhraní API potřebuje výslovně určit chatovací model.

Ponechte `OPENAI_ORG_ID` a `OPENAI_BASE_URL` nenastavené pro výchozí konfiguraci. ID organizace přidejte jen v případě, že ho váš účet potřebuje, a základní adresu URL nastavte pouze při použití vlastního koncového bodu. Nekopírujte zástupné hodnoty pro volitelná nastavení.

## Anthropic Claude

Anthropic použijte, pokud voláte přímo rozhraní API Claude. Vytvořte si [klíč rozhraní API Anthropic](https://platform.claude.com/docs/en/get-started) a vyberte podporované [ID modelu Claude](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` a `ANTHROPIC_MODEL` jsou povinné. Není třeba nastavovat `CO_OP_TRANSLATOR_MODEL_CLIENT`; výchozím backendem je Agent Framework.

Ponechte `ANTHROPIC_BASE_URL` nenastavené pro rozhraní API Anthropic. Nastavte ho pouze při použití vlastního koncového bodu.

`ANTHROPIC_MAX_TOKENS` má výchozí hodnotu `8192`, která ponechává prostor pro skripty s velkým počtem tokenů, například v jazyce Meitei Mayek. Snižte ji, pokud váš model nebo koncový bod kompatibilní s Anthropic omezuje výstup na nižší hodnotu.

## Azure AI Vision

Překlad obrázků ve výchozím nastavení používá [GPT-6.1 Terra v Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Používá chatovací nasazení Terra, nebo při použití jiného textového modelu nasazení s názvem `gpt-6.1-terra`. Nastavte `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` pro vlastní nasazení. Samostatné klíče OCR nemění výchozí nastavení.

Chcete-li používat samostatné OCR, nakonfigurujte Document Intelligence Read vedle stávajícího poskytovatele textu (Azure OpenAI, OpenAI nebo Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

Starší poskytovatel vyžaduje `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`. Microsoft vyřadí Image Analysis 4.0 dne **25. září 2028**. [Projděte si kroky migrace](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Pokud je vybrán překlad obrázků s `-img`, `images=True`, nebo bez filtru typu obsahu, nástroj před zahájením překladu ověří konfiguraci Vision.

## Více sad přihlašovacích údajů

Vrstva konfigurace podporuje více sad přihlašovacích údajů přidáním stejného indexu jako přípony proměnných:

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

Každá sada musí být kompletní. Před pokračováním v překladu vybere kontrola stavu funkční sadu.

OpenAI a Anthropic podporují stejnou konvenci přípon. U všech proměnných v sadě přihlašovacích údajů používejte stejnou příponu, včetně volitelných hodnot, jako jsou `OPENAI_BASE_URL_1` nebo `ANTHROPIC_BASE_URL_1`.

## Požadavky příkazů

| Příkaz nebo rozhraní API | Vyžaduje LLM | Vyžaduje Vision | Poznámky |
| --- | --- | --- | --- |
| `translate -md` | Ano | Ne | Překládá pouze Markdown. |
| `translate -nb` | Ano | Ne | Překládá pouze notebooky. |
| `translate -img` | Ano | Ano | Překládá pouze obrázky. |
| `translate` bez příznaků typu | Ano | Ano | Výchozí režim zahrnuje Markdown, notebooky a obrázky. |
| `evaluate` | Ano | Ne | Používá vyhodnocení LLM, pokud není vybráno `--fast` . |
| `migrate-links` | Ne | Ne | Provádí místní migraci odkazů bez volání poskytovatele. |
| `co-op-review` | Ne | Ne | Provádí deterministické kontroly struktury překladu, aktuálnosti, Markdownu, notebooků a místních odkazů. |
| `run_translation(markdown=True)` | Ano | Ne | Programový překlad Markdownu. |
| `run_translation(images=True)` | Ano | Ano | Programový překlad obrázků. |
| `run_review(...)` | Ne | Ne | Programová deterministická kontrola. |

## Výstupní adresáře

Výchozí výstup překladu textu:

```text
translations/<language-code>/<source-relative-path>
```

Výchozí výstup přeložených obrázků:

```text
translated_images/<language-code>/<source-relative-path>
```

Rozhraní API Pythonu může tyto adresáře přepsat pomocí `translations_dir` a `image_dir`.