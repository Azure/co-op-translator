# AGENTS.md

## Projekto apžvalga

„Co-op Translator“ – „Python“ komandų eilutės įrankis ir „GitHub Actions“ darbo eiga, verčianti „Markdown“ failus, „Jupyter“ bloknotus ir paveikslėlių tekstą į kelias kalbas. Išvestis jis tvarko konkrečioms kalboms skirtuose aplankuose ir sinchronizuoja vertimus su šaltinio turiniu. Projektas sukurtas kaip „Poetry“ valdoma biblioteka su CLI įvesties taškais.

### Architektūros apžvalga

- CLI įvesties taškai (`translate`, `migrate-links`, `evaluate`) iškviečia vieningą CLI, kuris nukreipia į vertimo, nuorodų perkėlimo ir vertinimo procesus.
- Konfigūracijos įkėlimo programa nuskaito `.env` ir automatiškai aptinka LLM teikėją („Azure OpenAI“ arba „OpenAI“) ir, jei pageidaujama, sukonfigūruotą vaizdų vertimo teikėją.
- Vertimo pagrindas apdoroja „Markdown“ ir bloknotus; vaizdų teksto apdorojimo procesas ištraukia tekstą iš paveikslėlių, kai naudojama `-img` .
- Išvestis tvarkoma aplankuose `translations/<lang>/` tekstui ir `translated_images/` paveikslėliams, išlaikant pradinę struktūrą.

### Pagrindinės technologijos ir karkasai

- „Python“ 3.11–3.14, „Poetry“ paketams kurti
- CLI: `click`
- LLM/DI SDK: „Azure OpenAI“, „OpenAI“, „Semantic Kernel“, „Microsoft Agent Framework“
- Vaizdai: „Azure AI Vision“, „Document Intelligence Read“ arba „Azure OpenAI“
- HTTP ir duomenys: `httpx`, `pydantic`
- Vaizdų apdorojimas: `pillow`, `opencv-python`, `matplotlib`
- Įrankiai: `pytest`, `black`, `ruff`

## Sąrankos komandos

### Būtinosios sąlygos

- „Python“ 3.11–3.14
- „Azure“ prenumerata (neprivaloma, reikalinga „Azure AI“ paslaugoms)
- Interneto prieiga LLM/ir vaizdų API (pvz., „Azure OpenAI“/„OpenAI“, „Azure AI Vision“)

### A parinktis: „Poetry“ (rekomenduojama)

```bash
# From repository root
pip install poetry
poetry install

# Run any command via Poetry
poetry run translate --help
```

### B parinktis: pip/venv

```bash
# Create & activate virtual environment
python -m venv .venv
# Windows
.venv\\Scripts\\activate
# Linux/macOS
# source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# (Optional) Editable install for local development
pip install -e .
```

## Naudojimas galutiniams naudotojams

### „Docker“ (paskelbtas atvaizdas)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

Pastabos:
- Numatytasis įvesties taškas yra `translate`. Pakeiskite jį naudodami `--entrypoint migrate-links` nuorodoms perkelti.
- Įsitikinkite, kad GHCR paketo matomumas nustatytas į „Public“, kad būtų galima jį atsisiųsti anonimiškai.

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### Aplinkos konfigūracija

Sukurkite `.env` failą saugyklos šakniniame aplanke ir pateikite prisijungimo duomenis/pasirinkto kalbos modelio galinius punktus ir (pasirinktinai) vaizdų apdorojimo paslaugą. Konkretaus teikėjo sąrankos instrukcijas rasite `docs/azure-ai-setup.md`.

### Būtini aplinkos kintamieji

Turi būti sukonfigūruotas bent vienas LLM teikėjas. Norėdami versti paveikslėlius, sukonfigūruokite vaizdų apdorojimo teikėją.

- „Azure OpenAI“ (tekstui versti):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- „OpenAI“ (alternatyva tekstui versti):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (neprivaloma)
  - `OPENAI_CHAT_MODEL_ID` (būtina naudojant „OpenAI“ teikėją)
  - `OPENAI_BASE_URL` (neprivaloma; numatytoji reikšmė yra `https://api.openai.com/v1`)

- Naudodami pasirinkite vaizdų vertimo teikėją `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (numatytoji reikšmė) naudoja „GPT-6.1 Terra“ „Azure OpenAI“ aplinkoje ir atpažinimui, ir vertimui. Reikia pateikti vaizdo įvestį, naudoti JSON režimą ir nustatyti nedideles samprotavimo pastangas. Pasirinkus šį režimą, atskirų OCR prisijungimo duomenų nurodyti nereikia.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` parenka „Document Intelligence Read“ (`2024-11-30`). Tik aiškiai nurodžius `azure_computer_vision` naudojama pasenusi „Image Analysis“.
  - `AZURE_AI_SERVICE_API_KEY` (rekomenduojama) arba senoji `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

Pavyzdys `.env` fragmentas:

```bash
# Custom Terra deployment for image translation
AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME="<your-terra-deployment>"

# Azure OpenAI (primary option)
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<your-azure-openai>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"

# OpenAI (alternative option)
OPENAI_API_KEY="..."
OPENAI_ORG_ID="..."            # optional
OPENAI_CHAT_MODEL_ID="gpt-4o"   # required when using OpenAI
OPENAI_BASE_URL="https://api.openai.com/v1" # optional
```

Pastabos:

- Įrankis automatiškai aptinka galimą LLM teikėją; sukonfigūruokite „Azure OpenAI“ arba „OpenAI“.
- Atskiram OCR reikia abiejų `AZURE_AI_SERVICE_API_KEY` ir `AZURE_AI_SERVICE_ENDPOINT`.
- Jei trūks būtinų kintamųjų, CLI pateiks aiškų klaidos pranešimą.

## Kūrimo eiga

- Šaltinio kodas yra aplanke `src/co_op_translator`; testai – aplanke `tests/`.
- Pagrindinės CLI programos (įdiegiamos per įvesties taškus):

```bash
# Translate content to one or more languages (space‑separated codes)
translate -l "fr es de"

# Restrict by content type
translate -l "ja" -md            # only Markdown
translate -l "ko" -nb            # only notebooks
translate -l "zh" -md -img       # Markdown + images

# Update links in previously translated notebooks/Markdown
migrate-links -l "all" -y
```

Papildomos naudojimo instrukcijos pateiktos faile `docs/`.

## Testavimo instrukcijos

Testus vykdykite iš saugyklos šakninio aplanko. Kai kuriems testams gali reikėti API prisijungimo duomenų; prireikus juos praleiskite.

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

Pasirenkama aprėptis (reikalauja `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## Kodo stiliaus gairės

- Formatuoklis: „Black“ (sukonfigūruota faile `pyproject.toml`, eilučių ilgis – 88)
- Linteris: „Ruff“ (sukonfigūruotas faile `pyproject.toml`, eilučių ilgis – 120)
- Tipų tikrinimas: „mypy“ (konfigūracija yra; įjunkite, jei įdiegta)

Komandos:

```bash
# Via Poetry
poetry run black .
poetry run ruff check .
poetry run ruff check . --fix   # safe auto‑fixes

# Or with global tools
black .
ruff check .
```

„Python“ šaltinio kodą laikykite aplanke `src/`, testus – aplanke `tests/`, o paketo vardų srityje teikite pirmenybę aiškiems importams (`co_op_translator.*`).

## Kūrimas ir diegimas

Sukūrimo artefaktai skelbiami adresu `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

Palaikomas automatizavimas naudojant „GitHub Actions“; žr.:

- `docs/github-actions.md`

### Konteinerio atvaizdas (GHCR)

- Oficialus atvaizdas: `ghcr.io/azure/co-op-translator:<tag>`
- Žymos: `latest` (pagrindinėje šakoje), semantinės žymos, pvz., `vX.Y.Z`, ir `sha` žyma
- Kelios architektūros: `linux/amd64, linux/arm64` palaikoma naudojant „Buildx“
- „Dockerfile“ šablonas: priklausomybių ratus kurkite kūrimo etape (su `build-essential` ir `python3-dev`) vykdymo etape įdiekite iš vietinės ratų saugyklos (`pip install --no-index --find-links=/wheels`)
- Darbo eiga: `.github/workflows/docker-publish.yml` sukuria atvaizdus ir perkelia juos į GHCR

## Saugumo aspektai

- API raktus ir galinius punktus laikykite faile `.env` arba CI paslapčių saugykloje; niekada neįtraukite paslapčių į versijų valdymo sistemą.
- Versdami paveikslėlius, naudokite pasirinkto vaizdų apdorojimo teikėjo prisijungimo duomenis.
- Patikrinkite teikėjo kvotas/ir užklausų dažnio apribojimus, kai vykdomos didelės vertimų partijos.

## „Pull Request“ gairės

### Prieš pateikiant

1. **Išbandykite savo pakeitimus:**
   - Visiškai paleiskite paveiktus bloknotus
   - Patikrinkite, ar visos ląstelės vykdomos be klaidų
   - Įsitikinkite, kad išvestys tinkamos

2. **Dokumentacijos atnaujinimai:**
   - Atnaujinkite `README.md` jei pridedate naujų sąvokų
   - Sudėtingo kodo bloknotuose pridėkite komentarų
   - Įsitikinkite, kad „Markdown“ langeliuose paaiškinta jų paskirtis

3. **Failų pakeitimai:**
   - Venkite pateikti `.env` failus (naudokite `.env.example`)
   - Nedėkite į versijų valdymą `venv/` arba `__pycache__/` katalogų
   - Palikite bloknotų išvestis, jei jos padeda paaiškinti sąvokas
   - Pašalinkite laikinus failus ir atsargines bloknotų kopijas (`*-backup.ipynb`)

4. **Stilius ir formatavimas:**
   - Laikykitės stiliaus ir formatavimo gairių
   - Paleiskite `poetry run black .` ir `poetry run ruff check .` kad patikrintumėte stiliaus ir formatavimo problemas

5. **Pridėkite/atnaujinkite testus ir CLI žinyną:**
   - Keisdami veikimą pridėkite arba atnaujinkite testus
   - Užtikrinkite, kad CLI žinynas atitiktų pakeitimus


### Įsipareigojimo pranešimas ir sujungimo strategija

Pagal numatytuosius nustatymus naudojame „Squash and Merge“. Galutinis sujungimo į vieną įsipareigojimą pranešimas turi atitikti šį formatą:

```bash
<type>: <description> (#<PR number>)
```

Leidžiami tipai:
- `Docs` — dokumentacijos atnaujinimai
- `Build` — kūrimo sistema, priklausomybės, konfigūracija/CI
- `Core` — pagrindinės funkcijos ir galimybės (pvz., `src/co_op_translator/core`)

Pavyzdžiai:
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

Pastabos:
- PR pavadinimams dažnai automatiškai pridedamas prefiksas pagal žymas; patikrinkite, ar sugeneruotas prefiksas teisingas.

### PR pavadinimo formatas

Rinkitės aiškius ir glaustus pavadinimus. Pirmenybę teikite tokiai pačiai struktūrai kaip galutiniame sujungimo į vieną įsipareigojimą pranešime:
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## Derinimas ir trikčių šalinimas

- Dažnos problemos ir jų sprendimai: `docs/troubleshooting.md`
- Palaikomos kalbos ir pastabos (įskaitant šriftus/žinomos problemos): `docs/supported-languages.md`
- Jei bloknotuose kyla problemų dėl nuorodų, paleiskite iš naujo: `migrate-links -l "all" -y`

## Pastabos agentams

- Atkartojamai aplinkai rinkitės „Poetry“; kitu atveju naudokite `requirements.txt`.
- Kai CI aplinkoje iškviečiate CLI programas, reikiamas paslaptis pateikite kaip aplinkos kintamuosius arba `.env` įterpimą.
- Naudojant šią saugyklą monorepo projektuose, ji veikia kaip atskiras paketas; subpaketų koordinuoti nereikia.

- Patarimai dėl kelių architektūrų: palikite `linux/arm64` kai tiksliniai naudotojai yra ARM įrenginių naudotojai („Apple Silicon“/ARM serveriai) ; kitu atveju `linux/amd64` paprastumo dėlei pakanka tik vieno.
- Nukreipkite naudotojus į „Docker Quick Start“ dokumentaciją faile `README.md` jei jie renkasi konteinerius; dėl kabučių skirtumų pateikite „Bash“ ir „PowerShell“ variantus.