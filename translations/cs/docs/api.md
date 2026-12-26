# Python API

Stabilní veřejné Python API je exportováno z `co_op_translator.api`. Většina integrací používá jeden z těchto postupů:

| Scénář | Kdy toto použít | Hlavní API |
| --- | --- | --- |
| Překlad jednotlivých souborů nebo dokumentů | Vaše aplikace načte zdrojový obsah, zavolá Co-op Translator kvůli překladu a rozhodne, kam uložit výsledek. | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Příprava obsahu pro překlad hostitelským agentem | Váš hostitel MCP nebo model aplikace přeloží části, zatímco Co-op Translator zajistí jejich rozdělení a opětovné sestavení. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Překlad celého repozitáře | Chcete, aby se Python API chovalo jako CLI a zajišťovalo vyhledání, výstupní cesty, metadata, čištění a zápisy. | `run_translation` |

Většina nízkoúrovňových modulů v `core`, `config`, `review`a `utils` jsou implementační detaily používané těmito vstupními body API.

Klienti MCP používají stejné veřejné API prostřednictvím [Server MCP](mcp.md). Tuto stránku použijte při přímém volání z Pythonu a průvodce MCP při zpřístupňování Co-op Translatoru agentovi nebo editoru. Pokud se rozhodujete mezi CLI, Python API a MCP, začněte stránkou [Výběr pracovního postupu](workflows.md).

## První použití API

Začněte zde, pokud voláte Co-op Translator z kódu v Pythonu:

1. Nakonfigurujte poskytovatele LLM podle pokynů v části [Konfigurace](configuration.md), pokud pouze nepřipravujete části Markdownu nebo notebooku pro překlad hostitelským agentem.
2. Rozhodněte, zda vaše aplikace zajišťuje souborové I/O.
3. Použijte API pro práci s obsahem, pokud vaše aplikace čte a zapisuje jednotlivé soubory.
4. Použijte `run_translation` pokud má Co-op Translator zpracovat repozitář jako CLI.
5. Použijte `run_review` po překladu, pokud potřebujete v automatizaci deterministické kontroly.

| Cíl | API, kterým začít |
| --- | --- |
| Přeložit jeden řetězec nebo soubor Markdownu | `translate_markdown_content` |
| Přeložit obsah jednoho notebooku | `translate_notebook_content` |
| Přeložit jeden obrázek | `translate_image_content` |
| Nechat hostitelského agenta přeložit části Markdownu nebo notebooku | `start_markdown_agent_translation` nebo `start_notebook_agent_translation` |
| Přepsat odkazy v překladu po výběru výstupní cesty | `rewrite_markdown_paths` nebo `rewrite_notebook_paths` |
| Přeložit celý repozitář | `run_translation` |
| Zkontrolovat přeložený výstup | `run_review` |

## Scénář 1: Překlad jednotlivých souborů nebo dokumentů

Tento postup použijte, pokud už máte soubor, obsah editoru, data notebooku, požadavek MCP nebo vstup z vlastního kanálu. Váš kód zajišťuje souborové I/O:

1. Načtěte zdrojový obsah.
2. Zavolejte API pro překlad obsahu.
3. Volitelně zavolejte API pro přepis cest, pokud se má přeložený obsah uložit do složky s překlady projektu.
4. Uložte nebo vraťte výsledek z aplikace.

API pro překlad obsahu nevyhledávají soubory v projektu, nezapisují metadata, nepřidávají upozornění na konci ani automaticky nepřepisují odkazy.

### Soubor Markdown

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

Pokud přeložený Markdown nebude umístěn do struktury projektu Co-op Translatoru, vynechte `rewrite_markdown_paths` a přeložený řetězec rovnou uložte.

### Soubor notebooku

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

`translate_notebook_content` překládá buňky Markdownu a zachovává buňky jiných typů. Přepis cest se použije pouze u buněk Markdownu.

### Soubor obrázku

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

`translate_image_content` načte zdrojový obrázek a vrátí vykreslený `PIL.Image.Image`. Metadata přeloženého obrázku nezapisuje.

## Scénář 2: Překlad celého repozitáře

Tento postup použijte, pokud chcete, aby se Python API chovalo jako `translate` CLI. `run_translation` vyhledá podporované soubory, přeloží vybrané typy obsahu, přepíše cesty, zapíše výstupní soubory, aktualizuje metadata a provede úlohy údržby překladu, například čištění.

`run_translation` je doporučeným vstupním bodem pro orchestraci projektu. `translate_project` je exportováno jako alias kvůli zpětné kompatibilitě se stejným chováním.

Přeložte soubory Markdownu v aktuálním repozitáři do korejštiny a japonštiny:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

Přeložte pouze notebooky z konkrétního kořene projektu:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

Zobrazte odhad objemu překladu bez zápisu souborů:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

Pro běh agenta nastavte explicitní zdroj, výstup, vyhledávání a kontext:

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

`source` a `output` jsou aliasy pro `root_dir` a `translations_dir`.
Sdílený nástroj pro řešení cest automaticky vyloučí výstupní složku vnořenou
do zdrojové složky. Kontextový řetězec nebo soubor s kontextem v kódování UTF-8 se vloží za
povinná pravidla zachování syntaxe a před zdrojový obsah.

Překládejte textové soubory souběžně v rámci každé fáze překladu:

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` musí být kladné celé číslo; výchozí hodnota je `1`. Omezuje počet aktivních
souborových/jazykových úloh, včetně zastaralých překladů a jazyků pouze pro README.
Obrázky si zachovávají dosavadní souběžnost a kořeny i skupiny se stále
zpracovávají postupně. Zvolte limit odpovídající kvótám vašeho poskytovatele; nejde o
omezovač počtu požadavků za minutu. Výsledky zůstávají přiřazeny ke vstupní
souborové/jazykové dvojici, i když se úlohy dokončí v jiném pořadí.

Zaznamenávejte strukturované události průběhu pro integraci:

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

Události používají verzované schéma `co-op.translation.event.v1`. Integrace by měly
záviset na stabilních polích, jako jsou `type` a `stage_key`, nikoli na textu pro uživatele
v konzoli ani na `stage_label`. Každá událost obsahuje `schema`, `type`,
`run_id`a `timestamp`; pole specifická pro daný typ zahrnují soubor a jazyk,
blok opakování a pokus, průběh fáze, odhady a konečný počet přeložených a
neúspěšných položek. Události neobsahují přihlašovací údaje poskytovatele, výzvy ani
obsah přeložených dokumentů.

Když je nastaveno `plan_json_path` , plán používá
`co-op.translation.plan.v1`. Zaznamenává vyřešené cesty, vzory zahrnutí a vyloučení
, jazyky, nové/zastaralé/aktuální dvojice soubor–jazyk, odhady a
zda je vyžadován přístup k poskytovateli. Plán pro více kořenových složek obsahuje `plans`
pole záznamů pro jednotlivé kořeny.

Přeložte několik kořenových složek obsahu jedním voláním:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

Zapisujte překlady do explicitně určených výstupních skupin:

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

Pokud má každý jazyk obsahovat vnořenou podsložku, použijte zástupný symbol pro jednotlivé jazyky:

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

Pokud není nastaveno žádné z `markdown`, `notebook`, ani `images` , API přeloží všechny podporované typy: Markdown, notebooky a obrázky.

<a id="configure-markdown-recovery-models"></a>

**Konfigurace záložních modelů Markdownu**

Názvy nasazení z prvního nakonfigurovaného prostředku Azure OpenAI použijte k výběru
primárního a záložního modelu pro běh překladu v Pythonu.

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

Pokud výstup primárního nasazení dvakrát neprojde kontrolami dané části, Co-op
Translator pro tuto část jednou použije záložní nasazení. Pokud překladač
ověřil začátek části, odešle pouze chybějící část. Rozpočet se
vztahuje na všechny soubory a skupiny v tomto běhu. Pokud je požadováno více jazyků,
rozpočet se rozdělí rovnoměrně a případná volání navíc se přidělí v pořadí
požadavků. Pokud počet jazyků překročí rozpočet, každý jazyk může využít jedno volání, dokud
má běh ještě k dispozici rozpočet.

Pokud selže ověření umístění odkazů nebo kódu, při opakování se přeloží upravitelné
textové fragmenty, znovu se sestaví v původním Markdownu a výsledek se ověří.
Při explicitním směrování modelů Markdownu ověření zachovává původní
pořadí chráněných značek odkazů a kódu na každém řádku a odmítá nový
kód Markdownu vložený mimo tyto značky.

### Zachování schválených lidských úprav pomocí poskytovatele stavu překladu

Ve výchozím nastavení pokračuje Co-op Translator na úrovni souborů. Dokončené soubory se shodnými
kontrolními součty zdroje se přeskočí a neúspěšné soubory se zkusí přeložit při dalším
běhu. Pokud je zdroj Markdownu zastaralý, celý přeložený soubor se vytvoří znovu.
Uložený stav pro pokračování na úrovni bloků momentálně není k dispozici. Hostované
integrace mohou volitelně předat `TranslationStateProvider` k zachování lidských
úprav ve zdrojových blocích, které se nezměnily.

Poskytovatel dodává poslední schválenou dvojici zdroj–/cíl a zaznamenává každého nového
kandidáta. Za schválení odpovídá integrace – například
po sloučení žádosti o změnu překladu:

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

U souborů Markdown s platným schváleným výchozím stavem Co-op Translator zarovná
bloky Markdownu nejvyšší úrovně. Nezměněné zdrojové bloky znovu použijí aktuální přeložené
bloky včetně lidských úprav; změněné nebo přidané zdrojové bloky se odešlou
k překladu; odstraněné zdrojové bloky se smažou. Pokud je zarovnání nejednoznačné,
struktura cíle se změnila, překlad bloku není platný nebo není k dispozici výchozí stav,
Co-op Translator bezpečně přejde zpět k dosavadnímu postupu překladu
celého souboru.

Toto API ukládá stav překladu dokumentů, nikoli překladovou paměť napříč dokumenty pro fráze nebo
segmenty. Aktuálně se používá pro projektový překlad Markdownu.
Chování notebooků a obrázků se nemění. Předáním `update=True`
se stále požaduje úplné vygenerování.

Pokud se nepodaří přeložit jeden či více souborů, `run_translation` vyvolá po dokončení pracovního postupu projektu výjimku
`PartialTranslationError` místo toho, aby
ohlásilo úspěšný běh s chybějícím výstupem. Pole `translated`, `failed`,
a `errors` popisují částečný výsledek. Integrace by měly zachovat
předchozí schválený stav překladu u neúspěšných souborů.

## Kontrola přeloženého výstupu

`run_review` spouští deterministické kontroly překladu bez přihlašovacích údajů LLM nebo Vision.

!!! poznámka „Beta“
    `run_review` je beta API pro deterministickou kontrolu. Nevolá poskytovatele modelů ani nezapisuje soubory, ale kontroly a schémata problémů se mohou měnit.

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

Po překladu pouze README použijte pro kontrolu stejný rozsah:

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` kontroluje pouze `README.md` v rámci každého nakonfigurovaného zdrojového kořene,
včetně vlastních `groups` a výstupních složek. Ostatní dokumenty a vnořené soubory
README jsou vyloučeny. Pokud chybí zdrojový soubor README, vyvolá se `ValueError`; neúspěšné
kontroly překladu vyvolají `RuntimeError`.

Zkontrolujte pouze soubory změněné oproti základní revizi a vypište výstup ve formátu GitHub-flavored:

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

## Příklady API ke kopírování

Přeložte obsah Markdownu bez zápisu souborů:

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

Překlad Markdownu chrání bloky kódu s ohraničením, odsazené bloky i vložený kód, adresy HTTP(S) ,
cíle fragmentů GitHubu, cíle odkazů a obrázků v Markdownu a atributy HTML před odesláním textu modelu. Viditelné popisky odkazů, text HTML a okolní
`href`/`src` text zůstávají přeložitelné. Názvy proměnných prostředí, příkazy shellu, cesty k souborům a programovací identifikátory
uvádějte v blocích kódu nebo poskytněte výslovné pokyny k jejich zachování pomocí
nebo
Přeložte a přepište odkazy v Markdownu: `context` Přeložte repozitář z Pythonu:
`context_file`.

Přeložte několik kořenových složek:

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

Zachovejte termíny ze slovníčku:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

Veřejné vstupní body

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

Obsahová API pro překlad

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

## API pro překlad obsahu jsou určena integracím, které už mají obsah načtený do paměti, například rozšíření editoru, nástroji MCP, zpracovateli notebooků nebo vlastnímu kanálu.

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

::: co_op_translatorFunkcetranslate_markdown_content

::: co_op_translatorVstuptranslate_notebook_content

::: co_op_translatorVýstuptranslate_image_content

::: co_op_translatorVstupně-výstupní operace se souborystart_markdown_agent_translation

::: co_op_translatorPoznámkyfinish_markdown_agent_translation

::: co_op_translatorMarkdownstart_notebook_agent_translation

::: co_op_translatorMarkdownfinish_notebook_agent_translation

::: co_op_translatorNerewrite_markdown_paths

::: co_op_translatorAsynchronní. Překládá pouze obsah Markdownu. Nepřepisuje odkazy, nezapisuje metadata ani nepřidává upozornění na konci.rewrite_notebook_paths

::: co_op_translatorJSON notebooku

::: co_op_translatornebo

::: co_op_translatorJSON notebooku

::: co_op_translatorNe

::: co_op_translatorAsynchronní. Překládá buňky Markdownu a zachovává buňky jiných typů. Nepřepisuje odkazy, nezapisuje metadata ani nepřidává upozornění na konci.

::: co_op_translator.api.translate_markdown_content

::: co_op_translator.api.translate_notebook_contentrun_translation

::: co_op_translator.api.translate_image_contenttranslate_project

::: co_op_translator.api.start_markdown_agent_translationrun_review

## .api.finish_markdown_agent_translation

.api.start_notebook_agent_translation

| .api.finish_notebook_agent_translation | .api.rewrite_markdown_paths | .api.rewrite_notebook_paths | .api.MarkdownTranslationOptions/.api.NotebookTranslationOptions | .api.ImageTranslationOptions |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | .api.TranslationBaseline `str` | .api.TranslationStateProvider `str` | .api.TranslationUpdate | .api.run_translation |
| `translate_notebook_content` | .api.translate_project `str` .api.run_review `dict` | API pro překlad obsahu `str` | API pro překlad obsahu jsou určena integracím, které už mají obsah načtený do paměti, například rozšíření editoru, nástroji MCP, zpracovateli notebooků nebo vlastnímu kanálu. | Funkce |
| `translate_image_content` | Cesta k obrázku | `PIL.Image.Image` | Čte pouze zdrojový obrázek | Synchronní. Extrahuje a překládá text z obrázku a poté vrátí vykreslený obrázek. Metadata přeloženého obrázku neukládá. |

`translate_markdown_content` a `translate_notebook_content` přijímají volitelný parametr `source_path` prostřednictvím svých možností. Cesta se předává překladateli jako kontext; za případné přepsání cesty specifické pro daný projekt po překladu odpovídají volající.

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

Stejné možnosti lze předat také jako slovníky:

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## Rozhraní API pro překlad s asistencí agenta

Rozhraní API s asistencí agenta nevolají nakonfigurovaného poskytovatele LLM z Co-op Translator. Připraví části Markdownu nebo poznámkového bloku k překladu hostitelským agentem a poté z přeložených částí znovu sestaví výsledný obsah.

| Funkce | Účel |
| --- | --- |
| `start_markdown_agent_translation` | Vrátí samostatnou úlohu Markdownu s částmi, výzvami a stavem potřebným k opětovnému sestavení. |
| `finish_markdown_agent_translation` | Znovu sestaví Markdown z úlohy a částí přeložených hostitelským agentem. |
| `start_notebook_agent_translation` | Vrátí úlohu poznámkového bloku s částmi buněk Markdownu k překladu hostitelským agentem. |
| `finish_notebook_agent_translation` | Znovu sestaví JSON poznámkového bloku a zachová buňky kódu, výstupy i metadata. |

Tento pracovní postup je určen především hostitelům MCP. Pokud potřebujete překládat produkční repozitář a chcete, aby volání poskytovatele spravoval Co-op Translator, použijte `translate_markdown_content`, `translate_notebook_content`, případně `run_translation`.

## Rozhraní API pro přepisování cest

Rozhraní API pro přepisování cest neprovádějí žádný překlad. Aktualizují cesty v odkazech a frontmatteru poté, co volající zjistí zdrojovou cestu, cestu k přeloženému cíli a strukturu projektu.

| Funkce | Rozsah | Poznámky |
| --- | --- | --- |
| `rewrite_markdown_paths` | Tělo Markdownu a frontmatter | Přepisuje odkazy Markdownu a podporovaná pole cest ve frontmatteru pro přeložený cíl. |
| `rewrite_notebook_paths` | Buňky Markdownu v JSON poznámkového bloku | Použije přepisování cest Markdownu na každou buňku Markdownu a buňky, které nejsou v Markdownu, ponechá beze změny. |

Argument `policy` může být slovník s těmito poli:

| Pole | Povinné | Účel |
| --- | --- | --- |
| `language_code` | Ano | Kód cílového jazyka, například `"ko"` nebo `"pt-BR"`. |
| `root_dir` | Ne | Kořenový adresář zdrojového projektu. Výchozí hodnota je `"."`. |
| `translations_dir` | Ne | Výstupní adresář pro překlady textu. Výchozí hodnota je `translations` v `root_dir`. |
| `translated_images_dir` | Ne | Výstupní adresář pro přeložené obrázky. Výchozí hodnota je `translated_images` v `root_dir`. |
| `translation_types` | Ne | Povolené typy překladů. Výchozí nastavení zahrnuje Markdown, poznámkové bloky a obrázky. |
| `lang_subdir` | Ne | Volitelný podadresář v každé složce jazyka. |

## Parametry překladu projektu

| Parametr | Typ | Výchozí hodnota | Účel |
| --- | --- | --- | --- |
| `language_codes` | `str` | Povinné | Kódy cílových jazyků oddělené mezerami, například `"ko ja fr"`, nebo `"all"`Kódy aliasů se normalizují na kanonické hodnoty BCP 47. |
| `root_dir` | `str` | `"."` | Kořenový adresář projektu pro jeden cíl překladu. Ignoruje se, pokud jsou zadány `root_dirs` nebo `groups` . |
| `source` | `str \| Path \| None` | `None` | Alias pro `root_dir` pro jeden cíl překladu. |
| `update` | `bool` | `False` | Odstraní a znovu vytvoří existující překlady pro vybrané jazyky. |
| `images` | `bool` | `False` | Zahrnout překlad obrázků pomocí [nakonfigurovaného poskytovatele](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | Zahrnout překlad Markdownu. |
| `notebook` | `bool` | `False` | Zahrnout překlad poznámkových bloků Jupyter. |
| `debug` | `bool` | `False` | Povolit protokolování ladicích informací. |
| `save_logs` | `bool` | `False` | Ukládat soubory protokolu na úrovni DEBUG do kořenového `logs/` adresáře. |
| `yes` | `bool` | `True` | Automaticky potvrzovat výzvy při programovém použití a v CI. |
| `add_disclaimer` | `bool` | `False` | Přidávat do přeložených souborů Markdownu a poznámkových bloků upozornění na strojový překlad. |
| `translations_dir` | `str \| None` | `None` | Vlastní výstupní adresář pro překlady textu. Relativní cesty se vyhodnocují vzhledem ke každému kořenovému adresáři. |
| `output` | `str \| Path \| None` | `None` | Alias pro `translations_dir`. |
| `image_dir` | `str \| None` | `None` | Vlastní výstupní adresář pro přeložené obrázky. Relativní cesty se vyhodnocují vzhledem ke každému kořenovému adresáři. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Více kořenových adresářů se stejným nastavením výstupu. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Explicitní `(root_dir, translations_dir)` dvojice. Mají přednost před `root_dirs`. |
| `repo_url` | `str \| None` | `None` | URL repozitáře používaná při vykreslování pokynů k jazykové tabulce README. |
| `glossaries` | `Iterable[str] \| None` | `None` | Termíny glosáře, které se mají při překladu zachovat. Duplicitní a prázdné termíny se normalizují. |
| `dry_run` | `bool` | `False` | Odhadne objem překladu a zobrazí náhled chování migrace, aniž by zapisovalo soubory. |
| `concurrency` | `int` | `1` | Maximální počet současně překládaných textových souborů/v jednotlivých jazycích v každé fázi. Musí jít o kladné celé číslo; nemění souběžnost překladu obrázků. |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | Volitelné názvy nasazení Azure a rozpočet platný pro celý běh pro obnovu částí Markdownu. |
| `include` | `Iterable[str] \| None` | `None` | Zahrnout zdrojové cesty odpovídající kterémukoli zadanému glob vzoru. |
| `exclude` | `Iterable[str] \| None` | `None` | Vyloučit zdrojové cesty odpovídající kterémukoli zadanému glob vzoru. Vyřešený výstupní strom je vždy vyloučen, pokud je vnořený ve zdrojovém stromu. |
| `context` | `str \| None` | `None` | Pokyny k terminologii a stylu použité po povinných pravidlech syntaxe. |
| `context_file` | `str \| Path \| None` | `None` | Soubor UTF-8 obsahující kontext překladu. Pokud je nastaveno také `context` , obsah souboru se připojí za něj. |
| `progress_callback` | `Callable \| None` | `None` | Přijímá objekty `co-op.translation.event.v1` . |
| `json_events_path` | `str \| Path \| None` | `None` | Zapisuje události průběhu ve formátu NDJSON. Při zkušebním běhu je tato funkce vypnutá. |
| `plan_json_path` | `str \| Path \| None` | `None` | Zapisuje plán `co-op.translation.plan.v1` i během zkušebního běhu. |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | Volitelný adaptér pro ukládání přijaté výchozí verze a kandidáta pro přírůstkové aktualizace Markdownu. Pokud jej vynecháte, zachová se stávající chování práce s celými soubory. |

## Parametry kontroly

`run_review` záměrně co nejvíce odpovídá signatuře `run_translation` aby automatizace mohla přepínat mezi pracovními postupy překladu a kontroly s minimálním větvením.

| Parametr | Typ | Výchozí hodnota | Účel |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | Složky cílových jazyků ke kontrole. Přijímá řetězce oddělené mezerami i iterovatelné objekty. `"all"` zkontroluje všechny nalezené jazyky překladu. |
| `root_dir` | `str` | `"."` | Kořenový adresář projektu pro jeden cíl kontroly. Ignoruje se, pokud jsou zadány `root_dirs` nebo `groups` . |
| `markdown` | `bool` | `False` | Zahrnout zdrojové soubory Markdown a MDX. |
| `notebook` | `bool` | `False` | Zahrnout zdrojové soubory poznámkových bloků Jupyter. |
| `images` | `bool` | `False` | Vyhrazeno pro shodu s možnostmi překladu. Odkazy na obrázky se kontrolují v Markdownu. |
| `translations_dir` | `str \| None` | `None` | Vlastní výstupní adresář pro překlady textu. Relativní cesty se vyhodnocují vzhledem ke každému kořenovému adresáři. |
| `include` | `Iterable[str] \| None` | `None` | Zahrnout zdrojové cesty odpovídající kterémukoli zadanému glob vzoru. |
| `exclude` | `Iterable[str] \| None` | `None` | Vyloučit zdrojové cesty odpovídající kterémukoli zadanému glob vzoru. Vnořený výstupní strom se vyloučí automaticky. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Více kořenových adresářů se stejným nastavením výstupu. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Explicitní `(root_dir, translations_dir)` dvojice. Mají přednost před `root_dirs`. |
| `changed_from` | `str \| None` | `None` | Odkaz Git použitý k omezení kontroly na změněné zdrojové soubory. |
| `readme_only` | `bool` | `False` | Kontrolovat pouze `README.md` v každém zdrojovém kořenovém adresáři. Pokud zdrojový README chybí, vyvolá se `ValueError`. |
| `output_format` | `str` | `"text"` | Formát výstupu kontroly. Podporované hodnoty jsou `"text"`, `"github"`, a `"json"`. |
| `fail_on_warnings` | `bool` | `False` | Považovat upozornění za selhání stejně jako chyby. |
| `debug` | `bool` | `False` | Povolit protokolování ladicích informací. |
| `save_logs` | `bool` | `False` | Ukládat soubory protokolu na úrovni DEBUG do kořenového `logs/` adresáře. |

Pokud není nastaveno žádné z `markdown`, `notebook`, ani `images` , API zkontroluje Markdown, poznámkové bloky a odkazy na obrázky, pokud jsou relevantní. Kontrola nevolá poskytovatele LLM a nevyžaduje klíče API.

Výstup kontroly ve formátu JSON používá `co-op.translation.verification.v1`. Uvádí
vyřešené zdrojové soubory a jazyky, počty stavů a problémů a logické hodnoty označující
aktuálnost zdroje, strukturu Markdownu, zdánlivou úplnost, chráněné
literály a odkazy, a dále strukturované záznamy problémů. Detekce chybějících bloků,
duplicitních bloků a podezřele nepřeloženého textu používá deterministické
heuristiky. Tyto kontroly upozorňují na pravděpodobné poškození nebo vynechání; neměří
jazykovou správnost ani kvalitu stylu.

## Požadavky na konfiguraci

Před překladem je nutné nakonfigurovat poskytovatele pro rozhraní API využívající poskytovatele:

- Překlad Markdownu a poznámkových bloků vyžaduje poskytovatele LLM. Nakonfigurujte Azure OpenAI, OpenAI nebo Anthropic.
- Překlad obrázků používá [nakonfigurovaného poskytovatele obrázků](configuration.md#azure-ai-vision).
- `run_translation` před zahájením překladu projektu provádí základní kontroly připojení.
- Rozhraní API s asistencí agenta `start_*_agent_translation` a `finish_*_agent_translation` nevolají poskytovatele LLM Co-op Translator. Připravené části překládá hostitelská aplikace nebo agent MCP.
- `rewrite_markdown_paths`, `rewrite_notebook_paths`, a `run_review` jsou deterministická a nevyžadují přihlašovací údaje poskytovatele.

Povinné proměnné Azure OpenAI:

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Povinné proměnné OpenAI:

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

Povinné proměnné Anthropic:

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` a `ANTHROPIC_MAX_TOKENS` jsou volitelné. Od verze Co-op Translator 0.22.0 je výchozím klientem modelu pro všechny poskytovatele Microsoft Agent Framework. Semantické jádro lze dočasně stále vybrat pomocí `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`, ale při tom se zobrazí upozornění na zastaralost; plán postupného odebrání najdete v části [konfigurace](configuration.md#model-client-backend) .

Obrázky ve výchozím nastavení používají [GPT-6.1 Terra on Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Chcete-li místo toho použít samostatné OCR, nakonfigurujte Document Intelligence Read následovně.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` je deterministické a nevyžaduje konfiguraci LLM ani Azure AI Vision.

## Poznámky k chování

- Rozhraní API pro překlad obsahu oddělují překlad od přepisování cest projektu. Zavolejte `rewrite_markdown_paths` nebo `rewrite_notebook_paths` výslovně, když je třeba upravit odkazy relativní k projektu v přeloženém obsahu pro cílové umístění.
- Rozhraní API pro orchestraci projektu přidávají k překladu obsahu chování na úrovni projektu, včetně vyhledávání souborů, zápisu, přepisování cest, metadat, čištění a volitelných upozornění.
- `run_translation` vypisuje průběh a souhrny odhadů prostřednictvím stejného reportéru využívajícího Rich jako CLI. V neinteraktivním režimu se výstup zobrazuje jako prostý text.
- `dry_run=True` počítá odhady pomocí virtuálních aktualizací README, ale nezapisuje README ani překladové soubory.
- `groups` se zpracovávají postupně. Před zahájením práce se vypíše jeden souhrnný odhad.
- Pokud je vybrán překlad obrázků, chybějící konfigurace Vision vyvolá chybu ještě před zahájením překladu.
- Existující jazykové složky založené na aliasech se detekují a v rámci běhu je lze převést na kanonické názvy jazykových složek.
- `run_review` selže, pokud chybí přeložené soubory, chybí metadata překladu nebo jsou zastaralá, případně pokud jsou chybně naformátovaná záhlaví Markdown frontmatter/oddělovače bloků kódu a neplatný JSON přeložených notebooků.
- `run_review` ve výchozím nastavení hlásí chybějící cíle místních odkazů na Markdown a obrázky jako varování.

## Interní cesta volání

Rozhraní API deleguje na stejnou základní implementaci, jakou používá CLI:

Překlad:

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`, nebo `translate_image_content` pro překlad v paměti.
2. `co_op_translator.api.translation.rewrite_markdown_paths` nebo `rewrite_notebook_paths` pro explicitní následné zpracování cest.
3. `co_op_translator.api.translation.run_translation` pro kompletní orchestraci projektu.
4. `co_op_translator.config.Config`, `LLMConfig`, a `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. Specializované mixiny pro překlad projektů v Markdownu, noteboocích a obrázcích.
8. Překladače Markdownu, notebooků, textu a obrázků v `co_op_translator.core`.

Kontrola:

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. Deterministické kontroly v `co_op_translator.review.checks`

Následující třídy jsou užitečné pro správce, ale nejsou exportovány jako stabilní API na úrovni balíčku.

| Třída | Modul | Odpovědnost |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | Koordinuje překlad na úrovni projektu, správu adresářů, normalizaci metadat pro jednotlivé jazyky a delegování na překladače Markdownu, notebooků a obrázků. |
| `TranslationManager` | `co_op_translator.core.project.translation` | Provádí asynchronní zpracování souborů včetně Markdownu, notebooků, obrázků, detekce zastaralých souborů a aktualizace metadat překladu. |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | Orchestruje čtení souborů Markdownu, překlad obsahu, přepisování cest, metadata, upozornění a zápisy. |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | Orchestruje čtení souborů notebooků, překlad buněk Markdownu, přepisování cest, metadata, upozornění a zápisy. |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | Orchestruje vyhledávání zdrojových obrázků, překlad obrázků, výstupní cesty, metadata a zápisy. |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | Vyhledává dvojice přeložených souborů Markdownu, vyhodnocuje kvalitu překladu a načítá metadata spolehlivosti pro pracovní postupy opravy překladů s nízkou spolehlivostí. |
| `ReviewRunner` | `co_op_translator.review.runner` | Koordinuje deterministické kontroly napříč zdrojovými soubory, cílovými jazyky a nakonfigurovanými kořeny překladů. |
| `ReviewTarget` | `co_op_translator.review.targets` | Popisuje zdrojový kořenový adresář a výstupní adresář překladu, který se pro tento kořen kontroluje. |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | Detekuje starší jazykové složky založené na aliasech a připravuje plány migrace na kanonické složky BCP 47. |
| `Config` | `co_op_translator.config.base_config` | Načítá `.env` soubory a ověřuje, zda jsou nakonfigurováni požadovaní poskytovatelé LLM a volitelní poskytovatelé Vision. |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | Automaticky detekuje Azure OpenAI, OpenAI nebo Anthropic, ověřuje požadované proměnné prostředí a provádí kontroly připojení k poskytovatelům. |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | Detekuje vybraného poskytovatele obrázků a provádí kontroly připojení pro překlad obrázků. |