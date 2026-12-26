# Python API

Stabilné verejné API Pythonu sa exportuje z `co_op_translator.api`. Väčšina integrácií používa jeden z týchto postupov:

| Scenár | Použite, keď | Hlavné API |
| --- | --- | --- |
| Preklad jednotlivých súborov alebo dokumentov | Vaša aplikácia načíta zdrojový obsah, zavolá Co-op Translator na preklad a rozhodne, kam uložiť výsledok. | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Príprava obsahu na preklad hostiteľským agentom | Váš hostiteľ MCP alebo model aplikácie preloží časti, zatiaľ čo Co-op Translator sa postará o rozdelenie na časti a ich opätovné zostavenie. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Preklad celého úložiska | Chcete, aby sa Python API správalo ako CLI a zabezpečovalo vyhľadávanie, cesty k výstupom, metadáta, čistenie a zápis. | `run_translation` |

Väčšina nízkoúrovňových modulov v `core`, `config`, `review`a `utils` sú implementačné detaily, ktoré používajú tieto vstupné body API.

Klienti MCP používajú rovnaké verejné API prostredníctvom [Server MCP](mcp.md). Túto stránku použite pri priamom volaní z Pythonu a príručku MCP, keď sprístupňujete Co-op Translator agentovi alebo editoru. Ak sa rozhodujete medzi CLI, Python API a MCP, začnite tu: [Výber pracovného postupu](workflows.md).

## Prvé kroky s API

Začnite tu, ak voláte Co-op Translator z kódu Pythonu:

1. Nakonfigurujte poskytovateľa LLM podľa pokynov v časti [Konfigurácia](configuration.md), pokiaľ iba nepripravujete časti Markdownu alebo poznámkového bloku na preklad hostiteľským agentom.
2. Rozhodnite, či vaša aplikácia sama zabezpečuje súborové I/O.
3. Použite API obsahu, keď vaša aplikácia číta a zapisuje jednotlivé súbory.
4. Použite `run_translation` , keď má Co-op Translator spracovať úložisko podobne ako CLI.
5. Použite `run_review` po preklade, ak potrebujete deterministické kontroly v automatizácii.

| Cieľ | API, ktorým začať |
| --- | --- |
| Preklad jedného reťazca alebo súboru Markdown | `translate_markdown_content` |
| Preklad údajov jedného poznámkového bloku | `translate_notebook_content` |
| Preklad jedného obrázka | `translate_image_content` |
| Preklad častí Markdownu alebo poznámkového bloku hostiteľským agentom | `start_markdown_agent_translation` alebo `start_notebook_agent_translation` |
| Prepísanie preložených odkazov po výbere výstupnej cesty | `rewrite_markdown_paths` alebo `rewrite_notebook_paths` |
| Preklad celého úložiska | `run_translation` |
| Kontrola preloženého výstupu | `run_review` |

## Scenár 1: Preklad jednotlivých súborov alebo dokumentov

Tento postup použite, keď už máte súbor, obsah editora, údaje poznámkového bloku, požiadavku MCP alebo vstup z vlastného procesu. Vaša aplikácia zabezpečuje súborové I/O:

1. Načítajte zdrojový obsah.
2. Zavolajte API na preklad obsahu.
3. Ak sa má preložený obsah uložiť do priečinka s prekladmi projektu, prípadne zavolajte API na prepísanie ciest.
4. Uložte alebo vráťte výsledok z aplikácie.

API na preklad obsahu nevyhľadávajú súbory v projekte, nezapisujú metadáta, nepridávajú vyhlásenia o odmietnutí zodpovednosti ani automaticky neprepisujú odkazy.

### Súbor Markdown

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

Ak sa preložený Markdown nebude nachádzať v štruktúre projektu Co-op Translator, vynechajte `rewrite_markdown_paths` a uložte preložený reťazec priamo.

### Súbor poznámkového bloku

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

`translate_notebook_content` prekladá bunky Markdownu a zachováva bunky iných typov. Prepísanie ciest sa uplatňuje iba na bunky Markdownu.

### Súbor obrázka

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

`translate_image_content` načíta zdrojový obrázok a vráti vykreslený `PIL.Image.Image`. Nezapisuje metadáta preloženého obrázka.

## Scenár 2: Preklad celého úložiska

Tento postup použite, keď chcete, aby sa Python API správalo ako `translate` CLI. `run_translation` vyhľadá podporované súbory, preloží vybrané typy obsahu, prepíše cesty, zapíše výstupné súbory, aktualizuje metadáta a vykoná úlohy údržby prekladu, napríklad čistenie.

`run_translation` je odporúčaným vstupným bodom na orchestráciu projektu. `translate_project` sa exportuje ako alias na zabezpečenie kompatibility s rovnakým správaním.

Preklad súborov Markdown v aktuálnom úložisku do kórejčiny a japončiny:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

Preklad iba poznámkových blokov z konkrétneho koreňového adresára projektu:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

Ukážka objemu prekladu bez zápisu súborov:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

Použitie explicitného zdroja, výstupu, nastavení vyhľadávania a kontextu pri spustení agenta:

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

`source` a `output` sú aliasy pre `root_dir` a `translations_dir`.
Zdieľaný rozpoznávač ciest automaticky vylučuje výstupný adresár vnorený
do zdrojového adresára. Kontextový reťazec alebo súbor s kontextom v UTF-8 sa vkladá za
povinné pravidlá zachovania syntaxe a pred zdrojový obsah.

Súbežný preklad textových súborov v rámci každej fázy prekladu:

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` musí byť kladné celé číslo; predvolená hodnota je `1`. Určuje maximálny počet aktívnych úloh
súboru/a jazyka vrátane zastaraných prekladov a jazykov obsahujúcich iba súbor README.
Obrázky si zachovávajú existujúcu úroveň súbežnosti a koreňové adresáre a skupiny sa naďalej spracúvajú
postupne. Vyberte limit zodpovedajúci kvótam vášho poskytovateľa; nejde o obmedzovač
počtu požiadaviek za minútu. Výsledky zostávajú priradené k vstupnej dvojici
súboru/a jazyka, aj keď sa úlohy dokončia v inom poradí.

Zaznamenávanie štruktúrovaných udalostí priebehu pre integráciu:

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

Udalosti používajú verzovanú schému `co-op.translation.event.v1`. Integrácie by sa mali
spoliehať na stabilné polia, ako sú `type` a `stage_key`, nie na text určený používateľom
v konzole ani na `stage_label`. Každá udalosť obsahuje `schema`, `type`,
`run_id`a `timestamp`; polia špecifické pre daný typ zahŕňajú súbor a jazyk,
blok opakovania a pokus, priebeh fázy, odhady a konečné počty preložených a
neúspešných položiek. Udalosti neobsahujú prihlasovacie údaje poskytovateľa, výzvy ani
obsah preložených dokumentov.

Keď je nastavené `plan_json_path` , plán používa
`co-op.translation.plan.v1`. Zaznamenáva vyriešené cesty, zahrnuté a vylúčené
vzory, jazyky a nové/zastarané/aktuálne dvojice súborov a jazykov, odhady a
informáciu, či je potrebný prístup k poskytovateľovi. Plán pre viac koreňových adresárov obsahuje `plans`
pole záznamov pre jednotlivé koreňové adresáre.

Preklad viacerých koreňových adresárov obsahu v jednom volaní:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

Zápis prekladov do explicitných výstupných skupín:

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

Použitie zástupného symbolu pre každý jazyk, ak má každý jazyk obsahovať vnorený podadresár:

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

Ak nie je nastavené nič z `markdown`, `notebook`, ani `images` , API preloží všetky podporované typy: Markdown, poznámkové bloky a obrázky.

<a id="configure-markdown-recovery-models"></a>

**Konfigurácia modelov na obnovu pre Markdown**

Zadajte názvy nasadení z prvého nakonfigurovaného zdroja Azure OpenAI a vyberte
primárny a záložný model pre spustenie prekladu v Pythone.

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

Ak primárne nasadenie dvakrát zlyhá pri kontrole výstupu časti, Co-op
Translator pre túto časť raz použije záložné nasadenie. Ak prekladač
overil začiatok časti, odošle iba jej chýbajúcu časť. Rozpočet sa
uplatňuje na všetky súbory a skupiny v tomto spustení. Pri požiadavke na viacero jazykov sa
rozpočet rozdelí rovnomerne a prípadné dodatočné volania sa pridelia v poradí
požiadaviek. Ak počet jazykov prekročí rozpočet, každý jazyk môže využiť jedno volanie,
kým má spustenie ešte dostupný rozpočet.

Ak zlyhá overenie umiestnenia odkazov alebo kódu, opakovanie preloží upraviteľné
textové fragmenty, znovu ich zostaví do pôvodného Markdownu a overí
výsledok. Pri explicitnom smerovaní modelu Markdown zachová overenie
pôvodné poradie chránených značiek odkazov a kódu na každom riadku a odmietne nový
kód Markdownu vložený mimo týchto značiek.

### Zachovanie prijatých úprav od ľudí pomocou poskytovateľa stavu prekladu

Predvolene Co-op Translator pokračuje na úrovni súborov. Dokončené súbory so
zhodnými kontrolnými súčtami zdroja sa preskočia a neúspešné súbory sa pri ďalšom
spustení spracujú znova. Ak je zdroj Markdownu zastaraný, celý preložený súbor sa vygeneruje nanovo.
Uložený stav pokračovania na úrovni blokov momentálne nie je k dispozícii. Hostované
integrácie môžu voliteľne odovzdať `TranslationStateProvider` na zachovanie úprav od ľudí
v zdrojových blokoch, ktoré sa nezmenili.

Poskytovateľ dodá poslednú prijatú dvojicu zdroja/a cieľa a zaznamená každý nový
kandidát. Za prijatie zodpovedá integrácia — napríklad
po zlúčení žiadosti o stiahnutie prekladu:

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

V prípade súborov Markdown s platným prijatým východiskovým stavom Co-op Translator zarovná
bloky Markdownu najvyššej úrovne. Nezmenené zdrojové bloky opätovne použijú aktuálne preložené
bloky vrátane úprav vykonaných ľuďmi; zmenené alebo pridané zdrojové bloky sa odošlú
na preklad a odstránené zdrojové bloky sa odstránia. Ak je zarovnanie nejednoznačné,
štruktúra cieľa sa zmenila, preklad bloku je neplatný alebo nie je k dispozícii
východiskový stav, Co-op Translator bezpečne použije existujúci postup
prekladu celého súboru.

Toto API ukladá stav prekladu dokumentov, nie prekladovú pamäť fráz alebo
segmentov naprieč dokumentmi. V súčasnosti sa vzťahuje na preklady projektov
Markdownu. Správanie pri práci s poznámkovými blokmi a obrázkami sa nemení. Odovzdaním `update=True`
sa aj naďalej vyžaduje úplné opätovné generovanie.

Ak sa nepodarí preložiť jeden alebo viac súborov, `run_translation` vyvolá výnimku
`PartialTranslationError` po dokončení pracovného postupu projektu namiesto toho, aby
oznámilo úspešné spustenie s chýbajúcim výstupom. Polia `translated`, `failed`,
a `errors` opisujú čiastočný výsledok. Integrácie by mali zachovať
predchádzajúci prijatý stav prekladu neúspešných súborov.

## Kontrola preloženého výstupu

`run_review` vykonáva deterministické kontroly prekladu bez poverení LLM alebo Vision.

!!! poznámka „Beta“
    `run_review` je beta verzia deterministického kontrolného API. Nevolá poskytovateľov modelov ani nezapisuje súbory, no kontroly a schémy problémov sa môžu meniť.

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

Po preklade iba súboru README použite pri kontrole rovnaký rozsah:

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` kontroluje iba `README.md` v každom nakonfigurovanom zdrojovom koreňovom adresári,
vrátane vlastných `groups` a výstupných adresárov. Ostatné dokumenty a vnorené súbory
README sa vylúčia. Ak chýba zdrojový súbor README, vyvolá sa `ValueError`; neúspešné
kontroly prekladu vyvolajú `RuntimeError`.

Kontrola iba súborov zmenených oproti základnej revízii a výpis vo formáte GitHubu:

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

## Príklady API na skopírovanie a vloženie

Preklad obsahu Markdownu bez zápisu súborov:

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

Preklad Markdownu chráni ohraničené, odsadené a vložené bloky kódu, adresy URL HTTP(S) ,
cieľové umiestnenia fragmentov GitHubu, cieľové umiestnenia odkazov a obrázkov Markdownu a atribúty HTML pred odoslaním textu modelu. Viditeľné texty odkazov
`href`/`src` a text HTML, ako aj okolitý text zostávajú preložiteľné. Názvy premenných
prostredia, príkazy shellu, cesty k súborom a programovacie identifikátory umiestnite
do úsekov kódu alebo prostredníctvom
zadajte výslovné pokyny na ich zachovanie `context` alebo
`context_file`.

Preklad a prepísanie odkazov Markdownu:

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

Preklad úložiska z Pythonu:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

Preklad viacerých koreňových adresárov:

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

Zachovanie výrazov zo slovníka:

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

## Verejné vstupné body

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

## API na preklad obsahu

API na preklad obsahu sú určené pre integrácie, ktoré už majú obsah v pamäti, napríklad rozšírenie editora, nástroj MCP, procesor poznámkových blokov alebo vlastný proces.

| Funkcia | Vstup | Výstup | Súborový vstupno-výstupný/výstup | Poznámky |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | Nie | Asynchrónne. Prekladá iba obsah Markdownu. Neprepisuje odkazy, nezapisuje metadáta ani nepridáva vyhlásenia o odmietnutí zodpovednosti. |
| `translate_notebook_content` | JSON poznámkového bloku `str` alebo `dict` | JSON poznámkového bloku `str` | Nie | Asynchrónne. Prekladá bunky Markdownu a zachováva bunky iných typov. Neprepisuje odkazy, nezapisuje metadáta ani nepridáva vyhlásenia o odmietnutí zodpovednosti. |
| `translate_image_content` | Cesta k obrázku | `PIL.Image.Image` | Číta iba zdrojový obrázok | Synchrónne. Extrahuje a prekladá text z obrázka a potom vráti vykreslený obrázok. Neukladá metadáta preloženého obrázka. |

`translate_markdown_content` a `translate_notebook_content` prijímajú voliteľný `source_path` prostredníctvom svojich možností. Cesta sa odovzdá prekladateľovi ako kontext; volajúci zodpovedajú za prípadné úpravy cesty špecifické pre projekt po preklade.

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

Rovnaké možnosti možno odovzdať aj ako slovníky:

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## Rozhrania API na preklad s asistenciou agenta

Rozhrania API s asistenciou agenta nevolajú nakonfigurovaného poskytovateľa LLM z Co-op Translator. Pripravujú bloky Markdownu alebo notebooku na preklad hostiteľským agentom a potom z preložených blokov znova zostavia výsledný obsah.

| Funkcia | Účel |
| --- | --- |
| `start_markdown_agent_translation` | Vráti samostatnú úlohu Markdownu s blokmi, výzvami a stavom potrebným na opätovné zostavenie. |
| `finish_markdown_agent_translation` | Znova zostaví Markdown z úlohy a blokov preložených hostiteľským agentom. |
| `start_notebook_agent_translation` | Vráti úlohu notebooku s blokmi buniek Markdownu určenými na preklad hostiteľským agentom. |
| `finish_notebook_agent_translation` | Znova zostaví JSON notebooku so zachovaním buniek s kódom, výstupov a metadát. |

Tento pracovný postup je určený najmä pre hostiteľov MCP. Ak potrebujete preklad produkčného úložiska, pri ktorom Co-op Translator spravuje volania poskytovateľa, použite `translate_markdown_content`, `translate_notebook_content`, alebo `run_translation`.

## Rozhrania API na prepisovanie ciest

Rozhrania API na prepisovanie ciest nevykonávajú preklad. Aktualizujú odkazy a cesty vo frontmatteri, keď volajúci poznajú zdrojovú cestu, cestu preloženého cieľa a rozloženie projektu.

| Funkcia | Rozsah | Poznámky |
| --- | --- | --- |
| `rewrite_markdown_paths` | Telo Markdownu a frontmatter | Prepíše odkazy v Markdowne a podporované polia ciest vo frontmatteri pre preložený cieľ. |
| `rewrite_notebook_paths` | Bunky Markdownu v JSON notebooku | Použije prepisovanie ciest v Markdowne na každú bunku Markdownu a ostatné bunky ponechá nezmenené. |

Argument `policy` môže byť slovníkom s týmito poľami:

| Pole | Povinné | Účel |
| --- | --- | --- |
| `language_code` | Áno | Kód cieľového jazyka, napríklad `"ko"` alebo `"pt-BR"`. |
| `root_dir` | Nie | Koreňový priečinok zdrojového projektu. Predvolene `"."`. |
| `translations_dir` | Nie | Výstupný priečinok pre preložený text. Predvolene `translations` v rámci `root_dir`. |
| `translated_images_dir` | Nie | Výstupný priečinok pre preložené obrázky. Predvolene `translated_images` v rámci `root_dir`. |
| `translation_types` | Nie | Povolené typy prekladu. Predvolene Markdown, notebooky a obrázky. |
| `lang_subdir` | Nie | Voliteľný podpriečinok v každom priečinku jazyka. |

## Parametre prekladu projektu

| Parameter | Typ | Predvolené | Účel |
| --- | --- | --- | --- |
| `language_codes` | `str` | Povinné | Kódy cieľových jazykov oddelené medzerami, napríklad `"ko ja fr"`, alebo `"all"`. Aliasové kódy sa normalizujú na kanonické hodnoty BCP 47. |
| `root_dir` | `str` | `"."` | Koreňový priečinok projektu pre jeden cieľ prekladu. Ignoruje sa, ak sú zadané `root_dirs` alebo `groups` . |
| `source` | `str \| Path \| None` | `None` | Alias pre `root_dir` pre jeden cieľ prekladu. |
| `update` | `bool` | `False` | Odstrániť a znova vytvoriť existujúce preklady pre vybrané jazyky. |
| `images` | `bool` | `False` | Zahrnúť preklad obrázkov pomocou [nakonfigurovaného poskytovateľa](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | Zahrnúť preklad Markdownu. |
| `notebook` | `bool` | `False` | Zahrnúť preklad notebookov Jupyter. |
| `debug` | `bool` | `False` | Povoliť protokolovanie ladenia. |
| `save_logs` | `bool` | `False` | Ukladať súbory denníka na úrovni DEBUG do koreňového priečinka `logs/` . |
| `yes` | `bool` | `True` | Automaticky potvrdiť výzvy na použitie v programoch a CI. |
| `add_disclaimer` | `bool` | `False` | Pridať upozornenia na strojový preklad do preložených súborov Markdownu a notebookov. |
| `translations_dir` | `str \| None` | `None` | Vlastný výstupný priečinok pre preložený text. Relatívne cesty sa vyhodnocujú vzhľadom na každý koreňový priečinok. |
| `output` | `str \| Path \| None` | `None` | Alias pre `translations_dir`. |
| `image_dir` | `str \| None` | `None` | Vlastný výstupný priečinok pre preložené obrázky. Relatívne cesty sa vyhodnocujú vzhľadom na každý koreňový priečinok. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Viacero koreňových priečinkov so spoločnými nastaveniami výstupu. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Explicitné `(root_dir, translations_dir)` dvojice. Majú prednosť pred `root_dirs`. |
| `repo_url` | `str \| None` | `None` | URL úložiska používaná pri vykresľovaní pokynov k jazykovej tabuľke README. |
| `glossaries` | `Iterable[str] \| None` | `None` | Pojmy zo slovníka, ktoré sa majú počas prekladu zachovať. Duplicitné a prázdne položky sa normalizujú. |
| `dry_run` | `bool` | `False` | Odhadne objem prekladu a zobrazí ukážku správania pri migrácii bez zapisovania súborov. |
| `concurrency` | `int` | `1` | Maximálny počet súčasne spracúvaných textových súborov/prekladov jazykov v každej fáze. Musí to byť kladné celé číslo; nemení súbežnosť obrázkov. |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | Voliteľné názvy nasadení Azure a rozpočet pre obnovu blokov Markdownu platný pre celý beh. |
| `include` | `Iterable[str] \| None` | `None` | Zahrnúť zdrojové cesty, ktoré zodpovedajú niektorému z poskytnutých globov. |
| `exclude` | `Iterable[str] \| None` | `None` | Vylúčiť zdrojové cesty, ktoré zodpovedajú niektorému z poskytnutých globov. Vyriešený výstupný strom sa vždy vylúči, ak je vnorený do zdrojového stromu. |
| `context` | `str \| None` | `None` | Terminologické a štylistické pokyny použité po uplatnení povinných syntaktických pravidiel. |
| `context_file` | `str \| Path \| None` | `None` | Súbor UTF-8 obsahujúci kontext prekladu. Ak je nastavené aj `context` , obsah súboru sa k nemu pripojí. |
| `progress_callback` | `Callable \| None` | `None` | Prijíma objekty `co-op.translation.event.v1` . |
| `json_events_path` | `str \| Path \| None` | `None` | Zapisuje udalosti priebehu vo formáte NDJSON. Počas skúšobného behu je vypnuté. |
| `plan_json_path` | `str \| Path \| None` | `None` | Zapisuje plán `co-op.translation.plan.v1` , a to aj počas skúšobného behu. |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | Voliteľný adaptér na ukladanie prijatých základných verzií a kandidátov pre priebežné aktualizácie Markdownu. Ak sa vynechá, zachová sa existujúce správanie spracovania celého súboru. |

## Parametre kontroly

`run_review` zámerne čo najviac kopíruje signatúru `run_translation` všade, kde je to možné, aby automatizácia mohla prepínať medzi pracovnými postupmi prekladu a kontroly s minimálnym vetvením.

| Parameter | Typ | Predvolené | Účel |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | Priečinky cieľových jazykov, ktoré sa majú skontrolovať. Akceptujú sa reťazce oddelené medzerami aj iterovateľné objekty. `"all"` skontroluje všetky nájdené jazyky prekladu. |
| `root_dir` | `str` | `"."` | Koreňový priečinok projektu pre jeden cieľ kontroly. Ignoruje sa, ak sú zadané `root_dirs` alebo `groups` . |
| `markdown` | `bool` | `False` | Zahrnúť zdrojové súbory Markdown a MDX. |
| `notebook` | `bool` | `False` | Zahrnúť zdrojové súbory notebookov Jupyter. |
| `images` | `bool` | `False` | Vyhradené na zachovanie zhody s možnosťami prekladu. Odkazy na obrázky sa kontrolujú v súboroch Markdownu. |
| `translations_dir` | `str \| None` | `None` | Vlastný výstupný priečinok pre preložený text. Relatívne cesty sa vyhodnocujú vzhľadom na každý koreňový priečinok. |
| `include` | `Iterable[str] \| None` | `None` | Zahrnúť zdrojové cesty, ktoré zodpovedajú niektorému z poskytnutých globov. |
| `exclude` | `Iterable[str] \| None` | `None` | Vylúčiť zdrojové cesty, ktoré zodpovedajú niektorému z poskytnutých globov. Vnorený výstupný strom sa vylúči automaticky. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Viacero koreňových priečinkov so spoločnými nastaveniami výstupu. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Explicitné `(root_dir, translations_dir)` dvojice. Majú prednosť pred `root_dirs`. |
| `changed_from` | `str \| None` | `None` | Referencia Git, ktorá obmedzí kontrolu na zmenené zdrojové súbory. |
| `readme_only` | `bool` | `False` | Kontrolovať iba `README.md` v každom zdrojovom koreňovom priečinku. Ak zdrojový súbor README chýba, vyvolá sa chyba `ValueError`. |
| `output_format` | `str` | `"text"` | Formát výstupu kontroly. Podporované hodnoty sú `"text"`, `"github"`a `"json"`. |
| `fail_on_warnings` | `bool` | `False` | Považovať upozornenia za zlyhania popri chybách. |
| `debug` | `bool` | `False` | Povoliť protokolovanie ladenia. |
| `save_logs` | `bool` | `False` | Ukladať súbory denníka na úrovni DEBUG do koreňového priečinka `logs/` . |

Ak nie je nastavená žiadna z možností `markdown`, `notebook`, ani `images` , rozhranie API skontroluje Markdown, notebooky a odkazy na obrázky, ak je to relevantné. Kontrola nevolá poskytovateľa LLM a nevyžaduje kľúče API.

Výstup kontroly vo formáte JSON používa `co-op.translation.verification.v1`. Uvádza
vyriešené zdrojové súbory a jazyky, počty stavov a problémov, logické hodnoty pre aktuálnosť
zdroja, štruktúru Markdownu, zdanlivú úplnosť, chránené
literály a odkazy, po ktorých nasledujú štruktúrované záznamy problémov. Detekcia chýbajúcich blokov,
duplicitných blokov a podozrivo nepreloženého textu používa deterministické
heuristiky. Tieto kontroly označujú pravdepodobné poškodenia alebo vynechania; nemerajú
jazykovú správnosť ani štylistickú kvalitu.

## Požiadavky na konfiguráciu

Rozhrania API na preklad využívajúce poskytovateľa vyžadujú pred prekladom konfiguráciu poskytovateľa:

- Preklad Markdownu a notebookov vyžaduje poskytovateľa LLM. Nakonfigurujte Azure OpenAI, OpenAI alebo Anthropic.
- Preklad obrázkov používa [nakonfigurovaného poskytovateľa obrázkov](configuration.md#azure-ai-vision).
- `run_translation` pred začiatkom prekladu projektu vykoná základné kontroly pripojenia.
- Rozhrania API s asistenciou agenta `start_*_agent_translation` a `finish_*_agent_translation` nevolajú poskytovateľov LLM služby Co-op Translator. Hostiteľská aplikácia alebo agent MCP prekladá pripravené bloky.
- `rewrite_markdown_paths`, `rewrite_notebook_paths`, a `run_review` sú deterministické a nevyžadujú prihlasovacie údaje poskytovateľa.

Povinné premenné Azure OpenAI:

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Povinné premenné OpenAI:

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

Povinné premenné Anthropic:

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` a `ANTHROPIC_MAX_TOKENS` sú voliteľné. Od verzie Co-op Translator 0.22.0 je Microsoft Agent Framework predvoleným klientom modelu pre všetkých poskytovateľov. Semantic Kernel možno naďalej dočasne vybrať pomocou `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`, no tým sa zobrazí upozornenie o zastaraní; plán postupného odstránenia nájdete v časti [konfigurácia](configuration.md#model-client-backend) .

Obrázky predvolene používajú [GPT-6.1 Terra v Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Ak chcete namiesto toho použiť samostatné OCR, nakonfigurujte Document Intelligence Read takto.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` je deterministický a nevyžaduje konfiguráciu LLM ani Azure AI Vision.

## Poznámky k správaniu

- API na preklad obsahu oddeľujú preklad od úpravy ciest v projekte. Zavolajte `rewrite_markdown_paths` alebo `rewrite_notebook_paths` výslovne, keď je potrebné upraviť odkazy relatívne k projektu v preloženom obsahu tak, aby zodpovedali cieľovému umiestneniu.
- API na orchestráciu projektov pridávajú k prekladu obsahu správanie na úrovni projektu vrátane vyhľadávania súborov, zápisu, úpravy ciest, metadát, čistenia a voliteľných upozornení.
- `run_translation` vypisuje priebeh a súhrny odhadov prostredníctvom toho istého nástroja na hlásenia založeného na Rich, ktorý používa CLI. V neinteraktívnom výstupe sa použije obyčajný text.
- `dry_run=True` vypočítava odhady pomocou virtuálnych aktualizácií README, ale nezapisuje README ani súbory s prekladmi.
- `groups` sa spracúvajú postupne. Pred začatím práce sa vypíše súhrnný odhad.
- Ak je vybraný preklad obrázkov, chýbajúca konfigurácia Vision vyvolá chybu ešte pred začatím prekladu.
- Existujúce priečinky jazykov založené na aliasoch sa rozpoznajú a počas behu sa môžu migrovať na kanonické názvy priečinkov jazykov.
- `run_review` zlyhá pri chýbajúcich preložených súboroch, chýbajúcich alebo zastaraných metadátach prekladu, nesprávne naformátovaných hlavičkách frontmatteru/blokoch kódu a neplatnom JSON-e preložených notebookov.
- `run_review` štandardne hlási chýbajúce lokálne ciele odkazov na Markdown a obrázky ako upozornenia.

## Interná cesta volaní

API deleguje na rovnakú základnú implementáciu, akú používa CLI:

Preklad:

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`, alebo `translate_image_content` na preklad v pamäti.
2. `co_op_translator.api.translation.rewrite_markdown_paths` alebo `rewrite_notebook_paths` na následné spracovanie explicitných ciest.
3. `co_op_translator.api.translation.run_translation` na úplnú orchestráciu projektu.
4. `co_op_translator.config.Config`, `LLMConfig`, a `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. Špecializované mixiny na preklad projektov pre Markdown, notebooky a obrázky.
8. Prekladače Markdownu, notebookov, textu a obrázkov v `co_op_translator.core`.

Kontrola:

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. Deterministické kontroly v `co_op_translator.review.checks`

Nasledujúce triedy sú užitočné pre správcov, ale nie sú exportované ako stabilné API na úrovni balíka.

| Trieda | Modul | Zodpovednosť |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | Koordinuje preklad na úrovni projektu, správu adresárov, normalizáciu metadát pre jednotlivé jazyky a delegovanie na prekladače Markdownu, notebookov a obrázkov. |
| `TranslationManager` | `co_op_translator.core.project.translation` | Vykonáva asynchrónne spracovanie súborov vrátane Markdownu, notebookov, obrázkov, zisťovania zastaraných súborov a aktualizácie metadát prekladu. |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | Orchestruje čítanie súborov Markdown, preklad obsahu, úpravu ciest, metadáta, upozornenia a zápis. |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | Orchestruje čítanie súborov notebookov, preklad buniek Markdown, úpravu ciest, metadáta, upozornenia a zápis. |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | Orchestruje vyhľadávanie zdrojových obrázkov, preklad obrázkov, výstupné cesty, metadáta a zápis. |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | Vyhľadáva dvojice preložených súborov Markdown, hodnotí kvalitu prekladu a načítava metadáta spoľahlivosti na opravu prekladov s nízkou spoľahlivosťou. |
| `ReviewRunner` | `co_op_translator.review.runner` | Koordinuje deterministické kontroly v rámci kontroly zdrojových súborov, cieľových jazykov a nakonfigurovaných koreňových adresárov prekladov. |
| `ReviewTarget` | `co_op_translator.review.targets` | Opisuje koreňový adresár zdrojových súborov a výstupný adresár prekladov kontrolovaný pre tento koreňový adresár. |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | Zisťuje staršie priečinky jazykov s aliasmi a pripravuje plány migrácie na kanonické priečinky BCP 47. |
| `Config` | `co_op_translator.config.base_config` | Načítava `.env` súbory a kontroluje, či sú nakonfigurovaní požadovaní poskytovatelia LLM a voliteľní poskytovatelia Vision. |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | Automaticky zisťuje Azure OpenAI, OpenAI alebo Anthropic, overuje povinné premenné prostredia a vykonáva kontroly pripojenia k poskytovateľovi. |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | Zisťuje vybraného poskytovateľa obrázkov a vykonáva kontroly pripojenia na účely prekladu obrázkov. |