# Referință CLI

Co-op Translator instalează următoarele puncte de intrare în linia de comandă:

- `translate`
- `evaluate`
- `migrate-links`
- `co-op-review`
- `co-op-translator-mcp`

Comenzile `translate`, `evaluate`, `migrate-links`și `co-op-review` sunt distribuite prin `co_op_translator.__main__`, care selectează implementarea comenzii în funcție de numele scriptului invocat. Serverul MCP utilizează `co_op_translator.mcp.server` direct.

Dacă nu știți ce să alegeți dintre CLI, API-ul Python și MCP, începeți cu [Alegeți fluxul de lucru](workflows.md).

## Ieșirea în consolă

Terminalele interactive folosesc formatarea Rich pentru antetul comenzii, progres și rezumate. În CI și în ieșirile non-interactive se revine automat la text simplu.

Setați `CO_OP_TRANSLATOR_OUTPUT_STYLE=plain` pentru a forța ieșirea în text simplu sau `CO_OP_TRANSLATOR_OUTPUT_STYLE=rich` pentru a forța ieșirea Rich. Setați `CO_OP_TRANSLATOR_NO_PROGRESS=1` pentru a păstra rezumatele, suprimând în același timp barele de progres în timp real.

Folosiți `translate --json-events progress.ndjson` când un alt sistem are nevoie de
progres care poate fi citit automat. CLI continuă să afișeze ieșirea destinată utilizatorilor, în timp ce
fișierul NDJSON primește evenimente `co-op.translation.event.v1` cu versiuni și
câmpuri stabile, precum `type`, `stage_key`, `completed`, `total`și
`current_path`.

## Primii pași în CLI

Începeți de aici dacă utilizați Co-op Translator dintr-un terminal:

1. Configurați un furnizor LLM conform descrierii din [Configurare](configuration.md).
2. Alegeți tipul de conținut pe care doriți să îl traduceți.
3. Rulați mai întâi o comandă restrânsă, de exemplu traducerea exclusivă a fișierelor Markdown.
4. Folosiți `--dry-run` înainte de modificări ample în depozit.
5. Folosiți `co-op-review` după traducere pentru a verifica structura și actualitatea.

| Obiectiv | Comanda cu care să începeți |
| --- | --- |
| Traducerea documentelor Markdown | `translate -l "ko" -md` |
| Traducerea notebookurilor | `translate -l "ko" -nb` |
| Traducerea textului din imagini | `translate -l "ko" -img` |
| Previzualizarea modificărilor fără a scrie fișiere | `translate -l "ko" -md --dry-run` |
| Revizuirea traducerilor existente | `co-op-review -l "ko"` |
| Actualizarea linkurilor din notebookuri și Markdown | `migrate-links -l "ko" --dry-run` |
| Expunerea instrumentelor către un client MCP | Configurați [Serverul MCP](mcp.md) în loc să rulați direct comenzile CLI. |

## translate

Traduceți fișiere Markdown, notebookuri și text din imagini într-una sau mai multe limbi țintă.

```bash
translate -l "ko ja fr"
```

### Exemple uzuale

Traduceți numai fișiere Markdown:

```bash
translate -l "de" -md
```

Traduceți numai notebookuri:

```bash
translate -l "zh-CN" -nb
```

Scrieți traducerile documentației în `docs/i18n/<lang>/`:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md
```

`--source` este un alias pentru `--root-dir`, iar `--output` este un alias pentru
`--translations-dir`. O cale de ieșire aflată deja în sursă, precum
`--source docs --output docs/i18n`, este rezolvată corect și exclusă automat
din detectarea sursei. Același model de căi este folosit pentru traducere,
revizuire și migrarea linkurilor. Ieșirea imaginilor rămâne în
`<source>/translated_images/`. Fără `--output`, ieșirea textului este scrisă implicit în
`<source>/translations/`.

Limitați detectarea și furnizați terminologia proiectului dintr-un fișier de context UTF-8:

```bash
translate --source docs --output docs/i18n -l "ko" -md \
  --include "guides/**/*.md" --exclude "archive/**" \
  --context-file translation-context.md --non-interactive
```

Contextul este inserat după regulile obligatorii ale Co-op Translator pentru protejarea Markdown,
deci nu poate dezactiva păstrarea codului sau a destinațiilor linkurilor.

Traduceți Markdown și imagini:

```bash
translate -l "pt-BR" -md -img
```

Actualizați traducerile existente ștergându-le și recreându-le:

```bash
translate -l "ko" -u
```

Rulați fără solicitări interactive:

```bash
translate -l "ko ja" -md -y
```

Salvați jurnalele:

```bash
translate -l "ko" -s
```

Scrieți evenimente de progres structurate:

```bash
translate -l "ko ja" -md --json-events progress.ndjson
```

Creați un plan înaintea unei rulări ample:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md \
  --include "**/*.md" --dry-run --plan-json plan.json
```

În timpul comenzii `--dry-run`, `--plan-json` este singurul fișier de ieșire solicitat care este
scris. Nu sunt necesare acreditările furnizorului.

### Concurența pentru text

Folosiți `--concurrency` pentru a procesa simultan mai multe perechi de fișiere text și/limbi:

```bash
translate -l "ko ja fr" -md -nb --concurrency 4
```

Valoarea implicită este `1`, ceea ce păstrează execuția secvențială. Valoarea trebuie să fie un număr întreg
pozitiv. Limita se aplică în fiecare etapă de text traducerilor Markdown
și notebookurilor noi sau neactualizate, reîncercărilor de formatare, `--fix`precum și limbilor disponibile numai în README.
Fragmentele și celulele notebookurilor dintr-un fișier își păstrează ordinea de procesare existentă.
Concurența traducerii imaginilor rămâne neschimbată.

Alegeți o valoare care se încadrează în cotele de solicitări și tokenuri ale furnizorului; reduceți-o dacă
furnizorul limitează solicitările. Această setare limitează numărul de sarcini active de/fișier și limbă,
nu numărul de solicitări pe minut. `--dry-run` rămâne o estimare locală și nu pornește niciun
lucrător de traducere.

### Opțiuni

| Opțiune | Obligatoriu | Descriere |
| --- | --- | --- |
| `-l`, `--language-codes` | Da | Coduri de limbă separate prin spații, de exemplu `"es fr de"`sau `"all"`. |
| `-r`, `--root-dir`, `--source` | Nu | Directorul sursă. Implicit este directorul curent. |
| `--translations-dir`, `--output` | Nu | Directorul de ieșire pentru Markdown și notebookuri. Căile relative sunt rezolvate în directorul sursă, cu excepția cazului în care includ deja prefixul sursei; implicit este `translations`. |
| `--include` | Nu | Includeți căile sursă care corespund acestui glob. Repetați pentru mai multe modele. |
| `--exclude` | Nu | Excludeți căile sursă care corespund acestui glob. Repetați pentru mai multe modele. |
| `--context-file` | Nu | Instrucțiuni de terminologie și stil în UTF-8, aplicate după regulile obligatorii de păstrare a sintaxei. |
| `--concurrency` | Nu | Numărul maxim de traduceri simultane pentru fișiere text și/limbi. Număr întreg pozitiv; valoarea implicită este `1`. |
| `-u`, `--update` | Nu | Ștergeți traducerile existente pentru limbile selectate și recreați-le. |
| `-img`, `--images` | Nu | Traduceți numai fișiere imagine. |
| `-md`, `--markdown` | Nu | Traduceți numai fișiere Markdown. |
| `-nb`, `--notebook` | Nu | Traduceți numai fișiere Jupyter Notebook. |
| `-d`, `--debug` | Nu | Activați jurnalizarea pentru depanare în consolă. |
| `-s`, `--save-logs` | Nu | Salvați jurnalele de nivel DEBUG în `<root-dir>/logs/`. |
| `--json-events` | Nu | Scrieți evenimente de progres al traducerii care pot fi citite automat, în format NDJSON. |
| `--plan-json` | Nu | Scrieți un plan de traducere JSON cu versiune. Opțiunea rămâne activată în timpul comenzii `--dry-run`. |
| `-x`, `--fix` | Nu | Retraduceți fișierele Markdown cu un nivel scăzut de încredere, pe baza rezultatelor evaluărilor anterioare. |
| `-c`, `--min-confidence` | Nu | Pragul de încredere pentru `--fix`. Valoarea implicită este `0.7`. |
| `--add-disclaimer`, `--no-disclaimer` | Nu | Adăugați sau suprimați avertismentele privind traducerea automată. Implicit, opțiunea este activată în CLI. |
| `-f`, `--fast` | Nu | Modul rapid pentru imagini, învechit. |
| `-y`, `--yes`, `--non-interactive` | Nu | Confirmați automat solicitările; util în CI și în rulările agenților. |
| `--repo-url` | Nu | Adresa URL a depozitului, folosită în recomandarea privind sparse-checkout din tabelul de limbi al README-ului. |
| `--migrate-language-folders` | Nu | Redenumiți directoarele cu aliasuri vechi, precum `cn` sau `tw`, în directoare BCP 47 canonice. |
| `--dry-run` | Nu | Previzualizați migrarea directoarelor de limbi și estimările traducerilor fără a scrie fișiere. |

Dacă nu este furnizat niciun indicator de tip, `translate` procesează fișiere Markdown, notebookuri și imagini. Pentru imagini, furnizorul implicit este GPT-6.1 Terra pe Azure OpenAI. [Configurați Terra sau selectați un OCR separat](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

## evaluate

Evaluați calitatea Markdown-ului tradus pentru o limbă.

!!! avertisment „Experimental”
    `evaluate` este o funcție experimentală. Poate utiliza verificări de calitate bazate pe reguli și pe LLM, scrie rezultatele evaluării în metadatele traducerii, iar modelul de evaluare și comportamentul metadatelor se pot schimba.

```bash
evaluate -l "ko"
```

### Exemple uzuale

Folosiți un prag mai strict pentru nivelul scăzut de încredere:

```bash
evaluate -l "es" -c 0.8
```

Rulați numai verificările bazate pe reguli:

```bash
evaluate -l "fr" -f
```

Rulați numai verificările bazate pe LLM:

```bash
evaluate -l "ja" -D
```

### Opțiuni

| Opțiune | Obligatoriu | Descriere |
| --- | --- | --- |
| `-l`, `--language-code` | Da | Codul limbii de evaluat. Codurile alias sunt normalizate. |
| `-r`, `--root-dir` | Nu | Directorul proiectului. Implicit este directorul curent. |
| `-c`, `--min-confidence` | Nu | Pragul folosit la listarea traducerilor cu un nivel scăzut de încredere. Valoarea implicită este `0.7`. |
| `-d`, `--debug` | Nu | Activați jurnalizarea pentru depanare. |
| `-s`, `--save-logs` | Nu | Salvați jurnalele de nivel DEBUG în `<root-dir>/logs/`. |
| `-f`, `--fast` | Nu | Numai evaluare bazată pe reguli. |
| `-D`, `--deep` | Nu | Numai evaluare bazată pe LLM. |

În mod implicit, `evaluate` utilizează atât evaluarea bazată pe reguli, cât și cea bazată pe LLM. Rezultatele sunt scrise în metadatele traducerii și rezumate în consolă.

## co-op-review

Rulați verificări deterministe de întreținere a traducerilor fără acreditări API.

!!! notă „Beta”
    `co-op-review` este o comandă beta de revizuire deterministă. Nu apelează furnizori de modele și nu scrie fișiere, însă verificările și schema rezultatelor problemelor pot evolua.

```bash
co-op-review -l "ko"
```

### Exemple uzuale

Revizuiți traducerile în coreeană și japoneză din directorul curent:

```bash
co-op-review -l "ko ja"
```

Revizuiți un director rădăcină de proiect specific:

```bash
co-op-review -l "fr" -r ./my-course
```

Revizuiți doar README-ul după o traducere limitată la README:

```bash
translate -l "ko" --readme-only -y
co-op-review -l "ko" --readme-only --format github
```

`--readme-only` ignoră celelalte documente și fișierele README imbricate. Eșuează dacă rădăcina
`README.md` lipsește. Combinată cu `--changed-from`, revizuiește numai README-ul
atunci când fișierul sursă a fost modificat. Traducerea limitată la README lasă README-ul sursă
neschimbat, inclusiv eventualii marcatori de secțiuni partajate.

Revizuiți numai fișierele sursă modificate față de o referință de bază:

```bash
co-op-review -l "ko" --changed-from origin/main
```

Afișați rezultatul în format Markdown compatibil cu GitHub pentru rezumatele CI:

```bash
co-op-review -l "ko ja" --changed-from origin/main --format github
```

Emiteți un raport de verificare JSON cu versiune:

```bash
co-op-review --source docs --output docs/i18n -l "ko" --format json
```

### Opțiuni

| Opțiune | Obligatoriu | Descriere |
| --- | --- | --- |
| `-l`, `--language-code` | Nu | Codul limbii de revizuit. Poate fi furnizat de mai multe ori sau ca valoare separată prin spații. Implicit sunt selectate toate limbile de traducere detectate. |
| `-r`, `--root-dir`, `--source` | Nu | Directorul sursă. Implicit este directorul curent. |
| `--translations-dir`, `--output` | Nu | Directorul de ieșire pentru traduceri. Implicit este `translations` în directorul sursă. |
| `--include` | Nu | Includeți căile sursă care corespund acestui glob. Repetați pentru mai multe modele. |
| `--exclude` | Nu | Excludeți căile sursă care corespund acestui glob. Repetați pentru mai multe modele. |
| `--changed-from` | Nu | Referința Git folosită pentru a limita revizuirea la fișierele sursă modificate. |
| `--readme-only` | Nu | Revizuiți numai traducerea din rădăcina `README.md` . |
| `--format` | Nu | Formatul de ieșire: `text`, `github`, sau `json`. Valoarea implicită este `text`. |

`co-op-review` verifică dacă lipsesc traduceri sau dacă sunt învechite, precum și structura Markdown și a notebookurilor,
literalii de cod protejați, linkurile locale, blocurile de text lipsă sau duplicate
și textul suspect în engleză rămas neschimbat. Verificările de completitudine și de text netradus
sunt euristici deterministe; identifică rezultate suspecte, dar nu
dovedesc calitatea lingvistică. Linkurile lipsă și textul suspect sunt avertismente
în mod implicit; problemele de structură, actualitate, blocuri lipsă și literali protejați
determină eșuarea comenzii.

## co-op-translator-mcp

Rulați serverul MCP Co-op Translator pentru agenți, editori și clienți compatibili cu MCP.

```bash
co-op-translator-mcp
```

Transportul implicit este `stdio`. Consultați ghidul [Server MCP](mcp.md) pentru configurarea clienților, instrumente, resurse și note de siguranță.

### Opțiuni

| Opțiune | Obligatoriu | Descriere |
| --- | --- | --- |
| `--transport` | Nu | Transport MCP: `stdio`, `streamable-http`, sau `sse`. Valoarea implicită este `stdio`. |

## migrate-links

Reprocesează fișierele Markdown traduse și actualizează linkurile din notebook-uri astfel încât să indice către notebook-urile traduse, atunci când sunt disponibile.

```bash
migrate-links -l "ko ja"
```

### Exemple uzuale

Previzualizați actualizările linkurilor:

```bash
migrate-links -l "ko" --dry-run
```

Procesează toate limbile acceptate fără confirmare:

```bash
migrate-links -l "all" -y
```

Rescrie linkurile numai atunci când există notebook-uri traduse:

```bash
migrate-links -l "ko" --no-fallback-to-original
```

### Opțiuni

| Opțiune | Obligatoriu | Descriere |
| --- | --- | --- |
| `-l`, `--language-codes` | Da | Coduri de limbă separate prin spații sau `"all"`. |
| `-r`, `--root-dir`, `--source` | Nu | Directorul rădăcină sursă. Implicit, este directorul curent. |
| `--translations-dir`, `--output` | Nu | Directorul de ieșire pentru traduceri. Implicit, este `translations` în directorul sursă. |
| `--include` | Nu | Include căile sursă care corespund acestui glob. Repetați pentru mai multe modele. |
| `--exclude` | Nu | Exclude căile sursă care corespund acestui glob. Repetați pentru mai multe modele. |
| `--image-dir` | Nu | Directorul imaginilor traduse, relativ la rădăcină. Implicit, este `translated_images`. |
| `--dry-run` | Nu | Afișează fișierele care ar fi modificate, fără a scrie actualizările. |
| `--fallback-to-original`, `--no-fallback-to-original` | Nu | Folosește linkurile notebook-urilor originale când lipsesc notebook-urile traduse. Activat implicit. |
| `-d`, `--debug` | Nu | Activează jurnalizarea pentru depanare. |
| `-s`, `--save-logs` | Nu | Salvează jurnalele de nivel DEBUG în `<root-dir>/logs/`. |
| `-y`, `--yes`, `--non-interactive` | Nu | Confirmă automat solicitările la procesarea tuturor limbilor. |

## Scheme pentru procesare automată

Toate denumirile schemelor sunt versionate. Se pot adăuga câmpuri în cadrul unei
versiuni; consumatorii ar trebui să ignore câmpurile pe care nu le recunosc.

- `co-op.translation.plan.v1` conține `source`, `output`, `include`,
  `exclude`, `languages`, `new_files`, `outdated_files`, `current_files`,
  `estimated_words`, `estimated_tokens`, și `api_required`. Fiecare element de fișier
  are `file` și `language`. Planurile API cu mai multe rădăcini includ planurile individuale în
  `plans`.
- `co-op.translation.event.v1` este câte un obiect JSON pe fiecare linie NDJSON. Fiecare eveniment
  are `schema`, `type`, `run_id`, și `timestamp`. În funcție de `type`, acesta
  poate include `file`, `language`, `block`, `attempt`, progresul etapelor, estimări ale numărului de tokenuri
  și de cuvinte sau `translated` și `failed` numărători finale. Evenimentele nu
  includ acreditări, secrete ale furnizorilor, solicitări sau conținutul documentelor
  traduse.
- `co-op.translation.verification.v1` conține rădăcina rezolvată, fișierele sursă,
  limbile, starea, numărul de probleme, indicatorii booleeni de verificare și înregistrările problemelor.
  Indicatorii booleeni de verificare acoperă actualitatea sursei, structura Markdown,
  euristicile de completitudine, textele literale protejate și linkurile.

## Coduri de ieșire

Comenzile destinate automatizării folosesc următoarele coduri de ieșire ale procesului:

| Cod | Semnificație |
| ---: | --- |
| `0` | Reușită. |
| `1` | Probleme de validare, inclusiv un raport de verificare nereușit. |
| `2` | Eșec parțial al traducerii după finalizarea altor fișiere. |
| `3` | Configurație sau căi nevalide ori configurarea obligatorie a furnizorului lipsește. |
| `4` | Eșec fatal la execuție. |

Fișierele neschimbate, procesate cu succes, sunt omise folosind hash-urile sursei, astfel încât o
execuție întreruptă poate fi reluată la nivel de fișier. Fișierele care au eșuat sunt reîncercate la
următoarea execuție. Reluarea persistentă la nivel de bloc nu este disponibilă în prezent.

Înainte de apelurile către model, traducerea Markdown protejează codul din blocuri delimitate, indentate și inline.
HTTP(S) URL-uri, destinațiile fragmentelor GitHub și Markdown,
destinațiile linkurilor și imaginilor, precum și `href`/`src` atributele HTML. Etichetele lizibile de oameni
și textul obișnuit rămân disponibile pentru traducere. Păstrați numele variabilelor de mediu
comenzile, căile, numele produselor și identificatorii de programare în span-uri de cod
sau adăugați reguli explicite de păstrare cu `--context-file`.

## Mediu

Când o comandă necesită acreditări pentru furnizor, configurați unul dintre aceste seturi de furnizori. `translate --dry-run` și `co-op-review` nu necesită acreditări pentru furnizor:

```bash
# Azure OpenAI
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"

# Or OpenAI
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"

# Or Anthropic
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

Imaginile folosesc implicit [GPT-6.1 Terra pe Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Pentru a folosi separat OCR, configurați Document Intelligence Read după cum urmează.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

## Structura de ieșire

Traducerile text sunt scrise în:

```text
translations/<language-code>/<original-path>
```

Imaginile traduse sunt scrise în:

```text
translated_images/<language-code>/<original-path>
```

De exemplu, traducerea `README.md` și `docs/setup.md` în coreeană produce:

```text
translations/ko/README.md
translations/ko/docs/setup.md
```

## Exemple CLI de copiat și lipit

Traduceți Markdown în trei limbi:

```bash
translate -l "ko ja fr" -md
```

Traduceți numai notebook-urile:

```bash
translate -l "zh-CN" -nb
```

Traduceți numai imaginile:

```bash
translate -l "pt-BR" -img
```

Previzualizați traducerea Markdown fără a scrie fișiere:

```bash
translate -l "de es" -md --dry-run
```

Reparați traducerile Markdown cu un nivel scăzut de încredere:

```bash
evaluate -l "ko" -c 0.8
translate -l "ko" --fix -c 0.8 -md
```

Rulați traducerea Markdown într-un mod potrivit pentru CI:

```bash
translate -l "ko ja" -md -y -s
```

Examinați rezultatul tradus:

```bash
co-op-review -l "ko ja"
```

Previzualizați migrarea linkurilor:

```bash
migrate-links -l "ko" --dry-run
```