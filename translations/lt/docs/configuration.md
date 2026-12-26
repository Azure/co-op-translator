# Konfigūracija

Co-op Translator reikia vieno kalbos modelio teikėjo. Vaizdams versti taip pat reikia [vaizdų teikėjo](#azure-ai-vision).

Konfigūracija nuskaitoma iš aplinkos kintamųjų. Vietiniuose projektuose įrašykite juos į `.env` failą projekto šakniniame kataloge.

Informacijos apie Azure išteklių sąranką žr. [Azure AI sąrankos instrukcijose](azure-ai-setup.md).

## Vietinės vykdymo aplinkos sąranka

Prieš vykdydami CLI vietoje, naudokite virtualiąją aplinką. Co-op Translator palaiko Python 3.11–3.14.

Įprastam CLI naudojimui įdiekite išleistą paketą virtualiojoje aplinkoje:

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

### Kūrimas saugykloje

Norėdami kurti projektą saugykloje, įdiekite priklausomybes iš projekto šakninio katalogo:

```bash
poetry install
poetry run translate --help
```

Kai CLI bus pasiekiama, sukonfigūruokite vieną kalbos modelio teikėją `.env`.

## Teikėjo pasirinkimas

Įrankis automatiškai aptinka teikėjus tokia tvarka:

1. Azure OpenAI
2. OpenAI
3. Anthropic

Vertimui reikalingi teikėjo kredencialai, išskyrus tokias peržiūras kaip `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`ir `run_review` yra deterministinės priežiūros operacijos, kurioms nereikia teikėjo kredencialų.

## Modelio kliento posistemė

Pradedant nuo Co-op Translator 0.22.0, Azure OpenAI, OpenAI ir Anthropic pagal numatytuosius nustatymus naudoja Microsoft Agent Framework. Įprastam naudojimui nereikia nustatyti jokios posistemės.

Semantic Kernel laikinai išlieka prieinamas dėl suderinamumo. Norėdami aiškiai jį pasirinkti, nustatykite:

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

Naudojant Semantic Kernel pateikiamas įspėjimas apie pasenusį naudojimą. Numatyta, kad 0.23.0 versijoje Semantic Kernel taps pasirenkama priklausomybe, o 0.24.0 versijoje integracija bus pašalinta, atsižvelgiant į suderinamumo rezultatus ir naudotojų atsiliepimus. Anthropic reikia `agent-framework`; aiškiai pasirinkus `semantic-kernel` su Anthropic, pateikiama konfigūracijos klaida. Netinkamos reikšmės sukelia klaidą inicijuojant teikėją naudojantį vertėją, o ne tylų grįžimą prie numatytosios reikšmės. Stebėkite diegimo eigą ir praneškite apie kliūtis [„GitHub“ problemų sekimo sistemoje #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

Naudokite Azure OpenAI, kai jūsų modelis įdiegtas Azure AI Foundry arba Azure OpenAI Service.

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Prieš pradedant versti, ryšys patikrinamas naudojant galinį punktą, API raktą, API versiją ir diegimo pavadinimą.

## OpenAI

Naudokite OpenAI, kai tiesiogiai kviečiate OpenAI API.

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` yra būtinas, nes vertėjui API iškvietoms reikia aiškiai nurodyti pokalbių modelį.

Palikite `OPENAI_ORG_ID` ir `OPENAI_BASE_URL` nenustatytus, jei norite naudoti numatytąją sąranką. Organizacijos ID pridėkite tik jei jo reikia jūsų paskyrai, o bazinį URL – tik jei naudojate pasirinktinį galinį punktą. Nekopijuokite pasirenkamų parametrų vietaženklių reikšmių.

## Anthropic Claude

Naudokite Anthropic, kai tiesiogiai kviečiate Claude API. Sukurkite [Anthropic API raktą](https://platform.claude.com/docs/en/get-started) ir pasirinkite palaikomą [Claude modelio ID](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` ir `ANTHROPIC_MODEL` yra būtini. Nereikia nustatyti `CO_OP_TRANSLATOR_MODEL_CLIENT`; Agent Framework yra numatytoji posistemė.

Palikite `ANTHROPIC_BASE_URL` nenustatytą, jei naudojate Anthropic API. Nustatykite jį tik naudodami pasirinktinį galinį punktą.

`ANTHROPIC_MAX_TOKENS` pagal numatytuosius nustatymus nustatoma į `8192`– taip paliekama vietos daug žetonų naudojantiems raštams, pavyzdžiui, Meitei Mayek. Sumažinkite šią reikšmę, jei jūsų modelis arba su Anthropic suderinamas galinis punktas riboja išvestį iki mažesnės reikšmės.

## Azure AI Vision

Vaizdų vertimui pagal numatytuosius nustatymus naudojamas [GPT-6.1 Terra sistemoje Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Naudojamas Terra pokalbių diegimas arba, jei pasirinktas kitas tekstinis modelis, diegimas, pavadintas `gpt-6.1-terra`Nustatykite `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` jei naudojate pasirinktinį diegimą. Atskiri OCR raktai numatytosios nuostatos nekeičia.

Jei norite naudoti atskirą OCR, sukonfigūruokite Document Intelligence Read kartu su esamu tekstiniu teikėju (Azure OpenAI, OpenAI arba Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

Senasis teikėjas reikalauja `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`. Microsoft nutrauks Image Analysis 4.0 palaikymą **2028 m. rugsėjo 25 d.**. [Peržiūrėkite perkėlimo veiksmus](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Jei pasirinktas vaizdų vertimas naudojant `-img`, `images=True`arba nenustačius turinio tipo filtro, įrankis prieš pradėdamas vertimą patikrina Vision konfigūraciją.

## Keli kredencialų rinkiniai

Konfigūracijos sluoksnis palaiko kelis kredencialų rinkinius, prie kintamųjų pavadinimų pridedant tą patį indeksą:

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

Kiekvienas rinkinys turi būti užpildytas. Prieš tęsiant vertimą, būklės patikros metu parenkamas veikiantis rinkinys.

OpenAI ir Anthropic palaiko tą pačią priesagų naudojimo tvarką. Visų kredencialų rinkinio kintamųjų priesaga turi būti vienoda, įskaitant pasirenkamas reikšmes, pvz. `OPENAI_BASE_URL_1` arba `ANTHROPIC_BASE_URL_1`.

## Komandų reikalavimai

| Komanda arba API | Reikalingas LLM | Reikalingas Vision | Pastabos |
| --- | --- | --- | --- |
| `translate -md` | Taip | Ne | Verčia tik Markdown failus. |
| `translate -nb` | Taip | Ne | Verčia tik bloknotus. |
| `translate -img` | Taip | Taip | Verčia tik vaizdus. |
| `translate` nenurodžius tipo vėliavėlių | Taip | Taip | Pagal numatytuosius nustatymus įtraukiami Markdown failai, bloknotai ir vaizdai. |
| `evaluate` | Taip | Ne | Naudojamas LLM vertinimas, nebent `--fast` pasirinkta. |
| `migrate-links` | Ne | Ne | Atliekamas vietinis nuorodų perkėlimas nekviečiant teikėjo. |
| `co-op-review` | Ne | Ne | Atliekami deterministiniai vertimo struktūros, aktualumo, Markdown, bloknotų ir vietinių nuorodų patikrinimai. |
| `run_translation(markdown=True)` | Taip | Ne | Programinis Markdown vertimas. |
| `run_translation(images=True)` | Taip | Taip | Programinis vaizdų vertimas. |
| `run_review(...)` | Ne | Ne | Programinė deterministinė peržiūra. |

## Išvesties katalogai

Numatytoji tekstinio vertimo išvestis:

```text
translations/<language-code>/<source-relative-path>
```

Numatytoji išverstų vaizdų išvestis:

```text
translated_images/<language-code>/<source-relative-path>
```

Python API gali pakeisti šiuos katalogus naudodama `translations_dir` ir `image_dir`.