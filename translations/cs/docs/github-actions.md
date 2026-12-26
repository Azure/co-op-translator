# GitHub Actions

Použijte GitHub Actions, chcete-li, aby se změněná dokumentace v repozitáři automaticky přeložila a otevřel se pull request s vygenerovanými výstupy.

Začněte standardním `GITHUB_TOKEN` nastavením, a to i v organizačních repozitářích, kde to zásady dovolují. Viz [Nastavení GitHub App](#github-app-setup) pokud vaše organizace vyžaduje identitu App nebo potřebujete automatická následná spuštění pracovních postupů.

**Ruční úpravy:** tyto pracovní postupy znovu překládají celé změněné zdrojové soubory a mohou přepsat znění upravené v jejich překladech. Před sloučením každý PR zkontrolujte. Zachování přijatých úprav na úrovni bloků Markdownu vyžaduje vlastní integraci s [poskytovatelem stavu překladu Python API](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Váš první PR s překladem README

Začněte s jedním kořenovým `README.md` a jedním cílovým jazykem. Tento pracovní postup překládá pouze Markdown, takže Azure AI Vision není potřeba.

1. Zkopírujte [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([zobrazte šablonu na GitHubu](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) do `.github/workflows/translate-readme.yml` v repozitáři, který chcete přeložit, a potvrďte ji do výchozí větve tohoto repozitáře. Šablona používá kořenovou akci v `Azure/co-op-translator@main`, která instaluje CLI ze stejné zdrojové reference. Pro reprodukovatelná spuštění připněte ověřený commit.
2. Otevřete **Akce > Přeložit README > Spustit pracovní postup**, vyberte jazyk a ponechte zaškrtnutou možnost **Pouze náhled** . V kroku náhledu zkontrolujte odhad tokenů. Náhled nevolá poskytovatele modelů, nezapisuje překlady ani nevytváří PR.
3. Přidejte tajné údaje pro jednoho [poskytovatele textového překladu](#prerequisites)a povolte možnost **Povolit GitHub Actions vytvářet a schvalovat pull requesty** v části **Nastavení > Akce > Obecné**. Šablona požaduje oprávnění `contents: write` a `pull-requests: write` pro svou úlohu; není třeba měnit výchozí oprávnění pro každý pracovní postup. Pokud zásady organizace tato oprávnění nebo toto nastavení blokují, požádejte správce o schválenou [GitHub App](#github-app-setup).
4. Spusťte pracovní postup znovu s možností **Pouze náhled** zrušenou. Provede náhled, překlad a `co-op-review --readme-only`, a vytvoří nebo aktualizuje překladový PR až poté, co překlad a kontrola proběhnou úspěšně. Souhrn pracovního postupu obsahuje odkaz na PR.
5. Zkontrolujte znění a změny souborů v PR a až budete připraveni, sloučte jej. Pracovní postup neslučuje PR automaticky.

PR obsahuje pouze `translations/<language>/README.md` a soubor metadat jazyka. Zdrojový soubor README zůstává beze změny a odkazy na další dokumenty nadále odkazují na zdrojové dokumenty. Tělo PR uvádí změněné soubory a výsledky strukturální kontroly. Pokud překlad nebo kontrola selže, prohlédněte si souhrn pracovního postupu a protokoly neúspěšného kroku; žádný PR se nevytvoří. Pokud nejsou žádné změny, nový PR není potřeba.

**Poznámka k organizaci a CI:** GitHub App je volitelná, vlastnictví organizací ji nevyžaduje. Při použití `GITHUB_TOKEN`vyžadují pracovní postupy pull requestů pro otevření, aktualizaci nebo opětovné otevření PR, aby uživatel s přístupem k zápisu vybral možnost **Schvalovat spouštění pracovních postupů**. Pracovní postupy při pushi se tímto tokenem nespouštějí. Informace o bezobslužném následném CI najdete v [Nastavení GitHub App](#github-app-setup) a v pravidlech GitHubu pro [spouštění pracovních postupů](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## Předpoklady

Před vytvořením pracovního postupu nastavte tajné údaje služeb AI, které překlad potřebuje.

Překlad textu vyžaduje jednoho poskytovatele jazykového modelu:

- Azure OpenAI: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI: `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`, volitelně také `OPENAI_ORG_ID` a `OPENAI_BASE_URL`
- Anthropic: `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`, volitelně také `ANTHROPIC_BASE_URL`

Překlad obrázků standardně používá GPT-6.1 Terra. [Před upgradem pracovních postupů, ve kterých chybí](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) si projděte kroky migrace `CO_OP_TRANSLATOR_VISION_PROVIDER`. Chcete-li vybraného poskytovatele změnit, nastavte jej v kroku překladu v poli `env` .

- `azure_document_intelligence` používá `AZURE_AI_SERVICE_API_KEY` a `AZURE_AI_SERVICE_ENDPOINT` tajné údaje společně s poskytovatelem textového překladu.
- `azure_openai` (výchozí nastavení) používá výše uvedené tajné údaje Azure OpenAI. Pro vlastní nasazení Terra oddělené od chatovacího modelu nastavte `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` .
- `azure_computer_vision` je zastaralé. Služba Image Analysis 4.0 bude ukončena 25. září 2028.

Podrobnosti o místním nastavení najdete v části [Konfigurace](configuration.md) a [Nastavení Azure AI](azure-ai-setup.md) .

## Standardní nastavení

Po vyzkoušení pracovního postupu pro README použijte toto nastavení k překladu souborů Markdown v repozitáři do několika jazyků. Před otevřením PR spustí kontrolu Markdownu a nevyžaduje Azure AI Vision.

### Krok 1: Přidejte tajné údaje repozitáře

V cílovém repozitáři otevřete **Nastavení** > **Tajné údaje a proměnné** > **Akce**, a přidejte tajné údaje poskytovatele, kterého bude váš pracovní postup používat.

![Vyberte tajné údaje Actions](../../../docs/assets/github-actions/select-setting-action.png)

### Krok 2: Povolte oprávnění pracovního postupu

Otevřete **Nastavení** > **Akce** > **Obecné**.

V části **Oprávnění pracovního postupu**:

1. povolte možnost **Povolit GitHub Actions vytvářet a schvalovat pull requesty**.
2. Uložte toto nastavení.

Níže uvedená úloha výslovně požaduje oprávnění `contents: write` a `pull-requests: write` . Výchozí oprávnění pracovního postupu v repozitáři ponechte beze změny. Pokud zásady organizace blokují vytváření PR, požádejte správce o schválenou [GitHub App](#github-app-setup).

### Krok 3: Přidejte pracovní postup

Vytvořte soubor `.github/workflows/co-op-translator.yml`:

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

Změňte `TARGET_LANGUAGES` na jazyky, které váš projekt potřebuje. Kontrola pomocí Python API ověřuje pouze Markdown, stejně jako krok překladu. Chyba překladu nebo kontroly zastaví úlohu před vytvořením PR. Pracovní postup PR automaticky nesloučí. U velkých repozitářů přidejte `paths:` filtr do části `on.push` , aby se pracovní postup spouštěl pouze při změnách dokumentace.

### Volitelné: poznámkové bloky a obrázky

U poznámkových bloků přidejte `-nb` do příkazu překladu a nastavte `notebook=True` v kroku kontroly. Chcete-li překládat text v obrázcích, předejte [výběr poskytovatele a požadované tajné údaje](#prerequisites) v kroku překladu v poli `env`, přidejte `-img` do příkazu a přidejte `translated_images/` do kroku PR v poli `add-paths`. Přeložené obrázky zkontrolujte vizuálně; deterministická kontrola nepotvrzuje správnost textu v obrázcích ani jazykovou přesnost.

## Nastavení GitHub App

Použijte schválenou GitHub App, pokud vaše organizace vyžaduje identitu App nebo pokud má vygenerovaný PR spustit následné CI bez kroku `GITHUB_TOKEN` schválení. App neobchází zásady organizace; správci nadále řídí její instalaci a oprávnění.

### Krok 1: Vytvořte nebo nainstalujte GitHub App

Použijte existující App poskytnutou organizací, pokud je k dispozici, nebo vytvořte novou s oprávněním ke čtení/a zápisu pro **Obsah** a **Pull requesty**. Nainstalujte ji do cílového repozitáře s případným požadovaným schválením organizace.

Poznamenejte si:

- ID App
- Obsah soukromého klíče

Uložte je jako tajné údaje repozitáře:

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### Krok 2: Vygenerujte token App

Přidejte tento krok bezprostředně před stávající krok pull requestu. V šabloně README použijte stejnou podmínku úspěchu, aby se při náhledech a neúspěšných překladech nežádalo o token App:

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

Poté změňte pouze vstup `token` stávajícího kroku pull requestu na `${{ steps.generate_token.outputs.token }}`. Zachovejte jeho podmínku úspěchu, větev, tělo PR a `add-paths` beze změny. Token je ve výchozím nastavení omezen na aktuální repozitář. Při úpravě standardního nastavení namísto šablony README vynechte výše uvedenou `if` : tento pracovní postup používá výchozí podmínku úspěchu, takže vytvoření tokenu i PR proběhne pouze po úspěšném dokončení překladu a kontroly.

Informace o instalaci a oprávněních tokenu najdete v oficiální akci [create-github-app-token](https://github.com/actions/create-github-app-token/tree/v2) .

## Omezení runneru

Runnerům hostovaným na GitHubu je stanovena maximální délka úlohy. Velké repozitáře nebo mnoho cílových jazyků mohou tento limit překročit.

U rozsáhlých překladových úloh:

- Překládejte při každém spuštění méně jazyků.
- Používejte příznaky obsahu, například `-md`, `-nb`nebo `-img`.
- Pokud kvůli velikosti repozitáře nebo latenci modelu nejsou hostované runnery spolehlivé, použijte vlastní runner.

## Kontrola v CI

Použijte `co-op-review` když má pull request ověřovat vygenerované překlady, aniž by volal poskytovatele LLM nebo Vision.

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` je beta verze deterministického příkazu pro kontrolu. Jeho kontroly a výstupní schéma se mohou měnit, je však navržen tak, aby byl bezpečný pro CI, protože nezapisuje soubory ani nevolá poskytovatele modelů.