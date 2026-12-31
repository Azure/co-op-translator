# API-ul Python

API-ul public și stabil Python este exportat din `co_op_translator.api`. Majoritatea integrărilor folosesc unul dintre aceste fluxuri de lucru:

| Scenariu | Folosiți această opțiune când | API-uri principale |
| --- | --- | --- |
| Traduceți fișiere sau documente individuale | Aplicația dvs. citește conținutul sursă, apelează Co-op Translator pentru traducere și decide unde să salveze rezultatul. | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Pregătiți conținutul pentru traducerea de către un agent gazdă | Gazda MCP sau modelul aplicației dvs. va traduce fragmentele, iar Co-op Translator se va ocupa de împărțirea în fragmente și de reasamblare. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Traduceți un întreg depozit | Doriți ca API-ul Python să se comporte ca CLI-ul și să gestioneze descoperirea, căile de ieșire, metadatele, curățarea și scrierea fișierelor. | `run_translation` |

Majoritatea modulelor de nivel inferior din `core`, `config`, `review`, precum și `utils` sunt detalii de implementare folosite de aceste puncte de intrare ale API-ului.

Clienții MCP folosesc același API public prin intermediul [Serverului MCP](mcp.md). Folosiți această pagină când apelați direct Python, iar ghidul MCP când expuneți Co-op Translator unui agent sau editor. Dacă încercați să alegeți între CLI, API-ul Python și MCP, începeți cu [Alegeți fluxul de lucru](workflows.md).

## Fluxul API pentru prima utilizare

Începeți de aici dacă apelați Co-op Translator din cod Python:

1. Configurați un furnizor LLM conform descrierii din [Configurare](configuration.md), cu excepția cazului în care pregătiți doar fragmente Markdown sau de notebook pentru traducerea de către un agent gazdă.
2. Decideți dacă aplicația dvs. gestionează operațiunile I/O.
3. Folosiți API-urile de conținut când aplicația dvs. citește și scrie fișiere individuale.
4. Folosiți `run_translation` când Co-op Translator ar trebui să proceseze un depozit ca CLI-ul.
5. Folosiți `run_review` după traducere dacă aveți nevoie de verificări deterministe în automatizare.

| Obiectiv | API-ul de la care să începeți |
| --- | --- |
| Traduceți un șir sau un fișier Markdown | `translate_markdown_content` |
| Traduceți datele unui singur notebook | `translate_notebook_content` |
| Traduceți o singură imagine | `translate_image_content` |
| Permiteți unui agent gazdă să traducă fragmente Markdown sau de notebook | `start_markdown_agent_translation` sau `start_notebook_agent_translation` |
| Rescrieți linkurile traduse după alegerea unei căi de ieșire | `rewrite_markdown_paths` sau `rewrite_notebook_paths` |
| Traduceți un întreg depozit | `run_translation` |
| Revizuiți rezultatul tradus | `run_review` |

## Scenariul 1: Traduceți fișiere sau documente individuale

Folosiți acest flux de lucru când aveți deja un fișier, un buffer de editor, datele unui notebook, o solicitare MCP sau o intrare dintr-o conductă personalizată. Codul dvs. gestionează operațiunile I/O:

1. Citiți conținutul sursă.
2. Apelați un API de traducere a conținutului.
3. Opțional, apelați un API de rescriere a căilor dacă conținutul tradus va fi scris într-un dosar de traduceri al proiectului.
4. Salvați sau returnați rezultatul din aplicația dvs.

API-urile de traducere a conținutului nu descoperă proiecte, nu scriu metadate, nu adaugă declinări de responsabilitate și nu rescriu automat linkurile.

### Fișier Markdown

```python
import asyncio
from pathlib import Path

from co_op_translator.api import (
    rewrite_markdown_paths,
    translate_markdown_content,
)


async def main() -> None:
    source_path = Path("docs/guide.md")
    target_path = Path("translations/ko/docs/guide.md")

    translated = await translate_markdown_content(
        source_path.read_text(encoding="utf-8"),
        "ko",
        {"source_path": source_path},
    )

    rewritten = rewrite_markdown_paths(
        translated,
        source_path=source_path,
        target_path=target_path,
        policy={
            "language_code": "ko",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["markdown", "images"],
        },
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten, encoding="utf-8")


asyncio.run(main())
```

Dacă fișierul Markdown tradus nu va fi într-o structură de proiect Co-op Translator, omiteți `rewrite_markdown_paths` și salvați direct șirul tradus.

### Fișier notebook

```python
import asyncio
from pathlib import Path

from co_op_translator.api import (
    rewrite_notebook_paths,
    translate_notebook_content,
)


async def main() -> None:
    source_path = Path("docs/tutorial.ipynb")
    target_path = Path("translations/ja/docs/tutorial.ipynb")

    translated_json = await translate_notebook_content(
        source_path.read_text(encoding="utf-8"),
        "ja",
        {"source_path": source_path},
    )

    rewritten_json = rewrite_notebook_paths(
        translated_json,
        source_path=source_path,
        target_path=target_path,
        policy={
            "language_code": "ja",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["notebook", "images"],
        },
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten_json, encoding="utf-8")


asyncio.run(main())
```

`translate_notebook_content` traduce celulele Markdown și păstrează celulele care nu sunt Markdown. Rescrierea căilor se aplică numai celulelor Markdown.

### Fișier imagine

```python
from pathlib import Path

from co_op_translator.api import translate_image_content

source_path = Path("docs/images/hero.png")
target_path = Path("translated_images/fr/hero.png")

translated_image = translate_image_content(
    source_path,
    "fr",
    {
        "root_dir": ".",
        "fast_mode": False,
    },
)

target_path.parent.mkdir(parents=True, exist_ok=True)
translated_image.save(target_path)
```

`translate_image_content` citește imaginea sursă și returnează un `PIL.Image.Image`redat. Nu scrie metadatele imaginii traduse.

## Scenariul 2: Traduceți un întreg depozit

Folosiți acest flux de lucru când doriți ca API-ul Python să se comporte ca `translate` CLI-ul. `run_translation` descoperă fișierele acceptate, traduce tipurile de conținut selectate, rescrie căile, scrie fișierele de ieșire, actualizează metadatele și efectuează sarcini de întreținere a traducerilor, precum curățarea.

`run_translation` este punctul de intrare recomandat pentru orchestrarea proiectelor. `translate_project` este exportat ca alias de compatibilitate cu același comportament.

Traduceți fișierele Markdown din depozitul curent în coreeană și japoneză:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

Traduceți numai notebookurile dintr-o anumită rădăcină de proiect:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

Previzualizați volumul traducerilor fără a scrie fișiere:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

Folosiți setări explicite pentru sursă, ieșire, descoperire și context într-o execuție pentru agent:

```python
run_translation(
    language_codes="ko ja",
    source="docs",
    output="docs/i18n",
    include=["guides/**/*.md"],
    exclude=["archive/**"],
    markdown=True,
    context_file="translation-context.md",
    dry_run=True,
    plan_json_path="artifacts/translation-plan.json",
)
```

`source` și `output` sunt aliasuri pentru `root_dir` și `translations_dir`.
Rezolvatorul partajat de căi exclude automat un director de ieșire imbricat
în directorul sursă. Un șir de context sau un fișier de context UTF-8 este inserat după
regulile obligatorii de păstrare a sintaxei și înaintea conținutului sursă.

Traduceți fișierele text în paralel în cadrul fiecărei etape de traducere:

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` trebuie să fie un întreg pozitiv și are valoarea implicită `1`. Limitează numărul de
fișiere/și perechi de limbi active, inclusiv traducerile învechite și limbile care au doar un README.
Imaginile își păstrează concurența existentă, iar rădăcinile și grupurile continuă să ruleze
secvențial. Alegeți o limită potrivită cotelor furnizorului dvs.; aceasta nu este o limitare a ratei
solicitărilor pe minut. Rezultatele rămân asociate cu perechea de limbă și
fișier/de intrare, chiar dacă sarcinile se încheie în altă ordine.

Înregistrați evenimente structurate de progres pentru o integrare:

```python
from co_op_translator.api import TranslationEvent, run_translation


def on_event(event: TranslationEvent) -> None:
    payload = event.to_dict()
    # Store payload in your job-event table or stream it to your UI.


run_translation(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    progress_callback=on_event,
)
```

Evenimentele folosesc schema versionată `co-op.translation.event.v1`. Integrările ar trebui să
se bazeze pe câmpuri stabile, precum `type` și `stage_key`, nu pe textul destinat utilizatorilor
din consolă sau pe `stage_label`. Fiecare eveniment include `schema`, `type`,
`run_id`, precum și `timestamp`; câmpurile specifice tipului includ fișierul și limba,
blocul și încercarea de reîncercare, progresul etapei, estimările și numărul final de elemente traduse și
eșuate. Evenimentele nu conțin acreditări ale furnizorului, solicitări sau
conținutul documentelor traduse.

Când este setat `plan_json_path` , planul folosește
`co-op.translation.plan.v1`. Înregistrează căile rezolvate, modelele de includere și excludere, limbile, perechile noi,
învechite și/actuale de fișier și limbă, estimările și/dacă este necesar accesul la furnizor. Un plan cu mai multe rădăcini conține un
tablou de înregistrări, câte una pentru fiecare rădăcină. `plans`
tablou

Traduceți mai multe rădăcini de conținut într-un singur apel:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

Scrieți traducerile în grupuri de ieșire explicite:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ja",
    markdown=True,
    groups=[
        ("./course-a", "./localized/course-a"),
        ("./course-b", "./localized/course-b"),
    ],
)
```

Folosiți un substituent pentru fiecare limbă când fiecare limbă ar trebui să conțină un subdirector imbricat:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    groups=[
        ("./course", "./translations/<lang>/course"),
    ],
)
```

Dacă niciuna dintre opțiunile `markdown`, `notebook`, sau `images` nu este setată, API-ul traduce toate tipurile acceptate: Markdown, notebookuri și imagini.

<a id="configure-markdown-recovery-models"></a>

**Configurați modelele de recuperare pentru Markdown**

Transmiteți numele implementărilor din prima resursă Azure OpenAI configurată pentru a alege
un model principal și unul de recuperare pentru o execuție de traducere Python.

```python
from co_op_translator.api import MarkdownModelOptions, run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    markdown_models=MarkdownModelOptions(
        primary_deployment="markdown-primary",
        recovery_deployment="markdown-recovery",
        max_recovery_calls=20,
    ),
)
```

Dacă implementarea principală nu trece de două ori verificările rezultatului fragmentului, Co-op
Translator folosește o dată implementarea de recuperare pentru fragmentul respectiv. Dacă traducătorul
a verificat începutul fragmentului, trimite doar partea lipsă. Bugetul
se aplică tuturor fișierelor și grupurilor din această execuție. Când sunt solicitate mai multe limbi,
bugetul este împărțit în mod egal, iar apelurile suplimentare sunt alocate în ordinea
solicitărilor. Dacă numărul de limbi depășește bugetul, fiecare limbă
poate folosi un apel atât timp cât mai există buget în execuție.

Când eșuează validarea poziționării linkurilor sau a codului, reîncercarea traduce fragmentele
textuale editabile, le reasamblează în Markdown-ul original și validează
rezultatul. Cu rutarea explicită a modelelor Markdown, validarea păstrează
ordinea originală a marcatorilor protejați pentru linkuri și cod de pe fiecare linie și respinge codul Markdown nou
introdus în afara acestor marcatori.

### Păstrați editările umane acceptate cu un furnizor de stare a traducerii

În mod implicit, Co-op Translator reia procesarea la nivel de fișier. Fișierele finalizate cu
hashuri sursă identice sunt omise, iar fișierele eșuate sunt reîncercate la următoarea
execuție. Când o sursă Markdown este învechită, întregul fișier tradus este regenerat.
Starea de reluare persistentă la nivel de bloc nu este disponibilă momentan. Integrările găzduite
pot transmite opțional un `TranslationStateProvider` pentru a păstra editările
umane din blocurile sursă care nu s-au modificat.

Furnizorul oferă ultima pereche sursă/și țintă acceptată și înregistrează fiecare candidat nou.
Acceptarea rămâne responsabilitatea integrării — de exemplu,
după îmbinarea unei solicitări de extragere pentru traducere:

```python
from pathlib import Path

from co_op_translator.api import (
    TranslationBaseline,
    TranslationUpdate,
    run_translation,
)


class DatabaseTranslationState:
    def load_baseline(
        self,
        *,
        source_path: Path,
        translation_path: Path,
        language_code: str,
    ) -> TranslationBaseline | None:
        row = load_accepted_translation(
            source_path=source_path,
            translation_path=translation_path,
            language_code=language_code,
        )
        if row is None:
            return None
        return TranslationBaseline(
            source_text=row.source_text,
            target_text=row.target_text,
            revision=row.accepted_revision,
        )

    def record_candidate(
        self,
        *,
        source_path: Path,
        translation_path: Path,
        language_code: str,
        source_text: str,
        target_text: str,
        update: TranslationUpdate,
    ) -> None:
        save_translation_candidate(
            source_path=source_path,
            translation_path=translation_path,
            language_code=language_code,
            source_text=source_text,
            target_text=target_text,
            mode=update.mode,
            fallback_reason=update.fallback_reason,
        )


run_translation(
    language_codes="ko",
    root_dir="./course",
    markdown=True,
    translation_state_provider=DatabaseTranslationState(),
)
```

Pentru fișierele Markdown cu o bază acceptată validă, Co-op Translator aliniază
blocurile Markdown de nivel superior. Blocurile sursă neschimbate reutilizează blocurile
traduse curente, inclusiv editările făcute de oameni; blocurile sursă modificate sau adăugate sunt trimise
pentru traducere; blocurile sursă șterse sunt eliminate. Dacă alinierea este ambiguă,
structura țintă s-a modificat, traducerea unui bloc este invalidă sau nu este disponibilă nicio bază,
Co-op Translator revine în siguranță la fluxul existent de traducere
a întregului fișier.

Acest API stochează starea traducerii documentelor, nu o memorie de traducere
a expresiilor sau segmentelor între documente. În prezent, se aplică traducerii de proiect
Markdown. Comportamentul pentru notebookuri și imagini nu se schimbă. Transmiterea `update=True`
solicită în continuare regenerarea completă.

Dacă unul sau mai multe fișiere nu pot fi traduse, `run_translation` generează o excepție
`PartialTranslationError` după finalizarea fluxului de lucru al proiectului, în loc să
raporteze o execuție reușită cu rezultate lipsă. Câmpurile `translated`, `failed`,
și `errors` descriu rezultatul parțial. Integrările ar trebui să păstreze starea acceptată
anterior pentru fișierele eșuate.

## Revizuirea rezultatului tradus

`run_review` execută verificări deterministe ale traducerii fără acreditări LLM sau Vision.

!!! notă „Beta”
    `run_review` este un API beta de revizuire deterministă. Nu apelează furnizori de modele și nu scrie fișiere, însă verificările și schemele problemelor se pot modifica.

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

După o traducere doar a README-urilor, folosiți același domeniu pentru revizuire:

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` revizuiește numai `README.md` din fiecare rădăcină sursă configurată,
inclusiv directoarele personalizate `groups` și directoarele de ieșire. Alte documente și fișierele README
imbricate sunt excluse. Dacă lipsește README-ul sursă, se generează `ValueError`; verificările de traducere eșuate
generează o excepție `RuntimeError`.

Revizuiți numai fișierele modificate față de o referință de bază și afișați rezultatul în format GitHub:

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    changed_from="origin/main",
    output_format="github",
)
```

## Exemple de API de copiat și lipit

Traduceți conținut Markdown fără a scrie fișiere:

```python
import asyncio

from co_op_translator.api import translate_markdown_content


async def main() -> None:
    translated = await translate_markdown_content(
        "# Hello\n\nWelcome to the course.",
        "ko",
    )
    print(translated)


asyncio.run(main())
```

Traducerea Markdown protejează blocurile de cod delimitate, indentate și inline, URL-urile HTTP(S) ,
destinațiile fragmentelor GitHub, destinațiile linkurilor și imaginilor Markdown și
`href`/`src` atributele HTML înainte de a trimite textul modelului. Etichetele vizibile ale linkurilor,
textul HTML și proza din jur rămân traductibile. Puneți numele variabilelor de mediu, comenzile
shell, căile fișierelor și identificatorii de programare în fragmente de cod
sau oferiți instrucțiuni explicite de păstrare prin intermediul `context` sau
`context_file`.

Traduceți și rescrieți linkurile Markdown:

```python
import asyncio

from co_op_translator.api import rewrite_markdown_paths, translate_markdown_content


async def main() -> None:
    translated = await translate_markdown_content(
        "[Setup](../setup.md)\n\n![Hero](images/hero.png)",
        "ko",
        {"source_path": "docs/guide.md"},
    )
    rewritten = rewrite_markdown_paths(
        translated,
        source_path="docs/guide.md",
        target_path="translations/ko/docs/guide.md",
        policy={
            "language_code": "ko",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["markdown", "images"],
        },
    )
    print(rewritten)


asyncio.run(main())
```

Traduceți un depozit din Python:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

Traduceți mai multe rădăcini:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=[
        "./docs",
        "./labs",
    ],
)
```

Păstrați termenii glosarului:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    markdown=True,
    glossaries=[
        "Co-op Translator",
        "Azure AI Foundry",
        "GitHub Actions",
    ],
)
```

## Puncte de intrare publice

```python
from co_op_translator.api import (
    ImageTranslationOptions,
    MarkdownTranslationOptions,
    NotebookTranslationOptions,
    TranslationBaseline,
    TranslationStateProvider,
    TranslationUpdate,
    finish_markdown_agent_translation,
    finish_notebook_agent_translation,
    run_review,
    run_translation,
    rewrite_markdown_paths,
    rewrite_notebook_paths,
    start_markdown_agent_translation,
    start_notebook_agent_translation,
    translate_image_content,
    translate_markdown_content,
    translate_notebook_content,
    translate_project,
)
```

::: co_op_translatortranslate_markdown_contenttranslate_markdown_content

::: co_op_translatortranslate_notebook_contenttranslate_notebook_content

::: co_op_translatortranslate_image_contenttranslate_image_content

::: co_op_translatorstart_markdown_agent_translationstart_markdown_agent_translation

::: co_op_translatorfinish_markdown_agent_translationfinish_markdown_agent_translation

::: co_op_translatorstart_notebook_agent_translationstart_notebook_agent_translation

::: co_op_translatorfinish_notebook_agent_translationfinish_notebook_agent_translation

::: co_op_translatorrewrite_markdown_pathsrewrite_markdown_paths

::: co_op_translatorrewrite_notebook_pathsrewrite_notebook_paths

::: co_op_translatorMarkdownTranslationOptions

::: co_op_translatorNotebookTranslationOptions

::: co_op_translatorImageTranslationOptions

::: co_op_translatorTranslationBaseline

::: co_op_translatorTranslationStateProvider

::: co_op_translatorTranslationUpdate

::: co_op_translatorrun_translationrun_translation

::: co_op_translatortranslate_projecttranslate_project

::: co_op_translatorrun_reviewrun_review

## API-uri de traducere a conținutului

API-urile de traducere a conținutului sunt destinate integrărilor care au deja conținutul în memorie, cum ar fi o extensie de editor, un instrument MCP, un procesor de notebookuri sau o conductă personalizată.

| Funcție | Intrare | Ieșire | Operațiuni de intrare//ieșire | Note |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | Nu | Asincronă. Traduce numai conținut Markdown. Nu rescrie linkuri, nu scrie metadate și nu adaugă declinări de responsabilitate. |
| `translate_notebook_content` | JSON de notebook `str` sau `dict` | JSON de notebook `str` | Nu | Asincronă. Traduce celulele Markdown și păstrează celulele care nu sunt Markdown. Nu rescrie linkuri, nu scrie metadate și nu adaugă declinări de responsabilitate. |
| `translate_image_content` | Calea imaginii | `PIL.Image.Image` | Citește doar imaginea sursă | Sincronă. Extrage și traduce textul din imagine, apoi returnează o imagine redată. Nu salvează metadatele imaginii traduse. |

`translate_markdown_content` și `translate_notebook_content` acceptă opțional un `source_path` prin intermediul opțiunilor lor. Calea este transmisă ca context traducătorului; apelanții rămân responsabili pentru orice rescriere a căii specifică proiectului, după traducere.

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

Aceleași opțiuni pot fi transmise și ca dicționare:

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## API-uri de traducere asistată de agent

API-urile asistate de agent nu apelează furnizorul LLM configurat din Co-op Translator. Acestea pregătesc fragmente Markdown sau de notebook pentru a fi traduse de un agent gazdă, apoi reconstruiesc conținutul final din fragmentele traduse.

| Funcție | Scop |
| --- | --- |
| `start_markdown_agent_translation` | Returnează o sarcină Markdown autonomă, cu fragmente, solicitări și starea necesară reconstruirii. |
| `finish_markdown_agent_translation` | Reconstruiește Markdown dintr-o sarcină și din fragmentele traduse de agentul gazdă. |
| `start_notebook_agent_translation` | Returnează o sarcină de notebook cu fragmente din celulele Markdown, pentru traducerea de către agentul gazdă. |
| `finish_notebook_agent_translation` | Reconstituie JSON-ul notebookului, păstrând celulele de cod, rezultatele și metadatele. |

Acest flux de lucru este destinat în principal gazdelor MCP. Dacă ai nevoie de traducerea unui depozit de producție, cu Co-op Translator gestionând apelurile către furnizor, folosește `translate_markdown_content`, `translate_notebook_content`sau `run_translation`.

## API-uri de rescriere a căilor

API-urile de rescriere a căilor nu efectuează traduceri. Acestea actualizează linkurile și căile din frontmatter după ce apelanții cunosc calea sursă, calea țintă tradusă și structura proiectului.

| Funcție | Domeniu | Note |
| --- | --- | --- |
| `rewrite_markdown_paths` | Corpul Markdown și frontmatter | Rescrie linkurile Markdown și câmpurile de cale acceptate din frontmatter pentru o țintă tradusă. |
| `rewrite_notebook_paths` | Celule Markdown din JSON-ul notebookului | Aplică rescrierea căilor Markdown fiecărei celule Markdown și lasă neschimbate celulele care nu sunt Markdown. |

Argumentul `policy` poate fi un dicționar cu următoarele câmpuri:

| Câmp | Obligatoriu | Scop |
| --- | --- | --- |
| `language_code` | Da | Codul limbii țintă, de exemplu `"ko"` sau `"pt-BR"`. |
| `root_dir` | Nu | Rădăcina proiectului sursă. Valoarea implicită este `"."`. |
| `translations_dir` | Nu | Directorul de ieșire pentru traducerea textului. Valoarea implicită este `translations` din `root_dir`. |
| `translated_images_dir` | Nu | Directorul de ieșire pentru imaginile traduse. Valoarea implicită este `translated_images` din `root_dir`. |
| `translation_types` | Nu | Tipurile de traducere activate. Implicit: Markdown, notebookuri și imagini. |
| `lang_subdir` | Nu | Subdirector opțional în fiecare dosar de limbă. |

## Parametrii traducerii proiectului

| Parametru | Tip | Implicit | Scop |
| --- | --- | --- | --- |
| `language_codes` | `str` | Obligatoriu | Codurile limbilor țintă, separate prin spații, de exemplu `"ko ja fr"`, sau `"all"`. Codurile alias sunt normalizate la valorile canonice BCP 47. |
| `root_dir` | `str` | `"."` | Rădăcina proiectului pentru o singură țintă de traducere. Ignorată când sunt furnizate `root_dirs` sau `groups` . |
| `source` | `str \| Path \| None` | `None` | Alias pentru `root_dir` pentru o singură țintă de traducere. |
| `update` | `bool` | `False` | Șterge și recreează traducerile existente pentru limbile selectate. |
| `images` | `bool` | `False` | Include traducerea imaginilor cu furnizorul [configurat](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | Include traducerea Markdown. |
| `notebook` | `bool` | `False` | Include traducerea notebookurilor Jupyter. |
| `debug` | `bool` | `False` | Activează jurnalizarea pentru depanare. |
| `save_logs` | `bool` | `False` | Salvează fișiere jurnal cu nivelul DEBUG în directorul rădăcină `logs/` . |
| `yes` | `bool` | `True` | Confirmă automat solicitările pentru utilizare programatică și în CI. |
| `add_disclaimer` | `bool` | `False` | Adaugă note de declinare a responsabilității privind traducerea automată în Markdown și notebookurile traduse. |
| `translations_dir` | `str \| None` | `None` | Director de ieșire personalizat pentru traducerea textului. Căile relative se rezolvă în raport cu fiecare rădăcină. |
| `output` | `str \| Path \| None` | `None` | Alias pentru `translations_dir`. |
| `image_dir` | `str \| None` | `None` | Director personalizat de ieșire pentru imaginile traduse. Căile relative se rezolvă în raport cu fiecare rădăcină. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Mai multe rădăcini care folosesc aceleași setări de ieșire. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Perechi explicite `(root_dir, translations_dir)` . Au prioritate față de `root_dirs`. |
| `repo_url` | `str \| None` | `None` | URL-ul depozitului utilizat la redarea indicațiilor din tabelul de limbi al fișierului README. |
| `glossaries` | `Iterable[str] \| None` | `None` | Termeni din glosar care trebuie păstrați în timpul traducerii. Dublurile și termenii goi sunt normalizați. |
| `dry_run` | `bool` | `False` | Estimează volumul traducerii și previzualizează comportamentul migrării fără a scrie fișiere. |
| `concurrency` | `int` | `1` | Numărul maxim de traduceri simultane ale fișierelor text/pentru limbi în fiecare etapă. Trebuie să fie un număr întreg pozitiv; nu modifică gradul de paralelism pentru imagini. |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | Nume opționale de implementare Azure și un buget pentru întreaga execuție, destinat recuperării fragmentelor Markdown. |
| `include` | `Iterable[str] \| None` | `None` | Include căile sursă care corespund oricărui model glob furnizat. |
| `exclude` | `Iterable[str] \| None` | `None` | Exclude căile sursă care corespund oricărui model glob furnizat. Arborele de ieșire rezolvat este întotdeauna exclus dacă se află în interiorul sursei. |
| `context` | `str \| None` | `None` | Indicații privind terminologia și stilul, aplicate după regulile obligatorii de sintaxă. |
| `context_file` | `str \| Path \| None` | `None` | Fișier UTF-8 care conține contextul traducerii. Când este setat și `context` , conținutul fișierului este adăugat după acesta. |
| `progress_callback` | `Callable \| None` | `None` | Primește obiecte `co-op.translation.event.v1` . |
| `json_events_path` | `str \| Path \| None` | `None` | Scrie evenimente de progres în format NDJSON. Dezactivat în timpul unei rulări de probă. |
| `plan_json_path` | `str \| Path \| None` | `None` | Scrie un plan `co-op.translation.plan.v1` , inclusiv în timpul unei rulări de probă. |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | Adaptor opțional de persistență pentru linia de bază acceptată și candidatul actualizat, folosit la actualizările incrementale Markdown. Dacă este omis, se păstrează comportamentul existent de procesare a fișierului întreg. |

## Parametrii revizuirii

`run_review` reflectă în mod intenționat semnătura `run_translation` pe cât posibil, astfel încât automatizările să poată comuta între fluxurile de lucru pentru traducere și revizuire cu ramificare minimă.

| Parametru | Tip | Implicit | Scop |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | Dosarele limbilor țintă de revizuit. Sunt acceptate șiruri separate prin spații și iterabile. `"all"` revizuiește fiecare limbă de traducere descoperită. |
| `root_dir` | `str` | `"."` | Rădăcina proiectului pentru o singură țintă de revizuire. Ignorată când sunt furnizate `root_dirs` sau `groups` . |
| `markdown` | `bool` | `False` | Include fișierele sursă Markdown și MDX. |
| `notebook` | `bool` | `False` | Include fișierele sursă ale notebookurilor Jupyter. |
| `images` | `bool` | `False` | Rezervat pentru compatibilitate cu opțiunile de traducere. Referințele la imagini din linkuri sunt verificate în Markdown. |
| `translations_dir` | `str \| None` | `None` | Director de ieșire personalizat pentru traducerea textului. Căile relative se rezolvă în raport cu fiecare rădăcină. |
| `include` | `Iterable[str] \| None` | `None` | Include căile sursă care corespund oricărui model glob furnizat. |
| `exclude` | `Iterable[str] \| None` | `None` | Exclude căile sursă care corespund oricărui model glob furnizat. Arborele de ieșire imbricat este exclus automat. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Mai multe rădăcini care folosesc aceleași setări de ieșire. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Perechi explicite `(root_dir, translations_dir)` . Au prioritate față de `root_dirs`. |
| `changed_from` | `str \| None` | `None` | Referință Git utilizată pentru a limita revizuirea la fișierele sursă modificate. |
| `readme_only` | `bool` | `False` | Revizuiește doar `README.md` din fiecare rădăcină sursă. Dacă lipsește un README sursă, se generează `ValueError`. |
| `output_format` | `str` | `"text"` | Formatul de ieșire al revizuirii. Valorile acceptate sunt `"text"`, `"github"`, și `"json"`. |
| `fail_on_warnings` | `bool` | `False` | Tratează avertismentele ca erori, pe lângă erorile propriu-zise. |
| `debug` | `bool` | `False` | Activează jurnalizarea pentru depanare. |
| `save_logs` | `bool` | `False` | Salvează fișiere jurnal cu nivelul DEBUG în directorul rădăcină `logs/` . |

Dacă niciunul dintre `markdown`, `notebook`, sau `images` nu este setat, API-ul revizuiește Markdown, notebookuri și referințe la linkuri către imagini, acolo unde este cazul. Revizuirea nu apelează un furnizor LLM și nu necesită chei API.

Ieșirea revizuirii în format JSON folosește `co-op.translation.verification.v1`. Raportează
fișierele sursă și limbile rezolvate, numărul de stări și probleme, valori booleene pentru
actualitatea sursei, structura Markdown, caracterul aparent complet, literalii
protejați și linkuri, urmate de înregistrări structurate ale problemelor. Detectarea blocurilor lipsă,
a blocurilor duplicate și a prozei suspecte netraduse se bazează pe euristici deterministe.
Aceste verificări semnalează posibile deteriorări sau omisiuni; ele nu măsoară
corectitudinea lingvistică sau calitatea stilului.

## Cerințe de configurare

API-urile de traducere care utilizează furnizori necesită configurarea furnizorului înainte de traducere:

- Traducerea Markdown și a notebookurilor necesită un furnizor LLM. Configurează Azure OpenAI, OpenAI sau Anthropic.
- Traducerea imaginilor folosește furnizorul de imagini [configurat](configuration.md#azure-ai-vision).
- `run_translation` efectuează verificări sumare ale conectivității înainte de începerea traducerii proiectului.
- API-urile asistate de agent `start_*_agent_translation` și `finish_*_agent_translation` nu apelează furnizorii LLM ai Co-op Translator. Aplicația gazdă sau agentul MCP traduce fragmentele pregătite.
- `rewrite_markdown_paths`, `rewrite_notebook_paths`și `run_review` sunt deterministe și nu necesită acreditări pentru furnizor.

Variabile Azure OpenAI obligatorii:

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Variabile OpenAI obligatorii:

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

Variabile Anthropic obligatorii:

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` și `ANTHROPIC_MAX_TOKENS` sunt opționale. Începând cu Co-op Translator 0.22.0, Microsoft Agent Framework este clientul de model implicit pentru toți furnizorii. Semantic Kernel poate fi selectat temporar în continuare cu `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`, însă acest lucru generează un avertisment de depreciere; consultă [configurația](configuration.md#model-client-backend) pentru planul de eliminare etapizată.

Imaginile folosesc implicit [GPT-6.1 Terra pe Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Pentru a utiliza în schimb OCR separat, configurează Document Intelligence Read după cum urmează.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` este determinist și nu necesită configurarea LLM sau Azure AI Vision.

## Note despre comportament

- API-urile de traducere a conținutului păstrează traducerea separată de rescrierea căilor proiectului. Apelați `rewrite_markdown_paths` sau `rewrite_notebook_paths` explicit atunci când linkurile relative la proiect din conținutul tradus trebuie ajustate pentru o locație țintă.
- API-urile de orchestrare a proiectelor adaugă comportamente specifice proiectelor peste traducerea conținutului, inclusiv descoperirea fișierelor, scrierea, rescrierea căilor, metadatele, curățarea și declinările opționale.
- `run_translation` afișează progresul și rezumatele estimărilor prin același instrument de raportare bazat pe Rich folosit de CLI. În modul non-interactiv, rezultatul este afișat ca text simplu.
- `dry_run=True` calculează estimările folosind actualizări virtuale ale README-ului, fără a scrie în README sau în fișierele de traducere.
- `groups` sunt procesate secvențial. Înainte de începerea procesării, se afișează o singură estimare agregată.
- Când este selectată traducerea imaginilor, lipsa configurației Vision provoacă o eroare înainte de începerea traducerii.
- Dosarele de limbă existente, bazate pe aliasuri, sunt detectate și pot fi migrate la denumirile canonice ale dosarelor de limbă în cadrul execuției.
- `run_review` eșuează dacă lipsesc fișiere traduse, metadatele traducerii lipsesc sau sunt învechite, frontmatter-ul Markdown este malformat/blocurile de cod și JSON-ul notebookului tradus este invalid.
- `run_review` raportează implicit ca avertismente țintele inexistente ale linkurilor locale către Markdown și imagini.

## Fluxul intern de apeluri

API-ul delegă implementarea de bază folosită și de CLI:

Traducere:

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`, sau `translate_image_content` pentru traducerea în memorie.
2. `co_op_translator.api.translation.rewrite_markdown_paths` sau `rewrite_notebook_paths` pentru postprocesarea explicită a căilor.
3. `co_op_translator.api.translation.run_translation` pentru orchestrarea completă a proiectului.
4. `co_op_translator.config.Config`, `LLMConfig`, și `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. Mixin-uri dedicate pentru traducerea proiectelor, axate pe Markdown, notebookuri și imagini.
8. Traducătoare pentru Markdown, notebookuri, text și imagini din `co_op_translator.core`.

Revizuire:

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. Verificări deterministe în `co_op_translator.review.checks`

Următoarele clase sunt utile pentru cei care întrețin proiectul, dar nu sunt exportate ca API stabil la nivel de pachet.

| Clasă | Modul | Responsabilitate |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | Coordonează traducerea la nivel de proiect, gestionarea directoarelor, normalizarea metadatelor pentru fiecare limbă și delegarea către traducătoarele pentru Markdown, notebookuri și imagini. |
| `TranslationManager` | `co_op_translator.core.project.translation` | Efectuează procesarea asincronă a fișierelor Markdown, a notebookurilor și a imaginilor, detectarea elementelor învechite și actualizarea metadatelor traducerii. |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | Orchestrează citirea fișierelor Markdown, traducerea conținutului, rescrierea căilor, gestionarea metadatelor și a declinărilor, precum și scrierea fișierelor. |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | Orchestrează citirea fișierelor notebook, traducerea celulelor Markdown, rescrierea căilor, gestionarea metadatelor și a declinărilor, precum și scrierea fișierelor. |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | Orchestrează descoperirea imaginilor sursă, traducerea imaginilor, căile de ieșire, gestionarea metadatelor și scrierea fișierelor. |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | Găsește perechi de fișiere Markdown traduse, evaluează calitatea traducerii și citește metadatele de încredere pentru fluxurile de lucru de reparare a traducerilor cu un nivel scăzut de încredere. |
| `ReviewRunner` | `co_op_translator.review.runner` | Coordonează verificările deterministe de revizuire pentru fișierele sursă, limbile țintă și rădăcinile de traducere configurate. |
| `ReviewTarget` | `co_op_translator.review.targets` | Descrie o rădăcină sursă și directorul de ieșire al traducerii care este revizuit pentru acea rădăcină. |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | Detectează dosarele de limbă moștenite, bazate pe aliasuri, și pregătește planuri de migrare către dosare canonice BCP 47. |
| `Config` | `co_op_translator.config.base_config` | Încarcă `.env` fișiere și verifică dacă furnizorii LLM obligatorii și cei opționali pentru Vision sunt configurați. |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | Detectează automat Azure OpenAI, OpenAI sau Anthropic, validează variabilele de mediu obligatorii și verifică conectivitatea furnizorilor. |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | Detectează furnizorul de imagini selectat și verifică conectivitatea pentru traducerea imaginilor. |