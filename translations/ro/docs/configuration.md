# Configurare

Co-op Translator necesită un furnizor de modele lingvistice. Traducerea imaginilor necesită și un [furnizor de imagini](#azure-ai-vision).

Configurarea se citește din variabilele de mediu. Pentru proiectele locale, plasați-le într-un `.env` fișier în rădăcina proiectului.

Pentru configurarea resurselor Azure, consultați [Configurarea Azure AI](azure-ai-setup.md).

## Configurarea runtime-ului local

Folosiți un mediu virtual înainte de a rula CLI-ul local. Co-op Translator acceptă Python 3.11 până la 3.14.

Pentru utilizarea obișnuită a CLI-ului, instalați pachetul publicat într-un mediu virtual:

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

### Dezvoltarea în depozit

Pentru dezvoltarea în depozit, instalați în schimb dependențele din rădăcina proiectului:

```bash
poetry install
poetry run translate --help
```

După ce CLI-ul este disponibil, configurați un furnizor de modele lingvistice în `.env`.

## Selectarea furnizorului

Instrumentul detectează automat furnizorii în această ordine:

1. Azure OpenAI
2. OpenAI
3. Anthropic

Traducerea necesită acreditări pentru furnizor, cu excepția previzualizărilor precum `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`și `run_review` sunt operațiuni de întreținere deterministe și nu necesită acreditări pentru furnizor.

## Backendul clientului de model

Începând cu Co-op Translator 0.22.0, Azure OpenAI, OpenAI și Anthropic folosesc implicit Microsoft Agent Framework. Pentru utilizarea obișnuită, nu este necesară nicio setare pentru backend.

Semantic Kernel rămâne disponibil temporar pentru compatibilitate. Pentru a-l selecta explicit, setați:

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

Utilizarea Semantic Kernel generează un avertisment privind deprecierea. Se preconizează că pachetul va trece Semantic Kernel la o dependență opțională în versiunea 0.23.0 și va elimina integrarea în versiunea 0.24.0, în funcție de rezultatele testelor de compatibilitate și de feedbackul utilizatorilor. Anthropic necesită `agent-framework`; selectarea explicită a `semantic-kernel` cu Anthropic provoacă o eroare de configurare. Valorile nevalide provoacă o eroare la inițializarea traducătorului care folosește un furnizor, în loc să se revină silențios la o alternativă. Urmăriți lansarea și raportați blocajele în [issue-ul GitHub #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

Folosiți Azure OpenAI când modelul este implementat în Azure AI Foundry sau Azure OpenAI Service.

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Verificarea conectivității utilizează endpointul, cheia API, versiunea API și numele implementării înainte de începerea traducerii.

## OpenAI

Folosiți OpenAI când apelați direct API-ul OpenAI.

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` este necesar deoarece traducătorul are nevoie de un model de chat explicit pentru apelurile API.

Lăsați `OPENAI_ORG_ID` și `OPENAI_BASE_URL` neconfigurate pentru setarea implicită. Adăugați un ID de organizație numai dacă este necesar pentru contul dvs. sau un URL de bază numai dacă folosiți un endpoint personalizat. Nu copiați valori substituente pentru setările opționale.

## Anthropic Claude

Folosiți Anthropic când apelați direct API-ul Claude. Creați o [cheie API Anthropic](https://platform.claude.com/docs/en/get-started) și alegeți un [ID de model Claude](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` și `ANTHROPIC_MODEL` sunt necesare. Nu trebuie să setați `CO_OP_TRANSLATOR_MODEL_CLIENT`; Agent Framework este backendul implicit.

Lăsați `ANTHROPIC_BASE_URL` neconfigurat pentru API-ul Anthropic. Setați-l numai când folosiți un endpoint personalizat.

`ANTHROPIC_MAX_TOKENS` valoarea implicită este `8192`, ceea ce lasă loc pentru scripturi dense în tokenuri, precum Meitei Mayek. Reduceți valoarea dacă modelul sau endpointul compatibil cu Anthropic limitează ieșirea la mai puțin decât atât.

## Azure AI Vision

Traducerea imaginilor folosește implicit [GPT-6.1 Terra pe Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Utilizează implementarea de chat Terra sau, pentru un alt model text, implementarea numită `gpt-6.1-terra`. Setați `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` pentru o implementare personalizată. Cheile OCR separate nu modifică valoarea implicită.

Pentru OCR separat, configurați Document Intelligence Read alături de furnizorul de text existent (Azure OpenAI, OpenAI sau Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

Furnizorul moștenit necesită `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`. Microsoft va retrage Image Analysis 4.0 la **25 septembrie 2028**. [Consultați pașii de migrare](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Dacă se selectează traducerea imaginilor cu `-img`, `images=True`, sau fără un filtru pentru tipul de conținut, instrumentul validează configurația Vision înainte de începerea traducerii.

## Seturi multiple de acreditări

Stratul de configurare acceptă mai multe seturi de acreditări prin adăugarea aceluiași indice ca sufix la variabile:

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

Fiecare set trebuie să fie complet. Verificarea stării selectează un set funcțional înainte de a continua traducerea.

OpenAI și Anthropic acceptă aceeași convenție de sufix. Păstrați toate variabilele dintr-un set de acreditări cu același sufix, inclusiv valorile opționale precum `OPENAI_BASE_URL_1` sau `ANTHROPIC_BASE_URL_1`.

## Cerințe pentru comenzi

| Comandă sau API | LLM necesar | Vision necesar | Note |
| --- | --- | --- | --- |
| `translate -md` | Da | Nu | Traduce numai fișiere Markdown. |
| `translate -nb` | Da | Nu | Traduce numai notebook-uri. |
| `translate -img` | Da | Da | Traduce numai imagini. |
| `translate` fără opțiuni de tip | Da | Da | Modul implicit include fișiere Markdown, notebook-uri și imagini. |
| `evaluate` | Da | Nu | Utilizează evaluarea LLM, cu excepția cazului în care `--fast` este selectat. |
| `migrate-links` | Nu | Nu | Efectuează migrarea locală a linkurilor fără apeluri către furnizor. |
| `co-op-review` | Nu | Nu | Rulează verificări deterministe pentru structura traducerii, actualitate, Markdown, notebook-uri și linkuri locale. |
| `run_translation(markdown=True)` | Da | Nu | Traducere programatică a fișierelor Markdown. |
| `run_translation(images=True)` | Da | Da | Traducere programatică a imaginilor. |
| `run_review(...)` | Nu | Nu | Revizuire programatică deterministă. |

## Directoare de ieșire

Directorul implicit de ieșire pentru traducerea textului:

```text
translations/<language-code>/<source-relative-path>
```

Directorul implicit de ieșire pentru imaginile traduse:

```text
translated_images/<language-code>/<source-relative-path>
```

API-ul Python poate suprascrie aceste directoare cu `translations_dir` și `image_dir`.