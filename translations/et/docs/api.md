# Pythoni API

Stabiilne avalik Pythoni API eksporditakse moodulist `co_op_translator.api`. Enamik integratsioone kasutab üht järgmistest töövoogudest:

| Stsenaarium | Kasuta seda siis, kui | Peamised API-d |
| --- | --- | --- |
| Üksikute failide või dokumentide tõlkimine | Sinu rakendus loeb lähtesisu, kutsub tõlkimiseks Co-op Translatorit ja otsustab, kuhu tulemus salvestada. | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Sisu ettevalmistamine hostagendi tõlkimiseks | Sinu MCP-host või rakenduse mudel tõlgib tekstilõike, samal ajal kui Co-op Translator tegeleb tükeldamise ja kokkupanemisega. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Terve hoidla tõlkimine | Soovid, et Pythoni API toimiks nagu CLI ning tegeleks failide leidmise, väljundteede, metaandmete, puhastamise ja salvestamisega. | `run_translation` |

Enamik madalama taseme mooduleid asukohas `core`, `config`, `review`ja `utils` on nende API sisendpunktide kasutatavad teostusdetailid.

MCP-kliendid kasutavad sama avalikku API-t [MCP-serveri](mcp.md)kaudu. Kasuta seda lehte otse Pythoni kutsumisel ning MCP juhendit siis, kui teed Co-op Translatori agendile või redaktorile kättesaadavaks. Kui valid CLI, Pythoni API ja MCP vahel, alusta lehelt [Töövoo valimine](workflows.md).

## API esmakordse kasutamise töövoog

Alusta siit, kui kutsud Co-op Translatorit Pythoni koodist:

1. Seadista LLM-i pakkuja, nagu kirjeldatud jaotises [Konfigureerimine](configuration.md), välja arvatud juhul, kui valmistad hostagendi tõlkimiseks ette ainult Markdowni või märkmiku tekstilõike.
2. Otsusta, kas sinu rakendus haldab failide I/O-d.
3. Kasuta sisu API-sid siis, kui sinu rakendus loeb ja kirjutab üksikuid faile.
4. Kasuta `run_translation` siis, kui Co-op Translator peaks töötlema hoidlat CLI-ga sarnaselt.
5. Kasuta `run_review` pärast tõlkimist, kui vajad automatiseerimises deterministlikke kontrolle.

| Eesmärk | Alustuseks kasutatav API |
| --- | --- |
| Ühe Markdowni stringi või faili tõlkimine | `translate_markdown_content` |
| Ühe märkmiku andmesisu tõlkimine | `translate_notebook_content` |
| Ühe pildi tõlkimine | `translate_image_content` |
| Hostagendil Markdowni või märkmiku tekstilõikude tõlkida laskmine | `start_markdown_agent_translation` või `start_notebook_agent_translation` |
| Tõlgitud linkide ümberkirjutamine pärast väljundtee valimist | `rewrite_markdown_paths` või `rewrite_notebook_paths` |
| Terve hoidla tõlkimine | `run_translation` |
| Tõlgitud väljundi ülevaatamine | `run_review` |

## Stsenaarium 1: üksikute failide või dokumentide tõlkimine

Kasuta seda töövoogu, kui sul on juba fail, redaktori puhver, märkmiku andmesisu, MCP päring või kohandatud torusisend. Sinu kood haldab failide I/O-d:

1. Loe lähtesisu.
2. Kutsu sisu tõlkimise API-t.
3. Soovi korral kutsu tee ümberkirjutamise API-t, kui tõlgitud sisu salvestatakse projekti tõlkekausta.
4. Salvesta tulemus või tagasta see oma rakendusest.

Sisu tõlkimise API-d ei otsi projektist faile, ei kirjuta metaandmeid, ei lisa lahtiütlusi ega kirjuta linke automaatselt ümber.

### Markdowni fail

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

Kui tõlgitud Markdown ei asu Co-op Translatori projektipaigutuses, jäta `rewrite_markdown_paths` vahele ja salvesta tõlgitud string otse.

### Märkmiku fail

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

`translate_notebook_content` tõlgib Markdowni lahtrid ja säilitab mitte-Markdowni lahtrid. Teede ümberkirjutamist rakendatakse ainult Markdowni lahtritele.

### Pildifail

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

`translate_image_content` loeb lähtpildi ja tagastab renderdatud `PIL.Image.Image`. See ei kirjuta tõlgitud pildi metaandmeid.

## Stsenaarium 2: terve hoidla tõlkimine

Kasuta seda töövoogu siis, kui soovid, et Pythoni API toimiks nagu `translate` CLI. `run_translation` leiab toetatud failid, tõlgib valitud sisutüübid, kirjutab teed ümber, kirjutab väljundfailid, uuendab metaandmeid ja teeb tõlke hooldustoiminguid, näiteks puhastamist.

`run_translation` on eelistatud projekti orkestreerimise sisendpunkt. `translate_project` eksporditakse sama käitumisega ühilduvusaliasena.

Tõlgi praeguse hoidla Markdowni failid korea ja jaapani keelde:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

Tõlgi määratud projekti juurest ainult märkmikud:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

Vaata tõlkemahu eelvaadet ilma faile kirjutamata:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

Määra agendi käivitamiseks sõnaselgelt lähte-, väljundi-, avastamis- ja kontekstiseaded:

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

`source` ja `output` on järgmiste aliasnimed: `root_dir` ja `translations_dir`.
Ühine teelahendaja jätab automaatselt välja väljundkausta, mis asub pesastatult
lähtekausta sees. Kontekstistring või UTF-8-kodeeringus kontekstifail lisatakse pärast
kohustuslikke süntaksi säilitamise reegleid ja enne lähtesisu.

Tõlgi tekstifaile igas tõlkeetapis samaaegselt:

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` peab olema positiivne täisarv ja vaikimisi on selle väärtus `1`. See piirab aktiivsete
faili/ja keele kombinatsioonide arvu, sealhulgas aegunud tõlkeid ja ainult README-faile sisaldavaid keeli.
Piltide puhul säilib olemasolev samaaegsus ning juured ja rühmad töötavad endiselt
järjestikku. Vali teenusepakkuja kvootidele sobiv piirang; see ei ole päringute arv minutis
piiraja. Tulemused jäävad seotuks sisendiga
faili/ja keele paariga ka siis, kui tööd lõpetatakse eri järjekorras.

Salvesta integratsiooni jaoks struktureeritud edenemissündmused:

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

Sündmused kasutavad versioonitud skeemi `co-op.translation.event.v1`. Integratsioonid peaksid
tuginema stabiilsetele väljadele, näiteks `type` ja `stage_key`, mitte kasutajale mõeldud
konsoolitekstile või `stage_label`-ile. Iga sündmus sisaldab välju `schema`, `type`,
`run_id`ja `timestamp`; tüübipõhised väljad hõlmavad faili ja keelt,
uuesti proovimise plokki ja katset, etapi edenemist, hinnanguid ning lõplikke tõlgitud ja
ebaõnnestunud üksuste arve. Sündmused ei sisalda teenusepakkuja mandaate, viipasid ega
tõlgitud dokumentide sisu.

Kui `plan_json_path` on määratud, kasutab plaan
`co-op.translation.plan.v1`-i. See salvestab lahendatud teed, kaasamis- ja välistamismustrid,
keeled, uued/aegunud/kehtivad faili ja keele paarid, hinnangud ning
selle, kas teenusepakkuja kasutamine on vajalik. Mitme juurega plaan sisaldab `plans`
juurepõhiste kirjete massiivi.

Tõlgi ühe kutsega mitu sisujuurt:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

Kirjuta tõlked määratud väljundrühmadesse:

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

Kasuta keelepõhist kohatäitjat, kui iga keel peaks asuma pesastatud alamkaustas:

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

Kui ükski järgmistest `markdown`, `notebook`või `images` pole määratud, tõlgib API kõik toetatud tüübid: Markdowni, märkmikud ja pildid.

<a id="configure-markdown-recovery-models"></a>

**Markdowni taastemudelite konfigureerimine**

Anna esimese konfigureeritud Azure OpenAI ressursi juurutusnimed, et valida
Pythoni tõlkekäivituse jaoks esmane ja taastemudel.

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

Kui esmane juurutus ebaõnnestub kaks korda lõigu väljundikontrollis, kasutab Co-op
Translator selle lõigu jaoks taastemudelit ühe korra. Kui tõlkija
on lõigu alguse kontrollinud, saadab see ainult puuduva osa. Eelarvet
arvestatakse kõigi selle käivituse failide ja rühmade lõikes. Kui taotletakse mitut keelt,
jagatakse eelarve võrdselt ning võimalikud lisakutsed määratakse taotluste
järjekorras. Kui keeli on eelarvest rohkem, saab iga keel kasutada üht kutset,
kui käivituse eelarves on veel ruumi.

Kui linkide või koodi paigutuse valideerimine ebaõnnestub, tõlgib korduskatse muudetavad
tekstifragmendid, paneb need algses Markdownis uuesti kokku ja valideerib
tulemuse. Markdowni mudeli selgesõnalise marsruutimise korral säilitab valideerimine kaitstud
lingi- ja koodimarkerite algse järjekorra igal real ning lükkab tagasi uue
Markdowni koodi, mis lisati väljapoole neid markereid.

### Säilita aktsepteeritud inimeste tehtud muudatused tõlke oleku pakkuja abil

Vaikimisi jätkab Co-op Translator failide kaupa. Lõpetatud failid, mille
lähtefailide räsid vastavad, jäetakse vahele ning ebaõnnestunud faile proovitakse järgmisel
käivitusel uuesti. Kui Markdowni lähtefail on aegunud, luuakse kogu tõlgitud fail uuesti.
Salvestatud plokitasemel jätkuolek pole praegu saadaval. Majutatud
integratsioonid võivad soovi korral edastada `TranslationStateProvider` inimeste tehtud muudatuste säilitamiseks
muutmata lähteplokkides.

Pakkuja annab viimati aktsepteeritud lähte- ja/sihtkeele paari ning salvestab iga uue
kandidaadi. Aktsepteerimise eest vastutab integratsioon, näiteks
pärast tõlke-päringu ühendamist:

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

Kehtiva aktsepteeritud lähtetasemega Markdowni failide puhul joondab Co-op Translator
tipptaseme Markdowni plokid. Muutmata lähteplokkide puhul kasutatakse praeguseid tõlgitud
plokke koos inimeste tehtud muudatustega; muudetud või lisatud lähteplokid saadetakse
tõlkimisele; kustutatud lähteplokid eemaldatakse. Kui joondus on mitmetimõistetav,
sihtstruktuur on muutunud, ploki tõlge ei kehti või lähtetase pole
saadaval, kasutab Co-op Translator turvaliselt olemasolevat kogu faili
tõlkimise rada.

See API salvestab dokumentide tõlkeolekut, mitte dokumentideülest fraaside või
segmentide tõlkemälu. Praegu kehtib see Markdowni projektide
tõlkimise kohta. Märkmike ja piltide käitumine ei muutu. Parameetri `update=True`
edastamine nõuab endiselt kogu faili uuesti loomist.

Kui ühe või mitme faili tõlkimine ebaõnnestub, `run_translation` annab
`PartialTranslationError` projektitöövoo lõppedes märku veaga, selle asemel et
teatada puuduvate väljunditega õnnestunud käivitusest. Selle `translated`, `failed`,
ja `errors` väljad kirjeldavad osalist tulemust. Integratsioonid peaksid säilitama
ebaõnnestunud failide varasema aktsepteeritud tõlkeoleku.

## Tõlgitud väljundi ülevaatamine

`run_review` käivitab deterministlikud tõlkekontrollid ilma LLM-i või Visioni mandaatideta.

!!! märkus "Beeta"
    `run_review` on beetaversioonis deterministlik ülevaatamise API. See ei kutsu mudelipakkujaid ega kirjuta faile, kuid kontrollide ja probleemide skeemid võivad muutuda.

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

Pärast ainult README tõlkimist kasuta ülevaatamisel sama ulatust:

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` vaatab üle ainult `README.md` iga konfigureeritud lähtejuure all olevad failid,
sealhulgas kohandatud `groups` ja väljundkaustad. Muud dokumendid ja pesastatud
README-failid jäetakse välja. Puuduva lähte-README korral väljastatakse `ValueError`; ebaõnnestunud
tõlkekontrollid annavad veateate `RuntimeError`.

Vaata üle ainult baasviitega võrreldes muudetud failid ja väljasta GitHub Flavored Markdowni vormingus tulemus:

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

## API näited kopeerimiseks ja kleepimiseks

Tõlgi Markdowni sisu faile kirjutamata:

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

Markdowni tõlkimisel kaitstakse enne teksti mudelile saatmist piiritletud, taandega ja tekstisisene kood, HTTP(S) URL-id,
GitHubi fragmendi sihtkohad, Markdowni linkide ja piltide sihtkohad ning
`href`/`src` HTML-i atribuudid. Nähtavad linkide
sildid, HTML-i tekst ja ümbritsev proosa jäävad tõlgitavaks. Pane keskkonna
muutujate nimed, shellikäsud, failiteed ja programmeerimise identifikaatorid koodiplokkidesse
või anna selgesõnalised säilitamisjuhised parameetri `context` või
`context_file`.

Tõlgi Markdowni lingid ja kirjuta need ümber:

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

Tõlgi hoidla Pythonist:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

Tõlgi mitu juurt:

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

Säilita sõnastiku terminid:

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

## Avalikud sisendpunktid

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

::: co_op_translator.api.translate_markdown_content

::: co_op_translator.api.translate_notebook_content

::: co_op_translator.api.translate_image_content

::: co_op_translator.api.start_markdown_agent_translation

::: co_op_translator.api.finish_markdown_agent_translation

::: co_op_translator.api.start_notebook_agent_translation

::: co_op_translator.api.finish_notebook_agent_translation

::: co_op_translator.api.rewrite_markdown_paths

::: co_op_translator.api.rewrite_notebook_paths

::: co_op_translator.api.MarkdownTranslationOptions

::: co_op_translator.api.NotebookTranslationOptions

::: co_op_translator.api.ImageTranslationOptions

::: co_op_translator.api.TranslationBaseline

::: co_op_translator.api.TranslationStateProvider

::: co_op_translator.api.TranslationUpdate

::: co_op_translator.api.run_translation

::: co_op_translator.api.translate_project

::: co_op_translator.api.run_review

## Sisu tõlkimise API-d

Sisu tõlkimise API-d on mõeldud integratsioonidele, millel on sisu juba mälus, näiteks redaktorilaiendil, MCP-tööriistal, märkmikutöötlejal või kohandatud torul.

| Funktsioon | Sisend | Väljund | Faili I/O | Märkused |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | Ei | Asünkroonne. Tõlgib ainult Markdowni sisu. Ei kirjuta linke ümber, metaandmeid ega lahtiütlusi. |
| `translate_notebook_content` | Märkmiku JSON `str` või `dict` | Märkmiku JSON `str` | Ei | Asünkroonne. Tõlgib Markdowni lahtrid ja säilitab mitte-Markdowni lahtrid. Ei kirjuta linke ümber, metaandmeid ega lahtiütlusi. |
| `translate_image_content` | Pildi tee | `PIL.Image.Image` | Loeb ainult lähtepildi | Sünkroonne. Eraldab pildilt teksti ja tõlgib selle, seejärel tagastab renderdatud pildi. Tõlgitud pildi metaandmeid ei salvestata. |

`translate_markdown_content` ja `translate_notebook_content` võtavad vastu valikulise `source_path` nende suvandite kaudu. Tee edastatakse tõlkijale kontekstina; helistajad vastutavad pärast tõlkimist projektipõhise tee ümberkirjutamise eest.

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

Samu suvandeid saab edastada ka sõnastikena:

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## Agendi abil tõlkimise API-d

Agendi abil tõlkimise API-d ei kutsu Co-op Translatoris konfigureeritud LLM-i pakkujat. Need koostavad Markdowni või märkmiku osad hostagendi tõlkimiseks ning panevad seejärel lõpliku sisu tõlgitud osadest uuesti kokku.

| Funktsioon | Eesmärk |
| --- | --- |
| `start_markdown_agent_translation` | Tagastab iseseisva Markdowni töö, mis sisaldab osi, viipasid ja uuestikoostamise olekut. |
| `finish_markdown_agent_translation` | Koostab Markdowni töö ja hostagendi tõlgitud osade põhjal uuesti. |
| `start_notebook_agent_translation` | Tagastab märkmikutöö, mis sisaldab hostagendi tõlkimiseks mõeldud Markdowni lahtrite osi. |
| `finish_notebook_agent_translation` | Koostab märkmiku JSON-i uuesti, säilitades koodilahtrid, väljundid ja metaandmed. |

See töövoog on mõeldud peamiselt MCP-hostidele. Kui vajate tootmiskeskkonnas hoidla tõlkimist, kus Co-op Translator haldab pakkuja väljakutseid, kasutage `translate_markdown_content`, `translate_notebook_content`või `run_translation`.

## Teede ümberkirjutamise API-d

Teede ümberkirjutamise API-d ei tõlgi. Need uuendavad linke ja frontmatter’i teid pärast seda, kui helistajad teavad lähte- ja sihtteed ning projekti paigutust.

| Funktsioon | Ulatus | Märkused |
| --- | --- | --- |
| `rewrite_markdown_paths` | Markdowni sisu ja frontmatter | Kirjutab Markdowni lingid ja toetatud frontmatter’i tee väljad tõlgitud sihtkoha jaoks ümber. |
| `rewrite_notebook_paths` | Markdowni lahtrid märkmiku JSON-is | Rakendab igale Markdowni lahtrile Markdowni teede ümberkirjutamise ja jätab Markdowni-välised lahtrid muutmata. |

Argument `policy` võib olla järgmiste väljadega sõnastik:

| Väli | Kohustuslik | Eesmärk |
| --- | --- | --- |
| `language_code` | Jah | Sihtkeele kood, näiteks `"ko"` või `"pt-BR"`. |
| `root_dir` | Ei | Lähteprojekti juurkaust. Vaikimisi `"."`. |
| `translations_dir` | Ei | Teksti tõlke väljundkaust. Vaikimisi `translations` all `root_dir`. |
| `translated_images_dir` | Ei | Tõlgitud piltide väljundkaust. Vaikimisi `translated_images` all `root_dir`. |
| `translation_types` | Ei | Lubatud tõlketüübid. Vaikimisi Markdown, märkmikud ja pildid. |
| `lang_subdir` | Ei | Valikuline alamkaust iga keelekausta sees. |

## Projekti tõlke parameetrid

| Parameeter | Tüüp | Vaikeväärtus | Eesmärk |
| --- | --- | --- | --- |
| `language_codes` | `str` | Kohustuslik | Tühikutega eraldatud sihtkeelte koodid, näiteks `"ko ja fr"`, või `"all"`. Aliaskoodid normaliseeritakse kanoonilisteks BCP 47 väärtusteks. |
| `root_dir` | `str` | `"."` | Ühe tõlkesihi projekti juurkaust. Eiratakse, kui on antud `root_dirs` või `groups` . |
| `source` | `str \| Path \| None` | `None` | Teise võimalusena `root_dir` ühe tõlkesihi korral. |
| `update` | `bool` | `False` | Kustutab valitud keelte olemasolevad tõlked ja loob need uuesti. |
| `images` | `bool` | `False` | Kaasa piltide tõlkimine, kasutades [konfigureeritud pakkujat](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | Kaasa Markdowni tõlkimine. |
| `notebook` | `bool` | `False` | Kaasa Jupyter Notebooki tõlkimine. |
| `debug` | `bool` | `False` | Luba silumislogimine. |
| `save_logs` | `bool` | `False` | Salvesta DEBUG-taseme logifailid juurkausta `logs/` kataloogi. |
| `yes` | `bool` | `True` | Kinnita programmilise ja CI-kasutuse korral viibad automaatselt. |
| `add_disclaimer` | `bool` | `False` | Lisa tõlgitud Markdowni ja märkmikesse masintõlke lahtiütlused. |
| `translations_dir` | `str \| None` | `None` | Kohandatud teksti tõlke väljundkaust. Suhtelised teed lahendatakse iga juurkausta suhtes. |
| `output` | `str \| Path \| None` | `None` | Teise võimalusena `translations_dir`. |
| `image_dir` | `str \| None` | `None` | Kohandatud tõlgitud piltide väljundkaust. Suhtelised teed lahendatakse iga juurkausta suhtes. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Mitu juurkausta, mille väljundsätted on samad. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Selgesõnalised `(root_dir, translations_dir)` paarid. Neil on eesõigus sätte ees `root_dirs`. |
| `repo_url` | `str \| None` | `None` | Hoidla URL, mida kasutatakse README keeltetabeli juhiste renderdamisel. |
| `glossaries` | `Iterable[str] \| None` | `None` | Tõlkimise ajal säilitatavad sõnastikuterminid. Korduvad ja tühjad terminid normaliseeritakse. |
| `dry_run` | `bool` | `False` | Hinda tõlke mahtu ja vaata migratsiooni käitumist eelvaates, ilma faile kirjutamata. |
| `concurrency` | `int` | `1` | Tekstifailide samaaegsete/keeleversioonide ülempiir igas etapis. Peab olema positiivne täisarv; ei muuda piltide samaaegsust. |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | Valikulised Azure’i juurutusnimed ja Markdowni osade taastamise kogu käituse eelarve. |
| `include` | `Iterable[str] \| None` | `None` | Kaasa lähtefailide teed, mis vastavad mõnele antud glob-mustrile. |
| `exclude` | `Iterable[str] \| None` | `None` | Jäta välja lähtefailide teed, mis vastavad mõnele antud glob-mustrile. Lahendatud väljundpuu jäetakse alati välja, kui see asub lähtepuu sees. |
| `context` | `str \| None` | `None` | Terminoloogia- ja stiilijuhised, mida rakendatakse pärast kohustuslikke süntaksireegleid. |
| `context_file` | `str \| Path \| None` | `None` | UTF-8-fail, mis sisaldab tõlkekonteksti. Kui määratud on ka `context` , lisatakse faili sisu selle järele. |
| `progress_callback` | `Callable \| None` | `None` | Võtab vastu `co-op.translation.event.v1` objekte. |
| `json_events_path` | `str \| Path \| None` | `None` | Kirjutab edenemissündmused NDJSON-vormingus. Proovikäivituse ajal keelatud. |
| `plan_json_path` | `str \| Path \| None` | `None` | Kirjutab `co-op.translation.plan.v1` plaani, ka proovikäivituse ajal. |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | Valikuline aktsepteeritud lähteversiooni ja kandidaadi püsimäluadapter Markdowni järkjärguliste värskenduste jaoks. Selle ärajätmisel säilib olemasolev kogu faili töötlemise käitumine. |

## Ülevaatuse parameetrid

`run_review` on sihilikult võimalikult sarnane `run_translation` signatuuriga, et automaatika saaks tõlkimise ja ülevaatuse töövoogude vahel minimaalse harunemisega vahetada.

| Parameeter | Tüüp | Vaikeväärtus | Eesmärk |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | Ülevaadatavad sihtkeelte kaustad. Sobivad tühikutega eraldatud stringid ja itereeritavad väärtused. `"all"` vaatab üle kõik leitud tõlkekeeled. |
| `root_dir` | `str` | `"."` | Ühe ülevaatussihi projekti juurkaust. Eiratakse, kui on antud `root_dirs` või `groups` . |
| `markdown` | `bool` | `False` | Kaasa Markdowni ja MDX-i lähtefailid. |
| `notebook` | `bool` | `False` | Kaasa Jupyter Notebooki lähtefailid. |
| `images` | `bool` | `False` | Reserveeritud tõlkesuvanditega kooskõla tagamiseks. Markdownist kontrollitakse piltidele viitavaid linke. |
| `translations_dir` | `str \| None` | `None` | Kohandatud teksti tõlke väljundkaust. Suhtelised teed lahendatakse iga juurkausta suhtes. |
| `include` | `Iterable[str] \| None` | `None` | Kaasa lähtefailide teed, mis vastavad mõnele antud glob-mustrile. |
| `exclude` | `Iterable[str] \| None` | `None` | Jäta välja lähtefailide teed, mis vastavad mõnele antud glob-mustrile. Pesastatud väljundpuu jäetakse automaatselt välja. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Mitu juurkausta, mille väljundsätted on samad. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Selgesõnalised `(root_dir, translations_dir)` paarid. Neil on eesõigus sätte ees `root_dirs`. |
| `changed_from` | `str \| None` | `None` | Giti viide, mille alusel piirata ülevaatus muudetud lähtefailidega. |
| `readme_only` | `bool` | `False` | Vaata üle ainult `README.md` iga lähtejuure sees. Lähte-README puudumisel tekitatakse `ValueError`. |
| `output_format` | `str` | `"text"` | Ülevaatuse väljundvorming. Toetatud väärtused on `"text"`, `"github"`, ja `"json"`. |
| `fail_on_warnings` | `bool` | `False` | Käsitle hoiatusi lisaks vigadele tõrgetena. |
| `debug` | `bool` | `False` | Luba silumislogimine. |
| `save_logs` | `bool` | `False` | Salvesta DEBUG-taseme logifailid juurkausta `logs/` kataloogi. |

Kui ükski järgmistest `markdown`, `notebook`, või `images` pole määratud, vaatab API vajaduse korral üle Markdowni, märkmikud ja piltide lingiviited. Ülevaatus ei kutsu LLM-i pakkujat ega nõua API-võtmeid.

JSON-ülevaatuse väljund kasutab `co-op.translation.verification.v1`. See esitab
lahendatud lähtefailid ja keeled, oleku ja probleemide arvu ning tõeväärtused järgmise kohta:
lähteandmete ajakohasus, Markdowni struktuur, sisu näiline täielikkus, kaitstud
literaalid ja lingid, millele järgnevad struktureeritud probleemikirjed. Puuduvate plokkide,
duplikaatplokkide ja kahtlase tõlkimata proosa tuvastamisel kasutatakse deterministlikke
heuristikuid. Need kontrollid märgivad tõenäolisi kahjustusi või väljajätmisi; need ei mõõda
keelelist korrektsust ega stiili kvaliteeti.

## Konfiguratsiooninõuded

Pakkujapõhised tõlke-API-d vajavad enne tõlkimist pakkuja konfiguratsiooni:

- Markdowni ja märkmike tõlkimiseks on vaja LLM-i pakkujat. Seadistage Azure OpenAI, OpenAI või Anthropic.
- Piltide tõlkimisel kasutatakse [konfigureeritud pildipakkujat](configuration.md#azure-ai-vision).
- `run_translation` teeb enne projekti tõlkimise alustamist kerged ühenduvuskontrollid.
- Agendi abil tõlkimise `start_*_agent_translation` ja `finish_*_agent_translation` API-d ei kutsu Co-op Translatori LLM-i pakkujaid. Ettevalmistatud osad tõlgib hostrakendus või MCP-agent.
- `rewrite_markdown_paths`, `rewrite_notebook_paths`, ja `run_review` on deterministlikud ega vaja pakkuja mandaate.

Nõutavad Azure OpenAI muutujad:

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Nõutavad OpenAI muutujad:

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

Nõutavad Anthropic muutujad:

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` ja `ANTHROPIC_MAX_TOKENS` on valikulised. Alates Co-op Translatori versioonist 0.22.0 on kõigi pakkujate vaikimisi mudeliklient Microsoft Agent Framework. Semantic Kernelit saab endiselt ajutiselt valida sättega `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`, kuid see annab aegumise hoiatuse; vt [konfiguratsiooni](configuration.md#model-client-backend) järkjärgulise kasutuselt kõrvaldamise plaani.

Piltide vaikeseade on [GPT-6.1 Terra Azure OpenAI-s](azure-ai-setup.md#translate-images-with-azure-openai). Eraldi OCR-i kasutamiseks konfigureerige selle asemel Document Intelligence Read järgmiselt.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` on deterministlik ega vaja LLM-i ega Azure AI Visioni seadistamist.

## Käitumise märkused

- Sisu tõlkimise API-d hoiavad tõlkimise projekti teede ümberkirjutamisest lahus. Kutsu `rewrite_markdown_paths` või `rewrite_notebook_paths` selgesõnaliselt, kui tõlgitud sisu projektipõhiseid linke tuleb sihtasukohale vastavaks muuta.
- Projekti orkestreerimise API-d lisavad sisu tõlkimisele projektipõhiseid toiminguid, sealhulgas failide leidmise, kirjutamise, teede ümberkirjutamise, metaandmete haldamise, koristamise ja valikulised lahtiütlused.
- `run_translation` kuvab edenemis- ja hinnangukokkuvõtteid sama Richi-põhise aruandluse kaudu, mida kasutab CLI. Mitteinteraktiivse väljundi korral kasutatakse lihtteksti.
- `dry_run=True` arvutab hinnanguid virtuaalsete README muudatuste põhjal, kuid ei kirjuta README-faili ega tõlkefaile.
- `groups` töödeldakse järjestikku. Enne töö alustamist kuvatakse koondhinnang.
- Kui valitakse piltide tõlkimine, põhjustab puuduolev Visioni seadistus tõlkimise alguse eel vea.
- Olemasolevad aliasel põhinevad keelekaustad tuvastatakse ning käituse käigus saab need üle viia kanooniliste nimedega keelekaustadeks.
- `run_review` annab vea, kui tõlgitud failid puuduvad, tõlke metaandmed puuduvad või on aegunud või Markdowni päis on vigane/koodiplokid või tõlgitud märkmiku JSON on vigased.
- `run_review` teavitab vaikimisi hoiatustena puuduvatest kohalike Markdowni- ja pildilinkide sihtfailidest.

## Sisemine kutsetee

API delegeerib töö samale tuumteostusele, mida kasutab CLI:

Tõlkimine:

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`, või `translate_image_content` mälusiseseks tõlkimiseks.
2. `co_op_translator.api.translation.rewrite_markdown_paths` või `rewrite_notebook_paths` teede selgesõnaliseks järeltöötluseks.
3. `co_op_translator.api.translation.run_translation` projekti täielikuks orkestreerimiseks.
4. `co_op_translator.config.Config`, `LLMConfig`, ja `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. Markdowni, märkmike ja piltide tõlkimiseks mõeldud projekti kitsama fookusega mixinid.
8. Markdowni, märkmike, teksti ja piltide tõlkijad asukohas `co_op_translator.core`.

Ülevaatus:

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. deterministlikud kontrollid asukohas `co_op_translator.review.checks`

Järgmised klassid on hooldajatele kasulikud, kuid neid ei ekspordita paketitaseme stabiilse API osana.

| Klass | Moodul | Vastutus |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | Koordineerib projektitaseme tõlkimist, kataloogide haldamist, keelepõhiste metaandmete normaliseerimist ning delegeerimist Markdowni, märkmike ja piltide tõlkijatele. |
| `TranslationManager` | `co_op_translator.core.project.translation` | Teostab Markdowni, märkmike ja piltide asünkroonset failitöötlust, aegunud failide tuvastamist ning tõlke metaandmete uuendamist. |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | Orkestreerib Markdown-failide lugemist, sisu tõlkimist, teede ümberkirjutamist, metaandmeid, lahtiütlusi ja failidesse kirjutamist. |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | Orkestreerib märkmikufailide lugemist, Markdowni lahtrite tõlkimist, teede ümberkirjutamist, metaandmeid, lahtiütlusi ja failidesse kirjutamist. |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | Orkestreerib lähtepiltide leidmist, piltide tõlkimist, väljundteid, metaandmeid ja failidesse kirjutamist. |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | Leiavad tõlgitud Markdown-failide paarid, hindavad tõlke kvaliteeti ning loevad usaldusväärsuse metaandmeid vähese usaldusväärsusega tõlgete parandamise töövoogude jaoks. |
| `ReviewRunner` | `co_op_translator.review.runner` | Koordineerib deterministlikke ülevaatuskontrolle lähtefailide, sihtkeelte ja seadistatud tõlkekataloogide lõikes. |
| `ReviewTarget` | `co_op_translator.review.targets` | Kirjeldab lähtekataloogi ja selle jaoks ülevaadatavat tõlke väljundkataloogi. |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | Tuvastab pärand-aliastega keelekaustad ja koostab kanooniliste BCP 47 kaustade migreerimisplaanid. |
| `Config` | `co_op_translator.config.base_config` | Laadib `.env` failid ning kontrollib, kas vajalikud LLM-i ja valikulised Visioni teenusepakkujad on seadistatud. |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | Tuvastab Azure OpenAI, OpenAI või Anthropic teenuse automaatselt, kontrollib nõutud keskkonnamuutujaid ja teeb teenusepakkuja ühenduvusteste. |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | Tuvastab valitud pilditeenuse pakkuja ja teeb piltide tõlkimise ühenduvusteste. |