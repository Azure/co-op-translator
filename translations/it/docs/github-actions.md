# GitHub Actions

Usa GitHub Actions quando vuoi che un repository traduca automaticamente la documentazione modificata e apra una pull request con i risultati generati.

Inizia con la configurazione `GITHUB_TOKEN` standard, anche per i repository dell'organizzazione per i quali i criteri lo consentono. Consulta [Configurazione di GitHub App](#github-app-setup) se la tua organizzazione richiede un'identità App o se hai bisogno di esecuzioni automatiche dei workflow a valle.

**Modifiche umane:** questi workflow ritraducono integralmente i file sorgente modificati e possono sovrascrivere il testo modificato nelle relative traduzioni. Esamina ogni PR prima di unirla. Per conservare a livello di blocco le modifiche accettate in Markdown è necessaria un'integrazione personalizzata con il provider dello stato delle traduzioni dell'API Python [del provider dello stato delle traduzioni dell'API Python](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## La tua prima PR di traduzione del README

Inizia con un file `README.md` nella radice e una lingua di destinazione. Questo workflow traduce solo Markdown, quindi Azure AI Vision non è necessario.

1. Copia [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([visualizza il modello su GitHub](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) in `.github/workflows/translate-readme.yml` nel repository che vuoi tradurre e assegnalo al ramo predefinito del repository con un commit. Il modello usa l'azione radice in `Azure/co-op-translator@main`, che installa la CLI dallo stesso riferimento sorgente. Fissa un commit verificato per ottenere esecuzioni riproducibili.
2. Apri **Actions > Translate README > Run workflow**, scegli una lingua e lascia selezionata **Solo anteprima** . Esamina la stima dei token nel passaggio di anteprima. L'anteprima non chiama i provider di modelli, non scrive traduzioni e non crea una PR.
3. Aggiungi i segreti per un [provider di testo](#prerequisites)e abilita **Consenti a GitHub Actions di creare e approvare pull request** in **Settings > Actions > General**. Il modello richiede `contents: write` e `pull-requests: write` per il proprio job; non è necessario modificare le autorizzazioni predefinite per tutti i workflow. Se i criteri dell'organizzazione bloccano queste autorizzazioni o questa impostazione, chiedi a un amministratore informazioni su una [GitHub App](#github-app-setup).
4. Esegui di nuovo il workflow con **Solo anteprima** deselezionato. Il workflow genera un'anteprima, traduce, esegue `co-op-review --readme-only`e crea o aggiorna una PR di traduzione solo dopo che la traduzione e la revisione sono state completate correttamente. Il riepilogo del workflow include un collegamento alla PR.
5. Esamina il testo e le modifiche ai file nella PR, quindi uniscila quando vuoi. Il workflow non esegue l'unione automaticamente.

La PR contiene solo `translations/<language>/README.md` e il relativo file di metadati della lingua. Il README sorgente resta invariato e i collegamenti ad altri documenti continuano a puntare ai documenti sorgente. Il corpo della PR elenca i file modificati e i risultati della revisione strutturale. Se la traduzione o la revisione non riesce, consulta il riepilogo del workflow e i log del passaggio non riuscito; non viene creata alcuna PR. Se non ci sono modifiche, non serve una nuova PR.

**Nota per organizzazioni e CI:** Una GitHub App è facoltativa, non è un requisito per la proprietà di un'organizzazione. Con `GITHUB_TOKEN`, i workflow per le pull request che aprono, aggiornano o riaprono una PR richiedono che un utente con accesso in scrittura selezioni **Approva l'esecuzione dei workflow**. I workflow Push non vengono attivati da questo token. Per la CI a valle non presidiata, consulta [Configurazione di GitHub App](#github-app-setup) e le [regole di attivazione dei workflow](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## Prerequisiti

Prima di creare il workflow, configura i segreti del servizio IA necessari per eseguire la traduzione.

La traduzione di testo richiede un provider di modelli linguistici:

- Azure OpenAI: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI: `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`, oltre a `OPENAI_ORG_ID` e `OPENAI_BASE_URL`
- Anthropic: `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`, oltre a `ANTHROPIC_BASE_URL`

La traduzione delle immagini usa GPT-6.1 Terra per impostazione predefinita. [Consulta i passaggi per la migrazione](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) prima di aggiornare i workflow che non specificano `CO_OP_TRANSLATOR_VISION_PROVIDER`. Imposta il provider nel campo `env` del passaggio di traduzione per sostituirlo.

- `azure_document_intelligence` usa `AZURE_AI_SERVICE_API_KEY` e `AZURE_AI_SERVICE_ENDPOINT` i segreti insieme al provider di testo.
- `azure_openai` (predefinito) usa i segreti di Azure OpenAI sopra indicati. Imposta `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` per una distribuzione Terra personalizzata distinta dal modello di chat.
- `azure_computer_vision` è obsoleto. Image Analysis 4.0 verrà ritirato il 25 settembre 2028.

Consulta [Configurazione](configuration.md) e [Configurazione di Azure AI](azure-ai-setup.md) per i dettagli della configurazione locale.

## Configurazione standard

Dopo aver provato il workflow per il README, usa questa configurazione per tradurre i file Markdown di un repository in più lingue. Esegue una revisione Markdown prima di aprire una PR e non richiede Azure AI Vision.

### Passaggio 1: aggiungi i segreti del repository

Nel repository di destinazione, apri **Settings** > **Secrets and variables** > **Actions**, e aggiungi i segreti del provider che userà il workflow.

![Seleziona Actions secrets](../../../docs/assets/github-actions/select-setting-action.png)

### Passaggio 2: abilita le autorizzazioni del workflow

Apri **Settings** > **Actions** > **General**.

In **Workflow permissions**:

1. Abilita **Consenti a GitHub Actions di creare e approvare pull request**.
2. Salva l'impostazione.

Il job qui sotto richiede esplicitamente `contents: write` e `pull-requests: write` . Lascia invariate le autorizzazioni predefinite del workflow del repository. Se i criteri dell'organizzazione bloccano la creazione di PR, chiedi a un amministratore informazioni su una [GitHub App](#github-app-setup).

### Passaggio 3: aggiungi il workflow

Crea `.github/workflows/co-op-translator.yml`:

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

Modifica `TARGET_LANGUAGES` nelle lingue necessarie al tuo progetto. La revisione usa l'API Python per controllare solo i file Markdown, come il passaggio di traduzione. Un errore di traduzione o revisione interrompe il job prima della creazione della PR. Il workflow non unisce automaticamente la PR. Per i repository di grandi dimensioni, aggiungi un `paths:` filtro in `on.push` per eseguire il workflow solo quando cambia la documentazione.

### Facoltativo: notebook e immagini

Per i notebook, aggiungi `-nb` al comando di traduzione e imposta `notebook=True` nel passaggio di revisione. Per il testo nelle immagini, passa il [selettore del provider e i segreti richiesti](#prerequisites) nel `env`del passaggio di traduzione, aggiungi `-img` al comando e aggiungi `translated_images/` al `add-paths`del passaggio della PR. Esamina visivamente le immagini tradotte; la revisione deterministica non certifica il testo delle immagini né l'accuratezza linguistica.

## Configurazione di GitHub App

Usa una GitHub App approvata quando la tua organizzazione richiede un'identità App o quando la PR generata deve attivare la CI a valle senza il passaggio di `GITHUB_TOKEN` . Un'App non aggira i criteri dell'organizzazione: gli amministratori continuano a controllarne l'installazione e le autorizzazioni.

### Passaggio 1: crea o installa una GitHub App

Se disponibile, usa un'App fornita dall'organizzazione, oppure creane una con accesso di lettura e/scrittura a **Contents** e **Pull requests**. . Installala nel repository di destinazione con le eventuali approvazioni organizzative richieste.

Annota:

- ID dell'App
- Contenuto della chiave privata

Salvali come segreti del repository:

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### Passaggio 2: genera un token dell'App

Aggiungi questo passaggio immediatamente prima del passaggio esistente per la pull request. Per il modello README, usa la stessa condizione di esito positivo, in modo che le anteprime e le traduzioni non riuscite non richiedano un token dell'App:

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

Quindi modifica solo l'input `token` del passaggio esistente per la pull request impostandolo su `${{ steps.generate_token.outputs.token }}`. Mantieni invariati la condizione di esito positivo, il ramo, il corpo della PR e `add-paths` . Per impostazione predefinita, il token è limitato al repository corrente. Se adatti la configurazione standard invece del modello README, ometti il `if` precedente: quel workflow usa la condizione predefinita di esito positivo, quindi la creazione del token e della PR avviene solo dopo il completamento corretto della traduzione e della revisione.

Consulta l'azione ufficiale [create-github-app-token](https://github.com/actions/create-github-app-token/tree/v2) per i dettagli sull'installazione e sulle autorizzazioni del token.

## Limiti degli esecutori

Gli esecutori ospitati da GitHub hanno una durata massima per i job. I repository di grandi dimensioni o un numero elevato di lingue di destinazione possono superare questo limite.

Per carichi di lavoro di traduzione di grandi dimensioni:

- Traduci meno lingue per esecuzione.
- Usa flag relativi ai contenuti come `-md`, `-nb`, oppure `-img`.
- Usa un esecutore self-hosted quando le dimensioni del repository o la latenza del modello rendono inaffidabili gli esecutori ospitati.

## Revisione in CI

Usa `co-op-review` quando una pull request deve convalidare le traduzioni generate senza chiamare provider LLM o Vision.

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` è un comando beta per la revisione deterministica. I suoi controlli e lo schema di output potrebbero evolversi, ma è progettato per essere sicuro in CI perché non scrive file né chiama provider di modelli.