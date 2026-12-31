# GitHub Actions

Koristite GitHub Actions kada želite da se promenjena dokumentacija u repozitorijumu automatski prevede i da se otvori zahtev za povlačenje sa generisanim rezultatima.

Počnite sa standardnim `GITHUB_TOKEN` podešavanjem, uključujući i repozitorijume organizacije ako pravila to dozvoljavaju. Pogledajte [Podešavanje GitHub App](#github-app-setup) ako vaša organizacija zahteva identitet aplikacije ili su vam potrebna automatska pokretanja nizvodnih tokova rada.

**Ljudske izmene:** ovi tokovi rada ponovo prevode izmenjene izvorne datoteke u celosti i mogu da prebrišu tekst izmenjen u njihovim prevodima. Pregledajte svaki zahtev za povlačenje pre spajanja. Za očuvanje prihvaćenih izmena na nivou Markdown blokova potrebna je prilagođena integracija sa [Python API dobavljačem stanja prevoda](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Prvi zahtev za povlačenje prevoda README datoteke

Počnite sa jednom README datotekom u korenu `README.md` i jednim ciljnim jezikom. Ovaj tok rada prevodi samo Markdown, pa Azure AI Vision nije potreban.

1. Kopirajte [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([pogledajte predložak na GitHubu](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) u `.github/workflows/translate-readme.yml` repozitorijum koji želite da prevedete i sačuvajte ga u podrazumevanoj grani tog repozitorijuma. Predložak koristi osnovnu Action u `Azure/co-op-translator@main`, koja instalira CLI iz iste izvorne reference. Za ponovljive rezultate fiksirajte proverenu reviziju.
2. Otvorite **Actions > Translate README > Run workflow**, izaberite jezik i ostavite opciju **Samo pregled** označenom. Pregledajte procenu tokena u koraku pregleda. Pregled ne poziva dobavljače modela, ne upisuje prevode niti kreira zahtev za povlačenje.
3. Dodajte tajne za jednog [dobavljača tekstualnog prevoda](#prerequisites)i omogućite opciju **Dozvoli GitHub Actions da kreira i odobrava zahteve za povlačenje** u odeljku **Settings > Actions > General**. Predložak zahteva dozvole `contents: write` i `pull-requests: write` za svoj posao; ne morate da menjate podrazumevane dozvole za svaki tok rada. Ako pravila organizacije blokiraju ove dozvole ili ovo podešavanje, obratite se administratoru i pitajte za odobreni [GitHub App](#github-app-setup).
4. Ponovo pokrenite tok rada tako da opcija **Samo pregled** ne bude označena. On obavlja pregled, prevodi, pokreće `co-op-review --readme-only`, a zatim kreira ili ažurira zahtev za povlačenje prevoda samo ako su prevod i pregled uspešni. Sažetak toka rada sadrži vezu ka zahtevu za povlačenje.
5. Pregledajte tekst i izmene datoteka u zahtevu za povlačenje, pa ga spojite kada budete spremni. Tok rada ne obavlja automatsko spajanje.

Zahtev za povlačenje sadrži samo `translations/<language>/README.md` i datoteku sa metapodacima jezika. Izvorna README datoteka ostaje neizmenjena, a veze ka drugim dokumentima i dalje upućuju na izvorne dokumente. Telo zahteva za povlačenje navodi izmenjene datoteke i rezultate strukturnog pregleda. Ako prevod ili pregled ne uspe, proverite sažetak toka rada i dnevnike neuspelog koraka; zahtev za povlačenje se ne kreira. Ako nema izmena, novi zahtev za povlačenje nije potreban.

**Napomena za organizacije i CI:** GitHub App nije obavezna, čak ni kada je repozitorijum u vlasništvu organizacije. Uz `GITHUB_TOKEN`, tokovi rada za zahteve za povlačenje — njihovo otvaranje, ažuriranje ili ponovno otvaranje — zahtevaju da korisnik sa pristupom za pisanje izabere opciju **Odobri pokretanje tokova rada**. Tokovi rada za slanje izmena ne pokreću se pomoću ovog tokena. Za nenadzirani nizvodni CI pogledajte [Podešavanje GitHub App](#github-app-setup) i GitHubova [pravila za pokretanje tokova rada](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## Preduslovi

Pre nego što napravite tok rada, podesite tajne za AI usluge koje su potrebne za prevođenje.

Za prevod teksta potreban je jedan dobavljač jezičkog modela:

- Azure OpenAI: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI: `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`, i opcionalno `OPENAI_ORG_ID` i `OPENAI_BASE_URL`
- Anthropic: `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`, i opcionalno `ANTHROPIC_BASE_URL`

Za prevod slika se podrazumevano koristi GPT-6.1 Terra. [Проверите кораке миграције](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) пре надоградње токова рада који не задају `CO_OP_TRANSLATOR_VISION_PROVIDER`. Подесите добављача у кораку превођења, у параметру `env` , да бисте га заменили.

- `azure_document_intelligence` користи `AZURE_AI_SERVICE_API_KEY` и `AZURE_AI_SERVICE_ENDPOINT` тајне поред добављача текстуалног превода.
- `azure_openai` (подразумевано) користи наведене Azure OpenAI тајне. Подесите `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` за прилагођену Terra имплементацију одвојену од модела за ћаскање.
- `azure_computer_vision` је застарело. Image Analysis 4.0 се повлачи 25. септембра 2028.

Погледајте [Конфигурација](configuration.md) и [Подешавање Azure AI](azure-ai-setup.md) за детаље локалне конфигурације.

## Стандардно подешавање

Након што испробате ток рада за README датотеку, користите ово подешавање да бисте превели Markdown датотеке у репозиторијуму на неколико језика. Пре отварања захтева за повлачење покреће преглед Markdown-а и не захтева Azure AI Vision.

### 1. корак: Додајте тајне репозиторијума

У циљном репозиторијуму отворите **Settings** > **Secrets and variables** > **Actions**, а затим додајте тајне за добављача које ће користити ваш ток рада.

![Изаберите Actions secrets](../../../docs/assets/github-actions/select-setting-action.png)

### 2. корак: Омогућите дозволе за ток рада

Отворите **Settings** > **Actions** > **General**.

У одељку **Workflow permissions**:

1. Омогућите **Allow GitHub Actions to create and approve pull requests**.
2. Сачувајте подешавање.

Посао у наставку изричито захтева `contents: write` и `pull-requests: write` . Оставите подразумеване дозволе за ток рада у репозиторијуму непромењене. Ако правила организације блокирају креирање захтева за повлачење, обратите се администратору и питајте за одобрену [GitHub App](#github-app-setup).

### 3. корак: Додајте ток рада

Направите `.github/workflows/co-op-translator.yml`:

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

Промените `TARGET_LANGUAGES` у језике који су потребни вашем пројекту. Преглед користи Python API да провери само Markdown, баш као и корак превођења. Грешка при превођењу или прегледу зауставља посао пре креирања захтева за повлачење. Ток рада не спаја захтев за повлачење аутоматски. За велике репозиторијуме додајте филтер `paths:` у одељку `on.push` да би се ток рада покретао само када се документација промени.

### Опционално: бележнице и слике

За бележнице додајте `-nb` у команду за превођење и подесите `notebook=True` у кораку прегледа. За текст на сликама проследите [бирач добављача и потребне тајне](#prerequisites) у кораку превођења, у параметру `env`, додајте `-img` у команду и додајте `translated_images/` у корак захтева за повлачење, у параметру `add-paths`. Визуелно прегледајте преведене слике; детерминистички преглед не потврђује текст на сликама нити језичку тачност.

## Подешавање GitHub App

Користите одобрену GitHub App ако ваша организација захтева идентитет апликације или ако генерисани захтев за повлачење треба да покрене низводни CI без корака `GITHUB_TOKEN` . Апликација не заобилази правила организације; администратори и даље контролишу њену инсталацију и дозволе.

### 1. корак: Креирајте или инсталирајте GitHub App

Користите постојећу апликацију коју је обезбедила организација, ако је доступна, или направите апликацију са приступом за читање и/писање за **Contents** и **Pull requests**. Инсталирајте је у циљни репозиторијум уз сва потребна одобрења организације.

Забележите:

- ID апликације
- Садржај приватног кључа

Сачувајте их као тајне репозиторијума:

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### 2. корак: Генеришите токен апликације

Додајте овај корак непосредно пре постојећег корака за захтев за повлачење. За предлошак README датотеке користите исти услов успешног завршетка како се токен апликације не би тражио при прегледима и неуспелим преводима:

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

Затим промените само улазни параметар `token` постојећег корака за захтев за повлачење у `${{ steps.generate_token.outputs.token }}`. Не мењајте његов услов успешног завршетка, грану, тело захтева за повлачење нити `add-paths` . Токен је подразумевано ограничен на тренутни репозиторијум. Када прилагођавате стандардно подешавање уместо предлошка README датотеке, изоставите претходни `if` : тај ток рада користи подразумевани услов успешног завршетка, па се креирање токена и захтева за повлачење покреће само ако су превод и преглед успешни.

Погледајте званичну акцију [create-github-app-token](https://github.com/actions/create-github-app-token/tree/v2) за инсталацију и дозволе токена.

## Ограничења покретача

Покретачи које хостује GitHub имају ограничено максимално трајање посла. Велики репозиторијуми или велики број циљних језика могу да премаше то ограничење.

За велика оптерећења превођења:

- Преводите мање језика у једном покретању.
- Користите заставице за садржај као што је `-md`, `-nb`, или `-img`.
- Користите сопствени покретач ако величина репозиторијума или кашњење модела чине да су покретачи које хостује GitHub непоуздани.

## Преглед у CI-ју

Користите `co-op-review` када захтев за повлачење треба да провери генерисане преводе без позивања LLM или Vision добављача.

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` је бета команда за детерминистички преглед. Њене провере и излазна шема могу да се мењају, али је осмишљена тако да буде безбедна за CI јер не уписује датотеке нити позива добављаче модела.