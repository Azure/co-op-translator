# Python-API

De stabiele openbare Python-API wordt geëxporteerd vanuit `co_op_translator.api`. De meeste integraties gebruiken een van deze workflows:

| Scenario | Gebruik dit wanneer | Belangrijkste API's |
| --- | --- | --- |
| Afzonderlijke bestanden of documenten vertalen | Je toepassing leest de broninhoud, roept Co-op Translator aan voor de vertaling en bepaalt waar het resultaat wordt opgeslagen. | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Inhoud voorbereiden voor vertaling door een hostagent | Je MCP-host of toepassingsmodel vertaalt de delen, terwijl Co-op Translator de verdeling in delen en de reconstructie verzorgt. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Een volledige repository vertalen | Je wilt dat de Python-API zich gedraagt als de CLI en de detectie, uitvoerpaden, metadata, opschoning en schrijfbewerkingen afhandelt. | `run_translation` |

De meeste modules op lager niveau onder `core`, `config`, `review`, en `utils` zijn implementatiedetails die door deze API-ingangspunten worden gebruikt.

MCP-clients gebruiken dezelfde openbare API via de [MCP-server](mcp.md). Gebruik deze pagina wanneer je Python rechtstreeks aanroept, en de MCP-handleiding wanneer je Co-op Translator beschikbaar maakt voor een agent of editor. Als je twijfelt tussen CLI, Python-API en MCP, begin dan bij [Kies je workflow](workflows.md).

## Eerste API-workflow

Begin hier als je Co-op Translator vanuit Python-code aanroept:

1. Configureer een LLM-provider zoals beschreven in [Configuratie](configuration.md), tenzij je alleen Markdown- of notebookdelen voorbereidt voor vertaling door een hostagent.
2. Bepaal of je toepassing eigenaar is van bestands-I/O.
3. Gebruik content-API's wanneer je toepassing afzonderlijke bestanden leest en schrijft.
4. Gebruik `run_translation` wanneer Co-op Translator een repository moet verwerken zoals de CLI dat doet.
5. Gebruik `run_review` na de vertaling als je deterministische controles nodig hebt in automatisering.

| Doel | API om mee te beginnen |
| --- | --- |
| Eén Markdown-tekenreeks of -bestand vertalen | `translate_markdown_content` |
| Eén notebook-payload vertalen | `translate_notebook_content` |
| Eén afbeelding vertalen | `translate_image_content` |
| Een hostagent Markdown- of notebookdelen laten vertalen | `start_markdown_agent_translation` of `start_notebook_agent_translation` |
| Vertaalde links herschrijven nadat je een uitvoerpad hebt gekozen | `rewrite_markdown_paths` of `rewrite_notebook_paths` |
| Een volledige repository vertalen | `run_translation` |
| Vertaalde uitvoer controleren | `run_review` |

## Scenario 1: afzonderlijke bestanden of documenten vertalen

Gebruik deze workflow wanneer je al een bestand, editorbuffer, notebook-payload, MCP-aanvraag of invoer voor een aangepaste pipeline hebt. Je code beheert bestands-I/O:

1. Lees de broninhoud.
2. Roep een contentvertalings-API aan.
3. Roep eventueel een API voor het herschrijven van paden aan als de vertaalde inhoud in een projectmap voor vertalingen wordt opgeslagen.
4. Sla het resultaat op of geef het terug vanuit je toepassing.

De contentvertalings-API's voeren geen projectdetectie uit, schrijven geen metadata, voegen geen disclaimers toe en herschrijven links niet automatisch.

### Markdown-bestand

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

Als de vertaalde Markdown niet in de projectstructuur van Co-op Translator wordt geplaatst, sla je `rewrite_markdown_paths` over en sla je de vertaalde tekenreeks rechtstreeks op.

### Notebookbestand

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

`translate_notebook_content` vertaalt Markdown-cellen en behoudt cellen die geen Markdown bevatten. Het herschrijven van paden wordt alleen toegepast op Markdown-cellen.

### Afbeeldingsbestand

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

`translate_image_content` leest de bronafbeelding en retourneert een gerenderde `PIL.Image.Image`. Er wordt geen vertaalde afbeeldingsmetadata weggeschreven.

## Scenario 2: een volledige repository vertalen

Gebruik deze workflow wanneer je wilt dat de Python-API zich gedraagt als de `translate` CLI. `run_translation` detecteert ondersteunde bestanden, vertaalt geselecteerde inhoudstypen, herschrijft paden, schrijft uitvoerbestanden, werkt metadata bij en voert onderhoudstaken voor vertalingen uit, zoals opschonen.

`run_translation` is het aanbevolen ingangspunt voor projectorkestratie. `translate_project` wordt geëxporteerd als een compatibiliteitsalias met hetzelfde gedrag.

Vertaal Markdown-bestanden in de huidige repository naar het Koreaans en Japans:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

Vertaal alleen notebooks vanuit een specifieke projecthoofdmap:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

Bekijk een voorbeeld van het vertaalvolume zonder bestanden te schrijven:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

Gebruik expliciete instellingen voor bron, uitvoer, detectie en context bij een agentuitvoering:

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

`source` en `output` zijn aliassen voor `root_dir` en `translations_dir`.
De gedeelde padresolver sluit automatisch een uitvoermap uit die genest is
in de bronmap. Een contexttekenreeks of UTF-8-contextbestand wordt ingevoegd na
de verplichte regels voor het behoud van syntaxis en vóór de broninhoud.

Vertaal tekstbestanden gelijktijdig binnen elke vertaalfase:

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` moet een positief geheel getal zijn en is standaard ingesteld op `1`. Dit begrenst het aantal actieve
bestands-/taaltaken, waaronder verouderde vertalingen en talen waarvoor alleen een README wordt vertaald.
Voor afbeeldingen blijft de bestaande gelijktijdigheid behouden, en hoofdmap- en groepsverwerkingen worden nog steeds
sequentieel uitgevoerd. Kies een limiet die past bij de quota van je provider; dit is geen
snelheidsbegrenzer voor aanvragen per minuut. Resultaten blijven gekoppeld aan hun invoer-
bestand-/taalpaar, ook wanneer taken niet in volgorde worden voltooid.

Leg gestructureerde voortgangsgebeurtenissen vast voor een integratie:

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

Gebeurtenissen gebruiken het versiebeheerde schema `co-op.translation.event.v1`. Integraties moeten
afhankelijk zijn van stabiele velden zoals `type` en `stage_key`, niet van voor mensen bedoelde
consoletekst of `stage_label`. Elke gebeurtenis bevat `schema`, `type`,
`run_id`, en `timestamp`; typegebonden velden omvatten bestand en taal,
herhaalblok en poging, fasevoortgang, schattingen en de uiteindelijke aantallen vertaalde en
mislukte bestanden. Gebeurtenissen bevatten geen inloggegevens van providers, prompts of
vertaalde documentinhoud.

Wanneer `plan_json_path` is ingesteld, gebruikt het plan
`co-op.translation.plan.v1`. Het registreert opgeloste paden, insluit- en uitsluit
patronen, talen, nieuwe/verouderde/huidige bestands-taalparen, schattingen en
of toegang tot de provider vereist is. Een plan met meerdere hoofdlocaties bevat een `plans`
array met records per hoofdlocatie.

Vertaal meerdere inhoudshoofdmappen in één aanroep:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

Schrijf vertalingen naar expliciete uitvoergroepen:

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

Gebruik een aanduiding per taal wanneer elke taal een geneste submap moet bevatten:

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

Als geen van `markdown`, `notebook`, of `images` is ingesteld, vertaalt de API alle ondersteunde typen: Markdown, notebooks en afbeeldingen.

<a id="configure-markdown-recovery-models"></a>

**Modellen voor Markdown-herstel configureren**

Geef implementatienamen van de eerste geconfigureerde Azure OpenAI-resource door om
een primair model en een herstelmodel voor een Python-vertaalrun te kiezen.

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

Wanneer de implementatie van het primaire model de uitvoercontroles van een deel tweemaal niet doorstaat, gebruikt Co-op
Translator de herstelimplementatie één keer voor dat deel. Als de vertaler
het begin van het deel heeft geverifieerd, verstuurt deze alleen het ontbrekende gedeelte. Het budget
geldt voor alle bestanden en groepen in deze run. Wanneer meerdere talen worden
aangevraagd, wordt het budget gelijkmatig verdeeld; eventuele extra aanroepen worden toegewezen in
de volgorde van de aanvragen. Als het aantal talen groter is dan het budget,
kan elke taal één aanroep gebruiken zolang er nog budget beschikbaar is voor de run.

Wanneer de validatie van de plaatsing van links of code mislukt, vertaalt de nieuwe poging de bewerkbare
tekstfragmenten, voegt deze weer samen in de oorspronkelijke Markdown en valideert het
resultaat. Bij expliciete routering naar Markdown-modellen behoudt de validatie de oorspronkelijke
volgorde van de beschermde link- en codemarkeringen op elke regel en worden nieuwe
Markdown-codefragmenten buiten die markeringen afgewezen.

### Geaccepteerde menselijke bewerkingen behouden met een provider voor de vertaalstatus

Standaard hervat Co-op Translator op bestandsniveau. Voltooide bestanden met
overeenkomende bronhashes worden overgeslagen en mislukte bestanden worden bij de volgende
run opnieuw geprobeerd. Wanneer een Markdown-bron verouderd is, wordt het volledige vertaalde bestand opnieuw gegenereerd.
Opgeslagen hervatstatus op blokniveau is momenteel niet beschikbaar. Gehoste
integraties kunnen optioneel een `TranslationStateProvider` doorgeven om menselijke bewerkingen te behouden
in bronblokken die niet zijn gewijzigd.

De provider levert het laatst geaccepteerde bron-/doelpaar en registreert elke nieuwe
kandidaat. De integratie is verantwoordelijk voor acceptatie, bijvoorbeeld
nadat een vertaalpullrequest is samengevoegd:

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

Voor Markdown-bestanden met een geldige geaccepteerde basisversie stemt Co-op Translator
Markdown-blokken op het hoogste niveau op elkaar af. Ongewijzigde bronblokken hergebruiken de huidige vertaalde
blokken, inclusief bewerkingen van mensen; gewijzigde of toegevoegde bronblokken worden
ter vertaling aangeboden; verwijderde bronblokken worden verwijderd. Als de afstemming dubbelzinnig is,
de doelstructuur is gewijzigd, een blokvertaling ongeldig is of er geen basisversie
beschikbaar is, valt Co-op Translator veilig terug op het bestaande pad voor
vertaling van het volledige bestand.

Deze API slaat de vertaalstatus van documenten op, niet een vertaalgeheugen voor zinnen of
segmenten tussen documenten. Momenteel is deze functie van toepassing op Markdown-project
vertalingen. Het gedrag voor notebooks en afbeeldingen blijft ongewijzigd. Door `update=True`
doorgeven wordt nog steeds om volledige regeneratie gevraagd.

Als een of meer bestanden niet kunnen worden vertaald, `run_translation` wordt een
`PartialTranslationError` veroorzaakt nadat de projectworkflow is voltooid, in plaats van
een geslaagde run met ontbrekende uitvoer te melden. De velden `translated`, `failed`,
en `errors` beschrijven het gedeeltelijke resultaat. Integraties moeten de
eerder geaccepteerde vertaalstatus behouden voor mislukte bestanden.

## Vertaalde uitvoer controleren

`run_review` voert deterministische vertaalcontroles uit zonder LLM- of Vision-inloggegevens.

!!! opmerking "Bèta"
    `run_review` is een bèta-API voor deterministische controles. Er worden geen modelproviders aangeroepen en er worden geen bestanden geschreven, maar controles en schemas voor problemen kunnen veranderen.

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

Gebruik na een vertaling waarvoor alleen README-bestanden zijn geselecteerd dezelfde reikwijdte voor de controle:

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` controleert alleen `README.md` onder elke geconfigureerde bronhoofdmap,
inclusief aangepaste `groups` en uitvoermappen. Andere documenten en geneste
README-bestanden worden uitgesloten. Als een bron-README ontbreekt, wordt `ValueError`veroorzaakt; mislukte
vertaalcontroles veroorzaken `RuntimeError`.

Controleer alleen bestanden die zijn gewijzigd ten opzichte van een basisreferentie en geef GitHub-opgemaakte uitvoer weer:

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

## API-voorbeelden om te kopiëren en plakken

Vertaal Markdown-inhoud zonder bestanden te schrijven:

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

Bij de Markdown-vertaling worden ingesloten, ingesprongen en inline-code, HTTP(S) URL's,
GitHub-fragmentbestemmingen, bestemmingen van Markdown-links en -afbeeldingen, en
`href`/`src` HTML-attributen beschermd voordat tekst naar het model wordt verzonden. Zichtbare link
labels, HTML-tekst en omliggende proza blijven vertaalbaar. Plaats namen van omgevingsvariabelen,
shellopdrachten, bestandspaden en programmeeridentificatoren in codefragmenten,
of geef expliciete aanwijzingen voor behoud via `context` of
`context_file`.

Vertaal Markdown-links en herschrijf ze:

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

Vertaal een repository vanuit Python:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

Vertaal meerdere hoofdlocaties:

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

Woordenlijsttermen behouden:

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

## Openbare ingangspunten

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

## API's voor inhoudsvertaling

De API's voor inhoudsvertaling zijn bedoeld voor integraties die al inhoud in het geheugen hebben, zoals een editoruitbreiding, MCP-tool, notebookprocessor of aangepaste pipeline.

| Functie | Invoer | Uitvoer | Bestands-I/O | Opmerkingen |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | Nee | Asynchroon. Vertaalt alleen Markdown-inhoud. Herschrijft geen links, schrijft geen metadata en voegt geen disclaimers toe. |
| `translate_notebook_content` | Notebook-JSON `str` of `dict` | Notebook-JSON `str` | Nee | Asynchroon. Vertaalt Markdown-cellen en behoudt cellen die geen Markdown bevatten. Herschrijft geen links, schrijft geen metadata en voegt geen disclaimers toe. |
| `translate_image_content` | Afbeeldingspad | `PIL.Image.Image` | Leest alleen de bronafbeelding | Synchroon. Haalt tekst uit de afbeelding en vertaalt deze, en retourneert vervolgens een gerenderde afbeelding. Slaat geen vertaalde afbeeldingsmetadata op. |

`translate_markdown_content` en `translate_notebook_content` accepteren een optionele `source_path` via hun opties. Het pad wordt als context aan de vertaler doorgegeven; bellers blijven verantwoordelijk voor projectspecifieke padomzetting na de vertaling.

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

Dezelfde opties kunnen ook als dictionaries worden doorgegeven:

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## API's voor agentondersteunde vertaling

Agentondersteunde API's roepen de geconfigureerde LLM-provider niet aan vanuit Co-op Translator. Ze bereiden Markdown- of notebookfragmenten voor die door een hostagent kunnen worden vertaald en stellen vervolgens de uiteindelijke inhoud samen uit de vertaalde fragmenten.

| Functie | Doel |
| --- | --- |
| `start_markdown_agent_translation` | Retourneert een zelfstandige Markdown-taak met fragmenten, prompts en de status voor het samenstellen. |
| `finish_markdown_agent_translation` | Stelt Markdown samen uit een taak en door een hostagent vertaalde fragmenten. |
| `start_notebook_agent_translation` | Retourneert een notebooktaak met Markdown-celfragmenten voor vertaling door een hostagent. |
| `finish_notebook_agent_translation` | Stelt notebook-JSON samen met behoud van codecellen, uitvoer en metadata. |

Deze workflow is voornamelijk bedoeld voor MCP-hosts. Gebruik `translate_markdown_content`, `translate_notebook_content`, of `run_translation`.

## API's voor padomzetting

API's voor padomzetting voeren geen vertalingen uit. Ze werken links en paden in frontmatter bij nadat bellers het bronpad, het vertaalde doelpad en de projectindeling kennen.

| Functie | Bereik | Opmerkingen |
| --- | --- | --- |
| `rewrite_markdown_paths` | Markdown-tekst en frontmatter | Zet Markdown-links en ondersteunde padvelden in frontmatter om voor een vertaald doel. |
| `rewrite_notebook_paths` | Markdown-cellen in notebook-JSON | Past Markdown-padomzetting toe op elke Markdown-cel en laat cellen die geen Markdown bevatten ongewijzigd. |

Het `policy` argument kan een dictionary met de volgende velden zijn:

| Veld | Vereist | Doel |
| --- | --- | --- |
| `language_code` | Ja | Taalcode van de doeltaal, zoals `"ko"` of `"pt-BR"`. |
| `root_dir` | Nee | Basismap van het bronproject. Standaard ingesteld op `"."`. |
| `translations_dir` | Nee | Uitvoermap voor tekstvertalingen. Standaard ingesteld op `translations` onder `root_dir`. |
| `translated_images_dir` | Nee | Uitvoermap voor vertaalde afbeeldingen. Standaard ingesteld op `translated_images` onder `root_dir`. |
| `translation_types` | Nee | Ingeschakelde vertaaltypen. Standaard ingesteld op Markdown, notebooks en afbeeldingen. |
| `lang_subdir` | Nee | Optionele submap binnen elke taalmap. |

## Parameters voor projectvertaling

| Parameter | Type | Standaard | Doel |
| --- | --- | --- | --- |
| `language_codes` | `str` | Vereist | Door spaties gescheiden codes van doeltalen, zoals `"ko ja fr"`, of `"all"`Aliascodes worden genormaliseerd naar canonieke BCP 47-waarden. |
| `root_dir` | `str` | `"."` | Projecthoofdmap voor één vertaaldoel. Wordt genegeerd wanneer `root_dirs` of `groups` worden opgegeven. |
| `source` | `str \| Path \| None` | `None` | Alias voor `root_dir` voor één vertaaldoel. |
| `update` | `bool` | `False` | Verwijder bestaande vertalingen voor de geselecteerde talen en maak ze opnieuw aan. |
| `images` | `bool` | `False` | Afbeeldingsvertaling opnemen met de [geconfigureerde provider](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | Markdown-vertaling opnemen. |
| `notebook` | `bool` | `False` | Jupyter-notebookvertaling opnemen. |
| `debug` | `bool` | `False` | Foutopsporingsregistratie inschakelen. |
| `save_logs` | `bool` | `False` | DEBUG-logbestanden opslaan in de hoofdmap `logs/` . |
| `yes` | `bool` | `True` | Prompts automatisch bevestigen voor programmatisch gebruik en CI. |
| `add_disclaimer` | `bool` | `False` | Disclaimers over machinevertaling toevoegen aan vertaalde Markdown en notebooks. |
| `translations_dir` | `str \| None` | `None` | Aangepaste uitvoermap voor tekstvertalingen. Relatieve paden worden opgelost ten opzichte van elke hoofdmap. |
| `output` | `str \| Path \| None` | `None` | Alias voor `translations_dir`. |
| `image_dir` | `str \| None` | `None` | Aangepaste uitvoermap voor vertaalde afbeeldingen. Relatieve paden worden opgelost ten opzichte van elke hoofdmap. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Meerdere hoofdlocaties met dezelfde uitvoerinstellingen. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Expliciete `(root_dir, translations_dir)` paren. Krijgen voorrang op `root_dirs`. |
| `repo_url` | `str \| None` | `None` | Repository-URL die wordt gebruikt bij het weergeven van de richtlijnen voor de README-taaltabel. |
| `glossaries` | `Iterable[str] \| None` | `None` | Woordenlijsttermen die tijdens de vertaling behouden moeten blijven. Dubbele en lege termen worden genormaliseerd. |
| `dry_run` | `bool` | `False` | Schat het vertaalvolume en bekijk het migratiegedrag zonder bestanden te schrijven. |
| `concurrency` | `int` | `1` | Maximumaantal gelijktijdige vertalingen van tekstbestanden per/taal binnen elke fase. Moet een positief geheel getal zijn; verandert de gelijktijdigheid van afbeeldingsvertalingen niet. |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | Optionele Azure-implementatienamen en een budget voor de hele uitvoering voor herstel van Markdown-fragmenten. |
| `include` | `Iterable[str] \| None` | `None` | Bronpaden opnemen die overeenkomen met een van de opgegeven globpatronen. |
| `exclude` | `Iterable[str] \| None` | `None` | Bronpaden uitsluiten die overeenkomen met een van de opgegeven globpatronen. De opgeloste uitvoerstructuur wordt altijd uitgesloten wanneer deze zich binnen de bronmap bevindt. |
| `context` | `str \| None` | `None` | Terminologie- en stijlaanwijzingen die worden toegepast na verplichte syntaxisregels. |
| `context_file` | `str \| Path \| None` | `None` | UTF-8-bestand met vertaalcontext. Wanneer `context` ook is ingesteld, wordt de inhoud van het bestand erachter toegevoegd. |
| `progress_callback` | `Callable \| None` | `None` | Ontvangt `co-op.translation.event.v1` objecten. |
| `json_events_path` | `str \| Path \| None` | `None` | Schrijft voortgangsgebeurtenissen als NDJSON. Uitgeschakeld tijdens een dry run. |
| `plan_json_path` | `str \| Path \| None` | `None` | Schrijft een `co-op.translation.plan.v1` plan, ook tijdens een dry run. |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | Optionele adapter voor het opslaan van geaccepteerde basisversies en kandidaatversies voor incrementele Markdown-updates. Als deze wordt weggelaten, blijft het bestaande gedrag voor volledige bestanden behouden. |

## Controleparameters

`run_review` is bewust zoveel mogelijk gelijk aan de `run_translation` signatuur, zodat automatisering met minimale vertakkingen kan wisselen tussen vertaal- en controlestromen.

| Parameter | Type | Standaard | Doel |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | Doeltaalmappen om te controleren. Tekenreeksen met spaties en iterables worden geaccepteerd. `"all"` controleert alle gevonden vertaalde talen. |
| `root_dir` | `str` | `"."` | Projecthoofdmap voor één controledoel. Wordt genegeerd wanneer `root_dirs` of `groups` worden opgegeven. |
| `markdown` | `bool` | `False` | Markdown- en MDX-bronbestanden opnemen. |
| `notebook` | `bool` | `False` | Jupyter-notebookbronbestanden opnemen. |
| `images` | `bool` | `False` | Gereserveerd om overeen te komen met vertaalopties. Verwijzingen naar afbeeldingen in links worden vanuit Markdown gecontroleerd. |
| `translations_dir` | `str \| None` | `None` | Aangepaste uitvoermap voor tekstvertalingen. Relatieve paden worden opgelost ten opzichte van elke hoofdmap. |
| `include` | `Iterable[str] \| None` | `None` | Bronpaden opnemen die overeenkomen met een van de opgegeven globpatronen. |
| `exclude` | `Iterable[str] \| None` | `None` | Bronpaden uitsluiten die overeenkomen met een van de opgegeven globpatronen. De geneste uitvoerstructuur wordt automatisch uitgesloten. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Meerdere hoofdlocaties met dezelfde uitvoerinstellingen. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Expliciete `(root_dir, translations_dir)` paren. Krijgen voorrang op `root_dirs`. |
| `changed_from` | `str \| None` | `None` | Git-ref om de controle te beperken tot gewijzigde bronbestanden. |
| `readme_only` | `bool` | `False` | Controleer alleen `README.md` binnen elke bronhoofdmap. Als een bron-README ontbreekt, wordt `ValueError`. |
| `output_format` | `str` | `"text"` | Uitvoerindeling voor de controle. Ondersteunde waarden zijn `"text"`, `"github"`, en `"json"`. |
| `fail_on_warnings` | `bool` | `False` | Behandel waarschuwingen naast fouten ook als mislukkingen. |
| `debug` | `bool` | `False` | Foutopsporingsregistratie inschakelen. |
| `save_logs` | `bool` | `False` | DEBUG-logbestanden opslaan in de hoofdmap `logs/` . |

Als geen van `markdown`, `notebook`, of `images` is ingesteld, controleert de API Markdown, notebooks en afbeeldingsverwijzingen waar van toepassing. De controle roept geen LLM-provider aan en vereist geen API-sleutels.

JSON-controle-uitvoer gebruikt `co-op.translation.verification.v1`. Deze rapporteert
opgeloste bronbestanden en talen, status en aantallen problemen, booleans voor de actualiteit van
de bron, Markdown-structuur, schijnbare volledigheid, beschermde
letterlijke waarden en links, gevolgd door gestructureerde probleemrecords. Detectie van ontbrekende
blokken, dubbele blokken en verdacht onvertaalde tekst gebruikt deterministische
heuristieken. Deze controles signaleren waarschijnlijke schade of omissies; ze meten niet de
taalkundige juistheid of stijlkwaliteit.

## Configuratievereisten

Voor API's die vertalen via een provider is configuratie van de provider vereist voordat er vertaald kan worden:

- Voor vertaling van Markdown en notebooks is een LLM-provider vereist. Configureer Azure OpenAI, OpenAI of Anthropic.
- Bij afbeeldingsvertaling wordt de [geconfigureerde afbeeldingsprovider gebruikt](configuration.md#azure-ai-vision).
- `run_translation` voert lichte connectiviteitscontroles uit voordat de projectvertaling begint.
- Agentondersteunde `start_*_agent_translation` en `finish_*_agent_translation` API's roepen geen LLM-providers van Co-op Translator aan. De hostapplicatie of MCP-agent vertaalt de voorbereide fragmenten.
- `rewrite_markdown_paths`, `rewrite_notebook_paths`, en `run_review` zijn deterministisch en vereisen geen providergegevens.

Vereiste Azure OpenAI-variabelen:

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Vereiste OpenAI-variabelen:

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

Vereiste Anthropic-variabelen:

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` en `ANTHROPIC_MAX_TOKENS` zijn optioneel. Vanaf Co-op Translator 0.22.0 is Microsoft Agent Framework de standaardmodelclient voor alle providers. Semantic Kernel kan tijdelijk nog worden geselecteerd met `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`, maar hierdoor verschijnt een waarschuwing dat de functie wordt afgeschaft; zie [configuratie](configuration.md#model-client-backend) voor het gefaseerde verwijderingsplan.

Afbeeldingen gebruiken standaard [GPT-6.1 Terra op Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Als u in plaats daarvan afzonderlijke OCR wilt gebruiken, configureert u Document Intelligence Read als volgt.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` is deterministisch en vereist geen configuratie van LLM of Azure AI Vision.

## Gedragsnotities

- Contentvertalings-API's houden vertaling gescheiden van het herschrijven van projectpaden. Roep `rewrite_markdown_paths` of `rewrite_notebook_paths` expliciet aan wanneer vertaalde inhoud projectrelatieve koppelingen moet laten aanpassen aan een doellocatie.
- Projectorkestratie-API's voegen projectgedrag toe aan contentvertaling, waaronder bestandsdetectie, schrijven, het herschrijven van paden, metadata, opschoning en optionele disclaimers.
- `run_translation` toont voortgangs- en schattingsoverzichten via dezelfde op Rich gebaseerde rapportage als de CLI. Niet-interactieve uitvoer valt terug op platte tekst.
- `dry_run=True` berekent schattingen op basis van virtuele README-updates, maar schrijft de README of vertaalbestanden niet weg.
- `groups` worden sequentieel verwerkt. Voordat het werk begint, wordt één geaggregeerde schatting weergegeven.
- Wanneer afbeeldingsvertaling is geselecteerd, leidt ontbrekende Vision-configuratie tot een fout voordat de vertaling begint.
- Bestaande taalmappen op basis van aliassen worden gedetecteerd en kunnen tijdens de uitvoering worden gemigreerd naar canonieke taalmapnamen.
- `run_review` mislukt bij ontbrekende vertaalde bestanden, ontbrekende of verouderde vertaalmetadata, ongeldige Markdown-frontmatter/code fences en ongeldige vertaalde notebook-JSON.
- `run_review` meldt standaard ontbrekende lokale Markdown- en afbeeldingsdoelen van koppelingen als waarschuwingen.

## Intern aanroeppad

De API delegeert naar dezelfde kernimplementatie als de CLI:

Vertaling:

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`, of `translate_image_content` voor vertaling in het geheugen.
2. `co_op_translator.api.translation.rewrite_markdown_paths` of `rewrite_notebook_paths` voor expliciete nabewerking van paden.
3. `co_op_translator.api.translation.run_translation` voor volledige projectorkestratie.
4. `co_op_translator.config.Config`, `LLMConfig`, en `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. Gerichte projectvertalingsmixins voor Markdown, notebooks en afbeeldingen.
8. Markdown-, notebook-, tekst- en afbeeldingsvertalers onder `co_op_translator.core`.

Review:

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. Deterministische controles onder `co_op_translator.review.checks`

De volgende klassen zijn nuttig voor beheerders, maar worden niet geëxporteerd als stabiele API op pakketniveau.

| Klasse | Module | Verantwoordelijkheid |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | Coördineert vertaling op projectniveau, mapbeheer, normalisatie van metadata per taal en de delegatie aan Markdown-, notebook- en afbeeldingsvertalers. |
| `TranslationManager` | `co_op_translator.core.project.translation` | Voert het asynchrone bestandsverwerkingswerk uit voor Markdown, notebooks, afbeeldingen, detectie van verouderde bestanden en updates van vertaalmetadata. |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | Orkestreert het lezen van Markdown-bestanden, contentvertaling, het herschrijven van paden, metadata, disclaimers en het wegschrijven van bestanden. |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | Orkestreert het lezen van notebookbestanden, vertaling van Markdown-cellen, het herschrijven van paden, metadata, disclaimers en het wegschrijven van bestanden. |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | Orkestreert de detectie van bronafbeeldingen, afbeeldingsvertaling, uitvoerpaden, metadata en het wegschrijven van bestanden. |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | Vindt paren van vertaalde Markdown-bestanden, beoordeelt de vertaalkwaliteit en leest betrouwbaarheidsmetadata voor herstelworkflows met lage betrouwbaarheid. |
| `ReviewRunner` | `co_op_translator.review.runner` | Coördineert deterministische reviewcontroles voor bronbestanden, doeltalen en geconfigureerde vertaalroots. |
| `ReviewTarget` | `co_op_translator.review.targets` | Beschrijft een bronroot en de vertaaluitvoermap die voor die root wordt beoordeeld. |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | Detecteert verouderde taalmappen met aliassen en stelt migratieplannen op voor canonieke BCP 47-mappen. |
| `Config` | `co_op_translator.config.base_config` | Laadt `.env` bestanden en controleert of de vereiste LLM-providers en optionele Vision-providers zijn geconfigureerd. |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | Detecteert automatisch Azure OpenAI, OpenAI of Anthropic, valideert de vereiste omgevingsvariabelen en voert connectiviteitscontroles voor providers uit. |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | Detecteert de geselecteerde afbeeldingsprovider en voert connectiviteitscontroles uit voor afbeeldingsvertaling. |