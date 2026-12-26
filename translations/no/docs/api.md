# Python-API

Det stabile offentlige Python-API-et eksporteres fra `co_op_translator.api`. De fleste integrasjoner bruker en av disse arbeidsflytene:

| Scenario | Bruk dette når | Hoved-API-er |
| --- | --- | --- |
| Oversett enkeltfiler eller dokumenter | Programmet leser kildeinnhold, kaller Co-op Translator for oversettelse og bestemmer hvor resultatet skal lagres. | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Klargjør innhold for oversettelse av en vertagent | MCP-verten eller applikasjonsmodellen oversetter deler, mens Co-op Translator håndterer oppdeling og sammensetting. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Oversett et helt repositorium | Du vil at Python-API-et skal oppføre seg som CLI-et og håndtere oppdagelse, utdata-stier, metadata, opprydding og skriving. | `run_translation` |

De fleste moduler på lavere nivå under `core`, `config`, `review`, og `utils` er implementasjonsdetaljer som brukes av disse API-inngangspunktene.

MCP-klienter bruker det samme offentlige API-et gjennom [MCP Server](mcp.md). Bruk denne siden når du kaller Python direkte, og MCP-veiledningen når du eksponerer Co-op Translator for en agent eller et redigeringsprogram. Hvis du vurderer CLI, Python-API og MCP opp mot hverandre, kan du begynne med [Velg arbeidsflyt](workflows.md).

## Første API-arbeidsflyt

Begynn her hvis du kaller Co-op Translator fra Python-kode:

1. Konfigurer en LLM-leverandør som beskrevet i [Konfigurasjon](configuration.md), med mindre du bare klargjør Markdown- eller notatblokkdeler for oversettelse av en vertagent.
2. Avgjør om applikasjonen din håndterer fil-I//O.
3. Bruk innholds-API-er når applikasjonen leser og skriver enkeltfiler.
4. Bruk `run_translation` når Co-op Translator skal behandle et repositorium på samme måte som CLI-et.
5. Bruk `run_review` etter oversettelsen hvis du trenger deterministiske kontroller i automatisering.

| Mål | API å begynne med |
| --- | --- |
| Oversett én Markdown-streng eller -fil | `translate_markdown_content` |
| Oversett én notatblokklast | `translate_notebook_content` |
| Oversett ett bilde | `translate_image_content` |
| La en vertagent oversette Markdown- eller notatblokkdeler | `start_markdown_agent_translation` eller `start_notebook_agent_translation` |
| Skriv om oversatte lenker etter at du har valgt en utdatasti | `rewrite_markdown_paths` eller `rewrite_notebook_paths` |
| Oversett et helt repositorium | `run_translation` |
| Se gjennom oversatt utdata | `run_review` |

## Scenario 1: Oversett enkeltfiler eller dokumenter

Bruk denne arbeidsflyten når du allerede har en fil, en buffer fra et redigeringsprogram, en notatblokklast, en MCP-forespørsel eller inndata fra en tilpasset prosess. Koden din håndterer fil-I//O:

1. Les kildeinnholdet.
2. Kall et API for innholdsoversettelse.
3. Kall eventuelt et API for stiomskriving hvis det oversatte innholdet skal skrives til en prosjektoversettelsesmappe.
4. Lagre eller returner resultatet fra applikasjonen din.

API-ene for innholdsoversettelse oppdager ikke prosjekter, skriver ikke metadata, legger ikke til ansvarsfraskrivelser og skriver ikke om lenker automatisk.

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

Hvis den oversatte Markdown-filen ikke skal ligge i en Co-op Translator-prosjektstruktur, kan du hoppe over `rewrite_markdown_paths` og lagre den oversatte strengen direkte.

### Notatblokkfil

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

`translate_notebook_content` oversetter Markdown-celler og bevarer celler som ikke er Markdown. Stiomskriving brukes bare på Markdown-celler.

### Bildefil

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

`translate_image_content` leser kildebildet og returnerer en gjengitt `PIL.Image.Image`. Den skriver ikke metadata for oversatte bilder.

## Scenario 2: Oversett et helt repositorium

Bruk denne arbeidsflyten når du vil at Python-API-et skal oppføre seg som `translate` CLI-et. `run_translation` oppdager støttede filer, oversetter valgte innholdstyper, skriver om stier, skriver utdatafiler, oppdaterer metadata og utfører vedlikeholdsoppgaver for oversettelser, for eksempel opprydding.

`run_translation` er det foretrukne inngangspunktet for prosjektorkestrering. `translate_project` eksporteres som et kompatibilitetsalias med samme virkemåte.

Oversett Markdown-filer i det gjeldende repositoriet til koreansk og japansk:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

Oversett bare notatblokker fra en bestemt prosjektrot:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

Forhåndsvis oversettelsesvolumet uten å skrive filer:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

Bruk eksplisitte kilde-, utdata-, oppdagelses- og kontekstinnstillinger for en agentkjøring:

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

`source` og `output` er aliaser for `root_dir` og `translations_dir`.
Den delte stioppløseren utelater automatisk en utdatamappe som ligger nøstet
i kilden. En kontekststreng eller UTF-8-kontekstfil settes inn etter
obligatoriske regler for bevaring av syntaks og før kildeinnholdet.

Oversett tekstfiler samtidig innenfor hvert oversettelsestrinn:

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` må være et positivt heltall og har standardverdien `1`. Den begrenser aktive
fil-/språkjobber, inkludert utdaterte oversettelser og språk som bare har en README.
Bilder beholder den eksisterende samtidigheten, og røtter og grupper kjøres fortsatt
sekvensielt. Velg en grense som passer kvotene til leverandøren din; dette er ikke en
frekvensbegrenser for forespørsler per minutt. Resultatene knyttes fortsatt til inndataenes
fil-/språkpar når jobbene fullføres i ulik rekkefølge.

Registrer strukturerte fremdriftshendelser for en integrasjon:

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

Hendelser bruker det versjonerte skjemaet `co-op.translation.event.v1`. Integrasjoner bør
basere seg på stabile felt som `type` og `stage_key`, ikke på menneskevendt
konsolltekst eller `stage_label`. Hver hendelse inneholder `schema`, `type`,
`run_id`, og `timestamp`; typespesifikke felt omfatter fil og språk,
ny forsøk-blokk og forsøk, trinnfremdrift, estimater og endelige antall oversatte og
mislykkede elementer. Hendelser inneholder ikke leverandørlegitimasjon, ledetekster eller
oversatt dokumentinnhold.

Når `plan_json_path` er angitt, bruker planen
`co-op.translation.plan.v1`. Den registrerer løste stier, inkluderings- og ekskluderings
mønstre, språk, nye/utdaterte/gjeldende fil-språk-par, estimater og
om tilgang til leverandøren er nødvendig. En plan med flere røtter inneholder en `plans`
matrise med poster for hver rot.

Oversett flere innholdsrøtter i ett kall:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

Skriv oversettelser til eksplisitte utd atagrupper:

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

Bruk en plassholder per språk når hvert språk skal ha en nøstet undermappe:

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

Hvis ingen av `markdown`, `notebook`, eller `images` er angitt, oversetter API-et alle støttede typer: Markdown, notatblokker og bilder.

<a id="configure-markdown-recovery-models"></a>

**Konfigurer gjenopprettingsmodeller for Markdown**

Oppgi distribusjonsnavn fra den første konfigurerte Azure OpenAI-ressursen for å velge
en primærmodell og en gjenopprettingsmodell for en Python-oversettelseskjøring.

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

Når den primære distribusjonen ikke består kontrollene av delens utdata to ganger, bruker Co-op
Translator gjenopprettingsdistribusjonen én gang for den delen. Hvis oversetteren
har verifisert begynnelsen av delen, sender den bare den manglende delen. Budsjettet
gjelder for alle filer og grupper i denne kjøringen. Når flere språk er
forespurt, deles budsjettet likt, og eventuelle ekstra kall fordeles i
forespørselsrekkefølge. Hvis antallet språk overstiger budsjettet, kan hvert språk
bruke ett kall så lenge kjøringen fortsatt har budsjett.

Når validering av lenke- eller kodeplassering mislykkes, oversetter nytt forsøk redigerbare
tekstfragmenter, setter dem sammen igjen i den opprinnelige Markdown-filen og validerer
resultatet. Ved eksplisitt ruting av Markdown-modeller bevarer valideringen
den opprinnelige rekkefølgen på beskyttede lenke- og kodemarkører på hver linje og avviser ny
Markdown-kode som er lagt til utenfor disse markørene.

### Bevar godkjente menneskelige redigeringer med en leverandør for oversettelsestilstand

Som standard gjenopptar Co-op Translator arbeidet på filnivå. Fullførte filer med
tilsvarende kildehash hoppes over, og mislykkede filer prøves på nytt ved neste
kjøring. Når en Markdown-kilde er utdatert, genereres hele den oversatte filen på nytt.
Vedvarende gjenopptakstilstand på blokknivå er foreløpig ikke tilgjengelig. Vertstjenester
kan valgfritt sende en `TranslationStateProvider` for å bevare menneskelige
redigeringer i kildeblokker som ikke er endret.

Leverandøren oppgir det sist godkjente kilde-/målparet og registrerer hver nye
kandidat. Det er integrasjonens ansvar å godkjenne den, for eksempel
etter at en oversettelses-pull-forespørsel er slått sammen:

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

For Markdown-filer med et gyldig godkjent grunnlag justerer Co-op Translator
Markdown-blokker på øverste nivå. Uendrede kildeblokker gjenbruker de gjeldende oversatte
blokkene, inkludert redigeringer gjort av mennesker; endrede eller tilføyde kildeblokker sendes
til oversettelse, og slettede kildeblokker fjernes. Hvis justeringen er tvetydig,
målstrukturen er endret, en blokketøysetting er ugyldig eller et grunnlag ikke er
tilgjengelig, går Co-op Translator trygt tilbake til den eksisterende arbeidsflyten for
oversettelse av hele filer.

Dette API-et lagrer dokumentoversettelsestilstand, ikke en oversettelseshukommelse for fraser eller
segmenter på tvers av dokumenter. Det gjelder foreløpig prosjektoversettelse av Markdown.
Virkemåten for notatblokker og bilder er uendret. Ved å sende `update=True`
bestilles fortsatt en fullstendig regenerering.

Hvis én eller flere filer ikke kan oversettes, `run_translation` utløser en
`PartialTranslationError` etter at prosjektarbeidsflyten er fullført, i stedet for å
rapportere en vellykket kjøring med manglende utdata. Feltene `translated`, `failed`,
og `errors` beskriver det delvise resultatet. Integrasjoner bør beholde den
tidligere godkjente oversettelsestilstanden for mislykkede filer.

## Se gjennom oversatt utdata

`run_review` kjører deterministiske oversettelseskontroller uten LLM- eller Vision-legitimasjon.

!!! merknad «Beta»
    `run_review` er et deterministisk API for gjennomgang i betaversjon. Det kaller ikke modellleverandører eller skriver filer, men kontrollene og problem­skjemaene kan endres.

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

Etter en oversettelse som bare omfatter README-filer, bruker du samme omfang for gjennomgangen:

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` gjennomgår bare `README.md` under hver konfigurerte kilderot,
inkludert tilpassede `groups` og utdatamapper. Andre dokumenter og nøstede
README-filer utelates. Hvis en kilde-README mangler, utløses `ValueError`; mislykkede
oversettelseskontroller utløser `RuntimeError`.

Gjennomgå bare filer som er endret i forhold til en basisreferanse, og skriv ut GitHub-formaterte resultater:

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

## Eksempler på API-er som kan kopieres og limes inn

Oversett Markdown-innhold uten å skrive filer:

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

Markdown-oversettelse beskytter avgrensede, innrykkede og innebygde kodeblokker, HTTP(S) URL-er,
GitHub-fragmentmål, Markdown-lenke- og bildemål samt HTML-attributter før teksten sendes til modellen. Synlige lenke
`href`/`src` etiketter, HTML-tekst og omkringliggende prosa kan fortsatt oversettes. Oppgi miljø
variabelnavn, skallkommandoer, filstier og programmeringsidentifikatorer i kode
spenn, eller gi eksplisitte instruksjoner om bevaring ved hjelp av
eller `context` og
`context_file`.

Oversett og skriv om Markdown-lenker:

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

Oversett et repositorium fra Python:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

Oversett flere røtter:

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

Bevar ordlistebegreper:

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

## Offentlige inngangspunkter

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

## API-er for innholdsoversettelse

API-er for innholdsoversettelse er beregnet på integrasjoner som allerede har innhold i minnet, for eksempel en utvidelse til et redigeringsprogram, et MCP-verktøy, en notatblokkbehandler eller en tilpasset prosess.

| Funksjon | Inndata | Utdata | Fil-I//O | Merknader |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | Nei | Asynkron. Oversetter bare Markdown-innhold. Skriver ikke om lenker, skriver ikke metadata og legger ikke til ansvarsfraskrivelser. |
| `translate_notebook_content` | JSON for notatblokk `str` eller `dict` | JSON for notatblokk `str` | Nei | Asynkron. Oversetter Markdown-celler og bevarer celler som ikke er Markdown. Skriver ikke om lenker, skriver ikke metadata og legger ikke til ansvarsfraskrivelser. |
| `translate_image_content` | Bildebane | `PIL.Image.Image` | Leser bare kildebildet | Synkront. Henter ut og oversetter bildetekst, og returnerer deretter et rendret bilde. Lagrer ikke oversatte bildemetadata. |

`translate_markdown_content` og `translate_notebook_content` godtar en valgfri `source_path` via alternativene sine. Banen sendes som kontekst til oversetteren; kallere er fortsatt ansvarlige for eventuell prosjektspesifikk omskriving av banen etter oversettelsen.

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

De samme alternativene kan også sendes som ordbøker:

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## API-er for agentassistert oversettelse

Agentassisterte API-er kaller ikke den konfigurerte LLM-leverandøren fra Co-op Translator. De klargjør Markdown- eller notatbokbiter som en vertsagent kan oversette, og setter deretter sammen det endelige innholdet fra de oversatte bitene.

| Funksjon | Formål |
| --- | --- |
| `start_markdown_agent_translation` | Returnerer en selvstendig Markdown-jobb med biter, instruksjoner og tilstand for sammensetting. |
| `finish_markdown_agent_translation` | Setter sammen Markdown fra en jobb og biter som er oversatt av vertsagenten. |
| `start_notebook_agent_translation` | Returnerer en notatbokjobb med Markdown-cellebiter for oversettelse utført av vertsagenten. |
| `finish_notebook_agent_translation` | Setter sammen JSON for notatboken samtidig som kodeceller, resultater og metadata bevares. |

Denne arbeidsflyten er hovedsakelig ment for MCP-verter. Hvis du trenger produksjonsoversettelse av et repositorium der Co-op Translator håndterer leverandørkallene, bruker du `translate_markdown_content`, `translate_notebook_content`, eller `run_translation`.

## API-er for omskriving av baner

API-er for omskriving av baner utfører ingen oversettelse. De oppdaterer lenker og baner i frontmatter etter at kallere kjenner kildebanen, den oversatte målbanen og prosjektstrukturen.

| Funksjon | Omfang | Merknader |
| --- | --- | --- |
| `rewrite_markdown_paths` | Markdown-innhold og frontmatter | Skriver om Markdown-lenker og støttede banefelter i frontmatter for et oversatt mål. |
| `rewrite_notebook_paths` | Markdown-celler i JSON for notatbøker | Bruker omskriving av Markdown-baner på hver Markdown-celle og lar celler som ikke er Markdown, være uendret. |

Argumentet `policy` kan være en ordbok med disse feltene:

| Felt | Obligatorisk | Formål |
| --- | --- | --- |
| `language_code` | Ja | Målkodespråk, for eksempel `"ko"` eller `"pt-BR"`. |
| `root_dir` | Nei | Rotkatalog for kildeprosjektet. Standard er `"."`. |
| `translations_dir` | Nei | Utdatamappe for tekstoversettelser. Standard er `translations` under `root_dir`. |
| `translated_images_dir` | Nei | Utdatamappe for oversatte bilder. Standard er `translated_images` under `root_dir`. |
| `translation_types` | Nei | Aktiverte oversettelsestyper. Standard er Markdown, notatbøker og bilder. |
| `lang_subdir` | Nei | Valgfri undermappe under hver språkm mappe. |

## Parametere for prosjektoversettelse

| Parameter | Type | Standard | Formål |
| --- | --- | --- | --- |
| `language_codes` | `str` | Obligatorisk | Målspråkkoder atskilt med mellomrom, for eksempel `"ko ja fr"`, eller `"all"`. Alias-koder normaliseres til kanoniske BCP 47-verdier. |
| `root_dir` | `str` | `"."` | Prosjektrot for ett enkelt oversettelsesmål. Ignoreres når `root_dirs` eller `groups` er angitt. |
| `source` | `str \| Path \| None` | `None` | Alias for `root_dir` for ett enkelt oversettelsesmål. |
| `update` | `bool` | `False` | Slett og opprett eksisterende oversettelser på nytt for de valgte språkene. |
| `images` | `bool` | `False` | Inkluder bildeoversettelse med den [konfigurerte leverandøren](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | Inkluder Markdown-oversettelse. |
| `notebook` | `bool` | `False` | Inkluder oversettelse av Jupyter-notatbøker. |
| `debug` | `bool` | `False` | Aktiver feilsøkingslogging. |
| `save_logs` | `bool` | `False` | Lagre loggfiler på DEBUG-nivå under rotens `logs/` mappe. |
| `yes` | `bool` | `True` | Bekreft spørsmål automatisk ved programmatisk bruk og CI-bruk. |
| `add_disclaimer` | `bool` | `False` | Legg til ansvarsfraskrivelser om maskinoversettelse i oversatt Markdown og i notatbøker. |
| `translations_dir` | `str \| None` | `None` | Egendefinert utdatamappe for tekstoversettelser. Relative baner løses i forhold til hver rot. |
| `output` | `str \| Path \| None` | `None` | Alias for `translations_dir`. |
| `image_dir` | `str \| None` | `None` | Egendefinert utdatamappe for oversatte bilder. Relative baner løses i forhold til hver rot. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Flere røtter som deler de samme utdatainnstillingene. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Eksplisitte `(root_dir, translations_dir)` par. Har forrang over `root_dirs`. |
| `repo_url` | `str \| None` | `None` | URL til repositoriet som brukes når veiledningen i README-tabellen over språk gjengis. |
| `glossaries` | `Iterable[str] \| None` | `None` | Ordlistebegreper som skal bevares under oversettelsen. Duplikater og tomme begreper normaliseres. |
| `dry_run` | `bool` | `False` | Beregn oversettelsesvolumet og forhåndsvis migreringsatferden uten å skrive filer. |
| `concurrency` | `int` | `1` | Maksimalt antall samtidige oversettelser av tekstfiler/for språk i hvert trinn. Må være et positivt heltall; endrer ikke samtidigheten for bilder. |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | Valgfrie Azure-distribusjonsnavn og et budsjett som gjelder for hele kjøringen, for gjenoppretting av Markdown-biter. |
| `include` | `Iterable[str] \| None` | `None` | Ta med kildebaner som samsvarer med et av de oppgitte glob-mønstrene. |
| `exclude` | `Iterable[str] \| None` | `None` | Utelat kildebaner som samsvarer med et av de oppgitte glob-mønstrene. Det løste utdata-treet utelates alltid når det ligger under kilden. |
| `context` | `str \| None` | `None` | Veiledning om terminologi og stil som brukes etter obligatoriske syntaksregler. |
| `context_file` | `str \| Path \| None` | `None` | UTF-8-fil med oversettelseskontekst. Når `context` også er angitt, legges filinnholdet til etter den. |
| `progress_callback` | `Callable \| None` | `None` | Mottar `co-op.translation.event.v1` objekter. |
| `json_events_path` | `str \| Path \| None` | `None` | Skriver fremdriftshendelser som NDJSON. Deaktivert under en tørrkjøring. |
| `plan_json_path` | `str \| Path \| None` | `None` | Skriver en `co-op.translation.plan.v1` plan, også under en tørrkjøring. |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | Valgfri adapter for lagring av godkjent grunnlinje og kandidat for inkrementelle Markdown-oppdateringer. Hvis den utelates, beholdes eksisterende atferd med full filbehandling. |

## Parametere for gjennomgang

`run_review` er bevisst speilet fra `run_translation` signaturen der det er mulig, slik at automatisering enkelt kan veksle mellom oversettelses- og gjennomgangsarbeidsflyter.

| Parameter | Type | Standard | Formål |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | Språkmappene som skal gjennomgås. Godtar strenger med mellomrom mellom verdiene og itererbare verdier. `"all"` gjennomgår alle oppdagede oversettelsesspråk. |
| `root_dir` | `str` | `"."` | Prosjektrot for ett enkelt mål for gjennomgang. Ignoreres når `root_dirs` eller `groups` er angitt. |
| `markdown` | `bool` | `False` | Inkluder Markdown- og MDX-kildefiler. |
| `notebook` | `bool` | `False` | Inkluder kildefiler for Jupyter-notatbøker. |
| `images` | `bool` | `False` | Reservert for samsvar med oversettelsesalternativer. Bildereferanser i lenker kontrolleres fra Markdown. |
| `translations_dir` | `str \| None` | `None` | Egendefinert utdatamappe for tekstoversettelser. Relative baner løses i forhold til hver rot. |
| `include` | `Iterable[str] \| None` | `None` | Ta med kildebaner som samsvarer med et av de oppgitte glob-mønstrene. |
| `exclude` | `Iterable[str] \| None` | `None` | Utelat kildebaner som samsvarer med et av de oppgitte glob-mønstrene. Det nestede utdatatreet utelates automatisk. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Flere røtter som deler de samme utdatainnstillingene. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Eksplisitte `(root_dir, translations_dir)` par. Har forrang over `root_dirs`. |
| `changed_from` | `str \| None` | `None` | Git-referanse som brukes til å begrense gjennomgangen til endrede kildefiler. |
| `readme_only` | `bool` | `False` | Gjennomgå bare `README.md` under hver kilderot. Hvis en kilde-README mangler, utløses `ValueError`. |
| `output_format` | `str` | `"text"` | Utdataformat for gjennomgangen. Støttede verdier er `"text"`, `"github"`, og `"json"`. |
| `fail_on_warnings` | `bool` | `False` | Behandle advarsler som feil i tillegg til faktiske feil. |
| `debug` | `bool` | `False` | Aktiver feilsøkingslogging. |
| `save_logs` | `bool` | `False` | Lagre loggfiler på DEBUG-nivå under rotens `logs/` mappe. |

Hvis ingen av `markdown`, `notebook`, eller `images` er angitt, gjennomgår API-et Markdown, notatbøker og bildereferanser i lenker der det er relevant. Gjennomgangen kaller ikke en LLM-leverandør og krever ikke API-nøkler.

JSON-utdataene fra gjennomgangen bruker `co-op.translation.verification.v1`. De rapporterer
løste kildefiler og språk, status- og problemtellinger, boolske verdier for
kildeoppdaterthet, Markdown-struktur, tilsynelatende fullstendighet, beskyttede
litteraler og lenker, etterfulgt av strukturerte problemoppføringer. Deteksjon av manglende blokker,
dupliserte blokker og mistenkelig uoversatt prosa bruker deterministiske
heuristikker. Disse kontrollene markerer sannsynlig skade eller utelatelser; de måler ikke
språklig korrekthet eller stilkvalitet.

## Konfigurasjonskrav

Oversettelses-API-er som bruker leverandører, krever at leverandøren konfigureres før oversettelse:

- Oversettelse av Markdown og notatbøker krever en LLM-leverandør. Konfigurer Azure OpenAI, OpenAI eller Anthropic.
- Bildeoversettelse bruker den [konfigurerte bildeleverandøren](configuration.md#azure-ai-vision).
- `run_translation` utfører enkle tilkoblingskontroller før prosjektoversettelsen starter.
- Agentassisterte `start_*_agent_translation` og `finish_*_agent_translation` API-er kaller ikke LLM-leverandørene til Co-op Translator. Vertsapplikasjonen eller MCP-agenten oversetter de klargjorte bitene.
- `rewrite_markdown_paths`, `rewrite_notebook_paths`, og `run_review` er deterministiske og krever ikke leverandørlegitimasjon.

Påkrevde Azure OpenAI-variabler:

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Påkrevde OpenAI-variabler:

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

Påkrevde Anthropic-variabler:

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` og `ANTHROPIC_MAX_TOKENS` er valgfrie. Microsoft Agent Framework er standardmodellklienten for alle leverandører fra og med Co-op Translator 0.22.0. Semantic Kernel kan fortsatt velges midlertidig med `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`, men dette utløser en advarsel om foreldelse; se [konfigurasjon](configuration.md#model-client-backend) for planen for trinnvis fjerning.

Bilder bruker som standard [GPT-6.1 Terra på Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Hvis du vil bruke separat OCR i stedet, konfigurerer du Document Intelligence Read slik.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` er deterministisk og krever ikke konfigurasjon av LLM eller Azure AI Vision.

## Merknader om virkemåte

- API-er for innholdsoversettelse holder oversettelsen atskilt fra omskriving av prosjektstier. Kall `rewrite_markdown_paths` eller `rewrite_notebook_paths` uttrykkelig når oversatt innhold trenger at prosjektrelative lenker justeres for en målplassering.
- API-er for prosjektorkestrering legger til prosjektfunksjonalitet rundt innholdsoversettelse, inkludert filsøk, skriving, omskriving av stier, metadata, opprydding og valgfrie ansvarsfraskrivelser.
- `run_translation` skriver ut fremdrifts- og kostnadsoverslag via den samme Rich-baserte rapportøren som brukes av CLI-et. Ikke-interaktiv utdata faller tilbake til ren tekst.
- `dry_run=True` beregner overslag ved hjelp av virtuelle README-oppdateringer, men skriver ikke README-filen eller oversettelsesfilene.
- `groups` behandles sekvensielt. Ett samlet overslag skrives ut før arbeidet begynner.
- Når bildeoversettelse er valgt, utløser manglende Vision-konfigurasjon en feil før oversettelsen starter.
- Eksisterende språkmapper basert på aliaser oppdages og kan migreres til kanoniske språkmappenavn som en del av kjøringen.
- `run_review` feiler ved manglende oversatte filer, manglende eller utdaterte oversettelsesmetadata, ugyldig Markdown-frontmatter/kodegjerder og ugyldig oversatt JSON for notatbøker.
- `run_review` rapporterer manglende lokale mål for Markdown- og bildelenker som advarsler som standard.

## Intern kallsti

API-et delegerer til den samme kjerneimplementasjonen som brukes av CLI-et:

Oversettelse:

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`, eller `translate_image_content` for oversettelse i minnet.
2. `co_op_translator.api.translation.rewrite_markdown_paths` eller `rewrite_notebook_paths` for eksplisitt etterbehandling av stier.
3. `co_op_translator.api.translation.run_translation` for full prosjektorkestrering.
4. `co_op_translator.config.Config`, `LLMConfig`, og `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. Dedikerte miksiner for prosjektoversettelse av Markdown, notatbøker og bilder.
8. Oversettere for Markdown, notatbøker, tekst og bilder under `co_op_translator.core`.

Gjennomgang:

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. Deterministiske kontroller under `co_op_translator.review.checks`

Følgende klasser er nyttige for vedlikeholdere, men eksporteres ikke som en stabil API på pakkenivå.

| Klasse | Modul | Ansvar |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | Koordinerer oversettelse på prosjektnivå, katalogbehandling, normalisering av metadata per språk og delegering til Markdown-, notatbok- og bildeoversettere. |
| `TranslationManager` | `co_op_translator.core.project.translation` | Utfører det asynkrone filbehandlingsarbeidet for Markdown, notatbøker og bilder, oppdaging av utdaterte oversettelser og oppdatering av oversettelsesmetadata. |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | Orkestrerer lesing av Markdown-filer, innholdsoversettelse, omskriving av stier, metadata, ansvarsfraskrivelser og skriving. |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | Orkestrerer lesing av notatbokfiler, oversettelse av Markdown-celler, omskriving av stier, metadata, ansvarsfraskrivelser og skriving. |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | Orkestrerer søk etter kildebilder, bildeoversettelse, utdata-stier, metadata og skriving. |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | Finner oversatte Markdown-par, evaluerer oversettelseskvalitet og leser konfidensmetadata for arbeidsflyter som reparerer oversettelser med lav konfidens. |
| `ReviewRunner` | `co_op_translator.review.runner` | Koordinerer deterministiske gjennomgangskontroller på tvers av kildefiler, målspråk og konfigurerte oversettelsesrøtter. |
| `ReviewTarget` | `co_op_translator.review.targets` | Beskriver en kilderot og oversettelsesutdatakatalogen som gjennomgås for denne roten. |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | Oppdager eldre språkkataloger basert på aliaser og klargjør migreringsplaner til kanoniske BCP 47-kataloger. |
| `Config` | `co_op_translator.config.base_config` | Laster inn `.env` filer og kontrollerer om nødvendige LLM-leverandører og valgfrie Vision-leverandører er konfigurert. |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | Oppdager automatisk Azure OpenAI, OpenAI eller Anthropic, validerer nødvendige miljøvariabler og utfører tilkoblingskontroller for leverandørene. |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | Oppdager den valgte bildeleverandøren og utfører tilkoblingskontroller for bildeoversettelse. |