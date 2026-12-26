# Depanarea

Folosiți această pagină când o rulare de traducere reușește în mod neașteptat, eșuează în timpul configurării sau produce rezultate care trebuie revizuite.

## Începeți aici

1. Rulați mai întâi o comandă restrânsă, cum ar fi `translate -l "ko" -md`.
2. Adăugați `-d` pentru jurnalele de depanare în consolă.
3. Adăugați `-s` pentru a salva jurnalele de depanare în `<root-dir>/logs/`.
4. Rulați `co-op-review` după traducere pentru a verifica actualitatea, structura și linkurile locale.

```bash
translate -l "ko" -md -d -s
co-op-review -l "ko"
```

## Erori de configurare

### Niciun furnizor de modele lingvistice

Eroare:

```text
No language model configuration found.
```

Remediere:

- Configurați Azure OpenAI, OpenAI sau Anthropic.
- Verificați dacă variabilele sunt disponibile în mediul în care rulează comanda.
- Pentru utilizare locală, puneți-le în `.env` din rădăcina proiectului.

Consultați [Configurare](configuration.md).

### Avertisment privind retragerea Image Analysis

Avertismentul înseamnă că traducerea imaginilor utilizează Azure Vision Image Analysis 4.0. Microsoft îl va retrage pe 25 septembrie 2028. Apelurile existente pot continua până la retragere. [Alegeți un înlocuitor](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) în mediul local și în fluxurile de lucru CI.

### Date de autentificare lipsă pentru furnizorul de imagini

- Pentru Document Intelligence Read, setați `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`, `AZURE_AI_SERVICE_API_KEY` și `AZURE_AI_SERVICE_ENDPOINT`.
- Pentru furnizorul implicit GPT-6.1 Terra, verificați datele de autentificare Azure OpenAI și deployment-ul. Dacă deployment-ul lipsește, verificați `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` pe resursa configurată.
- Pentru a traduce doar textul, utilizați `-md`, `-nb` sau ambele.

### Cheie sau endpoint nevalid

Simptomele pot include `401`, erori de permisiune cu detalii redactate sau erori de acces la endpoint.

Remediere:

- Confirmați că cheia aparține aceleiași resurse Azure ca endpoint-ul.
- Confirmați că resursa acceptă furnizorul de imagini selectat atunci când utilizați `-img`.
- Confirmați că numele deployment-ului Azure OpenAI și versiunea API corespund deployment-ului dvs.
- Rulați cu jurnalele de depanare: `translate -l "ko" -md -d -s`.

## Nu s-au tradus fișiere

Cauze frecvente:

- Opțiunile selectate nu corespund fișierelor dvs.
- Fișierele traduse există deja.
- Fișierele sursă se află în directoare excluse.
- Comanda rulează din directorul rădăcină greșit al proiectului.

Verificări:

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -nb --dry-run
translate -l "ko" -img --dry-run
```

Utilizați `--root-dir` când comanda este rulată în afara directorului rădăcină al proiectului.

## Comportament neașteptat al linkurilor

Rescrierea linkurilor depinde de tipurile de conținut selectate:

- `-nb` incluse: linkurile din notebookuri pot indica spre notebookuri traduse.
- `-nb` excluse: linkurile din notebookuri pot rămâne direcționate către notebookurile sursă.
- `-img` incluse: linkurile imaginilor pot indica spre imagini traduse.
- `-img` excluse: linkurile imaginilor pot rămâne direcționate către imaginile sursă.

Rulați o traducere completă a conținutului când toate linkurile interne ar trebui să indice cu prioritate către rezultatele traduse:

```bash
translate -l "ko" -md -nb -img
```

Rulați o revizuire a linkurilor după traducere:

```bash
co-op-review -l "ko"
```

## Probleme de randare Markdown

Dacă Markdown-ul tradus se afișează incorect:

- Verificați dacă frontmatter-ul începe și se termină cu `---`.
- Verificați dacă numărul de delimitatori ai blocurilor de cod este același în fișierele sursă și cele traduse.
- Rulați `co-op-review` pentru a detecta problemele uzuale de structură.
- Traduceți din nou fișierul respectiv dacă rezultatul a fost deteriorat.

```bash
co-op-review -l "ko" --format github
```

## Acțiunea GitHub a rulat, dar nu a fost creată nicio solicitare de extragere

Dacă `peter-evans/create-pull-request` raportează că ramura nu este înaintea ramurii de bază, fluxul de lucru nu a găsit fișiere de comis.

Cauze probabile:

- Rularea traducerii nu a produs modificări.
- `.gitignore` exclude `translations/`, `translated_images/`, sau notebookuri traduse.
- `add-paths` nu corespunde directoarelor de ieșire generate.
- Pasul de traducere s-a încheiat prematur.

Remedieri:

1. Confirmați că fișierele generate există în `translations/` sau `translated_images/`.
2. Confirmați că `.gitignore` nu ignoră rezultatele generate.
3. Utilizați opțiuni corespunzătoare `add-paths`:

   ```yaml
   with:
     add-paths: |
       translations/
       translated_images/
   ```

4. Adăugați temporar opțiuni de depanare la comanda de traducere:

   ```bash
   translate -l "ko" -md -d -s
   ```

5. Confirmați că permisiunile fluxului de lucru includ:

   ```yaml
   permissions:
     contents: write
     pull-requests: write
   ```

## Calitatea traducerii

Traducerile automate pot necesita revizuire umană. Utilizați `evaluate` numai când doriți evaluarea experimentală a calității și fluxuri de lucru pentru remedierea rezultatelor cu un nivel scăzut de încredere.

!!! Experimental
    `evaluate` poate utiliza verificări bazate pe reguli și pe LLM, iar modelul de evaluare și comportamentul metadatelor se pot schimba. Nu îl includeți în verificările CI obligatorii decât dacă fluxul dvs. de lucru este pregătit pentru schimbări.

Pentru verificări CI deterministe, utilizați `co-op-review` în schimb.