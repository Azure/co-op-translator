# GitHub Actions

Naudokite GitHub Actions, kai norite, kad saugykla automatiškai išverstų pakeistą dokumentaciją ir atidarytų PR su sugeneruotais rezultatais.

Pradėkite nuo standartinės `GITHUB_TOKEN` sąrankos, taip pat organizacijų saugyklose, kuriose tai leidžia politika. Žr. [GitHub App sąranka](#github-app-setup) kai jūsų organizacijai būtina „App“ tapatybė arba reikia automatiškai paleisti tolesnes darbo eigas.

**Žmonių atliekami pakeitimai:** šios darbo eigos iš naujo išverčia visus pakeistus šaltinio failus ir gali perrašyti jų vertimuose redaguotas formuluotes. Prieš sujungdami peržiūrėkite kiekvieną PR. Norint išsaugoti priimtus pakeitimus Markdown blokų lygmeniu, reikia pasirinktinės integracijos su [Python API vertimo būsenos teikliu](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Pirmasis README vertimo PR

Pradėkite nuo vieno šakninio `README.md` failo ir vienos tikslinės kalbos. Ši darbo eiga verčia tik Markdown, todėl Azure AI Vision nereikia.

1. Nukopijuokite [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([peržiūrėkite šabloną GitHub](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) į `.github/workflows/translate-readme.yml` saugyklą, kurią norite versti, ir įrašykite jį į numatytąją tos saugyklos šaką. Šablone naudojama šakninė Action, esanti `Azure/co-op-translator@main`, kuri įdiegia CLI iš tos pačios šaltinio nuorodos. Kad vykdymai būtų atkuriami, prisegkite patikrintą commit.
2. Atidarykite **Veiksmai > Versti README > Paleisti darbo eigą**, pasirinkite kalbą ir palikite parinktį **Tik peržiūra** pažymėtą. Peržiūros veiksme patikrinkite žetonų sąmatą. Peržiūros metu nesikreipiama į modelių teikėjus, neįrašomi vertimai ir nekuriamas PR.
3. Pridėkite vieno [teksto teikėjo](#prerequisites)paslaptis ir įjunkite parinktį **Leisti GitHub Actions kurti ir tvirtinti užklausas įtraukti pakeitimus** skiltyje **Nustatymai > Veiksmai > Bendra**. Šablone prašoma suteikti `contents: write` ir `pull-requests: write` leidimus jo užduočiai; nereikia keisti numatytųjų leidimų visoms darbo eigoms. Jei organizacijos politika neleidžia šių leidimų arba šio nustatymo, paprašykite administratoriaus patvirtintos [GitHub App](#github-app-setup).
4. Dar kartą paleiskite darbo eigą, šįkart parinktį **Tik peržiūra** atžymėję. Ji peržiūri, verčia, vykdo `co-op-review --readme-only`, o vertimas ir peržiūra sėkmingai užbaigiami prieš sukuriant arba atnaujinant vertimo PR. Darbo eigos suvestinėje pateikiama nuoroda į PR.
5. Peržiūrėkite PR formuluotes ir failų pakeitimus, tada, kai būsite pasiruošę, sujunkite. Darbo eiga automatiškai nesujungia pakeitimų.

PR yra tik `translations/<language>/README.md` ir jo kalbos metaduomenų failas. Šaltinio README lieka nepakeistas, o nuorodos į kitus dokumentus ir toliau veda į šaltinio dokumentus. PR apraše pateikiami pakeisti failai ir struktūrinės peržiūros rezultatai. Jei vertimas arba peržiūra nepavyksta, patikrinkite darbo eigos suvestinę ir nepavykusio veiksmo žurnalus; PR nesukuriamas. Jei pakeitimų nėra, naujo PR nereikia.

**Pastaba apie organizaciją ir CI:** GitHub App yra pasirenkama, o ne organizacijos nuosavybės reikalavimas. Naudojant `GITHUB_TOKEN`, PR atidarymo, atnaujinimo arba pakartotinio atidarymo darbo eigoms reikia, kad naudotojas, turintis rašymo prieigą, pasirinktų parinktį **Patvirtinti darbo eigų vykdymą**. Push įvykiai šiuo žetonu darbo eigų nepaleidžia. Apie automatiškai vykdomą tolesnį CI skaitykite [GitHub App sąranka](#github-app-setup) ir GitHub [darbo eigų paleidimo taisyklėse](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## Būtinosios sąlygos

Prieš kurdami darbo eigą, sukonfigūruokite AI paslaugos paslaptis, kurių reikia vertimui.

Tekstui versti reikia vieno kalbos modelio teikėjo:

- Azure OpenAI: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI: `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`, taip pat pasirinktinai `OPENAI_ORG_ID` ir `OPENAI_BASE_URL`
- Anthropic: `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`, taip pat pasirinktinai `ANTHROPIC_BASE_URL`

Vaizdų vertimui pagal numatytuosius nustatymus naudojamas GPT-6.1 Terra. [Peržiūrėkite perkėlimo veiksmus](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) prieš atnaujindami darbo eigas, kuriose nenurodytas `CO_OP_TRANSLATOR_VISION_PROVIDER`. Norėdami jį pakeisti, vertimo veiksmo lauke `env` nurodykite teikėją.

- `azure_document_intelligence` naudoja `AZURE_AI_SERVICE_API_KEY` ir `AZURE_AI_SERVICE_ENDPOINT` paslaptis kartu su teksto teikėju.
- `azure_openai` (numatytoji parinktis) naudoja pirmiau nurodytas Azure OpenAI paslaptis. Jei Terra diegimas skiriasi nuo pokalbių modelio, nustatykite `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` pasirinktinį Terra diegimą.
- `azure_computer_vision` yra nebenaudojamas. Image Analysis 4.0 bus nebepasiekiamas nuo 2028 m. rugsėjo 25 d.

Žr. [Konfigūracija](configuration.md) ir [Azure AI sąranka](azure-ai-setup.md) vietinės konfigūracijos informacijos.

## Standartinė sąranka

Išbandę README darbo eigą, naudokite šią sąranką, kad išverstumėte saugyklos Markdown failus į kelias kalbas. Prieš atidarant PR, atliekama Markdown peržiūra; Azure AI Vision nereikia.

### 1 veiksmas: pridėkite saugyklos paslaptis

Tikslinėje saugykloje atidarykite **Nustatymai** > **Paslaptys ir kintamieji** > **Veiksmai**, ir pridėkite paslaugų teikėjo paslaptis, kurias naudos darbo eiga.

![Pasirinkite Actions paslaptis](../../../docs/assets/github-actions/select-setting-action.png)

### 2 veiksmas: įgalinkite darbo eigos leidimus

Atidarykite **Nustatymai** > **Veiksmai** > **Bendra**.

Skiltyje **Darbo eigos leidimai**:

1. įjunkite parinktį **Leisti GitHub Actions kurti ir tvirtinti užklausas įtraukti pakeitimus**.
2. Išsaugokite nustatymą.

Toliau nurodyta užduotis aiškiai prašo suteikti `contents: write` ir `pull-requests: write` leidimus. Nepakeiskite numatytųjų saugyklos darbo eigos leidimų. Jei organizacijos politika neleidžia kurti PR, paprašykite administratoriaus patvirtintos [GitHub App](#github-app-setup).

### 3 veiksmas: pridėkite darbo eigą

Sukurkite failą `.github/workflows/co-op-translator.yml`:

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

Pakeiskite `TARGET_LANGUAGES` projekto reikiamomis kalbomis. Peržiūrai naudojama Python API, tikrinanti tik Markdown, kaip ir vertimo veiksmui. Vertimo arba peržiūros klaida sustabdo užduotį prieš kuriant PR. Darbo eiga PR automatiškai nesujungia. Didelėse saugyklose pridėkite `paths:` filtrą skiltyje `on.push` kad darbo eiga būtų vykdoma tik pasikeitus dokumentacijai.

### Pasirinktinai: bloknotai ir vaizdai

Jei verčiate bloknotus, prie vertimo komandos pridėkite `-nb` ir peržiūros veiksme nustatykite `notebook=True` . Jei verčiate vaizdų tekstą, nurodykite [teikėjo parinkiklį ir būtinas paslaptis](#prerequisites) vertimo veiksmo lauke `env`, prie komandos pridėkite `-img` , o prie PR veiksmo lauko `translated_images/` pridėkite `add-paths`. Išverstus vaizdus peržiūrėkite vizualiai; deterministinė peržiūra nepatvirtina vaizdų teksto ar kalbinio tikslumo.

## GitHub App sąranka

Naudokite patvirtintą GitHub App, jei jūsų organizacijai būtina „App“ tapatybė arba jei reikia, kad sugeneruotas PR paleistų tolesnį CI be `GITHUB_TOKEN` patvirtinimo veiksmo. „App“ neapeina organizacijos politikos; administratoriai ir toliau kontroliuoja jos diegimą bei leidimus.

### 1 veiksmas: sukurkite arba įdiekite GitHub App

Jei yra, naudokite organizacijos suteiktą esamą „App“ arba sukurkite tokią, kuriai suteikta skaitymo ir/rašymo prieiga prie **turinio** ir **užklausų įtraukti pakeitimus**. Įdiekite ją tikslinėje saugykloje ir gaukite visus būtinus organizacijos patvirtinimus.

Užsirašykite:

- „App“ ID
- privataus rakto turinį

Išsaugokite juos kaip saugyklos paslaptis:

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### 2 veiksmas: sugeneruokite „App“ žetoną

Pridėkite šį veiksmą iškart prieš esamą PR veiksmą. README šablone naudokite tą pačią sėkmės sąlygą, kad peržiūroms ir nepavykusiems vertimams nebūtų prašoma „App“ žetono:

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

Tada pakeiskite tik esamo PR veiksmo lauką `token` įvesties `${{ steps.generate_token.outputs.token }}`. Nepakeiskite sėkmės sąlygos, šakos, PR aprašo ir `add-paths` . Pagal numatytuosius nustatymus žetonas apribojamas dabartine saugykla. Jei vietoj README šablono pritaikote standartinę sąranką, pirmiau nurodyto `if` neįtraukite: ši darbo eiga naudoja numatytąją sėkmės sąlygą, todėl žetonas sukuriamas ir PR atidaromas tik sėkmingai užbaigus vertimą ir peržiūrą.

Žr. oficialų [create-github-app-token Action](https://github.com/actions/create-github-app-token/tree/v2) diegimo ir žetono leidimų informaciją.

## Vykdyklės apribojimai

GitHub priglobtoms vykdyklėms nustatyta maksimali užduoties trukmė. Didelės saugyklos arba daug tikslinių kalbų gali viršyti šią ribą.

Jei verčiate daug turinio:

- Vienu kartu verskite mažiau kalbų.
- Naudokite turinio vėliavėles, pvz., `-md`, `-nb`, arba `-img`.
- Naudokite savarankiškai priglobtą vykdyklę, jei dėl saugyklos dydžio arba modelio delsos priglobtos vykdyklės veikia nepatikimai.

## Peržiūra CI aplinkoje

Naudokite `co-op-review` kai norite, kad pull request patikrintų sugeneruotus vertimus, nesikreipdamas į LLM ar Vision teikėjus.

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` yra beta versijos deterministinės peržiūros komanda. Jos tikrinimai ir išvesties schema gali keistis, tačiau ji sukurta taip, kad būtų saugi naudoti CI aplinkoje, nes neįrašo failų ir nesikreipia į modelių teikėjus.