# Ghidul responsabilului de mentenanță

Această pagină rezumă modul în care API-ul, CLI-ul și site-ul documentației sunt interconectate.

## Limita API-ului public

API-ul Python stabil este exportat din:

```python
co_op_translator.api
```

API-ul public este organizat în funcții ajutătoare pentru traducerea conținutului, rescrierea căilor, orchestrarea proiectelor și revizuire:

```python
from co_op_translator.api import (
    ImageTranslationOptions,
    MarkdownTranslationOptions,
    NotebookTranslationOptions,
    TranslationBaseline,
    TranslationStateProvider,
    TranslationUpdate,
    run_review,
    run_translation,
    rewrite_markdown_paths,
    rewrite_notebook_paths,
    translate_image_content,
    translate_markdown_content,
    translate_notebook_content,
    translate_project,
)
```

`TranslationStateProvider` este limita de persistență pentru integrările găzduite.
Trebuie să păstreze candidații generați separat de versiunile de referință acceptate, astfel încât o
traducere neintegrată să nu poată deveni sursa de referință.

Când adăugați API-uri publice noi, actualizați:

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- testele API relevante din `tests/co_op_translator/`, precum `test_api.py` sau `test_review_api.py`

Evitați să documentați modulele de nivel inferior `core` drept API stabil, cu excepția cazului în care proiectul intenționează să le susțină direct.

## Puncte de intrare CLI

Pachetul definește aceste scripturi Poetry:

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` face dispecerizarea în funcție de numele scriptului:

- `translate` apelează `co_op_translator.cli.translate.translate_command`
- `evaluate` apelează `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` apelează `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` apelează `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` omite `__main__.py` și apelează `co_op_translator.mcp.server:main` direct.

Când adăugați sau modificați opțiuni CLI, actualizați:

- elementul relevant `src/co_op_translator/cli/*.py` comandă
- `docs/cli.md`
- testele asociate CLI-ului, dacă se schimbă comportamentul

## Server MCP

Serverul MCP este implementat în:

```python
co_op_translator.mcp.server
```

Serverul învăluie în mod intenționat API-ul Python public, în loc să apeleze modulele de nivel inferior `core` . Păstrați această limită intactă, astfel încât clienții MCP, apelanții Python și CLI-ul să aibă același comportament.

Când adăugați sau modificați instrumente MCP, actualizați:

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` dacă se schimbă suprafața API-ului public

Instrumentele de traducere a depozitului pot fi apelate de modele prin MCP și pot scrie în multe fișiere. Păstrați `dry_run=True` drept opțiune implicită și solicitați `confirm_write=True` înaintea traducerii proiectului fără simulare.

## Fluxul de traducere

Fluxul de traducere la nivel înalt al proiectului este:

1. Analizați argumentele CLI sau parametrii API.
2. Validați configurația LLM folosind `LLMConfig`.
3. Validați furnizorul de imagini configurat când este selectată traducerea imaginilor.
4. Normalizați codurile de limbă.
5. Detectați aliasurile vechi ale dosarelor de limbă.
6. Estimați volumul traducerii.
7. Actualizați secțiunile din README privind limbile/și cursurile, dacă este cazul.
8. Delegați traducerea proiectului către `ProjectTranslator`.
9. `ProjectTranslator` deleagă procesarea fișierelor către `TranslationManager`.

`TranslationManager` este alcătuit din mixinuri specializate pe tipuri de fișiere:

- `ProjectMarkdownTranslationMixin` gestionează citirea fișierelor Markdown, traducerea conținutului, rescrierea căilor, metadatele, declinările de responsabilitate și scrierea fișierelor.
- `ProjectNotebookTranslationMixin` gestionează citirea fișierelor notebook, traducerea celulelor Markdown, rescrierea căilor, metadatele, declinările de responsabilitate și scrierea fișierelor.
- `ProjectImageTranslationMixin` gestionează descoperirea imaginilor și extragerea textului/traducerea, scrierea imaginilor randate și metadatele.

API-urile de nivel inferior pentru conținut omit fluxul de lucru al proiectului:

1. `translate_markdown_content` și `translate_notebook_content` traduc doar conținutul din memorie.
2. `translate_image_content` traduce textul dintr-o singură imagine și returnează un obiect imagine randat.
3. `rewrite_markdown_paths` și `rewrite_notebook_paths` sunt funcții explicite de postprocesare. Nu efectuează traduceri și nu scriu în proiect.

## Fluxul de revizuire

Fluxul determinist de revizuire este:

1. Analizați argumentele CLI sau parametrii API.
2. Normalizați codurile de limbă solicitate.
3. Construiți una sau mai multe ținte de revizuire din `root_dir`, `root_dirs`, sau `groups`.
4. Opțional, limitați fișierele sursă folosind `--changed-from`.
5. Efectuați verificări deterministe pentru structură, actualitatea traducerii, integritatea Markdown și căile locale către linkuri/și imagini.
6. Afișați rezultatul fie ca text, fie ca Markdown în formatul GitHub.
7. Încheiați cu eroare dacă sunt găsite erori la revizuire.

Fluxul de revizuire nu necesită chei API și rămâne disponibil pentru verificări locale sau pentru CI-ul opțional al consumatorilor. Acest depozit nu rulează `co-op-review` automat la fiecare cerere de integrare.

## Actualizarea dependențelor fixate

După ce modificați o dependență în `pyproject.toml`, rulați `poetry lock` și regenerați ambele exporturi folosind `poetry-plugin-export`. Păstrați hashurile SHA-256.

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

Păstrați `az-ai-healthcheck[vision]` și `pyjwt[crypto]` în `requirements.txt` dacă exportatorul omite numele suplimentare. Rulați `python -m pytest tests/test_dependency_manifests.py` pentru a verifica versiunile, hashurile și dependențele suplimentare în raport cu fișierul de blocare.

Mediile de build, documentație și inițializare Poetry au fișiere `requirements-*.in` separate. Pentru a-l reîmprospăta pe unul dintre ele, rulați comanda din antetul corespunzător `.txt` cu `--upgrade`. Jobul fuzz folosește roata Linux x86-64 pentru Python 3.12 din `requirements-fuzz.txt`.

## Site-ul documentației

Site-ul documentației este configurat de:

```text
mkdocs.yml
requirements-docs.txt
docs/
```

Directorul `docs/` este sursa canonică a documentației. Nu adăugați ghiduri noi pentru utilizatorii finali în afara acestui director, cu excepția cazului în care proiectul introduce intenționat o altă suprafață de documentație publicată.

Construiți local:

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

Previzualizați local:

```bash
python -m mkdocs serve
```

Site-ul generat este scris în `site/`, care este ignorat de git.

## Fluxul de lucru GitHub Pages

`.github/workflows/docs.yml` construiește site-ul la cererile de integrare și îl publică la push-uri către `main`.

Fluxul de lucru instalează:

```bash
pip install --require-hashes -r requirements-docs.txt
```

Fluxul de lucru pentru documentație instalează doar setul de instrumente pentru documentație. `mkdocs.yml` indică `mkdocstrings` spre `src/` astfel încât paginile API-ului public să poată fi randate din arborele sursă fără a instala întregul set de dependențe de execuție. Dacă pe viitor documentația API necesită importarea furnizorilor opționali de execuție în timpul buildului, actualizați atât `.github/workflows/docs.yml` cât și acest ghid.

## Standardul de calitate al documentației

Înainte de a integra modificările documentației, rulați:

```bash
python -m mkdocs build --strict
git diff --check
```

Folosiți builduri stricte, astfel încât linkurile întrerupte, intrările de navigare nevalide și problemele de randare API să fie detectate din timp.