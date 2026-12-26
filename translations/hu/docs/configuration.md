# Konfiguráció

A Co-op Translatorhoz egy nyelvimodell-szolgáltató szükséges. A képek fordításához egy [képszolgáltató](#azure-ai-vision).

A konfiguráció beolvasása környezeti változókból történik. Helyi projektek esetén helyezze el őket egy `.env` fájlban a projekt gyökérkönyvtárában.

Az Azure-erőforrások beállításáról lásd: [Azure AI beállítása](azure-ai-setup.md).

## Helyi futtatókörnyezet beállítása

A CLI helyi futtatása előtt használjon virtuális környezetet. A Co-op Translator a Python 3.11–3.14 verzióit támogatja.

A CLI szokásos használatához telepítse a közzétett csomagot egy virtuális környezetbe:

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

### Fejlesztés a tárházban

A tárház fejlesztéséhez ehelyett telepítse a függőségeket a projekt gyökérkönyvtárából:

```bash
poetry install
poetry run translate --help
```

Miután a CLI elérhető, állítson be egy nyelvimodell-szolgáltatót a `.env`.

## Szolgáltató kiválasztása

Az eszköz automatikusan, az alábbi sorrendben észleli a szolgáltatókat:

1. Azure OpenAI
2. OpenAI
3. Anthropic

A fordításhoz szolgáltatói hitelesítő adatok szükségesek, kivéve az olyan előnézetek esetében, mint például `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`, valamint `run_review` determinisztikus karbantartási műveletek, és nem igényelnek szolgáltatói hitelesítő adatokat.

## Modellkliens-háttér

A Co-op Translator 0.22.0 verziójától kezdődően az Azure OpenAI, az OpenAI és az Anthropic alapértelmezés szerint a Microsoft Agent Frameworköt használja. A szokásos használathoz nincs szükség háttérbeállításra.

A Semantic Kernel kompatibilitási okokból átmenetileg továbbra is elérhető. Kifejezett kiválasztásához állítsa be:

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

A Semantic Kernel használata elavulási figyelmeztetést ad. A tervek szerint a csomag a Semantic Kernelt opcionális függőséggé teszi a 0.23.0 verzióban, majd a 0.24.0 verzióban eltávolítja az integrációt, a kompatibilitási eredményektől és a felhasználói visszajelzésektől függően. Az Anthropic használatához szükséges `agent-framework`; a kifejezett kiválasztása `semantic-kernel` Anthropic használata esetén konfigurációs hibát okoz. Az érvénytelen értékek a szolgáltatót használó fordító inicializálásakor hibát okoznak, nem pedig csendes visszaállást. Kövesse a bevezetés menetét, és jelezze az akadályokat itt: [GitHub-probléma #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

Akkor használja az Azure OpenAI-t, ha a modellje az Azure AI Foundryban vagy az Azure OpenAI Service-ben van üzembe helyezve.

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

A fordítás megkezdése előtt a kapcsolatellenőrzés az endpointot, az API-kulcsot, az API-verziót és az üzembe helyezés nevét használja.

## OpenAI

Akkor használja az OpenAI-t, ha közvetlenül az OpenAI API-t hívja.

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` azért szükséges, mert a fordítónak explicit chatmodellt kell megadni az API-hívásokhoz.

Hagyja `OPENAI_ORG_ID` és `OPENAI_BASE_URL` beállítatlanul az alapértelmezett konfigurációhoz. Szervezeti azonosítót csak akkor adjon meg, ha a fiókja igényli, alap-URL-t pedig csak egyéni végpont használatakor. Ne másolja át az opcionális beállítások helyőrző értékeit.

## Anthropic Claude

Akkor használja az Anthropicot, ha közvetlenül a Claude API-t hívja. Hozzon létre egy [Anthropic API-kulcsot](https://platform.claude.com/docs/en/get-started) és válasszon egy támogatott [Claude-modellazonosítót](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` és `ANTHROPIC_MODEL` kötelező. Nem kell beállítania a `CO_OP_TRANSLATOR_MODEL_CLIENT`; az Agent Framework az alapértelmezett háttér.

Hagyja `ANTHROPIC_BASE_URL` beállítatlanul az Anthropic API esetén. Csak egyéni végpont használatakor állítsa be.

`ANTHROPIC_MAX_TOKENS` alapértelmezés szerint `8192`, így marad hely az olyan, tokenekben sűrű szkriptek számára, mint a Meitei Mayek. Csökkentse az értéket, ha a modell vagy az Anthropic-kompatibilis végpont ennél alacsonyabb kimeneti korlátot szab.

## Azure AI Vision

A képek fordításánál alapértelmezés szerint a [GPT-6.1 Terra az Azure OpenAI-on](azure-ai-setup.md#translate-images-with-azure-openai). A Terra chat-üzembe helyezését használja, vagy más szövegmodell esetén az alábbi nevű üzembe helyezést: `gpt-6.1-terra`. Egyéni üzembe helyezéshez állítsa be a `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` értéket. A külön OCR-kulcsok nem módosítják az alapértelmezést.

Külön OCR-hez konfigurálja a Document Intelligence Read szolgáltatást a meglévő szövegszolgáltató mellett (Azure OpenAI, OpenAI vagy Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

A régi szolgáltatóhoz szükséges `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`. A Microsoft ekkor megszünteti az Image Analysis 4.0 szolgáltatást: **2028. szeptember 25.**. [Tekintse át az átállás lépéseit](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Ha a képek fordítása van kiválasztva a `-img`, `images=True`vagy tartalomtípus-szűrő nélkül, az eszköz a fordítás megkezdése előtt ellenőrzi a Vision konfigurációját.

## Több hitelesítőadat-készlet

A konfigurációs réteg több hitelesítőadat-készletet támogat, ha a változók nevéhez azonos indexű utótagot ad:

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

Minden készletnek teljesnek kell lennie. Az állapotellenőrzés kiválaszt egy működő készletet, mielőtt a fordítás folytatódna.

Az OpenAI és az Anthropic ugyanazt az utótag-konvenciót támogatja. Egy hitelesítőadat-készlet minden változójánál azonos utótagot használjon, beleértve az olyan opcionális értékeket is, mint a `OPENAI_BASE_URL_1` vagy a `ANTHROPIC_BASE_URL_1`.

## Parancskövetelmények

| Parancs vagy API | LLM szükséges | Vision szükséges | Megjegyzések |
| --- | --- | --- | --- |
| `translate -md` | Igen | Nem | Csak Markdown-fájlokat fordít. |
| `translate -nb` | Igen | Nem | Csak jegyzetfüzeteket fordít. |
| `translate -img` | Igen | Igen | Csak képeket fordít. |
| `translate` típusjelzők nélkül | Igen | Igen | Az alapértelmezett mód Markdown-fájlokat, jegyzetfüzeteket és képeket tartalmaz. |
| `evaluate` | Igen | Nem | LLM-értékelést használ, kivéve ha a `--fast` van kiválasztva. |
| `migrate-links` | Nem | Nem | Helyi hivatkozások áttelepítését végzi szolgáltatói hívások nélkül. |
| `co-op-review` | Nem | Nem | Determinisztikus fordítási struktúra-, frissességi, Markdown-, jegyzetfüzet- és helyihivatkozás-ellenőrzéseket futtat. |
| `run_translation(markdown=True)` | Igen | Nem | Programozott Markdown-fordítás. |
| `run_translation(images=True)` | Igen | Igen | Programozott képfájl-fordítás. |
| `run_review(...)` | Nem | Nem | Programozott, determinisztikus felülvizsgálat. |

## Kimeneti könyvtárak

Alapértelmezett szövegfordítási kimenet:

```text
translations/<language-code>/<source-relative-path>
```

Alapértelmezett lefordított kép kimenete:

```text
translated_images/<language-code>/<source-relative-path>
```

A Python API felülbírálhatja ezeket a könyvtárakat a következőkkel: `translations_dir` és `image_dir`.