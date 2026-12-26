# GitHub Actions

Upotrijebite GitHub Actions kada želite da se promijenjena dokumentacija u repozitoriju automatski prevede i da se otvori pull request s generiranim izlaznim datotekama.

Započnite sa standardnim `GITHUB_TOKEN` postavljanjem, uključujući i repozitorije organizacija u kojima to pravila dopuštaju. Pogledajte [Postavljanje GitHub Appa](#github-app-setup) ako vaša organizacija zahtijeva identitet aplikacije ili su vam potrebna automatska pokretanja nizvodnih tijekova rada.

**Ručno uređivanje:** ovi tijekovi rada ponovno prevode cijele promijenjene izvorne datoteke i mogu prebrisati tekst uređen u njihovim prijevodima. Pregledajte svaki PR prije spajanja. Za očuvanje prihvaćenih izmjena na razini Markdown blokova potrebna je prilagođena integracija s [pružateljem stanja prijevoda Python API-ja](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Vaš prvi PR s prijevodom README-a

Započnite s jednim korijenskim `README.md` i jednim ciljnim jezikom. Ovaj tijek rada prevodi samo Markdown, pa Azure AI Vision nije potreban.

1. Kopirajte [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([pogledajte predložak na GitHubu](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) u `.github/workflows/translate-readme.yml` repozitorij koji želite prevesti i predajte ga u zadanu granu tog repozitorija. Predložak upotrebljava korijenski Action u `Azure/co-op-translator@main`, koji instalira CLI iz iste izvorne reference. Za ponovljiva pokretanja odredite pregledani commit.
2. Otvorite **Actions > Translate README > Run workflow**, odaberite jezik i ostavite uključeno **Preview only** . Pregledajte procjenu broja tokena u koraku pretpregleda. Pretpregled ne poziva pružatelje modela, ne zapisuje prijevode ni ne stvara PR.
3. Dodajte tajne za jednog [pružatelja tekstualnog prijevoda](#prerequisites)i omogućite opciju **Allow GitHub Actions to create and approve pull requests** u odjeljku **Settings > Actions > General**. Predložak traži dopuštenja `contents: write` i `pull-requests: write` za svoj posao; ne morate mijenjati zadana dopuštenja za sve tijekove rada. Ako pravila organizacije blokiraju ta dopuštenja ili ovu postavku, zatražite od administratora odobrenu [GitHub App](#github-app-setup).
4. Ponovno pokrenite tijek rada uz isključenu opciju **Preview only** . Prikazuje pretpregled, prevodi, pokreće `co-op-review --readme-only`i stvara ili ažurira PR s prijevodom tek nakon uspješnog prijevoda i pregleda. Sažetak tijeka rada sadrži poveznicu na PR.
5. Pregledajte tekst i promjene datoteka u PR-u, a zatim ga spojite kad budete spremni. Tijek rada ne spaja ga automatski.

PR sadrži samo `translations/<language>/README.md` i datoteku metapodataka jezika. Izvorni README ostaje nepromijenjen, a poveznice na druge dokumente i dalje vode na izvorne dokumente. Tijelo PR-a navodi promijenjene datoteke i rezultate strukturnog pregleda. Ako prijevod ili pregled ne uspije, provjerite sažetak tijeka rada i zapisnike neuspjelog koraka; PR se neće stvoriti. Ako nema promjena, novi PR nije potreban.

**Napomena o organizacijama i CI-ju:** GitHub App nije obvezan, čak ni ako je repozitorij u vlasništvu organizacije. Uz `GITHUB_TOKEN`, tijekove rada za pull request koji otvaraju, ažuriraju ili ponovno otvaraju PR mora pokrenuti korisnik s dopuštenjem za pisanje, a treba odabrati **Approve workflows to run**. Tijekovi rada pri slanju promjena ne pokreću se ovim tokenom. Za nenadzirani nizvodni CI pogledajte [Postavljanje GitHub Appa](#github-app-setup) i GitHubova [pravila pokretanja tijekova rada](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## Preduvjeti

Prije stvaranja tijeka rada konfigurirajte tajne za AI uslugu potrebne za pokretanje prijevoda.

Za prijevod teksta potreban je jedan pružatelj jezičnog modela:

- Azure OpenAI: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI: `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`, uz neobavezne `OPENAI_ORG_ID` i `OPENAI_BASE_URL`
- Anthropic: `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`, uz neobavezne `ANTHROPIC_BASE_URL`

Prijevod slika prema zadanim postavkama upotrebljava GPT-6.1 Terra. [Provjerite korake migracije](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) prije nadogradnje tijekova rada koji izostavljaju `CO_OP_TRANSLATOR_VISION_PROVIDER`. Postavite pružatelja u koraku prijevoda, u polju `env` da biste ga nadjačali.

- `azure_document_intelligence` upotrebljava `AZURE_AI_SERVICE_API_KEY` i `AZURE_AI_SERVICE_ENDPOINT` tajne uz pružatelja tekstualnog prijevoda.
- `azure_openai` (zadani) upotrebljava gore navedene tajne za Azure OpenAI. Postavite `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` za prilagođenu implementaciju Terre odvojenu od modela za čavrljanje.
- `azure_computer_vision` zastarjelo je. Image Analysis 4.0 prestaje biti dostupan 25. rujna 2028.

Pogledajte [Konfiguracija](configuration.md) i [Postavljanje Azure AI-ja](azure-ai-setup.md) za pojedinosti o lokalnoj konfiguraciji.

## Standardno postavljanje

Nakon isprobavanja tijeka rada za README upotrijebite ovo postavljanje za prevođenje Markdown datoteka repozitorija na više jezika. Prije otvaranja PR-a pokreće pregled Markdowna i ne zahtijeva Azure AI Vision.

### 1. korak: dodajte tajne repozitorija

U ciljnom repozitoriju otvorite **Settings** > **Secrets and variables** > **Actions**, a zatim dodajte tajne pružatelja koje će tijek rada upotrebljavati.

![Odaberite Actions secrets](../../../docs/assets/github-actions/select-setting-action.png)

### 2. korak: omogućite dopuštenja tijeka rada

Otvorite **Settings** > **Actions** > **General**.

U odjeljku **Workflow permissions**:

1. omogućite **Allow GitHub Actions to create and approve pull requests**.
2. Spremite postavku.

Posao u nastavku izričito traži `contents: write` i `pull-requests: write` . Ostavite zadana dopuštenja tijeka rada u repozitoriju nepromijenjenima. Ako pravila organizacije blokiraju stvaranje PR-ova, zatražite od administratora odobrenu [GitHub App](#github-app-setup).

### 3. korak: dodajte tijek rada

Izradite `.github/workflows/co-op-translator.yml`:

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

Promijenite `TARGET_LANGUAGES` u jezike koji su potrebni vašem projektu. Pregled upotrebljava Python API za provjeru samo Markdowna, baš kao i korak prijevoda. Pogreška pri prijevodu ili pregledu zaustavlja posao prije stvaranja PR-a. Tijek rada ne spaja PR automatski. Za velike repozitorije dodajte filtar `paths:` u odjeljak `on.push` kako bi se tijek rada pokretao samo kada se dokumentacija promijeni.

### Neobavezno: bilježnice i slike

Za bilježnice dodajte `-nb` u naredbu za prevođenje i postavite `notebook=True` u koraku pregleda. Za tekst na slikama proslijedite [odabir pružatelja i potrebne tajne](#prerequisites) u koraku prijevoda, u polju `env`, dodajte `-img` u naredbu, a zatim dodajte `translated_images/` u koraku PR-a, u polju `add-paths`. Vizualno pregledajte prevedene slike; deterministički pregled ne potvrđuje tekst na slikama ni jezičnu točnost.

## Postavljanje GitHub Appa

Upotrijebite odobrenu GitHub App ako vaša organizacija zahtijeva identitet aplikacije ili ako generirani PR treba pokrenuti nizvodni CI bez koraka `GITHUB_TOKEN` . Aplikacija ne zaobilazi pravila organizacije; administratori i dalje kontroliraju njezinu instalaciju i dopuštenja.

### 1. korak: izradite ili instalirajte GitHub App

Ako je dostupna, upotrijebite postojeću aplikaciju koju je omogućila organizacija ili izradite aplikaciju s dopuštenjima za čitanje i/pisanje za **Contents** i **Pull requests**. Instalirajte je u ciljni repozitorij uz sva potrebna odobrenja organizacije.

Zabilježite:

- ID aplikacije
- sadržaj privatnog ključa

Pohranite ih kao tajne repozitorija:

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### 2. korak: generirajte token aplikacije

Dodajte ovaj korak neposredno prije postojećeg koraka za pull request. Za predložak README-a upotrijebite isti uvjet uspjeha kako se token aplikacije ne bi zatražio pri pretpregledu ili neuspjelim prijevodima:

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

Zatim promijenite samo postojeći unos `token` u koraku za pull request u `${{ steps.generate_token.outputs.token }}`. Ostavite nepromijenjenima uvjet uspjeha, granu, tijelo PR-a i `add-paths` . Token je prema zadanim postavkama ograničen na trenutačni repozitorij. Ako prilagođavate standardno postavljanje umjesto predloška README-a, izostavite gore navedeni `if` : taj tijek rada upotrebljava zadani uvjet uspjeha, pa se stvaranje tokena i PR-a pokreće tek nakon uspješnog prijevoda i pregleda.

Pogledajte službeni [Action create-github-app-token](https://github.com/actions/create-github-app-token/tree/v2) za pojedinosti o instalaciji i dopuštenjima tokena.

## Ograničenja izvođača

Izvođači koje hostira GitHub imaju najveće dopušteno trajanje posla. Veliki repozitoriji ili velik broj ciljnih jezika mogu premašiti to ograničenje.

Za velika opterećenja prijevodom:

- Prevodi manje jezika po pokretanju.
- Upotrijebite zastavice za sadržaj kao što su `-md`, `-nb`, ili `-img`.
- Upotrijebite vlastiti izvođač kada veličina repozitorija ili latencija modela čine izvođače koje hostira GitHub nepouzdanima.

## Pregled u CI-ju

Upotrijebite `co-op-review` kada pull request treba provjeriti generirane prijevode bez pozivanja pružatelja LLM-a ili Visiona.

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` beta je naredba za deterministički pregled. Njezine se provjere i izlazna shema mogu mijenjati, no osmišljena je za sigurno korištenje u CI-ju jer ne zapisuje datoteke ni ne poziva pružatelje modela.