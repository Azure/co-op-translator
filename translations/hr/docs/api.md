# Python API

Stabilni javni Python API izvozi se iz `co_op_translator.api`. Većina integracija koristi jedan od ovih tijekova rada:

| Scenarij | Koristite ovo kada | Glavni API-ji |
| --- | --- | --- |
| Prevesti pojedinačne datoteke ili dokumente | Vaša aplikacija čita izvorni sadržaj, poziva Co-op Translator radi prijevoda i odlučuje gdje će spremiti rezultat. | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Pripremiti sadržaj za prijevod putem host-agenta | Vaš MCP host ili aplikacijski model prevest će segmente, a Co-op Translator obavit će segmentiranje i rekonstrukciju. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Prevesti cijelo spremište | Želite da se Python API ponaša poput CLI-ja i upravlja otkrivanjem, izlaznim putanjama, metapodacima, čišćenjem i zapisivanjem. | `run_translation` |

Većina modula niže razine unutar `core`, `config`, `review`, kao i `utils` detalji su implementacije koje koriste ove ulazne točke API-ja.

MCP klijenti koriste isti javni API putem [MCP poslužitelj](mcp.md). Ovu stranicu koristite pri izravnom pozivanju Pythona, a vodič za MCP kada Co-op Translator izlažete agentu ili uređivaču. Ako odlučujete između CLI-ja, Python API-ja i MCP-a, započnite s odjeljkom [Odaberite tijek rada](workflows.md).

## Prvi tijek rada s API-jem

Započnite ovdje ako Co-op Translator pozivate iz Python koda:

1. Konfigurirajte pružatelja LLM-a kako je opisano u odjeljku [Konfiguracija](configuration.md), osim ako samo pripremate segmente Markdowna ili bilježnice za prijevod putem host-agenta.
2. Odlučite upravlja li vaša aplikacija datotečnim U/I/O-om.
3. Koristite API-je za sadržaj kada vaša aplikacija čita i zapisuje pojedinačne datoteke.
4. Koristite `run_translation` kada Co-op Translator treba obraditi spremište kao CLI.
5. Koristite `run_review` nakon prijevoda ako su vam potrebne determinističke provjere u automatizaciji.

| Cilj | API za početak |
| --- | --- |
| Prevesti jedan Markdown niz ili datoteku | `translate_markdown_content` |
| Prevesti sadržaj jedne bilježnice | `translate_notebook_content` |
| Prevesti jednu sliku | `translate_image_content` |
| Prepustiti host-agentu prijevod Markdown ili notebook segmenata | `start_markdown_agent_translation` ili `start_notebook_agent_translation` |
| Prepisati prevedene poveznice nakon odabira izlazne putanje | `rewrite_markdown_paths` ili `rewrite_notebook_paths` |
| Prevesti cijelo spremište | `run_translation` |
| Pregledati prevedeni izlaz | `run_review` |

## Scenarij 1: Prevođenje pojedinačnih datoteka ili dokumenata

Koristite ovaj tijek rada kada već imate datoteku, međuspremnik uređivača, sadržaj bilježnice, MCP zahtjev ili ulaz iz prilagođenog cjevovoda. Vaš kod upravlja datotečnim U/I/O-om:

1. Pročitajte izvorni sadržaj.
2. Pozovite API za prijevod sadržaja.
3. Po želji pozovite API za prepisivanje putanja ako će prevedeni sadržaj biti zapisan u mapu prijevoda projekta.
4. Spremite ili vratite rezultat iz svoje aplikacije.

API-ji za prijevod sadržaja ne otkrivaju projekte, ne zapisuju metapodatke, ne dodaju izjave o odricanju odgovornosti i ne prepisuju automatski poveznice.

### Markdown datoteka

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

Ako prevedeni Markdown neće biti smješten u strukturu projekta Co-op Translator, preskočite `rewrite_markdown_paths` i spremite prevedeni niz izravno.

### Datoteka bilježnice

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

`translate_notebook_content` prevodi Markdown ćelije i čuva ćelije koje nisu Markdown. Prepisivanje putanja primjenjuje se samo na Markdown ćelije.

### Slikovna datoteka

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

`translate_image_content` čita izvornu sliku i vraća prikazanu datoteku `PIL.Image.Image`. Ne zapisuje metapodatke prevedene slike.

## Scenarij 2: Prevođenje cijelog spremišta

Koristite ovaj tijek rada kada želite da se Python API ponaša poput `translate` CLI-ja. `run_translation` otkriva podržane datoteke, prevodi odabrane vrste sadržaja, prepisuje putanje, zapisuje izlazne datoteke, ažurira metapodatke i obavlja zadatke održavanja prijevoda kao što je čišćenje.

`run_translation` preporučena je ulazna točka za orkestraciju projekta. `translate_project` izvozi se kao pseudonim kompatibilnosti s istim ponašanjem.

Prevedite Markdown datoteke u trenutačnom spremištu na korejski i japanski:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

Prevedite samo bilježnice iz određenog korijena projekta:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

Pregledajte opseg prijevoda bez zapisivanja datoteka:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

Za pokretanje agenta navedite izričite postavke izvora, izlaza, otkrivanja i konteksta:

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

`source` i `output` pseudonimi su za `root_dir` i `translations_dir`.
Zajednički razrješivač putanja automatski isključuje izlazni direktorij ugniježđen
unutar izvora. Niz konteksta ili UTF-8 datoteka konteksta umeće se nakon
obveznih pravila za očuvanje sintakse, a prije izvornog sadržaja.

Istodobno prevodite tekstualne datoteke unutar svake faze prijevoda:

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` mora biti pozitivan cijeli broj, a zadana je vrijednost `1`. Ograničava broj aktivnih
datotečnih/jezičnih zadataka, uključujući zastarjele prijevode i jezike samo s README-om.
Slike zadržavaju postojeću istodobnost, a korijeni i grupe i dalje se pokreću
uzastopno. Odaberite ograničenje koje odgovara kvotama vašeg pružatelja; ovo nije
ograničivač broja zahtjeva u minuti. Rezultati ostaju povezani s ulaznim parom
datoteke/i jezika čak i kada zadaci završe drugim redoslijedom.

Bilježite strukturirane događaje napretka za integraciju:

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

Događaji koriste verzioniranu shemu `co-op.translation.event.v1`. Integracije bi se trebale
oslanjati na stabilna polja kao što su `type` i `stage_key`, a ne na tekst
konzole namijenjen korisnicima ni na `stage_label`. Svaki događaj sadrži `schema`, `type`,
`run_id`, kao i `timestamp`; polja specifična za vrstu uključuju datoteku i jezik,
blok za ponovni pokušaj i broj pokušaja, napredak faze, procjene te konačne brojeve prevedenih i
neuspjelih stavki. Događaji ne sadrže vjerodajnice pružatelja, upite ni
sadržaj prevedenih dokumenata.

Kada je postavljeno `plan_json_path` , plan koristi
`co-op.translation.plan.v1`. Bilježi razriješene putanje, uključne i isključne
uzorke, jezike, nove/zastarjele/trenutačne parove datoteka i jezika, procjene te
je li potreban pristup pružatelju. Plan s više korijena sadrži `plans`
niz zapisa za svaki korijen.

Prevedite više korijena sadržaja jednim pozivom:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

Zapišite prijevode u izričite izlazne grupe:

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

Koristite rezervirano mjesto po jeziku kada svaki jezik treba imati ugniježđeni poddirektorij:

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

Ako ništa od ovoga nije `markdown`, `notebook`postavljeno, odnosno `images` API prevodi sve podržane vrste: Markdown, bilježnice i slike.

<a id="configure-markdown-recovery-models"></a>

**Konfiguriranje modela za oporavak Markdowna**

Proslijedite nazive implementacija iz prvog konfiguriranog resursa Azure OpenAI da biste odabrali
primarni model i model za oporavak za pokretanje prijevoda u Pythonu.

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

Ako primarna implementacija dvaput ne prođe provjere izlaza segmenta, Co-op
Translator jednom koristi implementaciju za oporavak za taj segment. Ako je prevoditelj
provjerio početak segmenta, šalje samo nedostajući dio. Ograničenje se
primjenjuje na sve datoteke i grupe u ovom pokretanju. Kada se zatraži više jezika,
ograničenje se ravnomjerno dijeli, a dodatni se pozivi dodjeljuju redoslijedom
zahtjeva. Ako broj jezika premašuje ograničenje, svaki jezik može koristiti jedan poziv
dok god u pokretanju ima preostalih poziva.

Kada provjera položaja poveznica ili koda ne uspije, ponovni pokušaj prevodi uređive
tekstne fragmente, ponovno ih sastavlja u izvorni Markdown i provjerava
rezultat. Uz izričito usmjeravanje modela za Markdown, provjera čuva izvorni
redoslijed zaštićenih oznaka poveznica i koda u svakom retku te odbacuje novi
Markdown kod dodan izvan tih oznaka.

### Sačuvajte prihvaćene ljudske izmjene pomoću pružatelja stanja prijevoda

Co-op Translator prema zadanim postavkama nastavlja rad na razini datoteke. Dovršene datoteke s
podudarnim sažetcima izvora preskaču se, a datoteke s pogreškama ponovno se pokušavaju u sljedećem
pokretanju. Kada je Markdown izvor zastario, ponovno se generira cijela prevedena datoteka.
Trajno pohranjeno stanje za nastavak rada na razini blokova trenutačno nije dostupno. Integracije s hostom
mogu neobavezno proslijediti `TranslationStateProvider` radi očuvanja ljudskih
izmjena u izvornim blokovima koji se nisu promijenili.

Pružatelj daje posljednji prihvaćeni par izvora i/cilja te bilježi svaki novi
kandidat. Za prihvaćanje je odgovorna integracija — primjerice,
nakon spajanja zahtjeva za povlačenje prijevoda:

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

Za Markdown datoteke s valjanom prihvaćenom osnovnom verzijom Co-op Translator poravnava
Markdown blokove najviše razine. Nepromijenjeni izvorni blokovi ponovno koriste trenutačne prevedene
blokove, uključujući ljudske izmjene; promijenjeni ili dodani izvorni blokovi šalju se
na prijevod; izbrisani izvorni blokovi uklanjaju se. Ako je poravnanje dvosmisleno,
struktura ciljnog teksta promijenjena, prijevod bloka nije valjan ili osnovna verzija
nije dostupna, Co-op Translator sigurno se vraća na postojeći postupak
prevođenja cijele datoteke.

Ovaj API pohranjuje stanje prijevoda dokumenta, a ne međudokumentnu memoriju
prijevoda fraza ili segmenata. Trenutačno se primjenjuje na prijevod Markdown
projekata. Ponašanje za bilježnice i slike ostaje nepromijenjeno. Prosljeđivanje `update=True`
i dalje pokreće potpunu ponovnu generaciju.

Ako se jedna ili više datoteka ne mogu prevesti, `run_translation` izaziva
`PartialTranslationError` nakon dovršetka tijeka rada projekta umjesto da
prijavi uspješno pokretanje s nedostajućim izlazom. Njegova polja `translated`, `failed`,
i `errors` opisuju djelomični rezultat. Integracije bi za datoteke s pogreškama trebale zadržati
prethodno prihvaćeno stanje prijevoda.

## Pregled prevedenog izlaza

`run_review` pokreće determinističke provjere prijevoda bez vjerodajnica za LLM ili Vision.

!!! napomena „Beta”
    `run_review` beta je verzija determinističkog API-ja za pregled. Ne poziva pružatelje modela niti zapisuje datoteke, no provjere i sheme problema mogu se mijenjati.

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

Nakon prijevoda samo README datoteka upotrijebite isti opseg za pregled:

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` pregledava samo `README.md` unutar svakog konfiguriranog izvornog korijena,
uključujući prilagođene `groups` i izlazne direktorije. Ostali dokumenti i ugniježđene
datoteke README isključene su. Ako nedostaje izvorna datoteka README, javlja se `ValueError`; neuspješne
provjere prijevoda izazivaju `RuntimeError`.

Pregledajte samo datoteke promijenjene u odnosu na osnovnu referencu i ispišite izlaz u formatu GitHuba:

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

## Primjeri API-ja za kopiranje i lijepljenje

Prevedite Markdown sadržaj bez zapisivanja datoteka:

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

Prije slanja teksta modelu, prijevod Markdowna štiti ograđene blokove koda, uvučeni i umetnuti kod, HTTP(S) URL-ove,
odredišta sidara na GitHubu, odredišta Markdown poveznica i slika te HTML atribute. Vidljive oznake poveznica, HTML tekst i okolna proza ostaju prevodivi. Smjestite nazive varijabli okruženja, naredbe ljuske, putanje datoteka i programske identifikatore u
`href`/`src` odredišta fragmenata na GitHubu, odredišta Markdown poveznica i slika te HTML atribute prije slanja teksta modelu. Vidljive oznake poveznica, HTML tekst i okolna proza ostaju prevodivi. Smjestite nazive varijabli okruženja, naredbe ljuske, putanje datoteka i programske identifikatore u
okolna proza ostaju prevodivi. Smjestite nazive varijabli okruženja, naredbe ljuske, putanje datoteka i programske identifikatore u
Smjestite nazive varijabli okruženja, naredbe ljuske, putanje datoteka i programske identifikatore u
raspone ili navedite izričite upute za očuvanje putem `context` ili
`context_file`.

Prevedite i prepišite Markdown poveznice:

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

Prevedite spremište iz Pythona:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

Prevedite više korijena:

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

Sačuvajte pojmove iz pojmovnika:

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

## Javne ulazne točke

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

## API-ji za prijevod sadržaja

API-ji za prijevod sadržaja namijenjeni su integracijama koje već imaju sadržaj u memoriji, kao što su proširenje uređivača, MCP alat, procesor bilježnica ili prilagođeni cjevovod.

| Funkcija | Ulaz | Izlaz | Datotečni U/I/O | Napomene |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | Ne | Asinkrono. Prevodi samo Markdown sadržaj. Ne prepisuje poveznice, ne zapisuje metapodatke ni ne dodaje izjave o odricanju odgovornosti. |
| `translate_notebook_content` | JSON bilježnice `str` ili `dict` | JSON bilježnice `str` | Ne | Asinkrono. Prevodi Markdown ćelije i čuva ćelije koje nisu Markdown. Ne prepisuje poveznice, ne zapisuje metapodatke ni ne dodaje izjave o odricanju odgovornosti. |
| `translate_image_content` | Putanja slike | `PIL.Image.Image` | Čita samo izvornu sliku | Sinkrono. Izdvaja i prevodi tekst na slici, a zatim vraća prikazanu sliku. Ne sprema metapodatke prevedene slike. |

`translate_markdown_content` i `translate_notebook_content` prihvaćaju neobavezni `source_path` putem svojih opcija. Putanja se prosljeđuje prevoditelju kao kontekst; pozivatelji su i dalje odgovorni za sva preoblikovanja putanje specifična za projekt nakon prijevoda.

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

Iste se opcije mogu proslijediti i kao rječnici:

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## API-ji za prijevod uz pomoć agenta

API-ji uz pomoć agenta ne pozivaju konfiguriranog pružatelja LLM-a iz Co-op Translatora. Pripremaju dijelove Markdowna ili bilježnice koje će prevesti agent domaćin, a zatim ponovno sastavljaju konačni sadržaj iz prevedenih dijelova.

| Funkcija | Namjena |
| --- | --- |
| `start_markdown_agent_translation` | Vraća samostalni Markdown zadatak s dijelovima, upitima i stanjem za ponovno sastavljanje. |
| `finish_markdown_agent_translation` | Ponovno sastavlja Markdown iz zadatka i dijelova koje je preveo agent domaćin. |
| `start_notebook_agent_translation` | Vraća zadatak za bilježnicu s dijelovima ćelija Markdowna za prijevod agenta domaćina. |
| `finish_notebook_agent_translation` | Ponovno sastavlja JSON bilježnice uz očuvanje ćelija koda, izlaza i metapodataka. |

Ovaj je tijek rada prvenstveno namijenjen MCP domaćinima. Ako vam je potreban prijevod produkcijskog repozitorija, pri čemu Co-op Translator upravlja pozivima pružatelja, upotrijebite `translate_markdown_content`, `translate_notebook_content`, ili `run_translation`.

## API-ji za preoblikovanje putanja

API-ji za preoblikovanje putanja ne obavljaju prijevod. Ažuriraju putanje poveznica i frontmattera nakon što pozivatelji utvrde izvornu putanju, prevedenu ciljnu putanju i strukturu projekta.

| Funkcija | Opseg | Napomene |
| --- | --- | --- |
| `rewrite_markdown_paths` | Tijelo Markdowna i frontmatter | Preoblikuje Markdown poveznice i podržana polja putanja u frontmatteru za prevedeno odredište. |
| `rewrite_notebook_paths` | Ćelije Markdowna u JSON-u bilježnice | Primjenjuje preoblikovanje putanja Markdowna na svaku ćeliju Markdowna, a ćelije koje nisu Markdown ostavlja nepromijenjenima. |

Argument `policy` može biti rječnik sa sljedećim poljima:

| Polje | Obavezno | Namjena |
| --- | --- | --- |
| `language_code` | Da | Kôd ciljnog jezika, kao što je `"ko"` ili `"pt-BR"`. |
| `root_dir` | Ne | Korijenska mapa izvornog projekta. Zadana je vrijednost `"."`. |
| `translations_dir` | Ne | Izlazna mapa za prijevod teksta. Zadana je vrijednost `translations` unutar `root_dir`. |
| `translated_images_dir` | Ne | Izlazna mapa za prevedene slike. Zadana je vrijednost `translated_images` unutar `root_dir`. |
| `translation_types` | Ne | Omogućene vrste prijevoda. Zadane su Markdown, bilježnice i slike. |
| `lang_subdir` | Ne | Neobavezna podmapa unutar svake jezične mape. |

## Parametri prijevoda projekta

| Parametar | Vrsta | Zadano | Namjena |
| --- | --- | --- | --- |
| `language_codes` | `str` | Obavezno | Kodovi ciljnih jezika odvojeni razmacima, kao što su `"ko ja fr"`, ili `"all"`. Alias kodovi normaliziraju se na kanonske vrijednosti BCP 47. |
| `root_dir` | `str` | `"."` | Korijenska mapa projekta za jedan cilj prijevoda. Zanemaruje se kada su zadani `root_dirs` ili `groups` . |
| `source` | `str \| Path \| None` | `None` | Alias za `root_dir` za jedan cilj prijevoda. |
| `update` | `bool` | `False` | Izbriši i ponovno stvori postojeće prijevode za odabrane jezike. |
| `images` | `bool` | `False` | Uključi prijevod slika s pomoću [konfiguriranog pružatelja](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | Uključi prijevod Markdowna. |
| `notebook` | `bool` | `False` | Uključi prijevod Jupyterovih bilježnica. |
| `debug` | `bool` | `False` | Omogući zapisivanje zapisnika za otklanjanje pogrešaka. |
| `save_logs` | `bool` | `False` | Spremi datoteke zapisnika razine DEBUG u mapu `logs/` u korijenskoj mapi. |
| `yes` | `bool` | `True` | Automatski potvrdi upite za programsku upotrebu i CI. |
| `add_disclaimer` | `bool` | `False` | Dodaj izjave o strojnom prijevodu u prevedene datoteke Markdowna i bilježnice. |
| `translations_dir` | `str \| None` | `None` | Prilagođena izlazna mapa za prijevod teksta. Relativne se putanje razrješavaju u odnosu na svaki korijen. |
| `output` | `str \| Path \| None` | `None` | Alias za `translations_dir`. |
| `image_dir` | `str \| None` | `None` | Prilagođena izlazna mapa za prevedene slike. Relativne se putanje razrješavaju u odnosu na svaki korijen. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Više korijenskih mapa koje dijele iste izlazne postavke. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Izričiti `(root_dir, translations_dir)` parovi. Imaju prednost pred `root_dirs`. |
| `repo_url` | `str \| None` | `None` | URL repozitorija koji se upotrebljava pri prikazivanju uputa za jezičnu tablicu README-a. |
| `glossaries` | `Iterable[str] \| None` | `None` | Pojmovi iz glosara koje treba sačuvati tijekom prijevoda. Duplikati i prazni pojmovi normaliziraju se. |
| `dry_run` | `bool` | `False` | Procijeni opseg prijevoda i pregledaj ponašanje migracije bez zapisivanja datoteka. |
| `concurrency` | `int` | `1` | Maksimalan broj istodobnih datoteka teksta/prijevoda jezika unutar svake faze. Mora biti pozitivan cijeli broj; ne mijenja istodobnost prijevoda slika. |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | Neobavezni nazivi implementacija Azurea i proračun za cijelo izvođenje za oporavak dijelova Markdowna. |
| `include` | `Iterable[str] \| None` | `None` | Uključi izvorne putanje koje odgovaraju bilo kojem zadanom glob uzorku. |
| `exclude` | `Iterable[str] \| None` | `None` | Isključi izvorne putanje koje odgovaraju bilo kojem zadanom glob uzorku. Razriješeno izlazno stablo uvijek se isključuje ako je ugniježđeno unutar izvora. |
| `context` | `str \| None` | `None` | Smjernice za terminologiju i stil koje se primjenjuju nakon obaveznih sintaktičkih pravila. |
| `context_file` | `str \| Path \| None` | `None` | Datoteka UTF-8 koja sadrži kontekst prijevoda. Kada je zadano i `context` , sadržaj datoteke dodaje se nakon njega. |
| `progress_callback` | `Callable \| None` | `None` | Prima `co-op.translation.event.v1` objekte. |
| `json_events_path` | `str \| Path \| None` | `None` | Zapisuje događaje napretka u obliku NDJSON. Onemogućeno tijekom probnog pokretanja. |
| `plan_json_path` | `str \| Path \| None` | `None` | Zapisuje `co-op.translation.plan.v1` plan, uključujući i tijekom probnog pokretanja. |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | Neobavezni prilagodnik za trajno spremanje prihvaćene osnovne verzije i kandidata za inkrementalna ažuriranja Markdowna. Ako se izostavi, zadržava se postojeće ponašanje obrade cijele datoteke. |

## Parametri pregleda

`run_review` namjerno zrcali potpis funkcije `run_translation` kad god je to moguće, kako bi automatizacija mogla uz minimalno grananje prelaziti između tijekova rada za prijevod i pregled.

| Parametar | Vrsta | Zadano | Namjena |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | Jezične mape za pregled. Prihvaćaju se nizovi razdvojeni razmacima i iterabilni objekti. `"all"` pregledava svaki otkriveni jezik prijevoda. |
| `root_dir` | `str` | `"."` | Korijenska mapa projekta za jedan cilj pregleda. Zanemaruje se kada su zadani `root_dirs` ili `groups` . |
| `markdown` | `bool` | `False` | Uključi izvorne datoteke Markdown i MDX. |
| `notebook` | `bool` | `False` | Uključi izvorne datoteke Jupyterovih bilježnica. |
| `images` | `bool` | `False` | Rezervirano radi usklađenosti s opcijama prijevoda. Reference na slike u poveznicama provjeravaju se iz Markdowna. |
| `translations_dir` | `str \| None` | `None` | Prilagođena izlazna mapa za prijevod teksta. Relativne se putanje razrješavaju u odnosu na svaki korijen. |
| `include` | `Iterable[str] \| None` | `None` | Uključi izvorne putanje koje odgovaraju bilo kojem zadanom glob uzorku. |
| `exclude` | `Iterable[str] \| None` | `None` | Isključi izvorne putanje koje odgovaraju bilo kojem zadanom glob uzorku. Ugniježđeno izlazno stablo automatski se isključuje. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Više korijenskih mapa koje dijele iste izlazne postavke. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Izričiti `(root_dir, translations_dir)` parovi. Imaju prednost pred `root_dirs`. |
| `changed_from` | `str \| None` | `None` | Git referenca koja ograničava pregled na izmijenjene izvorne datoteke. |
| `readme_only` | `bool` | `False` | Pregledaj samo `README.md` unutar svakog izvornog korijena. Ako izvorni README nedostaje, javlja se pogreška `ValueError`. |
| `output_format` | `str` | `"text"` | Izlazni format pregleda. Podržane su vrijednosti `"text"`, `"github"`, i `"json"`. |
| `fail_on_warnings` | `bool` | `False` | Tretiraj upozorenja kao neuspjehe, uz pogreške. |
| `debug` | `bool` | `False` | Omogući zapisivanje zapisnika za otklanjanje pogrešaka. |
| `save_logs` | `bool` | `False` | Spremi datoteke zapisnika razine DEBUG u mapu `logs/` u korijenskoj mapi. |

Ako nijedna od vrijednosti `markdown`, `notebook`, ili `images` nije zadana, API pregledava Markdown, bilježnice i reference na poveznice sa slikama gdje je to primjenjivo. Pregled ne poziva pružatelja LLM-a i ne zahtijeva API ključeve.

JSON izlaz pregleda upotrebljava `co-op.translation.verification.v1`. Izvještava o
razriješenim izvornim datotekama i jezicima, broju statusa i problema, logičkim vrijednostima za
aktualnost izvora, strukturu Markdowna, prividnu cjelovitost, zaštićene
literalne vrijednosti i poveznice, a zatim slijede strukturirani zapisi problema. Otkrivanje nedostajućih blokova,
dupliciranih blokova i sumnjivog neprevedenog teksta koristi determinističke
heuristike. Te provjere označavaju vjerojatna oštećenja ili izostavljanja; ne mjere
jezičnu ispravnost ni kvalitetu stila.

## Zahtjevi za konfiguraciju

Prije prevođenja API-ji koji upotrebljavaju pružatelja zahtijevaju konfiguraciju pružatelja:

- Za prijevod Markdowna i bilježnica potreban je pružatelj LLM-a. Konfigurirajte Azure OpenAI, OpenAI ili Anthropic.
- Za prijevod slika upotrebljava se [konfigurirani pružatelj slika](configuration.md#azure-ai-vision).
- `run_translation` obavlja lagane provjere povezivosti prije početka prijevoda projekta.
- API-ji uz pomoć agenta `start_*_agent_translation` i `finish_*_agent_translation` ne pozivaju pružatelje LLM-a Co-op Translatora. Aplikacija domaćin ili MCP agent prevodi pripremljene dijelove.
- `rewrite_markdown_paths`, `rewrite_notebook_paths`, a `run_review` deterministički su i ne zahtijevaju vjerodajnice pružatelja.

Obavezne varijable za Azure OpenAI:

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Obavezne varijable za OpenAI:

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

Obavezne varijable za Anthropic:

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` i `ANTHROPIC_MAX_TOKENS` neobavezni su. Microsoft Agent Framework zadani je klijent modela za sve pružatelje od Co-op Translatora 0.22.0 nadalje. Semantic Kernel i dalje se može privremeno odabrati s pomoću `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`, no to će izazvati upozorenje o zastarijevanju; pogledajte [konfiguraciju](configuration.md#model-client-backend) za plan postupnog uklanjanja.

Slike prema zadanim postavkama upotrebljavaju [GPT-6.1 Terra na Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Umjesto toga, za upotrebu zasebnog OCR-a konfigurirajte Document Intelligence Read na sljedeći način.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` deterministički je i ne zahtijeva konfiguraciju LLM-a ni Azure AI Visiona.

## Napomene o ponašanju

- API-ji za prevođenje sadržaja odvajaju prevođenje od prepisivanja putanja projekta. Pozovite `rewrite_markdown_paths` ili `rewrite_notebook_paths` izričito kada je potrebno prilagoditi poveznice relativne u odnosu na projekt ciljnoj lokaciji u prevedenom sadržaju.
- API-ji za orkestraciju projekata dodaju ponašanje na razini projekta prevođenju sadržaja, uključujući otkrivanje datoteka, zapisivanje, prepisivanje putanja, metapodatke, čišćenje i neobavezna odricanja od odgovornosti.
- `run_translation` ispisuje sažetke napretka i procjena putem istog izvjestitelja temeljenog na Richu koji upotrebljava CLI. U neinteraktivnom načinu rada ispis se prebacuje na običan tekst.
- `dry_run=True` izračunava procjene pomoću virtualnih ažuriranja README datoteke, ali ne zapisuje README ni datoteke prijevoda.
- `groups` obrađuju se sekvencijalno. Prije početka rada ispisuje se jedna objedinjena procjena.
- Kada je odabrano prevođenje slika, nedostajuća konfiguracija Visiona uzrokuje pogrešku prije početka prevođenja.
- Otkrivaju se postojeće mape jezika temeljene na aliasima i tijekom izvođenja mogu se migrirati u kanonske nazive mapa jezika.
- `run_review` prijavljuje pogrešku ako nedostaju prevedene datoteke, nedostaju metapodaci prijevoda ili su zastarjeli, ako je neispravno oblikovan Markdown frontmatter/blokovi koda ili JSON prevedene bilježnice nije valjan.
- `run_review` prema zadanim postavkama prijavljuje upozorenja za nedostajuća lokalna odredišta poveznica u Markdownu i na slikama.

## Interni tijek poziva

API delegira na istu temeljnu implementaciju koju upotrebljava CLI:

Prevođenje:

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`, ili `translate_image_content` za prevođenje u memoriji.
2. `co_op_translator.api.translation.rewrite_markdown_paths` ili `rewrite_notebook_paths` za izričitu naknadnu obradu putanja.
3. `co_op_translator.api.translation.run_translation` za potpunu orkestraciju projekta.
4. `co_op_translator.config.Config`, `LLMConfig`, i `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. Namjenski miksevi za prevođenje projekata koji obrađuju Markdown, bilježnice i slike.
8. Prevoditelji za Markdown, bilježnice, tekst i slike u `co_op_translator.core`.

Pregled:

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. Determinističke provjere u `co_op_translator.review.checks`

Sljedeće su klase korisne održavateljima, ali nisu izvezene kao stabilni API na razini paketa.

| Klasa | Modul | Odgovornost |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | Koordinira prevođenje na razini projekta, upravljanje direktorijima, normalizaciju metapodataka za pojedine jezike te delegiranje prevoditeljima za Markdown, bilježnice i slike. |
| `TranslationManager` | `co_op_translator.core.project.translation` | Obavlja asinkronu obradu datoteka za Markdown, bilježnice i slike, otkrivanje zastarjelih stavki te ažuriranje metapodataka prijevoda. |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | Orkestrira čitanje Markdown datoteka, prevođenje sadržaja, prepisivanje putanja, metapodatke, odricanja od odgovornosti i zapisivanje. |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | Orkestrira čitanje datoteka bilježnica, prevođenje ćelija Markdowna, prepisivanje putanja, metapodatke, odricanja od odgovornosti i zapisivanje. |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | Orkestrira otkrivanje izvornih slika, prevođenje slika, izlazne putanje, metapodatke i zapisivanje. |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | Pronalazi parove prevedenih Markdown datoteka, procjenjuje kvalitetu prijevoda i čita metapodatke o pouzdanosti za tijekove rada za popravak prijevoda niske pouzdanosti. |
| `ReviewRunner` | `co_op_translator.review.runner` | Koordinira determinističke provjere pri pregledu izvornih datoteka, ciljnih jezika i konfiguriranih korijenskih direktorija prijevoda. |
| `ReviewTarget` | `co_op_translator.review.targets` | Opisuje izvorni korijenski direktorij i izlazni direktorij prijevoda koji se pregledava za taj korijenski direktorij. |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | Otkriva zastarjele mape jezika temeljene na aliasima i priprema planove migracije u kanonske mape BCP 47. |
| `Config` | `co_op_translator.config.base_config` | Učitava `.env` datoteke i provjerava jesu li obavezni pružatelji LLM-a i neobavezni pružatelji Visiona konfigurirani. |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | Automatski otkriva Azure OpenAI, OpenAI ili Anthropic, provjerava obavezne varijable okruženja i provodi provjere povezivosti s pružateljem. |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | Otkriva odabranog pružatelja za slike i provodi provjere povezivosti za prevođenje slika. |