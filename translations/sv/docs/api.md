# Python-API

Det stabila offentliga Python-API:t exporteras från `co_op_translator.api`. De flesta integreringar använder ett av följande arbetsflöden:

| Scenario | Använd detta när | Huvud-API:er |
| --- | --- | --- |
| Översätta enskilda filer eller dokument | Programmet läser källinnehåll, anropar Co-op Translator för översättning och avgör var resultatet ska sparas. | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Förbereda innehåll för översättning via en värdagent | Din MCP-värd eller programmets modell översätter textsegmenten, medan Co-op Translator hanterar segmentering och återuppbyggnad. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Översätta ett helt kodförråd | Du vill att Python-API:t ska fungera som CLI:t och hantera identifiering, utdatasökvägar, metadata, rensning och skrivning. | `run_translation` |

De flesta moduler på lägre nivå under `core`, `config`, `review`, och `utils` är implementeringsdetaljer som används av dessa API-ingångspunkter.

MCP-klienter använder samma offentliga API via [MCP-servern](mcp.md). Använd den här sidan när du anropar Python direkt och MCP-guiden när du gör Co-op Translator tillgängligt för en agent eller redigerare. Om du väljer mellan CLI, Python-API och MCP kan du börja med [Välj ditt arbetsflöde](workflows.md).

## API-arbetsflöde för förstagångsanvändare

Börja här om du anropar Co-op Translator från Python-kod:

1. Konfigurera en LLM-leverantör enligt beskrivningen i [Konfiguration](configuration.md), såvida du inte enbart förbereder Markdown- eller notebook-segment för översättning via en värdagent.
2. Avgör om programmet hanterar fil-I/O.
3. Använd innehålls-API:er när programmet läser och skriver enskilda filer.
4. Använd `run_translation` när Co-op Translator ska bearbeta ett kodförråd på samma sätt som CLI:t.
5. Använd `run_review` efter översättningen om du behöver deterministiska kontroller i automatisering.

| Mål | API att börja med |
| --- | --- |
| Översätta en Markdown-sträng eller -fil | `translate_markdown_content` |
| Översätta en notebook-nyttolast | `translate_notebook_content` |
| Översätta en bild | `translate_image_content` |
| Låta en värdagent översätta Markdown- eller notebook-segment | `start_markdown_agent_translation` eller `start_notebook_agent_translation` |
| Skriva om översatta länkar när du har valt en utdatasökväg | `rewrite_markdown_paths` eller `rewrite_notebook_paths` |
| Översätta ett helt kodförråd | `run_translation` |
| Granska översatt utdata | `run_review` |

## Scenario 1: Översätta enskilda filer eller dokument

Använd det här arbetsflödet när du redan har en fil, en buffert i en redigerare, en notebook-nyttolast, en MCP-begäran eller indata från en anpassad pipeline. Din kod hanterar fil-I/O:

1. Läs källinnehållet.
2. Anropa ett API för innehållsöversättning.
3. Anropa eventuellt ett API för sökvägsomskrivning om det översatta innehållet ska skrivas till en projektöversättningsmapp.
4. Spara eller returnera resultatet från programmet.

API:erna för innehållsöversättning identifierar inte projektfiler, skriver inte metadata, lägger inte till ansvarsfriskrivningar och skriver inte automatiskt om länkar.

### Markdown-fil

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

Om den översatta Markdown-filen inte ska ligga i en Co-op Translator-projektstruktur kan du hoppa över `rewrite_markdown_paths` och spara den översatta strängen direkt.

### Notebook-fil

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

`translate_notebook_content` översätter Markdown-celler och bevarar celler som inte är Markdown. Sökvägar skrivs endast om i Markdown-celler.

### Bildfil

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

`translate_image_content` läser källbilden och returnerar en renderad `PIL.Image.Image`. Den skriver inte metadata för den översatta bilden.

## Scenario 2: Översätta ett helt kodförråd

Använd det här arbetsflödet när du vill att Python-API:t ska fungera som `translate` CLI:t. `run_translation` identifierar filer som stöds, översätter valda innehållstyper, skriver om sökvägar, skriver utdatafiler, uppdaterar metadata och utför underhållsuppgifter för översättning, till exempel rensning.

`run_translation` är den rekommenderade ingångspunkten för projektorkestrering. `translate_project` exporteras som ett kompatibilitetsalias med samma beteende.

Översätt Markdown-filer i det aktuella kodförrådet till koreanska och japanska:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

Översätt endast notebook-filer från en angiven projektrot:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

Förhandsgranska översättningsvolymen utan att skriva filer:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

Använd uttryckliga inställningar för källa, utdata, filidentifiering och kontext vid en agentkörning:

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

`source` och `output` är alias för `root_dir` och `translations_dir`.
Den gemensamma sökvägslösaren utesluter automatiskt en utdatakatalog som ligger inuti
källan. En kontextsträng eller UTF-8-kodad kontextfil infogas efter
obligatoriska regler för syntaxbevarande och före källinnehållet.

Översätt textfiler samtidigt inom varje översättningssteg:

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` måste vara ett positivt heltal och har standardvärdet `1`. Det begränsar antalet aktiva
fil/språkjobb, inklusive inaktuella översättningar och språk som endast har README-filer.
Bilder behåller sin befintliga samtidighetsnivå, och rötter och grupper körs fortfarande
sekventiellt. Välj en gräns som passar leverantörens kvoter. Detta är ingen
hastighetsbegränsare för antal begäranden per minut. Resultaten kopplas fortfarande till sitt indata-
fil/språkpar även när jobben slutförs i annan ordning.

Registrera strukturerade förloppshändelser för en integrering:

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

Händelserna använder det versionshanterade schemat `co-op.translation.event.v1`. Integreringar bör
förlita sig på stabila fält som `type` och `stage_key`, inte på användarsynlig
konsoltext eller `stage_label`. Varje händelse innehåller `schema`, `type`,
`run_id`, och `timestamp`; typspecifika fält omfattar fil och språk,
omförsöksblock och försök, stegets förlopp, uppskattningar samt slutliga antal översatta och
misslyckade filer. Händelserna innehåller inte autentiseringsuppgifter till leverantörer, prompter eller
översatta dokument.

När `plan_json_path` är inställt använder planen
`co-op.translation.plan.v1`. Den registrerar upplösta sökvägar, inkluderings- och exkluderings
mönster, språk, nya/inaktuella/aktuella fil- och språkpar, uppskattningar samt
om åtkomst till leverantören krävs. En plan med flera rötter innehåller en `plans`
matris med poster för varje rot.

Översätt flera innehållsrötter i ett anrop:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

Skriv översättningar till uttryckliga utdatagruupper:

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

Använd en platshållare per språk när varje språk ska ha en underkatalog:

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

Om inget av `markdown`, `notebook`, eller `images` är inställt översätter API:t alla innehållstyper som stöds: Markdown, notebooks och bilder.

<a id="configure-markdown-recovery-models"></a>

**Konfigurera återställningsmodeller för Markdown**

Ange distributionsnamn från den första konfigurerade Azure OpenAI-resursen för att välja
en primär modell och en återställningsmodell för en Python-översättningskörning.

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

Om den primära distributionen misslyckas med segmentets utdatakontroller två gånger använder
Co-op Translator återställningsdistributionen en gång för det segmentet. Om översättaren
har verifierat början av segmentet skickas endast den återstående delen. Budgeten
gäller för alla filer och grupper i den här körningen. När flera språk
begärs delas budgeten jämnt, och eventuella extra anrop fördelas i
begärandenas ordning. Om antalet språk överstiger budgeten kan varje språk
använda ett anrop så länge det finns budget kvar för körningen.

Om valideringen av länk- eller kodplacering misslyckas översätter omförsöket redigerbara
textfragment, sammanfogar dem i den ursprungliga Markdown-texten och validerar
resultatet. Vid uttrycklig modellstyrning för Markdown bevarar valideringen
den ursprungliga ordningen för skyddade länk- och kodmarkörer på varje rad och avvisar ny
Markdown-kod som infogats utanför dessa markörer.

### Bevara godkända mänskliga ändringar med en leverantör för översättningstillstånd

Som standard återupptar Co-op Translator arbetet på filnivå. Slutförda filer med
matchande källhashar hoppas över, och misslyckade filer görs om vid nästa
körning. När en Markdown-källa är inaktuell genereras hela den översatta filen på nytt.
Sparat återupptagningstillstånd på blocknivå är för närvarande inte tillgängligt. Värdtjänstbaserade
integreringar kan valfritt skicka en `TranslationStateProvider` för att bevara mänskliga
ändringar i källblock som inte har ändrats.

Leverantören tillhandahåller det senast godkända käll-/målparet och registrerar varje ny
kandidat. Integreringen ansvarar för godkännandet – till exempel
när en översättnings-pullbegäran har slagits samman:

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

För Markdown-filer med en giltig godkänd baslinje justerar Co-op Translator
Markdown-block på den översta nivån. Oförändrade källblock återanvänder de aktuella översatta
blocken, inklusive ändringar som människor har gjort. Ändrade eller tillagda källblock skickas
för översättning, och borttagna källblock tas bort. Om justeringen är tvetydig,
målstrukturen har ändrats, en blocköversättning är ogiltig eller ingen baslinje
finns tillgänglig återgår Co-op Translator på ett säkert sätt till den befintliga
översättningsmetoden för hela filer.

Det här API:t lagrar tillstånd för dokumentöversättning, inte ett översättningsminne för fraser eller
segment mellan dokument. Det gäller för närvarande projektöversättning av Markdown.
Beteendet för notebooks och bilder är oförändrat. Om du skickar `update=True`
begärs fortfarande en fullständig generering.

Om en eller flera filer inte kan översättas `run_translation` utlöser
`PartialTranslationError` ett fel när projektarbetsflödet har slutförts, i stället för att
rapportera en lyckad körning med saknad utdata. Dess `translated`, `failed`,
och `errors` fält beskriver det partiella resultatet. Integreringar bör behålla det
tidigare godkända översättningstillståndet för filer som misslyckades.

## Granska översatt utdata

`run_review` kör deterministiska översättningskontroller utan LLM- eller Vision-autentiseringsuppgifter.

!!! anteckningen ”Beta”
    `run_review` anger att detta är ett API för deterministisk granskning i betaversion. Det anropar inte modellleverantörer och skriver inte filer, men kontroller och problemscheman kan komma att ändras.

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

Efter en översättning som endast omfattar README-filer använder du samma omfång vid granskningen:

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` granskar endast `README.md` under varje konfigurerad källrot,
inklusive anpassade `groups` och utdatakataloger. Andra dokument och nästlade
README-filer utesluts. Om en käll-README saknas utlöses `ValueError`; misslyckade
översättningskontroller utlöser `RuntimeError`.

Granska endast filer som ändrats jämfört med en basreferens och skriv ut GitHub-formaterat resultat:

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

## API-exempel att kopiera och klistra in

Översätt Markdown-innehåll utan att skriva filer:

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

Markdown-översättning skyddar inhägnade, indragna och infogade kodblock, HTTP(S) URL:er,
GitHub-ankarmål, mål för Markdown-länkar och bilder samt HTML-attribut innan text skickas till modellen. Synliga länketiketter,
`href`/`src` HTML-text och omgivande prosa går fortfarande att översätta. Placera namn på miljövariabler,
skalkommandon, filsökvägar och programmeringsidentifierare i kodspann, eller ange
uttryckliga instruktioner om vad som ska bevaras via
eller `context` Översätt och skriv om Markdown-länkar:
`context_file`.

Översätt ett kodförråd från Python:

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

Översätt flera rötter:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

Bevara ordlistebegrepp:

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

Offentliga ingångspunkter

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

## Offentliga ingångspunkter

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

## API:er för innehållsöversättning

API:er för innehållsöversättning är avsedda för integreringar som redan har innehåll i minnet, till exempel ett tillägg för en redigerare, ett MCP-verktyg, en notebook-processor eller en anpassad pipeline.

| Funktion | Indata | Utdata | Fil-I/O | Anteckningar |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | Nej | Asynkront. Översätter endast Markdown-innehåll. Skriver inte om länkar, skriver inte metadata och lägger inte till ansvarsfriskrivningar. |
| `translate_notebook_content` | Notebook-JSON `str` eller `dict` | Notebook-JSON `str` | Nej | Asynkront. Översätter Markdown-celler och bevarar celler som inte är Markdown. Skriver inte om länkar, skriver inte metadata och lägger inte till ansvarsfriskrivningar. |
| `translate_image_content` | Bildsökväg | `PIL.Image.Image` | Läser endast källbilden | Synkron. Extraherar och översätter bildtext och returnerar sedan en renderad bild. Sparar inte metadata för översatta bilder. |

`translate_markdown_content` och `translate_notebook_content` accepterar en valfri `source_path` via sina alternativ. Sökvägen skickas som kontext till översättaren; anroparna ansvarar fortfarande för eventuell projektspecifik omskrivning av sökvägen efter översättningen.

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

Samma alternativ kan skickas som ordböcker:

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## API:er för agentassisterad översättning

Agentassisterade API:er anropar inte den konfigurerade LLM-leverantören från Co-op Translator. De förbereder Markdown- eller notebook-block för översättning av en värdagent och återskapar sedan det slutliga innehållet utifrån de översatta blocken.

| Funktion | Syfte |
| --- | --- |
| `start_markdown_agent_translation` | Returnerar ett fristående Markdown-jobb med block, instruktioner och rekonstruktionsstatus. |
| `finish_markdown_agent_translation` | Återskapar Markdown från ett jobb och block som översatts av värdagenten. |
| `start_notebook_agent_translation` | Returnerar ett notebook-jobb med Markdown-cellblock för översättning av värdagenten. |
| `finish_notebook_agent_translation` | Återskapar notebook-JSON samtidigt som kodceller, utdata och metadata bevaras. |

Det här arbetsflödet är främst avsett för MCP-värdar. Om du behöver produktionsöversättning av kodförråd där Co-op Translator hanterar anropen till leverantören använder du `translate_markdown_content`, `translate_notebook_content`, eller `run_translation`.

## API:er för sökvägsomskrivning

API:er för sökvägsomskrivning utför ingen översättning. De uppdaterar länkar och sökvägar i frontmatter när anroparna känner till källsökvägen, den översatta målsökvägen och projektets struktur.

| Funktion | Omfattning | Anmärkningar |
| --- | --- | --- |
| `rewrite_markdown_paths` | Markdown-brödtext och frontmatter | Skriver om Markdown-länkar och sökvägsfält i frontmatter som stöds för ett översatt mål. |
| `rewrite_notebook_paths` | Markdown-celler i notebook-JSON | Tillämpar omskrivning av Markdown-sökvägar på varje Markdown-cell och lämnar celler som inte är Markdown oförändrade. |

Argumentet `policy` kan vara en ordbok med följande fält:

| Fält | Obligatoriskt | Syfte |
| --- | --- | --- |
| `language_code` | Ja | Målspråkets kod, till exempel `"ko"` eller `"pt-BR"`. |
| `root_dir` | Nej | Källprojektets rotkatalog. Standardvärdet är `"."`. |
| `translations_dir` | Nej | Utdatakatalog för textöversättningar. Standardvärdet är `translations` under `root_dir`. |
| `translated_images_dir` | Nej | Utdatakatalog för översatta bilder. Standardvärdet är `translated_images` under `root_dir`. |
| `translation_types` | Nej | Aktiverade översättningstyper. Standardvärdet är Markdown, notebook-filer och bilder. |
| `lang_subdir` | Nej | Valfri underkatalog i varje språkmapp. |

## Parametrar för projektöversättning

| Parameter | Typ | Standardvärde | Syfte |
| --- | --- | --- | --- |
| `language_codes` | `str` | Obligatoriskt | Målspråkskoder separerade med blanksteg, till exempel `"ko ja fr"`, eller `"all"`. Alias-koder normaliseras till kanoniska BCP 47-värden. |
| `root_dir` | `str` | `"."` | Projektrot för ett enda översättningsmål. Ignoreras när `root_dirs` eller `groups` anges. |
| `source` | `str \| Path \| None` | `None` | Alias för `root_dir` för ett enda översättningsmål. |
| `update` | `bool` | `False` | Tar bort och återskapar befintliga översättningar för de valda språken. |
| `images` | `bool` | `False` | Inkludera bildöversättning med den [konfigurerade leverantören](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | Inkludera Markdown-översättning. |
| `notebook` | `bool` | `False` | Inkludera översättning av Jupyter-notebook-filer. |
| `debug` | `bool` | `False` | Aktivera felsökningsloggning. |
| `save_logs` | `bool` | `False` | Spara loggfiler på DEBUG-nivå i rotens `logs/` katalog. |
| `yes` | `bool` | `True` | Bekräfta frågor automatiskt för programmatisk användning och CI. |
| `add_disclaimer` | `bool` | `False` | Lägg till ansvarsfriskrivningar om maskinöversättning i översatta Markdown- och notebook-filer. |
| `translations_dir` | `str \| None` | `None` | Anpassad utdatakatalog för textöversättningar. Relativa sökvägar tolkas i förhållande till varje rot. |
| `output` | `str \| Path \| None` | `None` | Alias för `translations_dir`. |
| `image_dir` | `str \| None` | `None` | Anpassad utdatakatalog för översatta bilder. Relativa sökvägar tolkas i förhållande till varje rot. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Flera rötter som delar samma utdatainställningar. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Uttryckliga `(root_dir, translations_dir)` par. Har företräde framför `root_dirs`. |
| `repo_url` | `str \| None` | `None` | URL till kodförråd som används när vägledning för språktabellen i README renderas. |
| `glossaries` | `Iterable[str] \| None` | `None` | Ordlistetermer som ska bevaras under översättningen. Dubbletter och tomma termer normaliseras. |
| `dry_run` | `bool` | `False` | Uppskatta översättningsvolymen och förhandsgranska migreringsbeteendet utan att skriva filer. |
| `concurrency` | `int` | `1` | Maximalt antal samtidiga textfils-/översättningar per språk inom varje steg. Måste vara ett positivt heltal; ändrar inte bildernas samtidighet. |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | Valfria Azure-distributionsnamn och en budget för hela körningen för återställning av Markdown-block. |
| `include` | `Iterable[str] \| None` | `None` | Inkludera källsökvägar som matchar något av de angivna globmönstren. |
| `exclude` | `Iterable[str] \| None` | `None` | Exkludera källsökvägar som matchar något av de angivna globmönstren. Det lösta utdaträdet exkluderas alltid om det ligger inuti källträdet. |
| `context` | `str \| None` | `None` | Terminologi- och stilvägledning som tillämpas efter obligatoriska syntaxregler. |
| `context_file` | `str \| Path \| None` | `None` | UTF-8-fil som innehåller översättningskontext. När `context` också anges läggs filinnehållet till efter den. |
| `progress_callback` | `Callable \| None` | `None` | Tar emot `co-op.translation.event.v1` -objekt. |
| `json_events_path` | `str \| Path \| None` | `None` | Skriver förloppshändelser som NDJSON. Inaktiverat vid en torrkörning. |
| `plan_json_path` | `str \| Path \| None` | `None` | Skriver en `co-op.translation.plan.v1` plan, även vid en torrkörning. |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | Valfri adapter för beständighetslagring av godkända baslinjer och kandidater vid inkrementella Markdown-uppdateringar. Om den utelämnas används det befintliga beteendet med hela filer. |

## Parametrar för granskning

`run_review` avsiktligt efterliknar `run_translation` signaturen där det är möjligt, så att automatisering kan växla mellan översättnings- och granskningsflöden med så få förgreningar som möjligt.

| Parameter | Typ | Standardvärde | Syfte |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | Målspråksmappar att granska. Strängar med värden separerade av blanksteg och itererbara objekt godtas. `"all"` granskar alla identifierade översättningsspråk. |
| `root_dir` | `str` | `"."` | Projektrot för ett enda granskningsmål. Ignoreras när `root_dirs` eller `groups` anges. |
| `markdown` | `bool` | `False` | Inkludera Markdown- och MDX-källfiler. |
| `notebook` | `bool` | `False` | Inkludera Jupyter-notebook-källfiler. |
| `images` | `bool` | `False` | Reserverat för överensstämmelse med översättningsalternativen. Bildreferenser i länkar kontrolleras från Markdown. |
| `translations_dir` | `str \| None` | `None` | Anpassad utdatakatalog för textöversättningar. Relativa sökvägar tolkas i förhållande till varje rot. |
| `include` | `Iterable[str] \| None` | `None` | Inkludera källsökvägar som matchar något av de angivna globmönstren. |
| `exclude` | `Iterable[str] \| None` | `None` | Exkludera källsökvägar som matchar något av de angivna globmönstren. Ett inbäddat utdaträd exkluderas automatiskt. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Flera rötter som delar samma utdatainställningar. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Uttryckliga `(root_dir, translations_dir)` par. Har företräde framför `root_dirs`. |
| `changed_from` | `str \| None` | `None` | Git-referens som begränsar granskningen till ändrade källfiler. |
| `readme_only` | `bool` | `False` | Granska endast `README.md` under varje källrot. Om en käll-README saknas utlöses `ValueError`. |
| `output_format` | `str` | `"text"` | Utdataformat för granskningen. Värden som stöds är `"text"`, `"github"`, och `"json"`. |
| `fail_on_warnings` | `bool` | `False` | Behandla varningar som fel utöver faktiska fel. |
| `debug` | `bool` | `False` | Aktivera felsökningsloggning. |
| `save_logs` | `bool` | `False` | Spara loggfiler på DEBUG-nivå i rotens `logs/` katalog. |

Om ingen av `markdown`, `notebook`, eller `images` anges granskar API:t Markdown, notebook-filer och bildreferenser i länkar där det är relevant. Granskningen anropar inte någon LLM-leverantör och kräver inga API-nycklar.

JSON-utdata från granskningen använder `co-op.translation.verification.v1`. Den rapporterar
identifierade källfiler och språk, status och antal problem, booleska värden för
källans aktualitet, Markdown-struktur, uppskattad fullständighet, skyddade
litteraler och länkar, följt av strukturerade problemposter. Detektering av saknade block,
dubblettblock och misstänkt oöversatt prosa använder deterministiska
heuristiker. Kontrollerna flaggar sannolika skador eller utelämnanden; de mäter inte
språklig korrekthet eller stilistisk kvalitet.

## Konfigurationskrav

API:er för leverantörsbaserad översättning kräver leverantörskonfiguration innan översättningen kan påbörjas:

- Översättning av Markdown och notebook-filer kräver en LLM-leverantör. Konfigurera Azure OpenAI, OpenAI eller Anthropic.
- Bildöversättning använder den [konfigurerade bildleverantören](configuration.md#azure-ai-vision).
- `run_translation` kör grundläggande anslutningskontroller innan projektöversättningen börjar.
- Agentassisterade `start_*_agent_translation` och `finish_*_agent_translation` API:er anropar inte Co-op Translators LLM-leverantörer. Värdprogrammet eller MCP-agenten översätter de förberedda blocken.
- `rewrite_markdown_paths`, `rewrite_notebook_paths`, och `run_review` är deterministiska och kräver inga inloggningsuppgifter för leverantören.

Obligatoriska Azure OpenAI-variabler:

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Obligatoriska OpenAI-variabler:

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

Obligatoriska Anthropic-variabler:

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` och `ANTHROPIC_MAX_TOKENS` är valfria. Microsoft Agent Framework är standardklient för modeller hos alla leverantörer från och med Co-op Translator 0.22.0. Semantic Kernel kan fortfarande väljas tillfälligt med `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`, men det genererar en varning om att stödet fasas ut; se [konfigurationen](configuration.md#model-client-backend) för den stegvisa planen för borttagning.

Bilder använder som standard [GPT-6.1 Terra på Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Om du i stället vill använda separat OCR konfigurerar du Document Intelligence Read enligt följande.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` är deterministisk och kräver ingen konfiguration av LLM eller Azure AI Vision.

## Beteendeöversikt

- Innehållsöversättnings-API:er håller översättningen åtskild från omskrivning av projektsökvägar. Anropa `rewrite_markdown_paths` eller `rewrite_notebook_paths` uttryckligen när översatt innehåll behöver få sina projektrelativa länkar justerade för en målplats.
- Projektorkestrerings-API:er lägger till projektbeteende kring innehållsöversättning, inklusive filsökning, skrivning, omskrivning av sökvägar, metadata, rensning och valfria ansvarsfriskrivningar.
- `run_translation` skriver ut förlopps- och kostnadsuppskattningar via samma Rich-baserade rapportör som används av CLI:t. I icke-interaktiv utdata används vanlig text i stället.
- `dry_run=True` beräknar uppskattningar med virtuella README-uppdateringar, men skriver inte README-filen eller översättningsfilerna.
- `groups` bearbetas sekventiellt. En samlad uppskattning skrivs ut innan arbetet påbörjas.
- När bildöversättning har valts utlöses ett fel före översättningen om Vision-konfiguration saknas.
- Befintliga språkmappningar baserade på alias identifieras och kan migreras till kanoniska språkmappnamn som en del av körningen.
- `run_review` misslyckas om översatta filer saknas, översättningsmetadata saknas eller är inaktuella, eller om Markdown-frontmatter är felaktigt/kodblock och ogiltig JSON i översatta notebook-filer.
- `run_review` rapporterar saknade lokala mål för Markdown- och bildlänkar som varningar som standard.

## Intern anropskedja

API:t delegerar till samma kärnimplementation som används av CLI:t:

Översättning:

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`, eller `translate_image_content` för översättning i minnet.
2. `co_op_translator.api.translation.rewrite_markdown_paths` eller `rewrite_notebook_paths` för explicit efterbearbetning av sökvägar.
3. `co_op_translator.api.translation.run_translation` för fullständig projektorkestrering.
4. `co_op_translator.config.Config`, `LLMConfig`, och `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. Specialiserade projektöversättningsmixiner för Markdown, notebook-filer och bilder.
8. Markdown-, notebook-, text- och bildöversättare under `co_op_translator.core`.

Granskning:

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. Deterministiska kontroller under `co_op_translator.review.checks`

Följande klasser är användbara för underhållsansvariga, men exporteras inte som en stabil API på paketnivå.

| Klass | Modul | Ansvar |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | Samordnar översättning på projektnivå, kataloghantering, normalisering av metadata per språk och delegering till Markdown-, notebook- och bildöversättare. |
| `TranslationManager` | `co_op_translator.core.project.translation` | Utför det asynkrona filbearbetningsarbetet för Markdown, notebook-filer och bilder, identifiering av inaktuella filer samt uppdatering av översättningsmetadata. |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | Orkestrerar läsning av Markdown-filer, innehållsöversättning, omskrivning av sökvägar, metadata, ansvarsfriskrivningar och skrivning. |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | Orkestrerar läsning av notebook-filer, översättning av Markdown-celler, omskrivning av sökvägar, metadata, ansvarsfriskrivningar och skrivning. |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | Orkestrerar identifiering av källbilder, bildöversättning, utdatasökvägar, metadata och skrivning. |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | Hittar översatta Markdown-par, utvärderar översättningskvaliteten och läser konfidensmetadata för arbetsflöden som reparerar översättningar med låg konfidens. |
| `ReviewRunner` | `co_op_translator.review.runner` | Samordnar deterministiska granskningskontroller mellan källfiler, målspråk och konfigurerade översättningsrötter. |
| `ReviewTarget` | `co_op_translator.review.targets` | Beskriver en källrot och den översättningsutdatakatalog som granskas för den roten. |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | Identifierar äldre språkmappningar baserade på alias och förbereder migreringsplaner till kanoniska BCP 47-mappar. |
| `Config` | `co_op_translator.config.base_config` | Läser in `.env` filer och kontrollerar om obligatoriska LLM-leverantörer och valfria Vision-leverantörer är konfigurerade. |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | Identifierar automatiskt Azure OpenAI, OpenAI eller Anthropic, validerar obligatoriska miljövariabler och kör anslutningstester för leverantörerna. |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | Identifierar den valda bildleverantören och kör anslutningstester för bildöversättning. |