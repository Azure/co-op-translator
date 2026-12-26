# API ya Python

API thabiti ya umma ya Python inatolewa kutoka `co_op_translator.api`. Miunganisho mingi hutumia mojawapo ya mtiririko huu wa kazi:

| Hali | Tumia hii wakati | API kuu |
| --- | --- | --- |
| Tafsiri faili au hati mahususi | Programu yako husoma maudhui chanzo, huiita Co-op Translator ili kutafsiri, kisha huamua mahali pa kuhifadhi matokeo. | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Andaa maudhui kwa tafsiri ya wakala mwenyeji | Mwenyeji wako wa MCP au modeli ya programu yako itatafsiri vipande, huku Co-op Translator ikishughulikia ugawaji wa vipande na kuviunganisha upya. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Tafsiri hazina nzima | Unataka API ya Python ifanye kazi kama CLI na ishughulikie ugunduzi, njia za matokeo, metadata, usafishaji na uandishi. | `run_translation` |

Moduli nyingi za kiwango cha chini zilizo chini ya `core`, `config`, `review`, na `utils` ni maelezo ya utekelezaji yanayotumiwa na sehemu hizi za kuanzia za API.

Wateja wa MCP hutumia API ileile ya umma kupitia [Seva ya MCP](mcp.md). Tumia ukurasa huu unapoita Python moja kwa moja, na mwongozo wa MCP unapowasilisha Co-op Translator kwa wakala au kihariri. Ikiwa unachagua kati ya CLI, API ya Python na MCP, anza na [Chagua Mtiririko Wako wa Kazi](workflows.md).

## Mtiririko wa Kwanza wa API

Anza hapa ikiwa unaita Co-op Translator kutoka kwenye msimbo wa Python:

1. Sanidi mtoa huduma wa LLM kama ilivyoelezwa katika [Usanidi](configuration.md), isipokuwa ikiwa unaandaa tu vipande vya Markdown au daftari kwa tafsiri ya wakala mwenyeji.
2. Amua ikiwa programu yako inamiliki/uingizaji/toaji.
3. Tumia API za maudhui programu yako inaposoma na kuandika faili mahususi.
4. Tumia `run_translation` wakati Co-op Translator inapaswa kuchakata hazina kama CLI.
5. Tumia `run_review` baada ya tafsiri ikiwa unahitaji ukaguzi thabiti katika uotomatishaji.

| Lengo | API ya kuanzia |
| --- | --- |
| Tafsiri mfuatano au faili moja ya Markdown | `translate_markdown_content` |
| Tafsiri data ya daftari moja | `translate_notebook_content` |
| Tafsiri picha moja | `translate_image_content` |
| Acha wakala mwenyeji atafsiri vipande vya Markdown au daftari | `start_markdown_agent_translation` au `start_notebook_agent_translation` |
| Andika upya viungo vilivyotafsiriwa baada ya kuchagua njia ya matokeo | `rewrite_markdown_paths` au `rewrite_notebook_paths` |
| Tafsiri hazina nzima | `run_translation` |
| Kagua matokeo yaliyotafsiriwa | `run_review` |

## Hali ya 1: Tafsiri Faili au Hati Mahususi

Tumia mtiririko huu wa kazi ikiwa tayari una faili, bafa ya kihariri, data ya daftari, ombi la MCP au ingizo la bomba maalum. Msimbo wako unasimamia/uingizaji/toaji:

1. Soma maudhui chanzo.
2. Ita API ya kutafsiri maudhui.
3. Hiari: ita API ya kuandika upya njia ikiwa maudhui yaliyotafsiriwa yataandikwa kwenye folda ya tafsiri ya mradi.
4. Hifadhi au rudisha matokeo kutoka kwenye programu yako.

API za kutafsiri maudhui hazigundui miradi, haziandiki metadata, haziongezi kanusho, wala haziandiki upya viungo kiotomatiki.

### Faili ya Markdown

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

Ikiwa Markdown iliyotafsiriwa haitawekwa katika mpangilio wa mradi wa Co-op Translator, ruka `rewrite_markdown_paths` na uhifadhi mfuatano uliotafsiriwa moja kwa moja.

### Faili ya Daftari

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

`translate_notebook_content` hutafsiri seli za Markdown na kuhifadhi seli zisizo za Markdown. Uandishi upya wa njia hutumika kwenye seli za Markdown pekee.

### Faili ya Picha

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

`translate_image_content` husoma picha chanzo na kurudisha picha iliyowasilishwa `PIL.Image.Image`. Haiandiki metadata ya picha iliyotafsiriwa.

## Hali ya 2: Tafsiri Hazina Nzima

Tumia mtiririko huu wa kazi unapotaka API ya Python ifanye kazi kama `translate` CLI. `run_translation` hugundua faili zinazotumika, hutafsiri aina za maudhui zilizochaguliwa, huandika upya njia, huandika faili za matokeo, husasisha metadata, na kutekeleza kazi za matengenezo ya tafsiri kama vile usafishaji.

`run_translation` ndiyo sehemu inayopendelewa ya kuanzia kwa uratibu wa mradi. `translate_project` hutolewa kama jina mbadala la uoanifu lenye tabia ileile.

Tafsiri faili za Markdown katika hazina ya sasa kwa Kikorea na Kijapani:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

Tafsiri daftari pekee kutoka kwenye mzizi mahususi wa mradi:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

Kagua kiasi cha tafsiri bila kuandika faili:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

Tumia mipangilio mahususi ya chanzo, matokeo, ugunduzi na muktadha kwa uendeshaji wa wakala:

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

`source` na `output` ni majina mbadala ya `root_dir` na `translations_dir`.
Kitatua njia cha pamoja huondoa kiotomatiki saraka ya matokeo iliyo ndani ya
chanzo. Mfuatano wa muktadha au faili ya muktadha ya UTF-8 huingizwa baada ya
kanuni za lazima za kuhifadhi sintaksia na kabla ya maudhui chanzo.

Tafsiri faili za maandishi kwa wakati mmoja ndani ya kila hatua ya tafsiri:

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` lazima iwe nambari kamili chanya na chaguo-msingi ni `1`. Huweka kikomo cha kazi za
faili/na lugha zinazoendeshwa, ikijumuisha tafsiri zilizopitwa na wakati na lugha zenye README pekee.
Picha huhifadhi kiwango chake cha sasa cha uendeshaji wa wakati mmoja, na mizizi pamoja na vikundi bado huendeshwa
mfululizo. Chagua kikomo kinacholingana na mgao wa mtoa huduma wako; hiki si kidhibiti cha kiwango cha
maombi kwa dakika. Matokeo hubaki yamehusishwa na jozi yake ya ingizo ya
faili/na lugha hata kazi zinapokamilika bila kufuata mpangilio.

Rekodi matukio ya maendeleo yenye muundo kwa ajili ya muunganisho:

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

Matukio hutumia taratibu ya toleo `co-op.translation.event.v1`. Miunganisho inapaswa
kutegemea sehemu thabiti kama vile `type` na `stage_key`, si maandishi ya
koni yanayoonyeshwa kwa watumiaji au `stage_label`. Kila tukio lina `schema`, `type`,
`run_id`, na `timestamp`; sehemu mahususi za aina ya tukio hujumuisha faili na lugha,
kizuizi cha majaribio tena na jaribio, maendeleo ya hatua, makadirio, na idadi ya mwisho ya zilizotafsiriwa na
zilizoshindwa. Matukio hayana taarifa za uthibitishaji za mtoa huduma, vidokezo, wala
maudhui ya hati yaliyotafsiriwa.

Wakati `plan_json_path` imewekwa, mpango hutumia
`co-op.translation.plan.v1`. Hurekodi njia zilizotatuliwa, ruwaza za kujumuisha na kuondoa
, lugha, jozi za faili-lugha mpya,/zilizopitwa na wakati,/za sasa, makadirio na
ikiwa ufikiaji wa mtoa huduma unahitajika. Mpango wa mizizi mingi huwa na `plans`
safu ya rekodi za kila mzizi.

Tafsiri mizizi mingi ya maudhui kwa mwito mmoja:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

Andika tafsiri katika vikundi mahususi vya matokeo:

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

Tumia kishikilia nafasi cha kila lugha ikiwa kila lugha inapaswa kuwa na saraka ndogo iliyopachikwa:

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

Ikiwa hakuna mojawapo ya `markdown`, `notebook`, au `images` iliyowekwa, API hutafsiri aina zote zinazotumika: Markdown, daftari na picha.

<a id="configure-markdown-recovery-models"></a>

**Sanidi modeli za urejeshaji za Markdown**

Pitisha majina ya deployment kutoka kwenye rasilimali ya kwanza ya Azure OpenAI iliyosanidiwa ili kuchagua
modeli ya msingi na modeli ya urejeshaji kwa uendeshaji wa tafsiri wa Python.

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

Deployment ya msingi ikishindwa kupita ukaguzi wa matokeo ya kipande mara mbili, Co-op
Translator hutumia deployment ya urejeshaji mara moja kwa kipande hicho. Ikiwa mtafsiri
amethibitisha mwanzo wa kipande, hutuma sehemu iliyokosekana pekee. Bajeti
hutumika kwa faili na vikundi vyote katika uendeshaji huu. Lugha nyingi
zikiombwa, bajeti hugawanywa sawasawa, huku miito yoyote ya ziada ikitolewa kwa
mpangilio wa maombi. Ikiwa idadi ya lugha inazidi bajeti, kila lugha
inaweza kutumia mwito mmoja mradi tu uendeshaji bado una bajeti.

Uthibitishaji wa mahali pa viungo au msimbo unaposhindwa, jaribio tena hutafsiri vipande vya
maandishi vinavyoweza kuhaririwa, huviunganisha tena katika Markdown ya awali na kuthibitisha
matokeo. Uelekezaji wa modeli ya Markdown ukiwekwa wazi, uthibitishaji huhifadhi
mpangilio asilia wa vialama vilivyolindwa vya viungo na msimbo kwenye kila mstari na hukataa
msimbo mpya wa Markdown ulioingizwa nje ya vialama hivyo.

### Hifadhi mabadiliko ya binadamu yaliyoidhinishwa kwa kutumia mtoa huduma wa hali ya tafsiri

Kwa chaguo-msingi, Co-op Translator huendelea kuanzia kiwango cha faili. Faili zilizokamilika zenye
hashi za chanzo zinazolingana hurukwa, na faili zilizoshindwa hujaribiwa tena katika
uendeshaji unaofuata. Chanzo cha Markdown kinapokuwa kimepitwa na wakati, faili nzima iliyotafsiriwa huzalishwa upya.
Hali ya kuendelea iliyohifadhiwa katika kiwango cha vizuizi haipatikani kwa sasa. Miunganisho
inayosimamiwa inaweza kupitisha kwa hiari `TranslationStateProvider` ili kuhifadhi mabadiliko ya binadamu
katika vizuizi vya chanzo ambavyo havijabadilika.

Mtoa huduma hutoa jozi ya mwisho ya chanzo na/lengo iliyokubaliwa na kurekodi kila
pendekezo jipya. Kuikubali ni jukumu la muunganisho—kwa mfano,
baada ya ombi la kuvuta la tafsiri kuunganishwa:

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

Kwa faili za Markdown zilizo na msingi halali uliokubaliwa, Co-op Translator hupanga
vizuizi vya Markdown vya kiwango cha juu. Vizuizi vya chanzo ambavyo havijabadilika hutumia tena vizuizi vya tafsiri vya sasa,
ikiwemo mabadiliko yaliyofanywa na watu; vizuizi vya chanzo vilivyobadilika au kuongezwa hutumwa
vitafsiriwe; vizuizi vya chanzo vilivyofutwa huondolewa. Ikiwa upangaji hauna uhakika,
muundo lengwa umebadilika, tafsiri ya kizuizi si halali, au hakuna msingi
unaopatikana, Co-op Translator hurudi kwa usalama kwenye njia iliyopo ya
kutafsiri faili nzima.

API hii huhifadhi hali ya tafsiri ya hati, si kumbukumbu ya tafsiri ya vifungu au
vipande inayovuka hati mbalimbali. Kwa sasa inatumika kwenye tafsiri ya mradi wa
Markdown pekee. Tabia ya daftari na picha haibadiliki. Kupitisha `update=True`
bado huomba uzalishaji upya kamili.

Faili moja au zaidi zisipoweza kutafsiriwa, `run_translation` huibua
`PartialTranslationError` baada ya mtiririko wa kazi wa mradi kukamilika badala ya
kuripoti uendeshaji uliofanikiwa huku matokeo yakikosekana. Sehemu zake za `translated`, `failed`,
na `errors` hueleza matokeo ya sehemu. Miunganisho inapaswa kuhifadhi hali ya tafsiri
iliyokubaliwa hapo awali kwa faili zilizoshindwa.

## Kagua Matokeo Yaliyotafsiriwa

`run_review` huendesha ukaguzi thabiti wa tafsiri bila taarifa za uthibitishaji za LLM au Vision.

!!! dokezo "Beta"
    `run_review` ni API ya beta ya ukaguzi thabiti. Haiiti watoa huduma wa modeli wala kuandika faili, lakini taratibu za ukaguzi na masuala zinaweza kubadilika.

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

Baada ya tafsiri ya README pekee, tumia wigo huohuo kwa ukaguzi:

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` hukagua `README.md` pekee chini ya kila mzizi wa chanzo uliosanidiwa,
ikiwemo `groups` maalum na saraka za matokeo. Hati nyingine na
README zilizopachikwa hazijumuishwi. README ya chanzo ikikosekana, huibua `ValueError`;
ukaguzi wa tafsiri ukishindwa, huibua `RuntimeError`.

Kagua faili zilizobadilika pekee ikilinganishwa na marejeo ya msingi na uchapishe matokeo katika umbizo la GitHub:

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

## Mifano ya API ya Kunakili na Kubandika

Tafsiri maudhui ya Markdown bila kuandika faili:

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

Tafsiri ya Markdown hulinda msimbo ulio ndani ya uzio, uliopangwa kwa nafasi na ulio ndani ya mstari, HTTP(S) URL,
sehemu lengwa za GitHub, sehemu lengwa za viungo na picha za Markdown, na
`href`/`src` sifa za HTML kabla ya kutuma maandishi kwa modeli. Lebo zinazoonekana za viungo
, maandishi ya HTML na nathari inayozunguka hubaki zikitafsiriwa. Weka majina ya vigeu vya
mazingira, amri za shell, njia za faili na vitambulisho vya programu ndani ya
vipande vya msimbo, au toa mwongozo wazi wa kuhifadhi kupitia `context` au
`context_file`.

Tafsiri na uandike upya viungo vya Markdown:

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

Tafsiri hazina kutoka Python:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

Tafsiri mizizi mingi:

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

Hifadhi istilahi za faharasa:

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

## Sehemu za Kuingilia za Umma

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

## API za Kutafsiri Maudhui

API za kutafsiri maudhui zimekusudiwa kwa miunganisho ambayo tayari ina maudhui kwenye kumbukumbu, kama vile kiendelezi cha kihariri, zana ya MCP, kichakataji cha daftari au bomba maalum.

| Chaguo za kukokotoa | Ingizo | Matokeo | Uingizaji/utoaji | Maelezo |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | Hapana | Asinkroni. Hutafsiri maudhui ya Markdown pekee. Haiandiki upya viungo, haandiki metadata wala kuongeza kanusho. |
| `translate_notebook_content` | JSON ya daftari `str` au `dict` | JSON ya daftari `str` | Hapana | Asinkroni. Hutafsiri seli za Markdown na kuhifadhi seli zisizo za Markdown. Haiandiki upya viungo, haandiki metadata wala kuongeza kanusho. |
| `translate_image_content` | Njia ya picha | `PIL.Image.Image` | Husoma picha chanzo pekee | Hufanya kazi sawia. Hutoa na kutafsiri maandishi ya picha, kisha hurejesha picha iliyochorwa. Haihifadhi metadata ya picha iliyotafsiriwa. |

`translate_markdown_content` na `translate_notebook_content` hukubali `source_path` ya hiari kupitia chaguo zao. Njia hupitishwa kama muktadha kwa mtafsiri; wanaoitumia bado wanawajibikia urekebishaji wowote wa njia mahususi kwa mradi baada ya tafsiri.

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

Chaguo hizo hizo zinaweza kupitishwa kama kamusi:

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## API za Tafsiri Zinazosaidiwa na Wakala

API zinazosaidiwa na wakala haziiti mtoa huduma wa LLM aliyesanidiwa kutoka Co-op Translator. Huandaa vipande vya Markdown au daftari ili vitafsiriwe na wakala mwenyeji, kisha huunda upya maudhui ya mwisho kutoka kwa vipande vilivyotafsiriwa.

| Kazi | Madhumuni |
| --- | --- |
| `start_markdown_agent_translation` | Hurejesha kazi ya Markdown inayojitosheleza yenye vipande, vidokezo na hali ya uundaji upya. |
| `finish_markdown_agent_translation` | Huunda upya Markdown kutoka kwa kazi na vipande vilivyotafsiriwa na wakala mwenyeji. |
| `start_notebook_agent_translation` | Hurejesha kazi ya daftari yenye vipande vya visanduku vya Markdown kwa tafsiri ya wakala mwenyeji. |
| `finish_notebook_agent_translation` | Huunda upya JSON ya daftari huku ikihifadhi visanduku vya msimbo, matokeo na metadata. |

Mtiririko huu wa kazi umekusudiwa hasa kwa wapangishaji wa MCP. Ikiwa unahitaji tafsiri ya hazina ya uzalishaji huku Co-op Translator ikisimamia miito ya watoa huduma, tumia `translate_markdown_content`, `translate_notebook_content`, au `run_translation`.

## API za Uandikaji Upya wa Njia

API za uandikaji upya wa njia hazifanyi tafsiri. Husasisha njia za viungo na frontmatter baada ya wanaozitumia kujua njia chanzo, njia lengwa iliyotafsiriwa na mpangilio wa mradi.

| Kazi | Wigo | Vidokezo |
| --- | --- | --- |
| `rewrite_markdown_paths` | Mwili wa Markdown na frontmatter | Huandika upya viungo vya Markdown na sehemu za njia za frontmatter zinazoungwa mkono kwa lengwa lililotafsiriwa. |
| `rewrite_notebook_paths` | Visanduku vya Markdown katika JSON ya daftari | Hutumia uandikaji upya wa njia za Markdown kwa kila kisanduku cha Markdown na huacha visanduku visivyo vya Markdown bila kubadilika. |

Hoja ya `policy` inaweza kuwa kamusi yenye sehemu hizi:

| Sehemu | Inahitajika | Madhumuni |
| --- | --- | --- |
| `language_code` | Ndiyo | Msimbo wa lugha lengwa, kama vile `"ko"` au `"pt-BR"`. |
| `root_dir` | Hapana | Mzizi wa mradi chanzo. Chaguomsingi ni `"."`. |
| `translations_dir` | Hapana | Saraka ya matokeo ya tafsiri ya maandishi. Chaguomsingi ni `translations` ndani ya `root_dir`. |
| `translated_images_dir` | Hapana | Saraka ya matokeo ya picha zilizotafsiriwa. Chaguomsingi ni `translated_images` ndani ya `root_dir`. |
| `translation_types` | Hapana | Aina za tafsiri zilizowezeshwa. Chaguomsingi ni Markdown, daftari na picha. |
| `lang_subdir` | Hapana | Saraka ndogo ya hiari ndani ya kila folda ya lugha. |

## Vigezo vya Tafsiri ya Mradi

| Kigezo | Aina | Chaguomsingi | Madhumuni |
| --- | --- | --- | --- |
| `language_codes` | `str` | Inahitajika | Misimbo ya lugha lengwa iliyotenganishwa kwa nafasi, kama vile `"ko ja fr"`, au `"all"`. Msimbo mbadala hubadilishwa kuwa thamani sanifu za BCP 47. |
| `root_dir` | `str` | `"."` | Mzizi wa mradi kwa lengwa moja la tafsiri. Hupuuzwa wakati `root_dirs` au `groups` zimetolewa. |
| `source` | `str \| Path \| None` | `None` | Jina mbadala la `root_dir` kwa lengwa moja la tafsiri. |
| `update` | `bool` | `False` | Futa na uunde upya tafsiri zilizopo kwa lugha zilizochaguliwa. |
| `images` | `bool` | `False` | Jumuisha tafsiri ya picha kwa kutumia mtoa huduma wa [aliyesanidiwa](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | Jumuisha tafsiri ya Markdown. |
| `notebook` | `bool` | `False` | Jumuisha tafsiri ya daftari la Jupyter. |
| `debug` | `bool` | `False` | Washa uwekaji wa kumbukumbu za utatuzi. |
| `save_logs` | `bool` | `False` | Hifadhi faili za kumbukumbu za kiwango cha DEBUG chini ya saraka ya mzizi `logs/` . |
| `yes` | `bool` | `True` | Thibitisha vidokezo kiotomatiki kwa matumizi ya programu na CI. |
| `add_disclaimer` | `bool` | `False` | Ongeza kanusho la tafsiri ya mashine kwenye Markdown na daftari zilizotafsiriwa. |
| `translations_dir` | `str \| None` | `None` | Saraka maalum ya matokeo ya tafsiri ya maandishi. Njia zinazohusiana hutatuliwa kulingana na kila mzizi. |
| `output` | `str \| Path \| None` | `None` | Jina mbadala la `translations_dir`. |
| `image_dir` | `str \| None` | `None` | Saraka maalum ya matokeo ya picha zilizotafsiriwa. Njia zinazohusiana hutatuliwa kulingana na kila mzizi. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Mizizi mingi inayotumia mipangilio ileile ya matokeo. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Jozi zilizoainishwa wazi za `(root_dir, translations_dir)` . Zinapewa kipaumbele kuliko `root_dirs`. |
| `repo_url` | `str \| None` | `None` | URL ya hazina inayotumiwa wakati wa kutoa mwongozo wa jedwali la lugha za README. |
| `glossaries` | `Iterable[str] \| None` | `None` | Istilahi za faharasa za istilahi za kuhifadhi wakati wa tafsiri. Nakala rudufu na istilahi tupu husanifishwa. |
| `dry_run` | `bool` | `False` | Kadiria kiasi cha tafsiri na hakiki tabia ya uhamishaji bila kuandika faili. |
| `concurrency` | `int` | `1` | Idadi ya juu ya faili za maandishi zinazochakatwa kwa wakati mmoja/za tafsiri za lugha ndani ya kila hatua. Lazima iwe nambari kamili chanya; haibadilishi uchakataji wa picha kwa wakati mmoja. |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | Majina ya hiari ya uwekaji Azure na bajeti ya jumla ya uendeshaji ya urejeshaji wa vipande vya Markdown. |
| `include` | `Iterable[str] \| None` | `None` | Jumuisha njia chanzo zinazolingana na glob yoyote iliyotolewa. |
| `exclude` | `Iterable[str] \| None` | `None` | Tenga njia chanzo zinazolingana na glob yoyote iliyotolewa. Mti wa matokeo uliotatuliwa hutengwa kila wakati ikiwa umewekwa ndani ya chanzo. |
| `context` | `str \| None` | `None` | Mwongozo wa istilahi na mtindo unaotumika baada ya sheria za sintaksia za lazima. |
| `context_file` | `str \| Path \| None` | `None` | Faili ya UTF-8 yenye muktadha wa tafsiri. Wakati `context` pia imewekwa, maudhui ya faili huongezwa baada yake. |
| `progress_callback` | `Callable \| None` | `None` | Hupokea vitu vya `co-op.translation.event.v1` . |
| `json_events_path` | `str \| Path \| None` | `None` | Huandika matukio ya maendeleo kama NDJSON. Huzima wakati wa uendeshaji wa majaribio. |
| `plan_json_path` | `str \| Path \| None` | `None` | Huandika mpango wa `co-op.translation.plan.v1` , ikijumuisha wakati wa uendeshaji wa majaribio. |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | Adapta ya hiari ya kuhifadhi msingi uliokubaliwa na matokeo yanayopendekezwa kwa masasisho ya Markdown ya nyongeza. Kuiacha huendeleza tabia iliyopo ya faili nzima. |

## Vigezo vya Ukaguzi

`run_review` imeundwa kwa makusudi ili kufanana na `run_translation` saini inapowezekana, ili uwekaji otomatiki uweze kubadilisha kati ya mitiririko ya tafsiri na ukaguzi kwa matawi machache.

| Kigezo | Aina | Chaguomsingi | Madhumuni |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | Folda za lugha lengwa za kukagua. Mifuatano iliyotenganishwa kwa nafasi na vitu vinavyoweza kurudiwa vinakubaliwa. `"all"` hukagua kila lugha ya tafsiri iliyogunduliwa. |
| `root_dir` | `str` | `"."` | Mzizi wa mradi kwa lengwa moja la ukaguzi. Hupuuzwa wakati `root_dirs` au `groups` zimetolewa. |
| `markdown` | `bool` | `False` | Jumuisha faili chanzo za Markdown na MDX. |
| `notebook` | `bool` | `False` | Jumuisha faili chanzo za daftari la Jupyter. |
| `images` | `bool` | `False` | Imehifadhiwa kwa ulinganifu na chaguo za tafsiri. Marejeleo ya viungo vya picha hukaguliwa kutoka Markdown. |
| `translations_dir` | `str \| None` | `None` | Saraka maalum ya matokeo ya tafsiri ya maandishi. Njia zinazohusiana hutatuliwa kulingana na kila mzizi. |
| `include` | `Iterable[str] \| None` | `None` | Jumuisha njia chanzo zinazolingana na glob yoyote iliyotolewa. |
| `exclude` | `Iterable[str] \| None` | `None` | Tenga njia chanzo zinazolingana na glob yoyote iliyotolewa. Mti wa matokeo ulio ndani hutengwa kiotomatiki. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Mizizi mingi inayotumia mipangilio ileile ya matokeo. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Jozi zilizoainishwa wazi za `(root_dir, translations_dir)` . Zinapewa kipaumbele kuliko `root_dirs`. |
| `changed_from` | `str \| None` | `None` | Rejeleo la Git linalotumiwa kupunguza ukaguzi kwa faili chanzo zilizobadilika. |
| `readme_only` | `bool` | `False` | Kagua tu `README.md` chini ya kila mzizi wa chanzo. Kukosekana kwa README ya chanzo husababisha `ValueError`. |
| `output_format` | `str` | `"text"` | Muundo wa matokeo ya ukaguzi. Thamani zinazotumika ni `"text"`, `"github"`, na `"json"`. |
| `fail_on_warnings` | `bool` | `False` | Chukulia maonyo kuwa makosa pamoja na hitilafu. |
| `debug` | `bool` | `False` | Washa uwekaji wa kumbukumbu za utatuzi. |
| `save_logs` | `bool` | `False` | Hifadhi faili za kumbukumbu za kiwango cha DEBUG chini ya saraka ya mzizi `logs/` . |

Ikiwa hakuna mojawapo ya `markdown`, `notebook`, au `images` iliyowekwa, API hukagua Markdown, daftari na marejeleo ya viungo vya picha inapofaa. Ukaguzi hauiti mtoa huduma wa LLM na hauhitaji funguo za API.

Matokeo ya ukaguzi wa JSON hutumia `co-op.translation.verification.v1`. Huripoti
faili chanzo na lugha zilizotatuliwa, hali na idadi ya masuala, thamani za boolean zinazoonyesha
usasa wa chanzo, muundo wa Markdown, ukamilifu unaoonekana,
vibambo halisi vilivyolindwa na viungo, zikifuatiwa na rekodi za masuala zilizopangwa. Ugunduzi wa vizuizi vinavyokosekana,
vizuizi vilivyorudiwa na maandishi ya kawaida yanayotiliwa shaka kuwa hayajatafsiriwa hutumia mbinu
za kiheuristiki zinazoamua kwa uhakika. Ukaguzi huu huashiria uharibifu au upungufu unaowezekana; haupimi
usahihi wa lugha wala ubora wa mtindo.

## Mahitaji ya Usanidi

API za tafsiri zinazotegemea watoa huduma zinahitaji usanidi wa mtoa huduma kabla ya kutafsiri:

- Tafsiri ya Markdown na daftari inahitaji mtoa huduma wa LLM. Sanidi Azure OpenAI, OpenAI au Anthropic.
- Tafsiri ya picha hutumia mtoa huduma wa picha [aliyesanidiwa](configuration.md#azure-ai-vision).
- `run_translation` hukagua muunganisho kwa wepesi kabla ya tafsiri ya mradi kuanza.
- API zinazosaidiwa na wakala `start_*_agent_translation` na `finish_*_agent_translation` haziiti watoa huduma wa LLM wa Co-op Translator. Programu mwenyeji au wakala wa MCP hutafsiri vipande vilivyoandaliwa.
- `rewrite_markdown_paths`, `rewrite_notebook_paths`, na `run_review` ni za matokeo yanayoweza kurudiwa na hazihitaji vitambulisho vya mtoa huduma.

Vigezo vinavyohitajika vya Azure OpenAI:

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Vigezo vinavyohitajika vya OpenAI:

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

Vigezo vinavyohitajika vya Anthropic:

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` na `ANTHROPIC_MAX_TOKENS` ni vya hiari. Microsoft Agent Framework ndiyo kiteja chaguomsingi cha modeli kwa watoa huduma wote kuanzia Co-op Translator 0.22.0. Semantic Kernel bado inaweza kuchaguliwa kwa muda kwa kutumia `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`, lakini kufanya hivyo hutoa onyo la kuacha kutumia; tazama [usanidi](configuration.md#model-client-backend) kwa mpango wa kuiondoa kwa hatua.

Picha hutumia chaguomsingi la [GPT-6.1 Terra kwenye Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Ili kutumia OCR tofauti badala yake, sanidi Document Intelligence Read kama ifuatavyo.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` hutoa matokeo yale yale na haihitaji usanidi wa LLM au Azure AI Vision.

## Maelezo ya Tabia

- API za kutafsiri maudhui hutenganisha tafsiri na urekebishaji wa njia za mradi. Tumia `rewrite_markdown_paths` au `rewrite_notebook_paths` waziwazi wakati maudhui yaliyotafsiriwa yanahitaji viungo vinavyohusiana na mradi virekebishwe kwa eneo lengwa.
- API za uratibu wa mradi huongeza tabia za mradi kwenye tafsiri ya maudhui, ikijumuisha ugunduzi wa faili, uandishi wa faili, urekebishaji wa njia, metadata, usafishaji na kanusho za hiari.
- `run_translation` huonyesha maendeleo na muhtasari wa makadirio kupitia ripota yuleyule anayetumia Rich kama CLI. Matokeo yasiyoingiliana hurudi kwenye maandishi ya kawaida.
- `dry_run=True` hukokotoa makadirio kwa kutumia masasisho pepe ya README, lakini haiandiki README au faili za tafsiri.
- `groups` huchakatwa moja baada ya nyingine. Makadirio ya jumla huchapishwa kabla ya kazi kuanza.
- Tafsiri ya picha inapochaguliwa, kukosekana kwa usanidi wa Vision husababisha hitilafu kabla tafsiri haijaanza.
- Folda za lugha zilizopo zinazotumia lakabu hutambuliwa na zinaweza kuhamishwa hadi majina sanifu ya folda za lugha wakati wa uendeshaji.
- `run_review` hushindwa iwapo faili zilizotafsiriwa hazipo, metadata ya tafsiri haipo au imepitwa na wakati, au frontmatter ya Markdown ina muundo usio sahihi/vizio vya msimbo, na JSON ya daftari lililotafsiriwa si halali.
- `run_review` huripoti viungo vya ndani vya Markdown na picha ambavyo havina lengwa kama maonyo kwa chaguomsingi.

## Mtiririko wa Ndani wa Miito

API hukabidhi kazi kwa utekelezaji mkuu uleule unaotumiwa na CLI:

Tafsiri:

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`, au `translate_image_content` kwa tafsiri inayofanyika kwenye kumbukumbu.
2. `co_op_translator.api.translation.rewrite_markdown_paths` au `rewrite_notebook_paths` kwa uchakataji wa njia unaoanzishwa waziwazi.
3. `co_op_translator.api.translation.run_translation` kwa uratibu kamili wa mradi.
4. `co_op_translator.config.Config`, `LLMConfig`, na `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. Mixins maalumu za tafsiri ya mradi kwa Markdown, madaftari na picha.
8. Vitafsiri vya Markdown, madaftari, maandishi na picha vilivyo chini ya `co_op_translator.core`.

Ukaguzi:

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. Ukaguzi bainifu ulio chini ya `co_op_translator.review.checks`

Madarasa yafuatayo ni muhimu kwa wasimamizi, lakini hayasafirishwi kama API thabiti ya kiwango cha kifurushi.

| Darasa | Moduli | Wajibu |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | Huratibu tafsiri katika kiwango cha mradi, usimamizi wa saraka, usanifishaji wa metadata kwa kila lugha, na kukabidhi kazi kwa vitafsiri vya Markdown, madaftari na picha. |
| `TranslationManager` | `co_op_translator.core.project.translation` | Hutekeleza uchakataji wa faili wa async kwa Markdown, madaftari, picha, ugunduzi wa vilivyopitwa na wakati, na masasisho ya metadata ya tafsiri. |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | Huratibu usomaji wa faili za Markdown, tafsiri ya maudhui, urekebishaji wa njia, metadata, kanusho na uandishi wa faili. |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | Huratibu usomaji wa faili za madaftari, tafsiri ya seli za Markdown, urekebishaji wa njia, metadata, kanusho na uandishi wa faili. |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | Huratibu ugunduzi wa picha chanzo, tafsiri ya picha, njia za matokeo, metadata na uandishi wa faili. |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | Hupata jozi za Markdown zilizotafsiriwa, hutathmini ubora wa tafsiri, na husoma metadata ya kiwango cha uhakika kwa ajili ya mitiririko ya kurekebisha tafsiri zenye uhakika mdogo. |
| `ReviewRunner` | `co_op_translator.review.runner` | Huratibu ukaguzi bainifu katika faili chanzo, lugha lengwa na mizizi ya tafsiri iliyosanidiwa. |
| `ReviewTarget` | `co_op_translator.review.targets` | Hufafanua mzizi wa chanzo na saraka ya matokeo ya tafsiri inayokaguliwa kwa ajili ya mzizi huo. |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | Hutambua folda za lugha za zamani zinazotumia lakabu na kuandaa mipango ya kuhamishia folda kwenye majina sanifu ya BCP 47. |
| `Config` | `co_op_translator.config.base_config` | Hupakia `.env` faili na hukagua ikiwa watoa huduma wa LLM wanaohitajika na watoa huduma wa Vision wa hiari wamesanidiwa. |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | Hutambua kiotomatiki Azure OpenAI, OpenAI au Anthropic, huthibitisha vigezo vinavyohitajika vya mazingira, na hufanya ukaguzi wa muunganisho wa mtoa huduma. |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | Hutambua mtoa huduma wa picha aliyechaguliwa na kufanya ukaguzi wa muunganisho kwa ajili ya tafsiri ya picha. |