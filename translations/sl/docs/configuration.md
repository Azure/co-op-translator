# Konfiguracija

Co-op Translator potrebuje vsaj enega ponudnika jezikovnih modelov. Za prevajanje slik je potreben tudi [ponudnik slik](#azure-ai-vision).

Konfiguracija se bere iz spremenljivk okolja. Za lokalne projekte jih shranite v `.env` datoteko v korenski mapi projekta.

Za nastavitev vira Azure glejte [Nastavitev Azure AI](azure-ai-setup.md).

## Nastavitev lokalnega izvajalnega okolja

Pred lokalnim zagonom CLI uporabite navidezno okolje. Co-op Translator podpira Python od različice 3.11 do 3.14.

Za običajno uporabo CLI namestite objavljeni paket v navidezno okolje:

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

Za razvoj repozitorija namesto tega namestite odvisnosti iz korenske mape projekta:

```bash
poetry install
poetry run translate --help
```

Ko je CLI na voljo, konfigurirajte enega ponudnika jezikovnih modelov v `.env`.

## Izbira ponudnika

Orodje samodejno zazna ponudnike v tem vrstnem redu:

1. Azure OpenAI
2. OpenAI
3. Anthropic

Prevajanje zahteva poverilnice ponudnika, razen pri predogledih, kot je `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`, in `run_review` so deterministična vzdrževalna opravila in ne zahtevajo poverilnic ponudnika.

## Zaledni sistem odjemalca modela

Od različice Co-op Translator 0.22.0 Azure OpenAI, OpenAI in Anthropic privzeto uporabljajo Microsoft Agent Framework. Za običajno uporabo ni treba nastaviti zalednega sistema.

Semantic Kernel je zaradi združljivosti začasno še na voljo. Če ga želite izrecno izbrati, nastavite:

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

Uporaba Semantic Kernel sproži opozorilo o opuščanju. V skladu z rezultati preverjanja združljivosti in povratnimi informacijami uporabnikov je predvideno, da bo paket v različici 0.23.0 Semantic Kernel prestavil med neobvezne odvisnosti, v različici 0.24.0 pa odstranil integracijo. Anthropic zahteva `agent-framework`; če izrecno izberete `semantic-kernel` z Anthropic, pride do napake v konfiguraciji. Neveljavne vrednosti povzročijo napako med inicializacijo prevajalnika, ki uporablja ponudnika, namesto da bi orodje tiho uporabilo nadomestno možnost. Spremljajte uvajanje in prijavite težave v [težavi na GitHubu #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

Azure OpenAI uporabite, če je vaš model uveden v Azure AI Foundry ali Azure OpenAI Service.

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Pred začetkom prevajanja preverjanje povezljivosti uporabi končno točko, ključ API-ja, različico API-ja in ime uvedbe.

## OpenAI

OpenAI uporabite za neposredno klicanje API-ja OpenAI.

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` je obvezen, ker prevajalnik za klice API-ja potrebuje izrecno določen klepetalni model.

Pustite `OPENAI_ORG_ID` in `OPENAI_BASE_URL` nenastavljena za privzeto nastavitev. ID organizacije dodajte le, če ga vaš račun potrebuje, osnovni URL pa le, kadar uporabljate domeno po meri. Vrednosti nadomestnih nastavitev za neobvezne nastavitve ne kopirajte.

## Anthropic Claude

Anthropic uporabite za neposredno klicanje API-ja Claude. Ustvarite [ključ API-ja Anthropic](https://platform.claude.com/docs/en/get-started) in izberite podprt [ID modela Claude](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` in `ANTHROPIC_MODEL` sta obvezna. Nastaviti vam ni treba `CO_OP_TRANSLATOR_MODEL_CLIENT`; Agent Framework je privzeti zaledni sistem.

Pustite `ANTHROPIC_BASE_URL` nenastavljeno za API Anthropic. Nastavite ga le, kadar uporabljate domeno po meri.

`ANTHROPIC_MAX_TOKENS` je privzeto nastavljeno na `8192`, kar omogoča uporabo pisav, ki porabijo veliko žetonov, kot je Meitei Mayek. Vrednost znižajte, če vaš model ali končna točka, združljiva z Anthropic, omejuje izhod na manjšo vrednost.

## Azure AI Vision

Prevajanje slik privzeto uporablja [GPT-6.1 Terra v Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Uporablja uvedbo klepetalnega modela Terra ali pa pri drugem besedilnem modelu uvedbo z imenom `gpt-6.1-terra`. Za uvedbo po meri nastavite `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` . Ločeni ključi OCR ne spremenijo privzete nastavitve.

Za ločeni OCR poleg obstoječega ponudnika besedilnih modelov konfigurirajte Document Intelligence Read (Azure OpenAI, OpenAI ali Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

Podedovani ponudnik zahteva `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`. Microsoft bo ukinil Image Analysis 4.0 dne **25. septembra 2028**. [Oglejte si korake za selitev](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Če je za prevajanje slik izbran `-img`, `images=True`ali če ni filtra vrste vsebine, orodje pred začetkom prevajanja preveri konfiguracijo Vision.

## Več naborov poverilnic

Konfiguracijska plast podpira več naborov poverilnic tako, da se spremenljivkam doda pripona z enakim indeksom:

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

Vsak nabor mora biti popoln. Preverjanje stanja pred nadaljevanjem prevajanja izbere nabor, ki deluje.

OpenAI in Anthropic podpirata enako pravilo pripon. Vse spremenljivke v naboru poverilnic ohranite z enako pripono, tudi neobvezne vrednosti, kot sta `OPENAI_BASE_URL_1` ali `ANTHROPIC_BASE_URL_1`.

## Zahteve ukazov

| Ukaz ali API | Potreben LLM | Potreben Vision | Opombe |
| --- | --- | --- | --- |
| `translate -md` | Da | Ne | Prevaja samo Markdown. |
| `translate -nb` | Da | Ne | Prevaja samo zvezke. |
| `translate -img` | Da | Da | Prevaja samo slike. |
| `translate` brez zastavic za vrsto | Da | Da | Privzeti način vključuje Markdown, zvezke in slike. |
| `evaluate` | Da | Ne | Uporablja vrednotenje LLM, razen če `--fast` je izbrano. |
| `migrate-links` | Ne | Ne | Izvede lokalno selitev povezav brez klicev ponudnika. |
| `co-op-review` | Ne | Ne | Izvede deterministična preverjanja strukture prevoda, ažurnosti, Markdowna, zvezkov in lokalnih povezav. |
| `run_translation(markdown=True)` | Da | Ne | Programski prevod Markdowna. |
| `run_translation(images=True)` | Da | Da | Programski prevod slik. |
| `run_review(...)` | Ne | Ne | Programski deterministični pregled. |

## Izhodni imeniki

Privzeti izhod za prevod besedila:

```text
translations/<language-code>/<source-relative-path>
```

Privzeti izhod za prevedene slike:

```text
translated_images/<language-code>/<source-relative-path>
```

API Python lahko preglasi te imenike z `translations_dir` in `image_dir`.