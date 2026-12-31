# Azure AI beállítása

Ezzel az útmutatóval beállíthatja az Azure OpenAI-t szövegek és képek fordításához, vagy hozzáadhat egy külön OCR-szolgáltatást.

## Migrálás az Azure Vision Image Analysis szolgáltatásról

!!! warning "Az Azure Vision Image Analysis 4.0 2028. szeptember 25-én megszűnik"
    A Microsoft [kivezetésre jelölte az Image Analysis 4.0-t](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview-image-analysis). A kérések a kivezetés után sikertelenek lesznek. A szolgáltató ideiglenes megtartásához állítsa be kifejezetten a következőt: `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision` és tartsa meg az Azure AI-szolgáltatás hitelesítő adatait.

A 0.25.0-s verziótól kezdődően, ha nincs megadva szolgáltató, vagy az értéke üres, a rendszer ezt választja: **GPT-6.1 Terra az Azure OpenAI-on**. Ez a teljes képet elküldi a beállított Azure OpenAI-erőforrásnak, akkor is, ha külön OCR-kulcsok is meg vannak adva. Frissítés előtt ellenőrizze az adatkezelési követelményeket és az üzembe helyezést. Ez érinti a `translate -img`tartalomjelzők nélküli futtatásokat, valamint azokat az API-munkafolyamatokat, amelyek képeket fordítanak. A csak szöveget feldolgozó futtatásokat nem érinti.

Válasszon az alábbi lehetőségek közül a projekt `.env` fájljában vagy a fordítási lépés `env` fájljában a GitHub Actions szolgáltatásban.

| Szolgáltató | Állítsa be ezt: `CO_OP_TRANSLATOR_VISION_PROVIDER` értékre: | Ellenőrizendő |
| --- | --- | --- |
| [GPT-6.1 Terra az Azure OpenAI-on](#translate-images-with-azure-openai) | `azure_openai` (alapértelmezett) | Állítsa be a Terra üzembe helyezését. Nincs szükség külön OCR-kulcsra vagy -végpontra. |
| [Document Intelligence Read](#configure-separate-image-ocr) | `azure_document_intelligence` | Tartsa meg a szövegmodellt. Ellenőrizze, hogy a mögötte lévő erőforrás `AZURE_AI_SERVICE_ENDPOINT` támogatja-e a Read szolgáltatást, és hogy a kulcs ehhez az erőforráshoz tartozik-e. |


A Microsoft [OCR-migrálási útmutatója](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options) a Document Intelligence szolgáltatást alternatívaként sorolja fel. A teljes munkafolyamat átállítása előtt tesztelje az új szolgáltatót egy friss képpel. A meglévő fordítások a gyorsítótárból újra felhasználhatók.

## Előfeltételek

- Azure-előfizetés.
- Engedély Azure AI-erőforrások és modelltelepítések létrehozásához vagy használatához.
- Hozzáférés a választott szolgáltatóhoz szükséges Azure-erőforrásokhoz.

## Azure AI-projekt létrehozása

1. Nyissa meg az [Azure AI Foundry](https://ai.azure.com).
2. alkalmazást, majd hozzon létre vagy válasszon ki egy projektet.
3. Hozzon létre vagy válasszon ki egy AI-hubot a projekthez.
4. A létrehozás után nyissa meg a projekt áttekintő oldalát.

## Azure OpenAI-modell üzembe helyezése

1. A projektben nyissa meg a **Models + endpoints**.
2. részt, majd válassza a **Deploy model**.
3. lehetőséget. Válassza a `gpt-6.1-terra` lehetőséget az alapértelmezett képi munkafolyamathoz, vagy a szöveghez használni kívánt modellt.
4. Helyezze üzembe a modellt.
5. Jegyezze fel a végpontot, az üzembe helyezés nevét, a modell nevét, az API-kulcsot és az API-verziót.

!!! note
    Az Azure OpenAI API-verziója különbözik az Azure AI Foundryban megjelenített modellverziótól. Válasszon az üzembe helyezés által támogatott API-verziót.

## Képek fordítása az Azure OpenAI használatával

Ha a `AZURE_OPENAI_MODEL_NAME=gpt-6.1-terra`van beállítva, a képek a csevegési üzembe helyezést használják. Másik szövegmodell esetén a képek alapértelmezés szerint az azonos Azure-erőforráson található `gpt-6.1-terra` nevű üzembe helyezést használják. Bármelyik név felülbírálásához állítsa be a `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` értékét. Számozott hitelesítőadat-készletek esetén használja a megfelelő utótagot, például: `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME_1`. Ez a beállítás soha nem módosítja a szövegfordítást. A Co-op Translator nem hoz létre üzembe helyezéseket, és nem vált automatikusan szolgáltatót.

Olyan üzembe helyezést használjon, amely támogatja a képbemenetet, a JSON-objektumként megadott válaszokat és az alacsony gondolkodási erőfeszítést az Azure OpenAI v1 Chat Completions végponton. Az alábbi példa a GPT-6.1 Terra modellt használja. Cserélje le az üzembe helyezés nevét a Foundryban választott névre.

```bash
# Default image provider, no selector required
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Futtassa a `translate -l ko -img --root-dir ./sample-images --concurrency 1` parancsot egy kis mappán, amely friss képeket tartalmaz. A rendszer a forrás alapján gyorsítótárazza a meglévő fordításokat, ezért a szolgáltatóváltás önmagában nem frissíti őket.

- Ez az üzemmód a teljes első képkockát elküldi a beállított Azure OpenAI-üzembe helyezésnek. Kihagyhatja a külön OCR beállítását, és elhagyhatja a `AZURE_AI_SERVICE_*`értéket. Hagyja meg az API-verziót a szokásos Azure OpenAI-konfigurációhoz és az állapotellenőrzéshez.
- Az indítási ellenőrzések után – beleértve egy kis képen végzett próbát is – képenként és célnyelvenként egy kérés adja vissza a forrásszöveget, a fordítást és a téglalapokat. A számozott hitelesítőadat-készletre való visszaállás további kéréseket eredményezhet. Minden üzembe helyezésnek ugyanazokat a képességeket kell támogatnia.
- A megjelenítő változatlanul hagyja a fel nem ismert szöveget. A hiányzó, érvénytelen vagy összeomlott téglalapok, illetve a hiányos válaszok miatt a rendszer mentés előtt hibásnak jelöli a képet. A kifejezetten megadott üres lista megőrzi az eredetit.
- Közzététel előtt ellenőrizze az eredményeket. A kis címkék, az elforgatott szövegek, a sortörésekkel tagolt mondatok és a közeli ikonok akkor is rossz helyre kerülhetnek, ha a szavak helyesek.

## Külön képi OCR beállítása

A képek fordításakor a rendszer kinyeri a szöveget és a képpontokból álló sokszögeket, lefordítja a szöveget, majd a lefordított sorokat visszailleszti a forrásképbe. Nem generálja újra a teljes képet.

A külön OCR opcionális használatához válassza a **Document Intelligence Read** szolgáltatást a következő API-verzióval: `2024-11-30`. Használjon Document Intelligence-erőforrást vagy olyan Foundry-/Azure AI Services-erőforrást, amely támogatja ezt az API-t. Válassza ki a `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`beállítással. Az OCR hitelesítő adatai ugyanazokat az alábbi `AZURE_AI_SERVICE_*` változókat használják, beleértve a számozott tartalék készleteket is.

A forrásként megadott PNG-, JPEG- és WebP-képeket az OCR-hez PNG-formátumúvá alakítjuk anélkül, hogy módosítanánk a megjelenítő képpontrácsát. A meglévő megjelenítőhöz hasonlóan animált képek esetén is csak az első képkockát fordítjuk le.

A Document Intelligence kiválasztásakor a rendszer közvetlenül ellenőrzi a Read szolgáltatással való kapcsolatot.

Az Azure AI-projektben keresse meg az Azure AI Services kulcsát és végpontját.

![Az Azure AI-szolgáltatás adatainak megkeresése](../../../docs/assets/find-azure-ai-info.png)

Jegyezze fel a következőket:

- Azure AI Service-végpont
- Azure AI Service API-kulcs

## Környezeti változók

Adja hozzá a hitelesítő adatokat a következőhöz: `.env` fájl vagy CI-titkok.

```bash
# Separate OCR with Document Intelligence Read
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"

# Example text provider for translating extracted lines
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

A szövegmodell továbbra is konfigurálható: a Terra csak példa, nem kötelezően használandó modell. A Luna használatához állítsa a modell- és üzembehelyezési változókat az elérhető Luna-üzembe helyezésre. A kiválasztott üzembe helyezésnek támogatnia kell a strukturált fordítási kimenetet, és meg kell őriznie az OCR minden sorához tartozó kimenetet.

Azt is megteheti, hogy megtartja a `azure_openai` beállítást, és ugyanazokat a `AZURE_AI_SERVICE_*` hitelesítő adatokat tartalékként konfigurálja. Ha az Azure OpenAI érvénytelen vagy csonka képi választ ad vissza, a Co-op Translator csak az adott képet és nyelvet próbálja újra a Document Intelligence Read szolgáltatással, majd kis kötegekben lefordítja a kinyert sorokat. OCR-hitelesítő adatok nélkül a rendszer az eredeti válasz hibáját jelzi.

Először futtasson egy kis képekre korlátozott fordítást:

```bash
translate -l ko -img --root-dir ./sample-images --concurrency 1
```

A sikertelen képeket hibaként jelzi a rendszer, és a CLI nem nulla kilépési kóddal, részleges hibát jelző állapottal fejezi be a futást. Ezeket nem helyettesíti az eredetinek látszó, sikeresnek tűnő másolatokkal, és a következő futáskor újra megpróbálja feldolgozni őket. A sikeres, felismert szöveget nem tartalmazó képek megőrizhetik az eredetit. Az egyértelmű sikerállapot rögzítésének bevezetése előtt létrejött képi metaadatokat a rendszer egyszer újra feldolgozza, mivel a régebbi metaadatok sikertelen, eredeti képre visszaálló feldolgozást is jelezhetnek.

A Co-op Translator emellett támogatja az opcionális tartalék hitelesítőadat-készleteket. Készítsen másolatot egy teljes szolgáltatói készletről, és használjon olyan utótagokat, mint a `_1` vagy a `_2`; a tartalék készlet minden változójának ugyanazt az utótagot kell használnia.

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"
```

## Következő lépések

- Térjen vissza a [Konfiguráció](configuration.md) részhez a helyi vagy CI-környezeti változók beállításához.
- A fordítási parancsokhoz használja a [CLI-referencia](cli.md) részt.
- A fordítási pull requestek automatizálásához használja a [GitHub Actions](github-actions.md) szolgáltatást.