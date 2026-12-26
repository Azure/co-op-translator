# Python-API

Den stabile offentlige Python-API eksporteres fra `co_op_translator.api`. De fleste integrationer bruger en af disse arbejdsgange:

| Scenarie | Brug dette, når | Vigtigste API'er |
| --- | --- | --- |
| Oversæt individuelle filer eller dokumenter | Din applikation læser kildeindhold, kalder Co-op Translator for at få det oversat og bestemmer, hvor resultatet skal gemmes. | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Forbered indhold til oversættelse via en værtsagent | Din MCP-vært eller applikationsmodel oversætter dele, mens Co-op Translator håndterer opdeling og sammensætning. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Oversæt et helt projektarkiv | Du vil have, at Python-API'en fungerer som CLI'en og håndterer registrering, outputstier, metadata, oprydning og skrivning. | `run_translation` |

De fleste moduler på lavere niveau under `core`, `config`, `review`, og `utils` er implementeringsdetaljer, der bruges af disse API-indgangspunkter.

MCP-klienter bruger den samme offentlige API via [MCP-serveren](mcp.md). Brug denne side, når du kalder Python direkte, og MCP-vejledningen, når du stiller Co-op Translator til rådighed for en agent eller editor. Hvis du skal vælge mellem CLI, Python-API og MCP, kan du starte med [Vælg din arbejdsgang](workflows.md).

## API-arbejdsgang for førstegangsbrugere

Start her, hvis du kalder Co-op Translator fra Python-kode:

1. Konfigurer en LLM-udbyder som beskrevet i [Konfiguration](configuration.md), medmindre du kun forbereder Markdown- eller notebook-dele til oversættelse via en værtsagent.
2. Beslut, om din applikation selv håndterer fil-I/O.
3. Brug indholds-API'er, når din applikation læser og skriver individuelle filer.
4. Brug `run_translation` når Co-op Translator skal behandle et projektarkiv som CLI'en.
5. Brug `run_review` efter oversættelsen, hvis du har brug for deterministiske kontroller i automatisering.

| Mål | API at starte med |
| --- | --- |
| Oversæt en Markdown-streng eller -fil | `translate_markdown_content` |
| Oversæt en notebook-nyttelast | `translate_notebook_content` |
| Oversæt et billede | `translate_image_content` |
| Lad en værtsagent oversætte Markdown- eller notebook-dele | `start_markdown_agent_translation` eller `start_notebook_agent_translation` |
| Omskriv oversatte links, når du har valgt en outputsti | `rewrite_markdown_paths` eller `rewrite_notebook_paths` |
| Oversæt et helt projektarkiv | `run_translation` |
| Gennemgå oversat output | `run_review` |

## Scenarie 1: Oversæt individuelle filer eller dokumenter

Brug denne arbejdsgang, når du allerede har en fil, en editorbuffer, en notebook-nyttelast, en MCP-anmodning eller input fra en brugerdefineret pipeline. Din kode håndterer fil-I/O:

1. Læs kildeindholdet.
2. Kald en API til indholdsoversættelse.
3. Kald eventuelt en API til omskrivning af stier, hvis det oversatte indhold skal skrives til en oversættelsesmappe i projektet.
4. Gem eller returner resultatet fra din applikation.

API'erne til indholdsoversættelse foretager ikke projektsøgning, skriver ikke metadata, tilføjer ikke ansvarsfraskrivelser og omskriver ikke automatisk links.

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

Hvis den oversatte Markdown ikke skal ligge i et Co-op Translator-projektlayout, skal du springe `rewrite_markdown_paths` over og gemme den oversatte streng direkte.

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

`translate_notebook_content` oversætter Markdown-celler og bevarer celler, der ikke er Markdown. Omskrivning af stier anvendes kun på Markdown-celler.

### Billedfil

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

`translate_image_content` læser kildebilledet og returnerer en gengivet `PIL.Image.Image`. Den skriver ikke oversatte billedmetadata.

## Scenarie 2: Oversæt et helt projektarkiv

Brug denne arbejdsgang, når du vil have Python-API'en til at fungere som `translate` CLI'en. `run_translation` finder understøttede filer, oversætter udvalgte indholdstyper, omskriver stier, skriver outputfiler, opdaterer metadata og udfører vedligeholdelsesopgaver for oversættelsen, f.eks. oprydning.

`run_translation` er det foretrukne indgangspunkt til projektorkestrering. `translate_project` eksporteres som et kompatibilitetsalias med samme funktionalitet.

Oversæt Markdown-filer i det aktuelle projektarkiv til koreansk og japansk:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

Oversæt kun notebooks fra en bestemt projektrod:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

Forhåndsvis oversættelsesmængden uden at skrive filer:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

Angiv eksplicitte kilde-, output-, søge- og kontekstindstillinger for en agentkørsel:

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
Den fælles stiresolver udelukker automatisk en outputmappe, der ligger indlejret
i kilden. En kontekststreng eller UTF-8-kontekstfil indsættes efter
de obligatoriske regler for bevarelse af syntaks og før kildeindholdet.

Oversæt tekstfiler parallelt inden for hvert oversættelsestrin:

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` skal være et positivt heltal og har standardværdien `1`. Det begrænser antallet af aktive
fil-/sprogjob, herunder forældede oversættelser og sprog, der kun har README-filer.
Billeder bevarer deres eksisterende samtidighedsgrad, og rødder og grupper køres stadig
sekventielt. Vælg en grænse, der passer til din udbyders kvoter; dette er ikke en hastighedsbegrænser for
anmodninger pr. minut. Resultaterne knyttes fortsat til deres input-
fil-/sprogpar, selv når job afsluttes i en anden rækkefølge.

Registrer strukturerede hændelser for at følge fremskridt i en integration:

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

Hændelserne bruger det versionsstyrede skema `co-op.translation.event.v1`. Integrationer bør
basere sig på stabile felter som `type` og `stage_key`, ikke på brugersynlig
konsoltekst eller `stage_label`. Hver hændelse indeholder `schema`, `type`,
`run_id`, og `timestamp`; felter, der afhænger af typen, omfatter fil og sprog,
genforsøgsblok og forsøg, trinforløb, estimater samt endelige antal oversatte og
mislykkede elementer. Hændelser indeholder ikke legitimationsoplysninger til udbydere, prompts eller
indholdet af oversatte dokumenter.

Når `plan_json_path` er angivet, bruger planen
`co-op.translation.plan.v1`. Den registrerer opløste stier, inkluderings- og ekskluderings
mønstre, sprog, nye/forældede/aktuelle fil-sprogpar, estimater og
om adgang til udbyderen er påkrævet. En plan med flere rødder indeholder et `plans`
array med poster for hver rod.

Oversæt flere indholdsrødder i ét kald:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

Skriv oversættelser til eksplicitte outputgrupper:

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

Brug en pladsholder pr. sprog, når hvert sprog skal have en indlejret undermappe:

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

Hvis ingen af `markdown`, `notebook`, eller `images` er angivet, oversætter API'en alle understøttede typer: Markdown, notebooks og billeder.

<a id="configure-markdown-recovery-models"></a>

**Konfigurer gendannelsesmodeller til Markdown**

Angiv implementeringsnavne fra den første konfigurerede Azure OpenAI-ressource for at vælge
en primær model og en gendannelsesmodel til en Python-oversættelseskørsel.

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

Hvis den primære implementering to gange ikke består kontrollen af delens output, bruger Co-op
Translator gendannelsesimplementeringen én gang for den pågældende del. Hvis oversætteren
har verificeret begyndelsen af delen, sender den kun den manglende del. Budgettet
gælder på tværs af alle filer og grupper i denne kørsel. Når der anmodes om flere sprog,
fordeles budgettet ligeligt, og eventuelle ekstra kald tildeles i
anmodningsrækkefølge. Hvis antallet af sprog overstiger budgettet,
kan hvert sprog bruge ét kald, så længe der stadig er budget til kørslen.

Når validering af link- eller kodeplacering mislykkes, oversætter et genforsøg de redigerbare
tekstfragmenter, sammensætter dem igen i den oprindelige Markdown og validerer
resultatet. Ved eksplicit modelrouting for Markdown bevarer valideringen den oprindelige
rækkefølge af beskyttede link- og kodemarkører på hver linje og afviser ny
Markdown-kode, der indsættes uden for disse markører.

### Bevar accepterede menneskelige ændringer med en udbyder af oversættelsestilstand

Som standard fortsætter Co-op Translator på filniveau. Færdige filer med
matchende kildehash udelades, og mislykkede filer forsøges oversat igen ved næste
kørsel. Når en Markdown-kilde er forældet, genereres hele den oversatte fil på ny.
Vedvarende tilstand til genoptagelse på blokniveau er ikke tilgængelig i øjeblikket. Hostede
integrationer kan valgfrit angive en `TranslationStateProvider` for at bevare menneskelige
ændringer i kildeblokke, der ikke er ændret.

Udbyderen leverer det senest accepterede kilde-/målpar og registrerer hver ny
kandidat. Det er integrationens ansvar at acceptere den—for eksempel
efter at en pull request med oversættelsen er flettet:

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

For Markdown-filer med en gyldig accepteret baseline tilpasser Co-op Translator
Markdown-blokke på øverste niveau. Uændrede kildeblokke genbruger de aktuelle oversatte
blokke, herunder ændringer foretaget af mennesker; ændrede eller tilføjede kildeblokke sendes
til oversættelse; slettede kildeblokke fjernes. Hvis tilpasningen er tvetydig,
målstrukturen er ændret, en blokoversættelse er ugyldig, eller der ikke findes en baseline,
går Co-op Translator sikkert tilbage til den eksisterende metode med
oversættelse af hele filen.

Denne API gemmer oversættelsestilstand for dokumenter, ikke en oversættelseshukommelse på tværs af dokumenter for fraser eller
segmenter. Den gælder i øjeblikket for oversættelse af Markdown-projekter.
Adfærden for notebooks og billeder er uændret. Hvis `update=True`
angives, anmodes der stadig om fuld genoversættelse.

Hvis en eller flere filer ikke kan oversættes, `run_translation` udløser
`PartialTranslationError` efter projektarbejdsgangen er afsluttet i stedet for at
rapportere en vellykket kørsel med manglende output. Felterne `translated`, `failed`,
og `errors` beskriver det delvise resultat. Integrationer bør beholde den
tidligere accepterede oversættelsestilstand for mislykkede filer.

## Gennemgå oversat output

`run_review` kører deterministiske oversættelseskontroller uden LLM- eller Vision-legitimationsoplysninger.

!!! note "Beta"
    `run_review` er en beta-API til deterministisk gennemgang. Den kalder ikke modeludbydere eller skriver filer, men kontrol- og problemsskemaerne kan ændre sig.

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

Brug samme omfang til gennemgang efter en oversættelse, der kun omfatter README-filer:

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` gennemgår kun `README.md` under hver konfigureret kilderod,
herunder tilpassede `groups` og outputmapper. Andre dokumenter og indlejrede
README-filer udelades. Hvis en README-kildefil mangler, udløses `ValueError`; mislykkede
oversættelseskontroller udløser `RuntimeError`.

Gennemgå kun filer, der er ændret i forhold til en basisreference, og udskriv GitHub-formateret output:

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

## API-eksempler, der kan kopieres og indsættes

Oversæt Markdown-indhold uden at skrive filer:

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

Markdown-oversættelse beskytter indrammede, indrykkede og indlejrede kodeblokke, HTTP(S) URL'er,
GitHub-fragmentdestinationer, destinationer for Markdown-links og -billeder samt
`href`/`src` HTML-attributter, før teksten sendes til modellen. Synlige link
etiketter, HTML-tekst og omgivende prosa kan stadig oversættes. Sæt navne på miljøvariabler,
shellkommandoer, filstier og programmeringsidentifikatorer i kodeafsnit, eller
angiv eksplicitte instruktioner om, hvad der skal bevares, via `context` eller
`context_file`.

Oversæt og omskriv Markdown-links:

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

Oversæt et projektarkiv fra Python:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

Oversæt flere rødder:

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

Bevar ordlisteudtryk:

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

## Offentlige indgangspunkter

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

## API'er til indholdsoversættelse

API'er til indholdsoversættelse er beregnet til integrationer, der allerede har indhold i hukommelsen, såsom en editorudvidelse, et MCP-værktøj, en notebook-behandler eller en brugerdefineret pipeline.

| Funktion | Input | Output | Fil-I/O | Bemærkninger |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | Nej | Asynkron. Oversætter kun Markdown-indhold. Omskriver ikke links, skriver ikke metadata og tilføjer ikke ansvarsfraskrivelser. |
| `translate_notebook_content` | Notebook-JSON `str` eller `dict` | Notebook-JSON `str` | Nej | Asynkron. Oversætter Markdown-celler og bevarer celler, der ikke er Markdown. Omskriver ikke links, skriver ikke metadata og tilføjer ikke ansvarsfraskrivelser. |
| `translate_image_content` | Billedsti | `PIL.Image.Image` | Læser kun kildebilledet | Synkron. Udtrækker og oversætter billedtekst og returnerer derefter et gengivet billede. Gemmer ikke oversatte billedmetadata. |

`translate_markdown_content` og `translate_notebook_content` accepterer en valgfri `source_path` via deres indstillinger. Stien videregives som kontekst til oversætteren; kaldere er fortsat ansvarlige for eventuel projektspecifik omskrivning af stier efter oversættelsen.

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

De samme indstillinger kan videregives som ordbøger:

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## API'er til agentassisteret oversættelse

Agentassisterede API'er kalder ikke den konfigurerede LLM-udbyder fra Co-op Translator. De forbereder Markdown- eller notebook-udsnit, som en værtsagent kan oversætte, og sammensætter derefter det endelige indhold ud fra de oversatte udsnit.

| Funktion | Formål |
| --- | --- |
| `start_markdown_agent_translation` | Returnerer et selvstændigt Markdown-job med udsnit, prompts og tilstand til genskabelse. |
| `finish_markdown_agent_translation` | Genskaber Markdown fra et job og udsnit oversat af værtsagenten. |
| `start_notebook_agent_translation` | Returnerer et notebook-job med Markdown-celleudsnit til oversættelse via værtsagenten. |
| `finish_notebook_agent_translation` | Genskaber notebook-JSON, mens kodeceller, output og metadata bevares. |

Denne arbejdsgang er primært beregnet til MCP-værter. Hvis du har brug for oversættelse af produktionslagre, hvor Co-op Translator håndterer udbyderkald, skal du bruge `translate_markdown_content`, `translate_notebook_content`, eller `run_translation`.

## API'er til omskrivning af stier

API'er til omskrivning af stier udfører ingen oversættelse. De opdaterer links og stier i frontmatter, når kalderne kender kildestien, den oversatte destinationssti og projektets struktur.

| Funktion | Omfang | Bemærkninger |
| --- | --- | --- |
| `rewrite_markdown_paths` | Markdown-brødtekst og frontmatter | Omskriver Markdown-links og understøttede sti-felter i frontmatter for en oversat destination. |
| `rewrite_notebook_paths` | Markdown-celler i notebook-JSON | Anvender omskrivning af Markdown-stier på hver Markdown-celle og lader celler, der ikke er Markdown, være uændrede. |

Argumentet `policy` kan være en ordbog med følgende felter:

| Felt | Påkrævet | Formål |
| --- | --- | --- |
| `language_code` | Ja | Målsprogskode, f.eks. `"ko"` eller `"pt-BR"`. |
| `root_dir` | Nej | Kildeprojektets rodmappe. Standardværdien er `"."`. |
| `translations_dir` | Nej | Outputmappe til tekstoversættelser. Standardværdien er `translations` under `root_dir`. |
| `translated_images_dir` | Nej | Outputmappe til oversatte billeder. Standardværdien er `translated_images` under `root_dir`. |
| `translation_types` | Nej | Aktiverede oversættelsestyper. Standardværdien er Markdown, notebooks og billeder. |
| `lang_subdir` | Nej | Valgfri undermappe i hver sprogmapppe. |

## Parametre for projektoversættelse

| Parameter | Type | Standardværdi | Formål |
| --- | --- | --- | --- |
| `language_codes` | `str` | Påkrævet | Målsprogskoder adskilt af mellemrum, f.eks. `"ko ja fr"`, eller `"all"`. Aliaskoder normaliseres til kanoniske BCP 47-værdier. |
| `root_dir` | `str` | `"."` | Projektets rodmappe for ét oversættelsesmål. Ignoreres, når `root_dirs` eller `groups` angives. |
| `source` | `str \| Path \| None` | `None` | Alias for `root_dir` for ét oversættelsesmål. |
| `update` | `bool` | `False` | Slet og genskab eksisterende oversættelser for de valgte sprog. |
| `images` | `bool` | `False` | Medtag billedoversættelse med den [konfigurerede udbyder](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | Medtag Markdown-oversættelse. |
| `notebook` | `bool` | `False` | Medtag oversættelse af Jupyter-notebooks. |
| `debug` | `bool` | `False` | Aktivér fejlsøgningslogning. |
| `save_logs` | `bool` | `False` | Gem logfiler på DEBUG-niveau under rodens `logs/` mappe. |
| `yes` | `bool` | `True` | Bekræft automatisk prompter ved programmatisk brug og CI-brug. |
| `add_disclaimer` | `bool` | `False` | Føj ansvarsfraskrivelser for maskinoversættelse til oversatte Markdown-filer og notebooks. |
| `translations_dir` | `str \| None` | `None` | Brugerdefineret outputmappe til tekstoversættelser. Relative stier fortolkes i forhold til hver rodmappe. |
| `output` | `str \| Path \| None` | `None` | Alias for `translations_dir`. |
| `image_dir` | `str \| None` | `None` | Brugerdefineret outputmappe til oversatte billeder. Relative stier fortolkes i forhold til hver rodmappe. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Flere rodmapper, der deler de samme outputindstillinger. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Eksplicitte `(root_dir, translations_dir)` par. Har forrang frem for `root_dirs`. |
| `repo_url` | `str \| None` | `None` | URL til lageret, der bruges ved gengivelse af vejledningen til README-sprogtabellen. |
| `glossaries` | `Iterable[str] \| None` | `None` | Ordlistetermer, der skal bevares under oversættelsen. Dubletter og tomme termer normaliseres. |
| `dry_run` | `bool` | `False` | Estimer oversættelsesmængden, og få vist en forhåndsvisning af migreringsadfærden uden at skrive filer. |
| `concurrency` | `int` | `1` | Maksimalt antal samtidige tekstfil-/oversættelser pr. trin. Skal være et positivt heltal; ændrer ikke samtidigheden for billeder. |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | Valgfrie Azure-udrulningsnavne og et budget for hele kørslen til gendannelse af Markdown-udsnit. |
| `include` | `Iterable[str] \| None` | `None` | Medtag kildebaner, der matcher et af de angivne glob-mønstre. |
| `exclude` | `Iterable[str] \| None` | `None` | Udelad kildebaner, der matcher et af de angivne glob-mønstre. Det løste outputtræ udelades altid, når det ligger indlejret under kilden. |
| `context` | `str \| None` | `None` | Terminologi- og stilvejledning, der anvendes efter obligatoriske syntaksregler. |
| `context_file` | `str \| Path \| None` | `None` | UTF-8-fil, der indeholder oversættelseskontekst. Når `context` også er angivet, tilføjes filindholdet efter den. |
| `progress_callback` | `Callable \| None` | `None` | Modtager `co-op.translation.event.v1` objekter. |
| `json_events_path` | `str \| Path \| None` | `None` | Skriver statusbegivenheder som NDJSON. Deaktiveret under en prøvekørsel. |
| `plan_json_path` | `str \| Path \| None` | `None` | Skriver en `co-op.translation.plan.v1` plan, også under en prøvekørsel. |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | Valgfri adapter til lagring af accepterede baseliner og kandidater for trinvise Markdown-opdateringer. Hvis den udelades, bevares den eksisterende adfærd med fulde filer. |

## Parametre for gennemgang

`run_review` efterligner med vilje `run_translation` signaturen, hvor det er muligt, så automatisering kan skifte mellem oversættelses- og gennemgangsarbejdsgange med minimal forgrening.

| Parameter | Type | Standardværdi | Formål |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | Målsprogsmapper, der skal gennemgås. Strenge med sprogkoder adskilt af mellemrum og iterables accepteres. `"all"` gennemgår alle fundne oversættelsessprog. |
| `root_dir` | `str` | `"."` | Projektets rodmappe for ét gennemgangsmål. Ignoreres, når `root_dirs` eller `groups` angives. |
| `markdown` | `bool` | `False` | Medtag Markdown- og MDX-kildefiler. |
| `notebook` | `bool` | `False` | Medtag Jupyter-notebook-kildefiler. |
| `images` | `bool` | `False` | Reserveret til overensstemmelse med oversættelsesindstillingerne. Billedreferencer i links kontrolleres fra Markdown. |
| `translations_dir` | `str \| None` | `None` | Brugerdefineret outputmappe til tekstoversættelser. Relative stier fortolkes i forhold til hver rodmappe. |
| `include` | `Iterable[str] \| None` | `None` | Medtag kildebaner, der matcher et af de angivne glob-mønstre. |
| `exclude` | `Iterable[str] \| None` | `None` | Udelad kildebaner, der matcher et af de angivne glob-mønstre. Det indlejrede outputtræ udelades automatisk. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Flere rodmapper, der deler de samme outputindstillinger. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Eksplicitte `(root_dir, translations_dir)` par. Har forrang frem for `root_dirs`. |
| `changed_from` | `str \| None` | `None` | Git-reference, der bruges til at begrænse gennemgangen til ændrede kildefiler. |
| `readme_only` | `bool` | `False` | Gennemgå kun `README.md` under hver kilderod. Hvis en kilde-README mangler, udløses `ValueError`. |
| `output_format` | `str` | `"text"` | Format for gennemgangsoutput. Understøttede værdier er `"text"`, `"github"`, og `"json"`. |
| `fail_on_warnings` | `bool` | `False` | Behandl advarsler som fejl ud over almindelige fejl. |
| `debug` | `bool` | `False` | Aktivér fejlsøgningslogning. |
| `save_logs` | `bool` | `False` | Gem logfiler på DEBUG-niveau under rodens `logs/` mappe. |

Hvis ingen af `markdown`, `notebook`, eller `images` er angivet, gennemgår API'et Markdown, notebooks og billedreferencer i links, hvor det er relevant. Gennemgangen kalder ikke en LLM-udbyder og kræver ikke API-nøgler.

JSON-outputtet for gennemgangen bruger `co-op.translation.verification.v1`. Det rapporterer
løste kildefiler og sprog, status- og problemoptællinger samt booleske værdier for
kildens aktualitet, Markdown-struktur, tilsyneladende fuldstændighed, beskyttede
litteraler og links, efterfulgt af strukturerede problemregistreringer. Registrering af manglende blokke,
dublerede blokke og mistænkeligt uoversat prosa bruger deterministiske
heuristikker. Disse kontroller markerer sandsynlige skader eller udeladelser; de måler ikke
sproglig korrekthed eller stilistisk kvalitet.

## Konfigurationskrav

Oversættelses-API'er, der benytter udbydere, kræver konfiguration af udbyderen før oversættelse:

- Oversættelse af Markdown og notebooks kræver en LLM-udbyder. Konfigurer Azure OpenAI, OpenAI eller Anthropic.
- Billedoversættelse bruger den [konfigurerede billedudbyder](configuration.md#azure-ai-vision).
- `run_translation` kører lette forbindelseskontroller, før projektoversættelsen begynder.
- Agentassisterede `start_*_agent_translation` og `finish_*_agent_translation` API'er kalder ikke Co-op Translators LLM-udbydere. Værtsprogrammet eller MCP-agenten oversætter de forberedte udsnit.
- `rewrite_markdown_paths`, `rewrite_notebook_paths`, og `run_review` er deterministiske og kræver ikke legitimationsoplysninger til udbyderen.

Påkrævede Azure OpenAI-variabler:

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Påkrævede OpenAI-variabler:

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

Påkrævede Anthropic-variabler:

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` og `ANTHROPIC_MAX_TOKENS` er valgfrie. Microsoft Agent Framework er standardmodelklienten for alle udbydere fra og med Co-op Translator 0.22.0. Semantic Kernel kan stadig vælges midlertidigt med `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`, men det udløser en advarsel om udfasning; se [konfigurationen](configuration.md#model-client-backend) for planen for trinvis fjernelse.

Billeder bruger som standard [GPT-6.1 Terra på Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Hvis du i stedet vil bruge separat OCR, skal du konfigurere Document Intelligence Read som følger.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` er deterministisk og kræver ikke konfiguration af LLM eller Azure AI Vision.

## Bemærkninger om adfærd

- API'er til indholdsoversættelse holder oversættelsen adskilt fra omskrivning af projektstier. Kald `rewrite_markdown_paths` eller `rewrite_notebook_paths` udtrykkeligt, når oversat indhold skal have justeret projektrelative links til en målplacering.
- API'er til projektorkestrering tilføjer projektfunktionalitet omkring indholdsoversættelse, herunder filsøgning, skrivning, omskrivning af stier, metadata, oprydning og valgfrie ansvarsfraskrivelser.
- `run_translation` udskriver status- og estimatsammendrag via den samme Rich-baserede rapportør, som CLI'en bruger. Ikke-interaktivt output falder tilbage til almindelig tekst.
- `dry_run=True` beregner estimater ved hjælp af virtuelle README-opdateringer, men skriver ikke README-filen eller oversættelsesfilerne.
- `groups` behandles sekventielt. Et samlet estimat udskrives, før arbejdet begynder.
- Når billedoversættelse er valgt, udløser manglende Vision-konfiguration en fejl, før oversættelsen begynder.
- Eksisterende sprogmappenavne baseret på aliaser registreres og kan migreres til kanoniske sprogmappenavne som en del af kørslen.
- `run_review` fejler ved manglende oversatte filer, manglende eller forældede oversættelsesmetadata, fejlformateret Markdown-frontmatter/kodehegn og ugyldig oversat notebook-JSON.
- `run_review` rapporterer som standard manglende lokale mål for Markdown- og billedlinks som advarsler.

## Intern kaldesti

API'en delegerer til den samme kerneimplementering, som CLI'en bruger:

Oversættelse:

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`, eller `translate_image_content` til oversættelse i hukommelsen.
2. `co_op_translator.api.translation.rewrite_markdown_paths` eller `rewrite_notebook_paths` til eksplicit efterbehandling af stier.
3. `co_op_translator.api.translation.run_translation` til fuld projektorkestrering.
4. `co_op_translator.config.Config`, `LLMConfig`, og `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. Specialiserede mixins til projektoversættelse af Markdown, notebooks og billeder.
8. Markdown-, notebook-, tekst- og billedoversættere under `co_op_translator.core`.

Gennemgang:

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. Deterministiske kontroller under `co_op_translator.review.checks`

Følgende klasser er nyttige for vedligeholdere, men eksporteres ikke som en stabil API på pakkeniveau.

| Klasse | Modul | Ansvar |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | Koordinerer oversættelse på projektniveau, håndtering af mapper, normalisering af metadata pr. sprog samt delegering til Markdown-, notebook- og billedoversættere. |
| `TranslationManager` | `co_op_translator.core.project.translation` | Udfører det asynkrone filbehandlingsarbejde for Markdown, notebooks, billeder, registrering af forældede oversættelser og opdatering af oversættelsesmetadata. |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | Orkestrerer læsning af Markdown-filer, indholdsoversættelse, omskrivning af stier, metadata, ansvarsfraskrivelser og skrivning. |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | Orkestrerer læsning af notebook-filer, oversættelse af Markdown-celler, omskrivning af stier, metadata, ansvarsfraskrivelser og skrivning. |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | Orkestrerer søgning efter kildebilleder, billedoversættelse, outputstier, metadata og skrivning. |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | Finder oversatte Markdown-par, evaluerer oversættelseskvalitet og læser konfidensmetadata til arbejdsgange for reparation af oversættelser med lav konfidens. |
| `ReviewRunner` | `co_op_translator.review.runner` | Koordinerer deterministiske gennemgangskontroller på tværs af kildefiler, målsprog og konfigurerede oversættelsesrødder. |
| `ReviewTarget` | `co_op_translator.review.targets` | Beskriver en kilderod og den oversættelsesoutputmappe, der gennemgås for den pågældende rod. |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | Registrerer ældre sprogmappenavne baseret på aliaser og forbereder planer for migrering til kanoniske BCP 47-mapper. |
| `Config` | `co_op_translator.config.base_config` | Indlæser `.env` filer og kontrollerer, om de påkrævede LLM- og valgfrie Vision-udbydere er konfigureret. |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | Registrerer automatisk Azure OpenAI, OpenAI eller Anthropic, validerer påkrævede miljøvariabler og kører forbindelsestest for udbyderne. |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | Registrerer den valgte billedudbyder og kører forbindelsestest til billedoversættelse. |