# Contribuire a Co-op Translator

## La tua prima contribuzione: non serve scrivere codice

Conosci una lingua e hai notato un problema di traduzione? Puoi contribuire senza installare Python, configurare un'API o scrivere un prompt.

Apri una [segnalazione di feedback sulla traduzione](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml) e indica:

1. Quale lingua stai revisionando?
2. Dove hai trovato il problema? Includi un link al documento e alla sezione.
3. Cosa dicono il testo originale e la traduzione attuale?
4. Cosa cambieresti e perché? Se non ne sei sicuro, descrivi cosa non è chiaro.

Puoi anche revisionare il suggerimento di qualcun altro: spiega se ne conserva il significato, fornisci il contesto e menziona eventuali differenze regionali o terminologiche. Basta un piccolo esempio per iniziare. Usa estratti pubblici e non includere credenziali o documenti privati.

Per una correzione della formulazione specifica di un corso, segui la procedura di contribuzione del corso. Per comportamenti ricorrenti della traduzione, problemi di struttura o regole linguistiche riutilizzabili, segnala il problema qui e inserisci un link a eventuali issue correlate del corso invece di copiare l'intera discussione. Se non ne sei sicuro, dillo: i maintainer possono aiutarti a determinarne l'ambito.

Consulta [Contribuire ai miglioramenti linguistici](docs/language-contributions.md) per un esempio di segnalazione della community giapponese e un esempio esistente di regola linguistica. Segnalare e revisionare esempi sono contributi preziosi anche se non invii modifiche al codice. Quando descrivono le correzioni risultanti, i maintainer dovrebbero riconoscere il contributo di chi ha segnalato e revisionato.

## Accordo per le pull request

Questo progetto accoglie contributi e suggerimenti. La maggior parte dei contributi richiede di accettare un
Accordo di licenza del contributore (CLA) in cui si dichiara di avere il diritto di concederci, e di concederci effettivamente,
i diritti di utilizzare il proprio contributo. Per maggiori dettagli, visita https://cla.opensource.microsoft.com.

Quando invii una pull request, un bot CLA determinerà automaticamente se devi fornire
un CLA e contrassegnerà la PR di conseguenza (ad es. controllo di stato, commento). Segui semplicemente le istruzioni
fornite dal bot. Dovrai farlo una sola volta per tutti i repository che utilizzano il nostro CLA.

## Configurazione dell'ambiente di sviluppo

Per configurare l'ambiente di sviluppo di questo progetto, consigliamo di usare Poetry per gestire le dipendenze. Usiamo `pyproject.toml` per gestire le dipendenze del progetto e, pertanto, per installarle, dovresti usare Poetry.

### Creare un ambiente virtuale

#### Con pip

```bash
python -m venv .venv
```

#### Con Poetry

Poetry crea e gestisce l'ambiente virtuale del progetto quando vengono installate le dipendenze:

```bash
poetry install
```

### Attivare l'ambiente virtuale

#### Sia con pip che con Poetry

- Windows:

    ```bash
    .venv\Scripts\activate.bat
    ```

- Mac/Linux:

    ```bash
    source .venv/bin/activate
    ```

#### Con Poetry

```bash
poetry shell
```

### Installare il pacchetto e i pacchetti richiesti

#### Con Poetry (da pyproject.toml)

```bash
poetry install
```

### Test manuali

Prima di inviare una PR, è importante testare la funzionalità di traduzione con documentazione reale:

1. Crea una directory di test nella directory principale:
    ```bash
    mkdir test_docs
    ```

2. Copia nella directory di test alcuni documenti Markdown e immagini che vuoi tradurre. Ad esempio:
    ```bash
    cp /path/to/your/docs/*.md test_docs/
    cp /path/to/your/images/*.png test_docs/
    ```

3. Installa il pacchetto localmente:
    ```bash
    pip install -e .
    ```

4. Esegui Co-op Translator sui documenti di test:
    ```bash
    python -m co_op_translator --language-codes ko --root-dir test_docs
    ```

5. Controlla i file tradotti in `test_docs/translations` e `test_docs/translated_images` per verificare:
   - La qualità della traduzione
   - La correttezza dei commenti dei metadati
   - Il mantenimento della struttura Markdown originale
   - Il corretto funzionamento di link e immagini

Questi test manuali aiutano a garantire che le modifiche funzionino bene in scenari reali.

### Variabili d'ambiente

1. Crea un `.env` file nella directory principale copiando il file `.env.template` fornito.
1. Compila le variabili d'ambiente seguendo le istruzioni.

> [!TIP]
>
> ### Altre opzioni per l'ambiente di sviluppo
>
> Oltre a eseguire il progetto localmente, puoi usare GitHub Codespaces o VS Code Dev Containers per configurare un ambiente di sviluppo alternativo.
>
> #### GitHub Codespaces
>
> Puoi eseguire questi esempi in un ambiente virtuale usando GitHub Codespaces, senza bisogno di ulteriori impostazioni o configurazioni.
>
> Il pulsante aprirà nel browser un'istanza di VS Code basata sul Web:
>
> 1. Apri il modello (l'operazione potrebbe richiedere alcuni minuti):
>
>     [![Apri in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/azure/co-op-translator)
>
> #### Esecuzione in locale con VS Code Dev Containers
>
> ⚠️ Questa opzione funziona solo se Docker Desktop dispone di almeno 16 GB di RAM. Se hai meno di 16 GB di RAM, puoi provare l'opzione [GitHub Codespaces](#github-codespaces) oppure [configurarlo localmente](#development-environment-setup).
>
> Un'opzione correlata è VS Code Dev Containers, che aprirà il progetto nel tuo VS Code locale usando l'estensione [Dev Containers](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers):
>
> 1. Avvia Docker Desktop (installalo se non è già installato)
> 2. Apri il progetto:
>
>    [![Apri in Dev Containers](https://img.shields.io/static/v1?style=for-the-badge&label=Dev%20Containers&message=Open&color=blue&logo=visualstudiocode)](https://vscode.dev/redirect?url=vscode://ms-vscode-remote.remote-containers/cloneInVolume?url=https://github.com/azure/co-op-translator)


### Stile del codice

Usiamo [Black](https://github.com/psf/black) come formattatore del codice Python per mantenere uno stile coerente in tutto il progetto. Black è un formattatore di codice rigoroso che riformatta automaticamente il codice Python per uniformarlo allo stile Black.

Per i moduli di riesportazione dei pacchetti, come `__init__.py`, preferisci importazioni esplicite e un `__all__` elenco esplicito invece delle importazioni con caratteri jolly.

#### Configurazione

La configurazione di Black è specificata nel nostro `pyproject.toml`:

```toml
[tool.black]
line-length = 88
target-version = ['py311']
include = '\.pyi?$'
```

#### Installare Black

Puoi installare Black con Poetry (consigliato) oppure con pip:

##### Con Poetry

Black viene installato automaticamente quando configuri l'ambiente di sviluppo:
```bash
poetry install
```

##### Con pip

Se usi pip, puoi installare Black direttamente:
```bash
pip install black
```

#### Usare Black

##### Con Poetry

1. Formatta tutti i file Python del progetto:
    ```bash
    poetry run black .
    ```

2. Formatta un file o una directory specifici:
    ```bash
    poetry run black path/to/file_or_directory
    ```

##### Con pip

1. Formatta tutti i file Python del progetto:
    ```bash
    black .
    ```

2. Formatta un file o una directory specifici:
    ```bash
    black path/to/file_or_directory
    ```

> [!TIP]
> Consigliamo di configurare l'editor in modo che formatti automaticamente il codice con Black al salvataggio. La maggior parte degli editor moderni supporta questa funzione tramite estensioni o plugin.

## Eseguire Co-op Translator

Per eseguire Co-op Translator con Poetry nel tuo ambiente, segui questi passaggi:

1. Vai alla directory in cui vuoi effettuare i test di traduzione oppure crea una cartella temporanea a questo scopo.

2. Esegui il comando seguente. Sostituisci `-l ko` con il codice della lingua in cui vuoi tradurre. Il flag `-d` indica la modalità di debug.

    ```bash
    poetry run co-op-translator translate -l ko -d
    ```

> [!NOTE]
> Assicurati che il tuo ambiente Poetry sia attivato (poetry shell) prima di eseguire il comando.

## Aggiungere una nuova lingua

Accogliamo con favore i contributi che aggiungono il supporto per nuove lingue. Prima di aprire una PR, completa i passaggi seguenti per agevolare la revisione.

1. Aggiungi la lingua alla mappatura dei font
   - Modifica `src/co_op_translator/fonts/font_language_mappings.yml`
   - Aggiungi una voce con:
     - `code`: codice lingua simile allo standard ISO (ad es., `vi`)
     - `name`: nome descrittivo della lingua
     - `font`: un font incluso in `src/co_op_translator/fonts/` che supporti il sistema di scrittura
     - `rtl`: `true` se la scrittura è da destra a sinistra, altrimenti `false`

2. Includi i file dei font richiesti (se necessario)
   - Se è necessario un nuovo font, verifica la compatibilità della licenza con la distribuzione open source
   - Aggiungi il file del font a `src/co_op_translator/fonts/`

3. Verifica locale
   - Esegui traduzioni su un piccolo campione (Markdown, immagini e notebook, secondo necessità)
   - Verifica che l'output venga visualizzato correttamente, inclusi i font e l'eventuale layout RTL

4. Aggiorna la documentazione
   - Assicurati che la lingua compaia in `docs/supported-languages.md`
   - Non è necessario modificare `docs/readme-languages-template.md` : viene generato dall'elenco delle lingue supportate

5. Apri una PR
   - Descrivi la lingua aggiunta e gli eventuali aspetti relativi alle licenze dei/font
   - Se possibile, allega screenshot dei risultati visualizzati

Esempio di voce YAML:

```yaml
new_lang(code):
  name: "New Language"
  font: "NotoSans-Medium.ttf"
  rtl: false
```

### Testare la nuova lingua

Puoi testare la nuova lingua eseguendo il comando seguente:

```bash
# Create and activate a virtual environment
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
# Install the development package
pip install -e .
# Run the translation
translate -l "new_lang"
```

## Maintainer

### Messaggio di commit e strategia di merge

Per garantire coerenza e chiarezza nella cronologia dei commit del progetto, seguiamo un formato specifico per i messaggi di commit **per il messaggio del commit finale** quando si usa la strategia **Squash and Merge** .

Quando una pull request (PR) viene unita, i singoli commit vengono raggruppati in un unico commit. Il messaggio del commit finale deve seguire il formato seguente per mantenere una cronologia pulita e coerente.

#### Formato del messaggio di commit (per Squash and Merge)

Usiamo il seguente formato per i messaggi di commit:

```bash
<type>: <description> (#<PR number>)
```

- **tipo**: Specifica la categoria del commit. Usiamo i seguenti tipi:
  - `Docs`: per gli aggiornamenti alla documentazione.
  - `Build`: per le modifiche relative al sistema di build o alle dipendenze, inclusi gli aggiornamenti ai file di configurazione, ai workflow CI o al Dockerfile.
  - `Core`: per le modifiche alle funzionalità o alle funzioni principali del progetto, in particolare quelle che riguardano i file nella `src/co_op_translator/core` directory.

- **descrizione**: Un riepilogo conciso della modifica.
- **numero della PR**: Il numero della pull request associata al commit.

**Esempi**:

- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

> [!NOTE]
> Attualmente, i prefissi **`Docs`**, **`Core`**, e **`Build`** vengono aggiunti automaticamente ai titoli delle PR in base alle etichette applicate al codice sorgente modificato. Se viene applicata l'etichetta corretta, in genere non è necessario aggiornare manualmente il titolo della PR. Devi solo verificare che tutto sia corretto e che il prefisso sia stato generato nel modo giusto.

#### Strategia di merge

Usiamo **Squash and Merge** come strategia predefinita per le pull request. Questa strategia garantisce che i messaggi di commit rispettino il nostro formato, anche se i singoli commit non lo fanno.

**Motivi**:

- Una cronologia del progetto lineare e ordinata.
- Coerenza nei messaggi di commit.
- Meno rumore dovuto ai commit minori (ad es. «correzione di un refuso»).

Al momento del merge, assicurati che il messaggio del commit finale rispetti il formato descritto sopra.

**Esempio di Squash and Merge**
Se una PR contiene i seguenti commit:

- `fix typo`
- `update README`
- `adjust formatting`

Dovrebbero essere raggruppati in un unico commit:
`Docs: Improve documentation clarity and formatting (#65)`

### Procedura di rilascio

Questa sezione descrive il modo più semplice per consentire ai maintainer di pubblicare una nuova versione di Co-op Translator.

#### 1. Aggiorna la versione in `pyproject.toml`

1. Scegli il numero della versione successiva (seguiamo il versionamento semantico: `MAJOR.MINOR.PATCH`).
2. Modifica `pyproject.toml` e aggiorna il campo `version` nella sezione `[tool.poetry]`.
3. Apri una pull request dedicata che modifichi solo la versione (e gli eventuali file di lock dei metadati aggiornati/automaticamente).
4. Dopo la revisione, usa **Squash and Merge** e assicurati che il messaggio del commit finale rispetti il formato descritto sopra.

#### 2. Crea una release su GitHub

Prima della prima pubblicazione attendibile da questo repository, configura PyPI Trusted Publishing per il progetto, in modo che il workflow GitHub Actions possa scambiare l'identità OIDC di GitHub con un'autorizzazione al caricamento su PyPI. In questo modo si sostituiscono i token API con ambito limitato al repository nel workflow di pubblicazione.

1. Vai alla pagina del repository GitHub e apri **Releases** → **Crea una nuova release in bozza**.
2. Crea un nuovo tag (ad esempio, `v0.13.0`) dal branch `main` .
3. Imposta il titolo della release sullo stesso numero di versione (ad esempio, `v0.13.0`).
4. Fai clic su **Generate release notes** per compilare automaticamente il changelog.
5. Se vuoi, modifica il testo (ad esempio, per mettere in evidenza le nuove lingue supportate o le modifiche importanti).
6. Pubblica la release.
7. Verifica che il workflow di pubblicazione su PyPI abbia esito positivo e che il nuovo pacchetto compaia nella pagina del progetto.