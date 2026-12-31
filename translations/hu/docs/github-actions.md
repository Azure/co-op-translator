# GitHub Actions

Akkor használja a GitHub Actionst, ha azt szeretné, hogy egy tároló automatikusan lefordítsa a módosított dokumentációt, és a létrehozott kimenetekkel pull requestet nyisson.

Kezdje a szabványos `GITHUB_TOKEN` beállítással, beleértve azokat a szervezeti tárolókat is, ahol ezt a szabályzat engedélyezi. Lásd: [GitHub App beállítása](#github-app-setup) , ha a szervezet App-identitást követel meg, vagy automatikusan el szeretné indítani a későbbi munkafolyamatokat.

**Emberi szerkesztések:** ezek a munkafolyamatok teljes egészében újrafordítják a módosított forrásfájlokat, és felülírhatják a fordításaikban szerkesztett szövegezést. Egyesítés előtt tekintse át az egyes PR-eket. A Markdown blokkszintű megőrzéséhez, az elfogadott szerkesztések megtartása érdekében, egyéni integráció szükséges a következővel: [Python API fordításiállapot-szolgáltató](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Az első README-fordítási PR

Kezdje egy gyökérszintű `README.md` fájllal és egy célnyelvvel. Ez a munkafolyamat kizárólag Markdown-fájlokat fordít, ezért nincs szükség az Azure AI Visionre.

1. Másolja [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([a sablon megtekintése a GitHubon](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) ide `.github/workflows/translate-readme.yml` abba a tárolóba, amelyet le szeretne fordítani, majd véglegesítse az alapértelmezett ágba. A sablon a gyökérszintű Actiont használja innen: `Azure/co-op-translator@main`, amely ugyanabból a forrás-referenciából telepíti a CLI-t. A reprodukálható futtatásokhoz rögzítsen egy ellenőrzött véglegesítést.
2. Nyissa meg a **Műveletek > README fordítása > Munkafolyamat futtatása**, válasszon nyelvet, és hagyja bejelölve a **Csak előnézet** lehetőséget. Tekintse át az előnézeti lépés tokenbecslését. Az előnézet nem hív meg modell-szolgáltatókat, nem ír fordításokat, és nem hoz létre PR-t.
3. Adja hozzá egy [szöveges szolgáltató](#prerequisites)titkait, és engedélyezze a **A GitHub Actions létrehozhat és jóváhagyhat pull requesteket** beállítást itt: **Beállítások > Műveletek > Általános**. A sablon a következő engedélyeket kéri: `contents: write` és `pull-requests: write` a feladatához; nem kell módosítania az összes munkafolyamat alapértelmezett engedélyeit. Ha a szervezeti szabályzat blokkolja ezeket az engedélyeket vagy ezt a beállítást, kérdezze meg a rendszergazdát egy jóváhagyott [GitHub App](#github-app-setup).
4. Futtassa újra a munkafolyamatot úgy, hogy a **Csak előnézet** beállítás ne legyen bejelölve. Előnézetet készít, fordít, futtatja a `co-op-review --readme-only`ellenőrzést, és csak akkor hoz létre vagy frissít fordítási PR-t, ha a fordítás és az ellenőrzés sikeres. A munkafolyamat összefoglalója hivatkozást tartalmaz a PR-re.
5. Ellenőrizze a PR-ben a szövegezést és a fájlmódosításokat, majd egyesítse, amikor kész. A munkafolyamat nem egyesíti automatikusan a módosításokat.

A PR kizárólag a következőt tartalmazza: `translations/<language>/README.md` és annak nyelvi metaadatfájlját. A forrás-README változatlan marad, a többi dokumentumra mutató hivatkozások pedig továbbra is a forrásdokumentumokra mutatnak. A PR törzse felsorolja a módosított fájlokat és a szerkezeti ellenőrzés eredményeit. Ha a fordítás vagy az ellenőrzés sikertelen, vizsgálja meg a munkafolyamat összefoglalóját és a sikertelen lépés naplóit; ilyenkor nem jön létre PR. Ha nincs módosítás, nincs szükség új PR-re.

**Szervezeti és CI-megjegyzés:** A GitHub App nem kötelező, és a szervezeti tulajdonlás sem teszi szükségessé. A következő használatakor: `GITHUB_TOKEN`, a PR megnyitására, frissítésére vagy újranyitására szolgáló munkafolyamatokhoz egy írási hozzáféréssel rendelkező felhasználónak ki kell választania a **Munkafolyamatok futtatásának jóváhagyása**. lehetőséget. A push-munkafolyamatokat nem indítja el ez a token. Felügyelet nélküli, későbbi CI-futtatásokhoz lásd a következőket: [GitHub App beállítása](#github-app-setup) és a GitHub [munkafolyamat-indítási szabályai](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## Előfeltételek

A munkafolyamat létrehozása előtt állítsa be a fordítási futtatáshoz szükséges AI-szolgáltatási titkokat.

A szövegfordításhoz egy nyelvimodell-szolgáltató szükséges:

- Azure OpenAI: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI: `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`, valamint opcionálisan `OPENAI_ORG_ID` és `OPENAI_BASE_URL`
- Anthropic: `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`, valamint opcionálisan `ANTHROPIC_BASE_URL`

A képek fordítása alapértelmezés szerint a GPT-6.1 Terrát használja. [Ellenőrizze az áttérési lépéseket](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) mielőtt frissíti azokat a munkafolyamatokat, amelyekből hiányzik a `CO_OP_TRANSLATOR_VISION_PROVIDER`beállítás. A felülbíráláshoz adja meg a szolgáltatót a fordítási lépés `env` mezőjében.

- `azure_document_intelligence` a következőt használja: `AZURE_AI_SERVICE_API_KEY` és `AZURE_AI_SERVICE_ENDPOINT` titkokat a szöveges szolgáltató mellett.
- `azure_openai` (alapértelmezett) a fenti Azure OpenAI-titkokat használja. A csevegési modelltől különálló, egyéni Terra-telepítéshez állítsa be a `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` értékét.
- `azure_computer_vision` elavult. Az Image Analysis 4.0 kivezetésére 2028. szeptember 25-én kerül sor.

További részletek: [Konfiguráció](configuration.md) és [Azure AI beállítása](azure-ai-setup.md) a helyi konfiguráció részleteiért.

## Szabványos beállítás

A README-munkafolyamat kipróbálása után ezzel a beállítással fordíthatja le egy tároló Markdown-fájljait több nyelvre. A PR megnyitása előtt Markdown-ellenőrzést futtat, és nem igényli az Azure AI Visiont.

### 1. lépés: Tárolótitkok hozzáadása

A céltárolóban nyissa meg a **Beállítások** > **Titkok és változók** > **Műveletek**, részt, majd adja hozzá a munkafolyamat által használandó szolgáltatói titkokat.

![Válassza a Műveletek titkai lehetőséget](../../../docs/assets/github-actions/select-setting-action.png)

### 2. lépés: Munkafolyamat-engedélyek bekapcsolása

Nyissa meg a **Beállítások** > **Műveletek** > **Általános**.

részen belül a **Munkafolyamat-engedélyek**:

1. beállításainál engedélyezze a **A GitHub Actions létrehozhat és jóváhagyhat pull requesteket**.
2. lehetőséget, majd mentse a beállítást.

Az alábbi feladat kifejezetten kéri a következő engedélyeket: `contents: write` és `pull-requests: write` . Hagyja változatlanul a tároló alapértelmezett munkafolyamat-engedélyeit. Ha a szervezeti szabályzat blokkolja a PR-ek létrehozását, kérdezze meg a rendszergazdát egy jóváhagyott [GitHub App](#github-app-setup).

### 3. lépés: Munkafolyamat hozzáadása

Hozza létre a következőt: `.github/workflows/co-op-translator.yml`:

```yaml
name: Co-op Translator

on:
  push:
    branches:
      - main

jobs:
  co-op-translator:
    runs-on: ubuntu-latest
    env:
      TARGET_LANGUAGES: "es fr de"

    permissions:
      contents: write
      pull-requests: write

    steps:
      - name: Checkout repository
        uses: actions/checkout@v4
        with:
          fetch-depth: 0

      - name: Set up Python
        uses: actions/setup-python@v7
        with:
          python-version: "3.11"

      - name: Install Co-op Translator
        run: |
          python -m pip install --upgrade pip
          pip install co-op-translator

      - name: Run Co-op Translator
        env:
          PYTHONIOENCODING: utf-8
          AZURE_OPENAI_API_KEY: ${{ secrets.AZURE_OPENAI_API_KEY }}
          AZURE_OPENAI_ENDPOINT: ${{ secrets.AZURE_OPENAI_ENDPOINT }}
          AZURE_OPENAI_MODEL_NAME: ${{ secrets.AZURE_OPENAI_MODEL_NAME }}
          AZURE_OPENAI_CHAT_DEPLOYMENT_NAME: ${{ secrets.AZURE_OPENAI_CHAT_DEPLOYMENT_NAME }}
          AZURE_OPENAI_API_VERSION: ${{ secrets.AZURE_OPENAI_API_VERSION }}
          OPENAI_API_KEY: ${{ secrets.OPENAI_API_KEY }}
          OPENAI_ORG_ID: ${{ secrets.OPENAI_ORG_ID }}
          OPENAI_CHAT_MODEL_ID: ${{ secrets.OPENAI_CHAT_MODEL_ID }}
          OPENAI_BASE_URL: ${{ secrets.OPENAI_BASE_URL }}
          ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
          ANTHROPIC_MODEL: ${{ secrets.ANTHROPIC_MODEL }}
          ANTHROPIC_BASE_URL: ${{ secrets.ANTHROPIC_BASE_URL }}
        run: |
          translate -l "$TARGET_LANGUAGES" -md -y

      - name: Review Markdown translations
        run: |
          python - <<'PY'
          import os
          from co_op_translator.api import run_review

          run_review(
              language_codes=os.environ["TARGET_LANGUAGES"].split(),
              markdown=True,
              notebook=False,
              output_format="github",
          )
          PY

      - name: Create Pull Request with translations
        uses: peter-evans/create-pull-request@v5
        with:
          token: ${{ secrets.GITHUB_TOKEN }}
          commit-message: "Update translations via Co-op Translator"
          title: "Update translations via Co-op Translator"
          body: |
            This PR updates translations for recent changes to the main branch.
            Markdown structure, freshness, and local links were reviewed.
            Review translation wording before merging.

            Generated by Co-op Translator.
          branch: update-translations
          base: main
          labels: translation, automated-pr
          delete-branch: true
          add-paths: |
            translations/
```

Módosítsa a `TARGET_LANGUAGES` beállítást a projekt által igényelt nyelvekre. Az ellenőrzés a Python API-val csak a Markdown-fájlokat vizsgálja, összhangban a fordítási lépéssel. Fordítási vagy ellenőrzési hiba esetén a feladat leáll, mielőtt létrehozná a PR-t. A munkafolyamat nem egyesíti automatikusan a PR-t. Nagy tárolók esetén adjon hozzá egy `paths:` szűrőt a `on.push` részhez, hogy a munkafolyamat csak dokumentációmódosítások esetén fusson.

### Opcionális: jegyzetfüzetek és képek

Jegyzetfüzetekhez adja hozzá a `-nb` beállítást a fordítási parancshoz, és állítsa be a `notebook=True` értékét az ellenőrzési lépésben. A képeken szereplő szövegek fordításához adja meg a [szolgáltató kiválasztóját és a szükséges titkokat](#prerequisites) a fordítási lépés `env`részében, adja hozzá a `-img` beállítást a parancshoz, valamint a `translated_images/` beállítást a PR-lépés `add-paths`részéhez. Szemrevételezéssel ellenőrizze a lefordított képeket; a determinisztikus ellenőrzés nem tanúsítja a képszövegek vagy a nyelvi pontosság helyességét.

## GitHub App beállítása

Használjon jóváhagyott GitHub Appet, ha a szervezet App-identitást követel meg, vagy ha a létrehozott PR-rel a `GITHUB_TOKEN` jóváhagyási lépés nélkül kell későbbi CI-folyamatokat elindítani. Az App nem írja felül a szervezeti szabályzatot; a rendszergazdák továbbra is ők szabályozzák a telepítését és az engedélyeit.

### 1. lépés: GitHub App létrehozása vagy telepítése

Ha van ilyen, használjon egy, a szervezet által biztosított meglévő Appet, vagy hozzon létre egyet olvasási és/írási hozzáféréssel a következőkhöz: **Tartalom** és **Pull requestek**. Telepítse a céltárolóra a szükséges szervezeti jóváhagyásokkal együtt.

Jegyezze fel a következőket:

- App-azonosító
- A privát kulcs tartalma

Tárolja ezeket tárolótitkokként:

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### 2. lépés: App-token létrehozása

Adja hozzá ezt a lépést közvetlenül a meglévő pull request lépés elé. A README-sablon esetén használja ugyanazt a sikerfeltételt, hogy az előnézetek és a sikertelen fordítások ne kérjenek App-tokent:

```yaml
      - name: Authenticate GitHub App
        id: generate_token
        if: ${{ !inputs.preview && steps.translate.outcome == 'success' && steps.review.outcome == 'success' }}
        uses: actions/create-github-app-token@v2
        with:
          app-id: ${{ secrets.GH_APP_ID }}
          private-key: ${{ secrets.GH_APP_PRIVATE_KEY }}
          permission-contents: write
          permission-pull-requests: write
```

Ezután kizárólag a meglévő pull request lépés `token` bemenetét módosítsa erre: `${{ steps.generate_token.outputs.token }}`. Hagyja változatlanul a sikerfeltételt, az ágat, a PR törzsét és a `add-paths` beállítást. A token alapértelmezés szerint az aktuális tárolóra van korlátozva. Ha a szabványos beállítást módosítja a README-sablon helyett, hagyja el a fenti `if` részt: ez a munkafolyamat az alapértelmezett sikerfeltételt használja, ezért a token létrehozása és a PR létrehozása csak a fordítás és az ellenőrzés sikeres befejezése után fut le.

Tekintse meg a hivatalos [create-github-app-token Actiont](https://github.com/actions/create-github-app-token/tree/v2) a telepítés és a tokenengedélyek részleteiért.

## Futtatókörnyezet-korlátok

A GitHub által üzemeltetett futtatókörnyezetekben a feladatok maximális időtartama korlátozott. Nagy tárolók vagy sok célnyelv esetén ez a korlát túlléphető.

Nagy fordítási feladatok esetén:

- Fordítson kevesebb nyelvre futtatásonként.
- Használjon tartalomszűrőket, például a `-md`, `-nb`vagy a `-img`.
- Ha a tároló mérete vagy a modell válaszideje miatt a GitHub által üzemeltetett futtatókörnyezetek megbízhatatlanok, használjon saját üzemeltetésű futtatókörnyezetet.

## Ellenőrzés CI-ben

Használja a `co-op-review` lehetőséget, ha azt szeretné, hogy egy pull request ellenőrizze a létrehozott fordításokat LLM- vagy Vision-szolgáltatók meghívása nélkül.

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` egy bétaállapotú, determinisztikus ellenőrzőparancs. Az ellenőrzései és a kimeneti sémája változhat, de úgy tervezték, hogy biztonságos legyen CI-ben való használatra, mivel nem ír fájlokat és nem hív meg modell-szolgáltatókat.