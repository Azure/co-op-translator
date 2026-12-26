# Konfigureerimine

Co-op Translator vajab üht keelemudeli teenusepakkujat. Piltide tõlkimiseks on vaja ka [pilditeenuse pakkujat](#azure-ai-vision).

Konfiguratsioon loetakse keskkonnamuutujatest. Kohalike projektide puhul määrake need `.env` failis projekti juurkaustas.

Azure’i ressursi seadistamise kohta vaadake [Azure AI seadistamine](azure-ai-setup.md).

## Kohaliku käituskeskkonna seadistamine

Enne CLI kohalikku käivitamist kasutage virtuaalkeskkonda. Co-op Translator toetab Pythonit versioonist 3.11 kuni 3.14.

CLI tavapäraseks kasutamiseks installige avaldatud pakett virtuaalkeskkonda:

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

### Hoidla arendamine

Hoidla arendamiseks installige sõltuvused selle asemel projekti juurkaustast:

```bash
poetry install
poetry run translate --help
```

Kui CLI on saadaval, seadistage üks keelemudeli teenusepakkuja failis `.env`.

## Teenusepakkuja valimine

Tööriist tuvastab teenusepakkujad automaatselt järgmises järjekorras:

1. Azure OpenAI
2. OpenAI
3. Anthropic

Tõlkimiseks on vaja teenusepakkuja mandaate, välja arvatud eelvaadete puhul, näiteks `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`, ja `run_review` on deterministlikud hooldustoimingud ega vaja teenusepakkuja mandaate.

## Mudelipõhine klient

Alates Co-op Translatori versioonist 0.22.0 kasutavad Azure OpenAI, OpenAI ja Anthropic vaikimisi Microsoft Agent Frameworki. Tavakasutuseks pole taustsüsteemi seadet vaja.

Semantic Kernel on ühilduvuse tagamiseks ajutiselt endiselt saadaval. Selle selgesõnaliseks valimiseks määrake:

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

Semantic Kerneli kasutamisel väljastatakse aegumise hoiatus. Pakett plaanitakse muuta nii, et Semantic Kernel oleks versioonis 0.23.0 valikuline sõltuvus ja versioonis 0.24.0 integratsioon eemaldataks, olenevalt ühilduvustestide tulemustest ja kasutajate tagasisidest. Anthropic vajab `agent-framework`; Anthropicuga selgesõnaliselt valides `semantic-kernel` tekib konfiguratsiooniviga. Vigased väärtused põhjustavad vea teenusepakkujat kasutava tõlkija lähtestamisel, mitte ei vii vaikselt tagasi vaikevalikule. Jälgige juurutamist ja teatage takistustest siin: [GitHubi probleem #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

Kasutage Azure OpenAI-d, kui teie mudel on juurutatud Azure AI Foundrys või Azure OpenAI Service’is.

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Ühenduvust kontrollitakse enne tõlkimise alustamist lõpp-punkti, API-võtme, API versiooni ja juurutuse nime abil.

## OpenAI

Kasutage OpenAI-d, kui helistate otse OpenAI API-le.

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` on nõutav, sest tõlkija vajab API-kutsete jaoks selgesõnaliselt määratud vestlusmudelit.

Jätke `OPENAI_ORG_ID` ja `OPENAI_BASE_URL` vaikehäälestuse korral määramata. Lisage organisatsiooni ID ainult siis, kui teie konto seda vajab, või baasaadress ainult kohandatud lõpp-punkti kasutamisel. Ärge kopeerige valikuliste seadete kohatäitjaid.

## Anthropic Claude

Kasutage Anthropicut, kui helistate otse Claude API-le. Looge [Anthropicu API-võti](https://platform.claude.com/docs/en/get-started) ja valige toetatud [Claude’i mudeli ID](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` ja `ANTHROPIC_MODEL` on nõutavad. Te ei pea määrama `CO_OP_TRANSLATOR_MODEL_CLIENT`; Agent Framework on vaikimisi taustsüsteem.

Jätke `ANTHROPIC_BASE_URL` Anthropicu API kasutamisel määramata. Määrake see ainult kohandatud lõpp-punkti kasutamisel.

`ANTHROPIC_MAX_TOKENS` vaikeväärtus on `8192`, mis jätab ruumi suure märgitihedusega skriptidele, näiteks Meitei Mayekile. Vähendage seda, kui teie mudel või Anthropicuga ühilduv lõpp-punkt piirab väljundit sellest väiksemaks.

## Azure AI Vision

Piltide tõlkimisel kasutatakse vaikimisi [Azure OpenAI mudelit GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai). Kasutatakse Terra vestlusmudeli juurutust või muu tekstimudeli korral juurutust nimega `gpt-6.1-terra`. Määrake `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` kohandatud juurutuse jaoks. Eraldi OCR-võtmed vaikevalikut ei muuda.

Eraldi OCR-i kasutamiseks seadistage Document Intelligence Read olemasoleva tekstiteenusepakkuja kõrvale (Azure OpenAI, OpenAI või Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

Pärandteenusepakkuja vajab `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`. Microsoft lõpetab Image Analysis 4.0 kasutamise kuupäeval **25. septembril 2028**. [Vaadake migratsiooni juhiseid](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Kui piltide tõlkimine on valitud koos `-img`, `images=True`või sisutüübi filtrita, kontrollib tööriist enne tõlkimise algust Visioni konfiguratsiooni.

## Mitu mandaadikomplekti

Konfiguratsioonikiht toetab mitut mandaadikomplekti, kui muutujatele lisatakse sama indeksiga järelliide:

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

Iga komplekt peab olema täielik. Tervisekontroll valib enne tõlkimise jätkamist toimiva komplekti.

OpenAI ja Anthropic toetavad sama järelliidete kokkulepet. Hoidke mandaadikomplekti kõik muutujad sama järelliitega, sealhulgas valikulised väärtused, näiteks `OPENAI_BASE_URL_1` või `ANTHROPIC_BASE_URL_1`.

## Käskude nõuded

| Käsk või API | LLM vajalik | Vision vajalik | Märkused |
| --- | --- | --- | --- |
| `translate -md` | Jah | Ei | Tõlgib ainult Markdowni. |
| `translate -nb` | Jah | Ei | Tõlgib ainult märkmikke. |
| `translate -img` | Jah | Jah | Tõlgib ainult pilte. |
| `translate` ilma tüübivalikuteta | Jah | Jah | Vaikerežiim hõlmab Markdowni, märkmikke ja pilte. |
| `evaluate` | Jah | Ei | Kasutab LLM-i hindamist, kui pole valitud `--fast` . |
| `migrate-links` | Ei | Ei | Teeb kohalike linkide migratsiooni ilma teenusepakkujat kasutamata. |
| `co-op-review` | Ei | Ei | Käivitab deterministlikud tõlke struktuuri, ajakohasuse, Markdowni, märkmike ja kohalike linkide kontrollid. |
| `run_translation(markdown=True)` | Jah | Ei | Markdowni programmiliseks tõlkimiseks. |
| `run_translation(images=True)` | Jah | Jah | Piltide programmiliseks tõlkimiseks. |
| `run_review(...)` | Ei | Ei | Programmiliseks deterministlikuks ülevaatuseks. |

## Väljundkaustad

Vaikimisi teksttõlke väljund:

```text
translations/<language-code>/<source-relative-path>
```

Vaikimisi tõlgitud pildi väljund:

```text
translated_images/<language-code>/<source-relative-path>
```

Pythoni API võimaldab need kaustad asendada parameetritega `translations_dir` ja `image_dir`.