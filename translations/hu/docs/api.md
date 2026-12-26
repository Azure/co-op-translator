# Python API

A stabil, nyilvános Python API innen érhető el: `co_op_translator.api`. A legtöbb integráció az alábbi munkafolyamatok egyikét használja:

| Forgatókönyv | Mikor használd | Fő API-k |
| --- | --- | --- |
| Egyedi fájlok vagy dokumentumok fordítása | Az alkalmazásod beolvassa a forrás tartalmát, meghívja a Co-op Translator fordítási API-ját, majd eldönti, hová mentse az eredményt. | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Tartalom előkészítése gazdaügynök általi fordításhoz | Az MCP-gazda vagy az alkalmazásod modellje fordítja le a részeket, a Co-op Translator pedig kezeli a részekre bontást és az összeállítást. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Teljes adattár fordítása | Azt szeretnéd, hogy a Python API a CLI-hez hasonlóan kezelje a fájlok felderítését, a kimeneti útvonalakat, a metaadatokat, a tisztítást és a fájlok írását. | `run_translation` |

A legtöbb alacsonyabb szintű modul a következő alatt: `core`, `config`, `review`, valamint a `utils` az API belépési pontjai által használt megvalósítási részletek.

Az MCP-kliensek ugyanazt a nyilvános API-t használják az [MCP Server](mcp.md)segítségével. Ezt az oldalt akkor használd, ha közvetlenül Pythonból hívod, az MCP-útmutatót pedig akkor, ha a Co-op Translator szolgáltatást ügynöknek vagy szerkesztőnek teszed elérhetővé. Ha a CLI, a Python API és az MCP között választasz, kezdd itt: [Munkafolyamat kiválasztása](workflows.md).

## Első API-munkafolyamat

Itt kezdd, ha Python-kódból hívod a Co-op Translator szolgáltatást:

1. Állíts be egy LLM-szolgáltatót a [Konfiguráció](configuration.md)című részben leírtak szerint, kivéve, ha csak Markdown- vagy notebookrészeket készítesz elő gazdaügynök általi fordításhoz.
2. Döntsd el, hogy az alkalmazásod kezeli-e a fájlok be-//kimenetét.
3. Használd a tartalmi API-kat, ha az alkalmazásod egyedi fájlokat olvas be és ír ki.
4. A `run_translation` használd, ha azt szeretnéd, hogy a Co-op Translator a CLI-hez hasonlóan dolgozzon fel egy adattárat.
5. A fordítás után használd a `run_review` API-t, ha automatizált, determinisztikus ellenőrzésekre van szükséged.

| Cél | Kezdésként használandó API |
| --- | --- |
| Egy Markdown-karakterlánc vagy -fájl fordítása | `translate_markdown_content` |
| Egy notebook-adattartalom fordítása | `translate_notebook_content` |
| Egy kép fordítása | `translate_image_content` |
| Markdown- vagy notebookrészek fordítása gazdaügynökkel | `start_markdown_agent_translation` vagy `start_notebook_agent_translation` |
| A lefordított hivatkozások átírása a kimeneti útvonal kiválasztása után | `rewrite_markdown_paths` vagy `rewrite_notebook_paths` |
| Teljes adattár fordítása | `run_translation` |
| A lefordított kimenet ellenőrzése | `run_review` |

## 1. forgatókönyv: egyedi fájlok vagy dokumentumok fordítása

Akkor használd ezt a munkafolyamatot, ha már rendelkezel fájllal, szerkesztőpufferrel, notebook-adattartalommal, MCP-kéréssel vagy egyéni feldolgozási folyamat bemenetével. A fájlok be-/és kimenetét a saját kódod kezeli:

1. Olvasd be a forrás tartalmát.
2. Hívj meg egy tartalomfordító API-t.
3. Opcionálisan hívj meg egy útvonal-átíró API-t, ha a lefordított tartalmat egy projektfordítási mappába mented.
4. Mentsd el vagy add vissza az eredményt az alkalmazásodból.

A tartalomfordító API-k nem derítik fel a projekt fájljait, nem írnak metaadatokat, nem fűznek hozzá jogi nyilatkozatokat, és nem írják át automatikusan a hivatkozásokat.

### Markdown-fájl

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

Ha a lefordított Markdown nem egy Co-op Translator-projekthez tartozó mappaszerkezetben lesz, hagyd ki a `rewrite_markdown_paths` hívást, és mentsd el közvetlenül a lefordított karakterláncot.

### Notebookfájl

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

`translate_notebook_content` lefordítja a Markdown-cellákat, a nem Markdown-tartalmú cellákat pedig változatlanul hagyja. Az útvonalak átírása csak a Markdown-cellákra vonatkozik.

### Képfájl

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

`translate_image_content` beolvassa a forrásképet, és visszaad egy renderelt `PIL.Image.Image`képet. Nem ír lefordított kép-metaadatokat.

## 2. forgatókönyv: teljes adattár fordítása

Akkor használd ezt a munkafolyamatot, ha azt szeretnéd, hogy a Python API a `translate` CLI-hez hasonlóan működjön. `run_translation` felderíti a támogatott fájlokat, lefordítja a kiválasztott tartalomtípusokat, átírja az útvonalakat, kiírja a kimeneti fájlokat, frissíti a metaadatokat, és olyan fordításkarbantartási feladatokat végez el, mint a tisztítás.

`run_translation` a projektek összehangolásához ajánlott belépési pont. `translate_project` azonos működésű, kompatibilitási álnévként van exportálva.

A jelenlegi adattár Markdown-fájljainak fordítása koreaira és japánra:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

Csak a megadott projektgyökérből származó notebookok fordítása:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

A fordítási mennyiség előnézete fájlírás nélkül:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

Kifejezett forrás-, kimenet-, felderítési és kontextusbeállítások használata egy ügynök futtatásához:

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

`source` és a `output` a következő aliasai: `root_dir` és a `translations_dir`.
Közös útvonal-feloldója automatikusan kizárja a forráskönyvtáron belül található kimeneti könyvtárat.
A kontextuskarakterlánc vagy UTF-8 kódolású kontextusfájl a kötelező szintaxismegőrzési szabályok után, de a forrástartalom előtt kerül beillesztésre.
A

Szövegfájlok párhuzamos fordítása az egyes fordítási szakaszokon belül:

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` értékének pozitív egész számnak kell lennie; alapértelmezés szerint `1`. Ez korlátozza az aktív
fájl-/és nyelvi feladatokat, beleértve az elavult fordításokat és a csak README-fájlokra vonatkozó nyelveket is.
A képek párhuzamossága változatlan marad, a gyökérkönyvtárak és csoportok pedig továbbra is
sorosan futnak. Olyan korlátot válassz, amely megfelel a szolgáltatód kvótáinak; ez nem a percenkénti kérések számát korlátozó
sebességkorlátozó. Az eredmények akkor is a megfelelő bemeneti
fájl-/és nyelvpárhoz tartoznak, ha a feladatok nem sorrendben fejeződnek be.

Strukturált folyamatjelző események rögzítése integrációhoz:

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

Az események a verziózott `co-op.translation.event.v1`sémát használják. Az integrációknak
olyan stabil mezőkre kell támaszkodniuk, mint a `type` és a `stage_key`, nem pedig a felhasználóknak szánt
konzolszövegre vagy a `stage_label`mezőre. Minden esemény tartalmazza a `schema`, `type`,
`run_id`és a `timestamp`mezőt; az eseménytípus-specifikus mezők közé tartozik a fájl és a nyelv, az
újrapróbálkozási blokk és kísérlet, a szakasz előrehaladása, a becslések, valamint a végső lefordított és
sikertelen darabszám. Az események nem tartalmaznak szolgáltatói hitelesítő adatokat, promptokat vagy
lefordított dokumentumtartalmat.

Ha a `plan_json_path` be van állítva, a terv a következőt használja:
`co-op.translation.plan.v1`. Rögzíti a feloldott útvonalakat, a bevonási és kizárási
mintákat, a nyelveket, az új/és elavult/aktuális fájl–nyelv párokat, a becsléseket, valamint azt,
hogy szükséges-e a szolgáltató elérése. A több gyökérkönyvtárra vonatkozó terv gyökérkönyvtáranként egy-egy rekordból álló `plans`
tömböt tartalmaz.

Több tartalmi gyökérkönyvtár fordítása egyetlen hívással:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

Fordítások kiírása kifejezetten megadott kimeneti csoportokba:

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

Nyelvenkénti helyettesítő használata, ha minden nyelvhez egy beágyazott alkönyvtárat szeretnél:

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

Ha egyik sincs beállítva a következők közül: `markdown`, `notebook`, illetve `images` , az API az összes támogatott típust lefordítja: Markdown, notebookok és képek.

<a id="configure-markdown-recovery-models"></a>

**Markdown-helyreállítási modellek konfigurálása**

Az Azure OpenAI elsőként konfigurált erőforrásának telepítési neveit megadva kiválaszthatod
a Python-fordítás elsődleges és helyreállítási modelljét.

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

Ha az elsődleges telepítés kétszer sem felel meg a rész kimenetére vonatkozó ellenőrzéseknek, a Co-op
Translator egyszer a helyreállítási telepítést használja az adott részhez. Ha a fordító
ellenőrizte a rész elejét, csak a hiányzó részt küldi el. A korlát
a futtatás összes fájljára és csoportjára érvényes. Több kért nyelv esetén a
keret egyenlően oszlik meg, a további hívásokat pedig a kérések sorrendjében osztja ki. Ha a nyelvek száma meghaladja a keretet, minden nyelv
egy hívást használhat, amíg a futtatás kerete ezt lehetővé teszi.
Amikor a hivatkozások vagy a kód elhelyezésének ellenőrzése sikertelen, az újrapróbálkozás a szerkeszthető szöveg

töredékeit fordítja le, visszailleszti őket az eredeti Markdownba, majd ellenőrzi az
eredményt. Kifejezett Markdown-modellirányítás esetén az ellenőrzés megőrzi a védett hivatkozás- és kódjelölők eredeti
sorrendjét minden sorban, és elutasítja az ezeken a jelölőkön kívül bevezetett új
Markdown-kódot.
A

### Elfogadott emberi szerkesztések megőrzése fordításiállapot-szolgáltatóval

alapértelmezés szerint fájlszinten folytatja a munkát. Az egyező forráshash-sel rendelkező, kész fájlokat
kihagyja, a sikertelen fájlokat pedig a következő futtatáskor újrapróbálja. Ha egy Markdown-forrás elavult, a teljes
lefordított fájl újragenerálódik.
A blokkszintű folytatáshoz szükséges állapot tartós tárolása jelenleg nem érhető el. A hosztolt
integrációk opcionálisan átadhatnak egy `TranslationStateProvider` objektumot, hogy megőrizzék az emberi
szerkesztéseket a nem módosult forrásblokkokban.

A szolgáltató megadja a legutóbb elfogadott forrás-/célpárt, és rögzíti az új
jelöltet. Az elfogadás az integráció felelőssége – például
a fordítási pull request összevonása után:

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

Érvényes, elfogadott alapfordítással rendelkező Markdown-fájlok esetén a Co-op Translator a felső szintű Markdown-blokkokat rendezi egymáshoz.
A változatlan forrásblokkokhoz a jelenlegi lefordított blokkokat használja fel újra, az emberek által végzett módosításokkal együtt; a megváltozott vagy hozzáadott forrásblokkokat
fordításra küldi; a törölt forrásblokkokat eltávolítja. Ha az illesztés nem egyértelmű,
megváltozott a célszöveg szerkezete, érvénytelen egy blokkfordítás, vagy nincs elérhető alapfordítás, a Co-op Translator biztonságosan visszatér
a meglévő, teljes fájlra kiterjedő fordítási módszerhez.
Ez az API a dokumentumok fordítási állapotát tárolja, nem pedig a dokumentumok közötti kifejezés- vagy szegmensszintű fordítási memóriát.
Jelenleg Markdown-projektfordításokra alkalmazható. A notebookok és képek kezelése változatlan. A

átadása továbbra is teljes újragenerálást kér.
Ha egy vagy több fájl fordítása sikertelen, a
a projektmunkafolyamat befejeződése után `update=True`
hibát jelez, nem pedig hiányos kimenettel sikeres futást jelent. A

és a `run_translation` mezők írják le a részleges eredményt. Az integrációknak meg kell őrizniük a
`PartialTranslationError` korábban elfogadott fordítási állapotot a sikertelen fájlokhoz.
A `translated`, `failed`,
mezők `errors` a részleges eredményt írják le. Az integrációknak meg kell őrizniük a
sikertelen fájlok korábban elfogadott fordítási állapotát.

## Lefordított kimenet ellenőrzése

`run_review` deterministikus fordítási ellenőrzéseket végez LLM- vagy Vision-hitelesítő adatok nélkül.

!!! megjegyzés: „Béta”
    `run_review` béta állapotú, determinisztikus ellenőrző API. Nem hív meg modell-szolgáltatókat, és nem ír fájlokat, de az ellenőrzések és a problémák sémái változhatnak.

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

Csak README-fájlok fordítása után ugyanazt a hatókört használd az ellenőrzéshez:

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` csak a `README.md` fájlokat ellenőrzi minden konfigurált forrásgyökérben,
beleértve az egyéni `groups` és kimeneti könyvtárakat. Az egyéb dokumentumok és a beágyazott
README-fájlok kimaradnak. Hiányzó forrás-README esetén a rendszer a `ValueError`hibát jelzi; a sikertelen
fordításellenőrzéseknél a `RuntimeError`.

hiba keletkezik.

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

## Csak az alaprefhez képest módosult fájlok ellenőrzése, majd GitHub-flavored Markdown kimenet nyomtatása:

Másolható API-példák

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

Markdown-tartalom fordítása fájlok írása nélkül:(Az HTTP) S
URL-címek, a GitHub-töredékcélok, a Markdown-hivatkozások és -képek céljai, valamint a
`href`/`src` HTML-attribútumok védelmet kapnak, mielőtt a szöveg a modellhez kerül. A látható hivatkozás-
feliratok, a HTML-szöveg és a környező próza továbbra is fordítható. A környezeti változók
neveit, a shell-parancsokat, a fájlútvonalakat és a programozási azonosítókat kódblokkokban
helyezd el, vagy adj meg kifejezett megőrzési útmutatást a `context` vagy a
`context_file`.

segítségével.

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

Markdown-hivatkozások fordítása és átírása:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

Adattár fordítása Pythonból:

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

Több gyökérkönyvtár fordítása:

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

## Szójegyzéki kifejezések megőrzése:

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

## Nyilvános belépési pontok

A tartalomfordító API-k olyan integrációknak készültek, amelyek már memóriában tartják a tartalmat, például szerkesztőbővítményeknek, MCP-eszközöknek, notebook-feldolgozóknak vagy egyéni feldolgozási folyamatoknak.

| Függvény | Bemenet | Kimenet | Fájl be-//kimenet | Megjegyzések |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | Nem | Aszinkron. Csak a Markdown-tartalmat fordítja le. Nem írja át a hivatkozásokat, nem ír metaadatokat, és nem fűz hozzá jogi nyilatkozatokat. |
| `translate_notebook_content` | Notebook JSON `str` vagy `dict` | Notebook JSON `str` | Nem | Aszinkron. Lefordítja a Markdown-cellákat, a nem Markdown-tartalmú cellákat pedig változatlanul hagyja. Nem írja át a hivatkozásokat, nem ír metaadatokat, és nem fűz hozzá jogi nyilatkozatokat. |
| `translate_image_content` | Kép elérési útja | `PIL.Image.Image` | Csak a forrásképet olvassa be | Szinkron. Kinyeri és lefordítja a kép szövegét, majd visszaad egy megjelenített képet. Nem menti a lefordított kép metaadatait. |

`translate_markdown_content` és `translate_notebook_content` egy opcionális `source_path` argumentumot fogadnak a beállításaikon keresztül. Az elérési út fordítási kontextusként kerül átadásra a fordítónak; a hívó felel a fordítás után szükséges, projektspecifikus útvonal-átalakításért.

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

Ugyanezek a beállítások szótárként is átadhatók:

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## Ügynök által támogatott fordítási API-k

Az ügynök által támogatott API-k nem hívják meg a Co-op Translatorban beállított LLM-szolgáltatót. Markdown- vagy jegyzetfüzet-darabokat készítenek elő, amelyeket a gazdaügynök lefordít, majd a lefordított darabokból állítják össze a végső tartalmat.

| Függvény | Cél |
| --- | --- |
| `start_markdown_agent_translation` | Önálló Markdown-feladatot ad vissza darabokkal, utasításokkal és az összeállítás állapotával. |
| `finish_markdown_agent_translation` | Markdown-fájl összeállítása egy feladatból és a gazdaügynök által lefordított darabokból. |
| `start_notebook_agent_translation` | Jegyzetfüzet-feladatot ad vissza, amely a gazdaügynök általi fordításhoz szükséges Markdown-cella-darabokat tartalmazza. |
| `finish_notebook_agent_translation` | Jegyzetfüzet-JSON összeállítása a kódcellák, kimenetek és metaadatok megőrzésével. |

Ezt a munkafolyamatot elsősorban MCP-gazdákhoz tervezték. Ha éles környezetben szeretne adattárakat fordítani úgy, hogy a Co-op Translator kezelje a szolgáltatói hívásokat, használja a következőt: `translate_markdown_content`, `translate_notebook_content`, vagy `run_translation`.

## Útvonal-átalakító API-k

Az útvonal-átalakító API-k nem végeznek fordítást. A hivatkozások és a front matter útvonalait módosítják, miután a hívók ismerik a forrás elérési útját, a lefordított cél elérési útját és a projekt felépítését.

| Függvény | Hatókör | Megjegyzések |
| --- | --- | --- |
| `rewrite_markdown_paths` | Markdown törzse és front matter része | Átalakítja a Markdown-hivatkozásokat és a támogatott front matter útvonalmezőket a lefordított célhoz. |
| `rewrite_notebook_paths` | A jegyzetfüzet-JSON Markdown-cellái | Minden Markdown-cellán alkalmazza a Markdown-útvonalak átalakítását, a nem Markdown-cellákat pedig változatlanul hagyja. |

Az `policy` argumentum az alábbi mezőket tartalmazó szótár lehet:

| Mező | Kötelező | Cél |
| --- | --- | --- |
| `language_code` | Igen | Célnyelvi kód, például `"ko"` vagy `"pt-BR"`. |
| `root_dir` | Nem | A forrásprojekt gyökérkönyvtára. Alapértelmezés szerint `"."`. |
| `translations_dir` | Nem | A szövegfordítás kimeneti könyvtára. Alapértelmezés szerint `translations` alatt `root_dir`. |
| `translated_images_dir` | Nem | A lefordított képek kimeneti könyvtára. Alapértelmezés szerint `translated_images` alatt `root_dir`. |
| `translation_types` | Nem | Engedélyezett fordítástípusok. Alapértelmezés szerint Markdown, jegyzetfüzetek és képek. |
| `lang_subdir` | Nem | Opcionális alkönyvtár az egyes nyelvi mappákon belül. |

## A projekt fordítási paraméterei

| Paraméter | Típus | Alapértelmezett | Cél |
| --- | --- | --- | --- |
| `language_codes` | `str` | Kötelező | Szóközzel elválasztott célnyelvi kódok, például `"ko ja fr"`, vagy `"all"`. Az alias-kódok szabványos BCP 47-értékekké alakulnak. |
| `root_dir` | `str` | `"."` | Egyetlen fordítási cél projektgyökér-könyvtára. Figyelmen kívül marad, ha meg van adva a `root_dirs` vagy a `groups` . |
| `source` | `str \| Path \| None` | `None` | A(z) `root_dir` aliasa egyetlen fordítási cél esetén. |
| `update` | `bool` | `False` | Törli, majd újra létrehozza a kijelölt nyelvek meglévő fordításait. |
| `images` | `bool` | `False` | Képfordítás hozzáadása a következővel: [beállított szolgáltató](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | Markdown-fordítás bekapcsolása. |
| `notebook` | `bool` | `False` | Jupyter-jegyzetfüzetek fordításának bekapcsolása. |
| `debug` | `bool` | `False` | Hibakeresési naplózás engedélyezése. |
| `save_logs` | `bool` | `False` | DEBUG-szintű naplófájlok mentése a gyökér `logs/` könyvtár alá. |
| `yes` | `bool` | `True` | Kérdések automatikus jóváhagyása programozott és CI-használat esetén. |
| `add_disclaimer` | `bool` | `False` | Gépi fordításra vonatkozó nyilatkozatok hozzáadása a lefordított Markdown-fájlokhoz és jegyzetfüzetekhez. |
| `translations_dir` | `str \| None` | `None` | Egyéni szövegfordítási kimeneti könyvtár. A relatív útvonalak az egyes gyökérkönyvtárakhoz képest értendők. |
| `output` | `str \| Path \| None` | `None` | A(z) `translations_dir`. |
| `image_dir` | `str \| None` | `None` | aliasa. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Több gyökérkönyvtár, amelyek ugyanazokkal a kimeneti beállításokkal rendelkeznek. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Explicit `(root_dir, translations_dir)` párok. Elsőbbséget élvez a következővel szemben: `root_dirs`. |
| `repo_url` | `str \| None` | `None` | Az README nyelvi táblázatára vonatkozó útmutató megjelenítésekor használt adattár-URL. |
| `glossaries` | `Iterable[str] \| None` | `None` | Fordítás közben megőrzendő szójegyzéki kifejezések. Az ismétlődő és üres kifejezések normalizálása megtörténik. |
| `dry_run` | `bool` | `False` | A fordítási mennyiség becslése és a migrálás viselkedésének előnézete fájlok írása nélkül. |
| `concurrency` | `int` | `1` | A szövegfájlok egyidejű/nyelvi fordításainak maximális száma az egyes szakaszokban. Pozitív egész számnak kell lennie; a képek párhuzamosságát nem módosítja. |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | Opcionális Azure-telepítési nevek és a Markdown-darabok helyreállítására vonatkozó, teljes futásra érvényes keret. |
| `include` | `Iterable[str] \| None` | `None` | A megadott globminták bármelyikének megfelelő forrásútvonalak bevonása. |
| `exclude` | `Iterable[str] \| None` | `None` | A megadott globminták bármelyikének megfelelő forrásútvonalak kizárása. A feloldott kimeneti fa mindig ki van zárva, ha a forráskönyvtáron belül található. |
| `context` | `str \| None` | `None` | A kötelező szintaktikai szabályok után alkalmazott terminológiai és stilisztikai útmutatás. |
| `context_file` | `str \| Path \| None` | `None` | UTF-8 kódolású fájl, amely fordítási kontextust tartalmaz. Ha a(z) `context` is be van állítva, a fájl tartalma az után kerül hozzáfűzésre. |
| `progress_callback` | `Callable \| None` | `None` | Fogad `co-op.translation.event.v1` objektumokat. |
| `json_events_path` | `str \| Path \| None` | `None` | NDJSON formátumban írja ki az előrehaladási eseményeket. Próbaüzemben le van tiltva. |
| `plan_json_path` | `str \| Path \| None` | `None` | Egy `co-op.translation.plan.v1` tervet ír ki, próbaüzem esetén is. |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | Opcionális adapter az elfogadott alapállapot és a jelölt verzió tárolásához, növekményes Markdown-frissítésekhez. Ha nincs megadva, a meglévő teljes fájlos működés marad érvényben. |

## Ellenőrzési paraméterek

`run_review` szándékosan tükrözi a `run_translation` aláírását, ahol lehetséges, így az automatizálás minimális elágazással válthat a fordítási és az ellenőrzési munkafolyamatok között.

| Paraméter | Típus | Alapértelmezett | Cél |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | Ellenőrizendő célnyelvi mappák. Szóközzel elválasztott karakterláncok és iterálható objektumok is elfogadottak. `"all"` az összes felderített fordítási nyelvet ellenőrzi. |
| `root_dir` | `str` | `"."` | Egyetlen ellenőrzési cél projektgyökér-könyvtára. Figyelmen kívül marad, ha meg van adva a `root_dirs` vagy a `groups` . |
| `markdown` | `bool` | `False` | Markdown- és MDX-forrásfájlok bevonása. |
| `notebook` | `bool` | `False` | Jupyter-jegyzetfüzetek forrásfájljainak bevonása. |
| `images` | `bool` | `False` | A fordítási beállításokkal való kompatibilitás érdekében fenntartva. A képekre mutató hivatkozásokat a Markdown-fájlokból ellenőrzi. |
| `translations_dir` | `str \| None` | `None` | Egyéni szövegfordítási kimeneti könyvtár. A relatív útvonalak az egyes gyökérkönyvtárakhoz képest értendők. |
| `include` | `Iterable[str] \| None` | `None` | A megadott globminták bármelyikének megfelelő forrásútvonalak bevonása. |
| `exclude` | `Iterable[str] \| None` | `None` | A megadott globminták bármelyikének megfelelő forrásútvonalak kizárása. A beágyazott kimeneti fa automatikusan ki van zárva. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Több gyökérkönyvtár, amelyek ugyanazokkal a kimeneti beállításokkal rendelkeznek. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Explicit `(root_dir, translations_dir)` párok. Elsőbbséget élvez a következővel szemben: `root_dirs`. |
| `changed_from` | `str \| None` | `None` | Git-hivatkozás, amely az ellenőrzést a módosult forrásfájlokra korlátozza. |
| `readme_only` | `bool` | `False` | Csak a következőt ellenőrzi: `README.md` az egyes forrásgyökér-könyvtárakon belül. Ha nincs forrás-README, a rendszer hibát jelez. `ValueError`. |
| `output_format` | `str` | `"text"` | Az ellenőrzés kimeneti formátuma. A támogatott értékek: `"text"`, `"github"`, és `"json"`. |
| `fail_on_warnings` | `bool` | `False` | A figyelmeztetéseket a hibák mellett sikertelen eredménynek tekinti. |
| `debug` | `bool` | `False` | Hibakeresési naplózás engedélyezése. |
| `save_logs` | `bool` | `False` | DEBUG-szintű naplófájlok mentése a gyökér `logs/` könyvtár alá. |

Ha a(z) `markdown`, `notebook`, vagy a `images` egyik sincs beállítva, az API a Markdown-fájlokat, a jegyzetfüzeteket, valamint az alkalmazható kép-hivatkozásokat ellenőrzi. Az ellenőrzés nem hív meg LLM-szolgáltatót, és nem igényel API-kulcsokat.

A JSON-ellenőrzési kimenet a következőt használja: `co-op.translation.verification.v1`. A jelentés tartalmazza a
feloldott forrásfájlokat és nyelveket, az állapot- és problémaszámokat, továbbá az alábbiakról szóló logikai értékeket:
a forrás aktualitása, a Markdown szerkezete, a feltételezett teljesség, a védett
literálok és a hivatkozások; ezeket strukturált problémarekordok követik. A hiányzó blokkok,
az ismétlődő blokkok és a gyanúsan le nem fordított prózaszöveg felismerése determinisztikus
heurisztikákat használ. Ezek az ellenőrzések a valószínűsíthető sérüléseket vagy hiányokat jelzik; nem mérik
a nyelvi helyességet vagy a stilisztikai minőséget.

## Konfigurációs követelmények

A szolgáltató által végzett fordítási API-k használatához a fordítás előtt konfigurálni kell a szolgáltatót:

- A Markdown- és jegyzetfüzet-fordításhoz LLM-szolgáltató szükséges. Konfigurálja az Azure OpenAI, az OpenAI vagy az Anthropic szolgáltatást.
- A képfordítás a [beállított képszolgáltatót használja](configuration.md#azure-ai-vision).
- `run_translation` a projektfordítás megkezdése előtt egyszerű kapcsolódási ellenőrzéseket végez.
- Az ügynök által támogatott `start_*_agent_translation` és `finish_*_agent_translation` API-k nem hívják meg a Co-op Translator LLM-szolgáltatóit. Az előkészített darabokat a gazdaalkalmazás vagy az MCP-ügynök fordítja le.
- `rewrite_markdown_paths`, `rewrite_notebook_paths`, valamint a `run_review` determinista módon működnek, és nem igényelnek szolgáltatói hitelesítő adatokat.

Szükséges Azure OpenAI-változók:

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Szükséges OpenAI-változók:

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

Szükséges Anthropic-változók:

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` és a `ANTHROPIC_MAX_TOKENS` nem kötelező. A Co-op Translator 0.22.0-s verziójától kezdve minden szolgáltató esetén alapértelmezés szerint a Microsoft Agent Framework az ügyfélkönyvtár. A Semantic Kernel átmenetileg továbbra is kiválasztható a(z) `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`használatával, de ez elavulási figyelmeztetést eredményez; a fokozatos eltávolítási tervet lásd a következő oldalon: [konfiguráció](configuration.md#model-client-backend) .

A képek alapértelmezés szerint a következőt használják: [GPT-6.1 Terra az Azure OpenAI-ban](azure-ai-setup.md#translate-images-with-azure-openai). Ha helyette külön OCR-t szeretne használni, konfigurálja a Document Intelligence Read szolgáltatást az alábbiak szerint.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` determinisztikus, és nem igényel LLM- vagy Azure AI Vision-konfigurációt.

## Viselkedési megjegyzések

- A tartalomfordítási API-k különválasztják a fordítást a projektútvonalak átírásától. Hívd meg a `rewrite_markdown_paths` vagy `rewrite_notebook_paths` metódust kifejezetten, ha a lefordított tartalom projektrelatív hivatkozásait egy célhelyhez kell igazítani.
- A projektkoordinációs API-k projektviselkedést adnak a tartalomfordításhoz, beleértve a fájlok felderítését, az írást, az útvonalak átírását, a metaadatokat, a tisztítást és az opcionális felelősségkizáró nyilatkozatokat.
- `run_translation` ugyanazt a Rich-alapú jelentéskészítő eszközt használva jeleníti meg az előrehaladást és a becslések összegzését, mint a CLI. Nem interaktív kimenet esetén egyszerű szövegre vált.
- `dry_run=True` virtuális README-frissítések használatával számítja ki a becsléseket, de nem írja át a README-t vagy a fordítási fájlokat.
- `groups` feldolgozása egymás után történik. A munka megkezdése előtt egyetlen összesített becslés jelenik meg.
- Képfordítás kiválasztásakor a hiányzó Vision-konfiguráció hibát vált ki a fordítás megkezdése előtt.
- A meglévő, aliasokon alapuló nyelvi mappákat felismeri, és a futtatás részeként átnevezheti a kanonikus nyelvi mappanevekre.
- `run_review` hibát jelez, ha hiányoznak a lefordított fájlok vagy a fordítási metaadatok, illetve ha azok elavultak, továbbá hibás a Markdown-front matter/kódblokkok, illetve érvénytelen a lefordított notebook JSON-ja.
- `run_review` alapértelmezés szerint figyelmeztetésként jelzi a hiányzó helyi Markdown- és képhivatkozási célpontokat.

## Belső hívási útvonal

Az API a CLI által is használt alapvető megvalósításra delegál:

Fordítás:

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`vagy `translate_image_content` memóriában történő fordításhoz.
2. `co_op_translator.api.translation.rewrite_markdown_paths` vagy `rewrite_notebook_paths` kifejezett útvonal-utófeldolgozáshoz.
3. `co_op_translator.api.translation.run_translation` a teljes projektkoordinációhoz.
4. `co_op_translator.config.Config`, `LLMConfig`és `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. Célzott projektfordítási mixinek Markdownhoz, notebookokhoz és képekhez.
8. Markdown-, notebook-, szöveg- és képfordítók a(z) alatt `co_op_translator.core`.

Ellenőrzés:

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. A determinisztikus ellenőrzések a(z) alatt `co_op_translator.review.checks`

A következő osztályok hasznosak a karbantartók számára, de nem részei a csomagszintű stabil API-nak.

| Osztály | Modul | Feladatkör |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | Koordinálja a projektszintű fordítást, a könyvtárkezelést, a nyelvenkénti metaadatok normalizálását, valamint a Markdown-, notebook- és képfordítók meghívását. |
| `TranslationManager` | `co_op_translator.core.project.translation` | Elvégzi a Markdown-fájlok, notebookok és képek aszinkron feldolgozását, az elavult elemek felismerését és a fordítási metaadatok frissítését. |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | Koordinálja a Markdown-fájlok beolvasását, a tartalom fordítását, az útvonalak átírását, a metaadatok és felelősségkizáró nyilatkozatok kezelését, valamint a fájlok írását. |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | Koordinálja a notebookfájlok beolvasását, a Markdown-cellák fordítását, az útvonalak átírását, a metaadatok és felelősségkizáró nyilatkozatok kezelését, valamint a fájlok írását. |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | Koordinálja a forrásképek felderítését, a képek fordítását, a kimeneti útvonalakat, a metaadatokat és a fájlok írását. |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | Megkeresi a lefordított Markdown-fájlpárokat, kiértékeli a fordítás minőségét, és beolvassa az alacsony megbízhatóságú fordítások javítási munkafolyamataihoz szükséges megbízhatósági metaadatokat. |
| `ReviewRunner` | `co_op_translator.review.runner` | Koordinálja a forrásfájlok, a célnyelvek és a konfigurált fordítási gyökérkönyvtárak determinisztikus ellenőrzését. |
| `ReviewTarget` | `co_op_translator.review.targets` | Leír egy forrás-gyökérkönyvtárat és az ahhoz tartozó gyökérkönyvtárban ellenőrzött fordítási kimeneti könyvtárat. |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | Felismeri az örökölt alias nyelvi mappákat, és előkészíti a kanonikus BCP 47 mappákra történő áttelepítési terveket. |
| `Config` | `co_op_translator.config.base_config` | Betölti a `.env` fájlokat, és ellenőrzi, hogy a szükséges LLM- és az opcionális Vision-szolgáltatók konfigurálva vannak-e. |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | Automatikusan felismeri az Azure OpenAI, az OpenAI vagy az Anthropic szolgáltatót, ellenőrzi a szükséges környezeti változókat, és kapcsolatellenőrzést futtat a szolgáltatóval. |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | Felismeri a kiválasztott képszolgáltatót, és kapcsolatellenőrzést futtat a képfordításhoz. |