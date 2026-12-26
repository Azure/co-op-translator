# Määritys

Co-op Translator tarvitsee yhden kielimallipalveluntarjoajan. Kuvien kääntäminen edellyttää myös [kuvapalveluntarjoajaa](#azure-ai-vision).

Määritykset luetaan ympäristömuuttujista. Paikallisissa projekteissa lisää ne `.env` tiedostoon projektin juureen.

Azure-resurssien määrittämisestä kerrotaan kohdassa [Azure AI:n määritys](azure-ai-setup.md).

## Paikallisen suoritusympäristön määrittäminen

Käytä virtuaaliympäristöä ennen CLI:n suorittamista paikallisesti. Co-op Translator tukee Python-versioita 3.11–3.14.

Tavallista CLI-käyttöä varten asenna julkaistu paketti virtuaaliympäristöön:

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

### Tietovaraston kehittäminen

Asenna tietovaraston kehittämistä varten riippuvuudet sen sijaan projektin juuresta:

```bash
poetry install
poetry run translate --help
```

Kun CLI on käytettävissä, määritä kielimallipalveluntarjoaja kohdassa `.env`.

## Palveluntarjoajan valinta

Työkalu tunnistaa palveluntarjoajat automaattisesti tässä järjestyksessä:

1. Azure OpenAI
2. OpenAI
3. Anthropic

Kääntäminen edellyttää palveluntarjoajan tunnistetietoja, lukuun ottamatta esikatseluja, kuten `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`, ja `run_review` ovat deterministisiä ylläpitotoimintoja, eivätkä ne edellytä palveluntarjoajan tunnistetietoja.

## Malliasiakasohjelman taustajärjestelmä

Co-op Translatorin versiosta 0.22.0 alkaen Azure OpenAI, OpenAI ja Anthropic käyttävät oletusarvoisesti Microsoft Agent Frameworkia. Tavallisessa käytössä taustajärjestelmää ei tarvitse määrittää.

Semantic Kernel on tilapäisesti käytettävissä yhteensopivuussyistä. Voit valita sen nimenomaisesti määrittämällä:

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

Semantic Kernelin käyttö tuottaa vanhentumisvaroituksen. Paketti on tarkoitus siirtää käyttämään Semantic Kerneliä valinnaisena riippuvuutena versiossa 0.23.0 ja integraatio on tarkoitus poistaa versiossa 0.24.0 yhteensopivuustulosten ja käyttäjäpalautteen perusteella. Anthropic edellyttää määritystä `agent-framework`; Anthropicille nimenomaisesti valittu `semantic-kernel` aiheuttaa määritysvirheen. Virheelliset arvot aiheuttavat virheen palveluntarjoajaa käyttävän kääntäjän alustuksessa sen sijaan, että ne palautuisivat huomaamatta oletusasetuksiin. Seuraa käyttöönottoa ja ilmoita esteistä kohdassa [GitHub-ongelma #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

Käytä Azure OpenAIta, kun mallisi on otettu käyttöön Azure AI Foundryssa tai Azure OpenAI Servicessä.

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Yhteystarkistus käyttää päätepistettä, API-avainta, API-versiota ja käyttöönoton nimeä ennen kääntämisen aloittamista.

## OpenAI

Käytä OpenAIta, kun kutsut OpenAI APIa suoraan.

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` vaaditaan, koska kääntäjä tarvitsee API-kutsuja varten erikseen määritetyn keskustelumallin.

Jätä `OPENAI_ORG_ID` ja `OPENAI_BASE_URL` määrittämättä oletusasetuksia varten. Lisää organisaation tunnus vain, jos tilisi sitä tarvitsee, ja perus-URL-osoite vain mukautettua päätepistettä käytettäessä. Älä kopioi valinnaisten asetusten paikkamerkkien arvoja.

## Anthropic Claude

Käytä Anthropicia, kun kutsut Claude APIa suoraan. Luo [Anthropic API -avain](https://platform.claude.com/docs/en/get-started) ja valitse tuettu [Claude-mallitunnus](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` ja `ANTHROPIC_MODEL` ovat pakollisia. Sinun ei tarvitse määrittää asetusta `CO_OP_TRANSLATOR_MODEL_CLIENT`; Agent Framework on oletusarvoinen taustajärjestelmä.

Jätä `ANTHROPIC_BASE_URL` määrittämättä Anthropic APIa varten. Määritä se vain mukautettua päätepistettä käytettäessä.

`ANTHROPIC_MAX_TOKENS` oletusarvo on `8192`, jolloin tilaa jää merkkejä tiheästi sisältäville kirjoitusjärjestelmille, kuten Meitei Mayekille. Pienennä arvoa, jos mallisi tai Anthropic-yhteensopiva päätepiste rajoittaa tulostetta tätä pienemmäksi.

## Azure AI Vision

Kuvien kääntämisessä käytetään oletusarvoisesti [GPT-6.1 Terraa Azure OpenAIssa](azure-ai-setup.md#translate-images-with-azure-openai). Se käyttää Terra-keskustelumallin käyttöönottoa tai muun tekstimallin tapauksessa käyttöönottoa nimeltä `gpt-6.1-terra`. Määritä `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` mukautettua käyttöönottoa varten. Erilliset OCR-avaimet eivät muuta oletusarvoa.

Määritä erillistä OCR:ää varten Document Intelligence Read nykyisen tekstipalveluntarjoajasi rinnalle (Azure OpenAI, OpenAI tai Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

Vanha palveluntarjoaja edellyttää asetusta `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`. Microsoft poistaa Image Analysis 4.0:n käytöstä **25. syyskuuta 2028**. [Tutustu siirtymisohjeisiin](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Jos kuvien kääntäminen valitaan asetuksen `-img`, `images=True`kanssa tai ilman sisältötyypin suodatinta, työkalu tarkistaa Vision-määritykset ennen kääntämisen aloittamista.

## Useita tunnistetietojoukkoja

Määrityskerros tukee useita tunnistetietojoukkoja lisäämällä muuttujien perään saman indeksin:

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

Jokaisen joukon on oltava täydellinen. Terveystarkistus valitsee toimivan joukon ennen kääntämisen jatkamista.

OpenAI ja Anthropic tukevat samaa jälkiliitekäytäntöä. Pidä tunnistetietojoukon kaikkien muuttujien jälkiliite samana myös valinnaisissa arvoissa, kuten `OPENAI_BASE_URL_1` tai `ANTHROPIC_BASE_URL_1`.

## Komentojen vaatimukset

| Komento tai API | LLM vaaditaan | Vision vaaditaan | Huomautukset |
| --- | --- | --- | --- |
| `translate -md` | Kyllä | Ei | Kääntää vain Markdown-tiedostoja. |
| `translate -nb` | Kyllä | Ei | Kääntää vain muistikirjoja. |
| `translate -img` | Kyllä | Kyllä | Kääntää vain kuvia. |
| `translate` ilman tyyppilippuja | Kyllä | Kyllä | Oletustila sisältää Markdown-tiedostot, muistikirjat ja kuvat. |
| `evaluate` | Kyllä | Ei | Käyttää LLM-arviointia, ellei `--fast` ole valittuna. |
| `migrate-links` | Ei | Ei | Suorittaa linkkien paikallisen siirron ilman palveluntarjoajakutsuja. |
| `co-op-review` | Ei | Ei | Suorittaa deterministiset käännösrakenteen, ajantasaisuuden, Markdownin, muistikirjojen ja paikallisten linkkien tarkistukset. |
| `run_translation(markdown=True)` | Kyllä | Ei | Ohjelmallinen Markdown-käännös. |
| `run_translation(images=True)` | Kyllä | Kyllä | Ohjelmallinen kuvien kääntäminen. |
| `run_review(...)` | Ei | Ei | Ohjelmallinen deterministinen tarkistus. |

## Tulostehakemistot

Tekstikäännöksen oletustuloste:

```text
translations/<language-code>/<source-relative-path>
```

Käännettyjen kuvien oletustuloste:

```text
translated_images/<language-code>/<source-relative-path>
```

Python APIlla nämä hakemistot voidaan ohittaa asetuksilla `translations_dir` ja `image_dir`.