# GitHub Actions

Folosiți GitHub Actions când doriți ca un depozit să traducă automat documentația modificată și să deschidă o cerere de tragere cu rezultatele generate.

Începeți cu configurația `GITHUB_TOKEN` standardă, inclusiv pentru depozitele organizației, atunci când politica permite acest lucru. Consultați [Configurarea GitHub App](#github-app-setup) dacă organizația dvs. solicită o identitate App sau aveți nevoie de rulări automate ale fluxurilor de lucru din aval.

**Editări umane:** aceste fluxuri de lucru traduc din nou integral fișierele sursă modificate și pot suprascrie formulările editate în traduceri. Examinați fiecare cerere de tragere înainte de a o îmbina. Păstrarea la nivel de bloc Markdown a editărilor acceptate necesită o integrare personalizată cu [furnizorul de stare a traducerii din API-ul Python](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Prima cerere de tragere pentru traducerea README

Începeți cu un fișier `README.md` rădăcină și o limbă țintă. Acest flux de lucru traduce doar Markdown, așadar Azure AI Vision nu este necesar.

1. Copiați [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([vedeți șablonul pe GitHub](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) în `.github/workflows/translate-readme.yml` depozitul pe care doriți să-l traduceți și confirmați-l în ramura implicită a acelui depozit. Șablonul folosește acțiunea rădăcină din `Azure/co-op-translator@main`, care instalează CLI-ul din aceeași referință sursă. Fixați un commit verificat pentru rulări reproductibile.
2. Deschideți **Acțiuni > Traducere README > Rulare flux de lucru**, alegeți o limbă și lăsați opțiunea **Doar previzualizare** bifată. Examinați estimarea tokenurilor din pasul de previzualizare. Previzualizarea nu apelează furnizori de modele, nu scrie traduceri și nu creează o cerere de tragere.
3. Adăugați secretele pentru un [furnizor de traducere text](#prerequisites)și activați opțiunea **Permiteți GitHub Actions să creeze și să aprobe cereri de tragere** în **Setări > Acțiuni > General**. Șablonul solicită `contents: write` și `pull-requests: write` pentru activitatea sa; nu este nevoie să modificați permisiunile implicite pentru fiecare flux de lucru. Dacă politica organizației blochează aceste permisiuni sau această setare, cereți unui administrator informații despre o [GitHub App](#github-app-setup).
4. Rulați din nou fluxul de lucru cu opțiunea **Doar previzualizare** debifată. Acesta previzualizează, traduce, rulează `co-op-review --readme-only`și creează sau actualizează o cerere de tragere pentru traducere numai după ce traducerea și examinarea reușesc. Rezumatul fluxului de lucru conține un link către cererea de tragere.
5. Examinați formularea și modificările fișierelor din cererea de tragere, apoi îmbinați-o când sunteți gata. Fluxul de lucru nu îmbină automat modificările.

Cererea de tragere conține doar `translations/<language>/README.md` și fișierul său cu metadatele limbii. Fișierul README sursă rămâne neschimbat, iar linkurile către alte documente continuă să indice documentele sursă. Corpul cererii de tragere enumeră fișierele modificate și rezultatele examinării structurale. Dacă traducerea sau examinarea eșuează, verificați rezumatul fluxului de lucru și jurnalele pasului eșuat; nu se creează nicio cerere de tragere. Dacă nu există modificări, nu este necesară o cerere de tragere nouă.

**Notă despre organizații și CI:** Un GitHub App este opțional, nu o cerință pentru depozitele deținute de organizații. Cu `GITHUB_TOKEN`, fluxurile de lucru pentru cererile de tragere care deschid, actualizează sau redeschid o cerere necesită ca un utilizator cu acces de scriere să selecteze opțiunea **Aprobați rularea fluxurilor de lucru**. Fluxurile de lucru Push nu sunt declanșate de acest token. Pentru CI din aval fără intervenție manuală, consultați [Configurarea GitHub App](#github-app-setup) și [regulile de declanșare a fluxurilor de lucru](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## Cerințe preliminare

Înainte de a crea fluxul de lucru, configurați secretele serviciului AI de care are nevoie rularea traducerii.

Traducerea textului necesită un singur furnizor de modele lingvistice:

- Azure OpenAI: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI: `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`, plus, opțional, `OPENAI_ORG_ID` și `OPENAI_BASE_URL`
- Anthropic: `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`, plus, opțional, `ANTHROPIC_BASE_URL`

Traducerea imaginilor folosește implicit GPT-6.1 Terra. [Consultați pașii de migrare](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) înainte de a actualiza fluxurile de lucru care omit `CO_OP_TRANSLATOR_VISION_PROVIDER`. Setați furnizorul în pasul de traducere, în `env` pentru a-l înlocui.

- `azure_document_intelligence` folosește `AZURE_AI_SERVICE_API_KEY` și `AZURE_AI_SERVICE_ENDPOINT` secretele aferente, pe lângă furnizorul de text.
- `azure_openai` (implicit) folosește secretele Azure OpenAI de mai sus. Setați `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` pentru o implementare Terra personalizată, separată de modelul de chat.
- `azure_computer_vision` este depreciat. Image Analysis 4.0 va fi retras pe 25 septembrie 2028.

Consultați [Configurarea](configuration.md) și [Configurarea Azure AI](azure-ai-setup.md) pentru detalii despre configurarea locală.

## Configurare standard

După ce încercați fluxul de lucru pentru README, folosiți această configurare pentru a traduce fișierele Markdown ale unui depozit în mai multe limbi. Aceasta rulează o examinare Markdown înainte de a deschide o cerere de tragere și nu necesită Azure AI Vision.

### Pasul 1: Adăugați secretele depozitului

În depozitul țintă, deschideți **Setări** > **Secrete și variabile** > **Acțiuni**, apoi adăugați secretele furnizorului pe care îl va folosi fluxul de lucru.

![Selectați secretele Actions](../../../docs/assets/github-actions/select-setting-action.png)

### Pasul 2: Activați permisiunile fluxului de lucru

Deschideți **Setări** > **Acțiuni** > **General**.

În secțiunea **Permisiunile fluxului de lucru**:

1. activați opțiunea **Permiteți GitHub Actions să creeze și să aprobe cereri de tragere**.
2. Salvați setarea.

Activitatea de mai jos solicită explicit `contents: write` și `pull-requests: write` . Păstrați neschimbate permisiunile implicite ale fluxului de lucru din depozit. Dacă politica organizației blochează crearea cererilor de tragere, cereți unui administrator informații despre o [GitHub App](#github-app-setup).

### Pasul 3: Adăugați fluxul de lucru

Creați `.github/workflows/co-op-translator.yml`:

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

Schimbați `TARGET_LANGUAGES` în limbile de care are nevoie proiectul dvs. Examinarea folosește API-ul Python pentru a verifica doar Markdown, la fel ca pasul de traducere. O eroare de traducere sau de examinare oprește activitatea înainte de crearea cererii de tragere. Fluxul de lucru nu îmbină automat cererea de tragere. Pentru depozitele mari, adăugați un `paths:` filtru în `on.push` astfel încât fluxul de lucru să ruleze doar atunci când se modifică documentația.

### Opțional: notebookuri și imagini

Pentru notebookuri, adăugați `-nb` la comanda de traducere și setați `notebook=True` în pasul de examinare. Pentru textul din imagini, transmiteți [selectorul furnizorului și secretele necesare](#prerequisites) în pasul de traducere, în `env`, adăugați `-img` la comandă și adăugați `translated_images/` în pasul cererii de tragere, la `add-paths`. Examinați vizual imaginile traduse; examinarea deterministă nu certifică textul din imagini sau acuratețea lingvistică.

## Configurarea GitHub App

Folosiți un GitHub App aprobat dacă organizația dvs. solicită o identitate App sau dacă cererea de tragere generată trebuie să declanșeze CI din aval fără `GITHUB_TOKEN` . Un App nu ocolește politica organizației; administratorii controlează în continuare instalarea și permisiunile acestuia.

### Pasul 1: Creați sau instalați un GitHub App

Folosiți un App existent furnizat de organizație, dacă este disponibil, sau creați unul cu acces de citire și/scriere la **Conținut** și **Cereri de tragere**. Instalați-l în depozitul țintă, cu aprobarea organizației, dacă este necesar.

Înregistrați:

- ID-ul App
- Conținutul cheii private

Stocați-le ca secrete ale depozitului:

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### Pasul 2: Generați un token App

Adăugați acest pas imediat înaintea pasului existent pentru cererea de tragere. Pentru șablonul README, folosiți aceeași condiție de succes, astfel încât previzualizările și traducerile eșuate să nu solicite un token App:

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

Apoi modificați doar `token` intrarea pasului existent pentru cererea de tragere, în `${{ steps.generate_token.outputs.token }}`. Păstrați neschimbate condiția de succes, ramura, corpul cererii de tragere și `add-paths` . În mod implicit, tokenul este limitat la depozitul curent. Când adaptați configurația standard în locul șablonului README, omiteți elementul `if` de mai sus: acel flux de lucru folosește condiția implicită de succes, astfel încât crearea tokenului și a cererii de tragere are loc doar după ce traducerea și examinarea reușesc.

Consultați acțiunea oficială [create-github-app-token](https://github.com/actions/create-github-app-token/tree/v2) pentru permisiunile de instalare și de token.

## Limitele runnerului

Runner-ele găzduite de GitHub au o durată maximă a activității. Depozitele mari sau numeroasele limbi țintă pot depăși această limită.

Pentru volume mari de traduceri:

- Traduceți mai puține limbi la fiecare rulare.
- Folosiți indicatori de conținut precum `-md`, `-nb`sau `-img`.
- Folosiți un runner auto-găzduit dacă dimensiunea depozitului sau latența modelului fac ca runner-ele găzduite să nu fie fiabile.

## Examinare în CI

Folosiți `co-op-review` atunci când o cerere de tragere trebuie să valideze traducerile generate fără a apela furnizori LLM sau Vision.

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` este o comandă beta de examinare deterministă. Verificările și schema de ieșire se pot modifica, dar comanda este concepută pentru a fi sigură în CI, deoarece nu scrie fișiere și nu apelează furnizori de modele.