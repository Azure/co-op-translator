# GitHub Actions

Uporabite GitHub Actions, če želite, da se spremenjena dokumentacija v repozitoriju samodejno prevede in da se odpre zahtevek za združitev z ustvarjenimi prevodi.

Začnite s standardno `GITHUB_TOKEN` nastavitvijo, tudi za repozitorije organizacij, kjer pravilniki to dovoljujejo. Glejte [Nastavitev GitHub App](#github-app-setup) če vaša organizacija zahteva identiteto aplikacije ali potrebujete samodejne zagone nadaljnjih potekov dela.

**Ročni popravki:** ti poteki dela znova v celoti prevedejo spremenjene izvorne datoteke in lahko prepišejo besedilo, popravljeno v prevodih. Pred združitvijo preglejte vsak zahtevek za združitev. Ohranjanje sprejetih popravkov na ravni blokov Markdown zahteva integracijo po meri z [ponudnikom stanja prevoda API-ja Python](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Vaš prvi zahtevek za združitev s prevodom README

Začnite z eno korensko datoteko `README.md` in enim ciljnim jezikom. Ta potek dela prevaja samo Markdown, zato Azure AI Vision ni potreben.

1. Kopirajte [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([ogled predloge na GitHubu](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) v `.github/workflows/translate-readme.yml` v repozitorij, ki ga želite prevesti, in jo potrdite v privzeti veji tega repozitorija. Predloga uporablja korensko dejanje v `Azure/co-op-translator@main`, ki namesti CLI iz iste izvorne reference. Za ponovljive zagone določite pregledano objavo.
2. Odprite **Dejanja > Prevedi README > Zaženi potek dela**, izberite jezik in pustite možnost **Samo predogled** označeno. V koraku predogleda preglejte oceno števila žetonov. Predogled ne kliče ponudnikov modelov, ne zapisuje prevodov in ne ustvari zahtevka za združitev.
3. Dodajte skrivnosti za enega [ponudnika besedilnih prevodov](#prerequisites)in omogočite možnost **Dovoli GitHub Actions ustvarjanje in odobritev zahtevkov za združitev** v razdelku **Nastavitve > Dejanja > Splošno**. Predloga zahteva `contents: write` in `pull-requests: write` za svoje opravilo; privzetih dovoljenj za vsak potek dela vam ni treba spreminjati. Če pravilnik organizacije blokira ta dovoljenja ali to nastavitev, se pri skrbniku pozanimajte o odobreni aplikaciji [GitHub App](#github-app-setup).
4. Znova zaženite potek dela z možnostjo **Samo predogled** odkljukano. Izvede predogled, prevod in `co-op-review --readme-only`, nato pa ustvari ali posodobi zahtevek za združitev s prevodom šele po uspešnem prevajanju in pregledu. Povzetek poteka dela vsebuje povezavo do zahtevka za združitev.
5. Preglejte besedilo in spremembe datotek v zahtevku za združitev ter ga nato po potrebi združite. Potek dela ga ne združi samodejno.

Zahtevek za združitev vsebuje samo `translations/<language>/README.md` in datoteko z metapodatki jezika. Izvorna datoteka README ostane nespremenjena, povezave do drugih dokumentov pa še naprej kažejo na izvorne dokumente. Telo zahtevka za združitev navaja spremenjene datoteke in rezultate strukturnega pregleda. Če prevajanje ali pregled spodleti, preverite povzetek poteka dela in dnevnike neuspešnega koraka; zahtevek za združitev se ne ustvari. Če ni sprememb, nov zahtevek za združitev ni potreben.

**Opomba o organizacijah in CI:** GitHub App je izbirna, ne pa pogoj za lastništvo organizacije. Pri uporabi `GITHUB_TOKEN`, poteki dela za zahtevke za združitev, ki jih odpirajo, posodabljajo ali znova odpirajo, zahtevajo uporabnika s pravico pisanja, da izbere možnost **Odobri zagon potekov dela**. Poteki dela ob potisku se ne sprožijo s tem žetonom. Za nenadzorovani nadaljnji CI glejte [Nastavitev GitHub App](#github-app-setup) in GitHubova [pravila za sprožanje potekov dela](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## Predpogoji

Preden ustvarite potek dela, konfigurirajte skrivnosti storitve umetne inteligence, ki jih potrebuje prevajanje.

Za prevajanje besedila potrebujete enega ponudnika jezikovnih modelov:

- Azure OpenAI: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI: `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`, ter po želji še `OPENAI_ORG_ID` in `OPENAI_BASE_URL`
- Anthropic: `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`, ter po želji še `ANTHROPIC_BASE_URL`

Za prevajanje slik je privzeto uporabljen GPT-6.1 Terra. [Pred nadgradnjo potekov dela, v katerih ni](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) preverite korake za selitev `CO_OP_TRANSLATOR_VISION_PROVIDER`. Ponudnika nastavite v koraku prevajanja v polju `env` da ga preglasite.

- `azure_document_intelligence` uporablja `AZURE_AI_SERVICE_API_KEY` in `AZURE_AI_SERVICE_ENDPOINT` skrivnosti skupaj s ponudnikom za besedilo.
- `azure_openai` (privzeto) uporablja zgornje skrivnosti Azure OpenAI. Nastavite `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` za ločeno uvedbo Terra po meri, ki ni povezana s klepetalnim modelom.
- `azure_computer_vision` je zastarel. Storitev Image Analysis 4.0 bo ukinjena 25. septembra 2028.

Za podrobnosti o lokalni konfiguraciji glejte [Konfiguracija](configuration.md) in [Nastavitev Azure AI](azure-ai-setup.md) .

## Standardna nastavitev

Ko preizkusite potek dela za README, uporabite to nastavitev za prevajanje datotek Markdown v repozitoriju v več jezikov. Preden odpre zahtevek za združitev, izvede pregled Markdowna; Azure AI Vision ni potreben.

### 1. korak: dodajte skrivnosti repozitorija

V ciljnem repozitoriju odprite **Nastavitve** > **Skrivnosti in spremenljivke** > **Dejanja**, in nato dodajte skrivnosti ponudnika, ki ga bo uporabil potek dela.

![Izberite skrivnosti za Actions](../../../docs/assets/github-actions/select-setting-action.png)

### 2. korak: omogočite dovoljenja za potek dela

Odprite **Nastavitve** > **Dejanja** > **Splošno**.

V razdelku **Dovoljenja za potek dela**:

1. omogočite možnost **Dovoli GitHub Actions ustvarjanje in odobritev zahtevkov za združitev**.
2. Shranite nastavitev.

Spodnje opravilo izrecno zahteva `contents: write` in `pull-requests: write` ; privzetih dovoljenj za potek dela v repozitoriju ne spreminjajte. Če pravilnik organizacije blokira ustvarjanje zahtevkov za združitev, se pri skrbniku pozanimajte o odobreni aplikaciji [GitHub App](#github-app-setup).

### 3. korak: dodajte potek dela

Ustvarite `.github/workflows/co-op-translator.yml`:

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

Spremenite `TARGET_LANGUAGES` v jezike, ki jih potrebuje vaš projekt. Pregled uporablja API Python za preverjanje samo Markdowna, enako kot korak prevajanja. Napaka pri prevajanju ali pregledu ustavi opravilo pred ustvarjanjem zahtevka za združitev. Potek dela zahtevka za združitev ne združi samodejno. Za velike repozitorije dodajte filter `paths:` pod `on.push` tako se bo potek dela zagnal samo ob spremembi dokumentacije.

### Izbirno: zvezki in slike

Za zvezke dodajte `-nb` v ukaz za prevajanje in nastavite `notebook=True` v koraku pregleda. Za besedilo na slikah podajte [izbirnik ponudnika in zahtevane skrivnosti](#prerequisites) v koraku prevajanja v polju `env`, ukazu dodajte `-img` in koraku zahtevka za združitev dodajte `translated_images/` v polju `add-paths`. Prevedene slike vizualno preglejte; deterministični pregled ne potrjuje pravilnosti besedila na slikah ali jezikovne točnosti.

## Nastavitev GitHub App

Uporabite odobreno aplikacijo GitHub App, če vaša organizacija zahteva identiteto aplikacije ali če mora ustvarjeni zahtevek za združitev sprožiti nadaljnji CI brez koraka `GITHUB_TOKEN` odobritve. Aplikacija ne zaobide pravilnikov organizacije; skrbniki še vedno nadzorujejo njeno namestitev in dovoljenja.

### 1. korak: ustvarite ali namestite aplikacijo GitHub App

Če je na voljo, uporabite obstoječo aplikacijo, ki jo je zagotovila organizacija, ali pa ustvarite aplikacijo z dovoljenjem za branje in/pisanje za **vsebino** in **zahtevke za združitev**. Namestite jo v ciljni repozitorij in pridobite morebitno zahtevano odobritev organizacije.

Zabeležite:

- ID aplikacije
- vsebino zasebnega ključa

Shranite ju kot skrivnosti repozitorija:

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### 2. korak: ustvarite žeton aplikacije

Ta korak dodajte neposredno pred obstoječi korak zahtevka za združitev. Za predlogo README uporabite enak pogoj uspešnosti, da predogledi in neuspešni prevodi ne zahtevajo žetona aplikacije:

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

Nato spremenite samo vhod `token` obstoječega koraka zahtevka za združitev v `${{ steps.generate_token.outputs.token }}`. Ohranite njegov pogoj uspešnosti, vejo, telo zahtevka za združitev in `add-paths` nespremenjene. Žeton je privzeto omejen na trenutni repozitorij. Če namesto predloge README prilagajate standardno nastavitev, izpustite zgornji `if` : ta potek dela uporablja privzeti pogoj uspešnosti, zato se ustvarjanje žetona in zahtevka za združitev izvede šele po uspešnem prevajanju in pregledu.

Glejte uradno dejanje [create-github-app-token](https://github.com/actions/create-github-app-token/tree/v2) za informacije o namestitvi in dovoljenjih žetona.

## Omejitve izvajalnika

Izvajalniki GitHub-hosted imajo omejeno najdaljše trajanje opravila. Veliki repozitoriji ali številni ciljni jeziki lahko to omejitev presežejo.

Za obsežna prevajanja:

- V posameznem zagonu prevajajte manj jezikov.
- Uporabite zastavice za vsebino, kot je `-md`, `-nb`, ali `-img`.
- Kadar velikost repozitorija ali zakasnitev modela povzroča nezanesljivo delovanje gostovanih izvajalnikov, uporabite lastno gostovani izvajalnik.

## Pregled v CI

Uporabite `co-op-review` kadar naj zahtevek za združitev preveri ustvarjene prevode, ne da bi klicali ponudnike LLM ali Vision.

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` je beta različica determinističnega ukaza za pregled. Njegova preverjanja in izhodna shema se lahko spreminjajo, vendar je zasnovan za varno uporabo v CI, ker ne zapisuje datotek in ne kliče ponudnikov modelov.