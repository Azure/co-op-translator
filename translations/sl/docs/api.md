# Pythonov API

Stabilni javni Pythonov API je na voljo v `co_op_translator.api`. Večina integracij uporablja enega od teh potekov dela:

| Primer uporabe | Uporabite, kadar | Glavni API-ji |
| --- | --- | --- |
| Prevajanje posameznih datotek ali dokumentov | Vaša aplikacija prebere izvorno vsebino, pokliče Co-op Translator za prevod in določi, kam shraniti rezultat. | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Priprava vsebine za prevajanje s posredniškim agentom | Vaš gostiteljski MCP ali aplikacijski model bo prevajal odseke, Co-op Translator pa poskrbi za razdelitev na odseke in njihovo sestavljanje. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Prevod celotnega repozitorija | Želite, da se Pythonov API vede kot CLI ter poskrbi za odkrivanje, izhodne poti, metapodatke, čiščenje in zapisovanje. | `run_translation` |

Večina modulov nižje ravni v `core`, `config`, `review`ter `utils` so podrobnosti implementacije, ki jih uporabljajo te vstopne točke API-ja.

Odjemalci MCP uporabljajo isti javni API prek [strežnika MCP](mcp.md). To stran uporabite, ko Python kličete neposredno, vodnik za MCP pa, kadar Co-op Translator ponudite agentu ali urejevalniku. Če izbirate med CLI-jem, Pythonom API-jem in MCP-jem, začnite z [Izbira poteka dela](workflows.md).

## Prvi potek dela z API-jem

Začnite tukaj, če Co-op Translator kličete iz Pythonove kode:

1. Konfigurirajte ponudnika LLM, kot je opisano v [Konfiguracija](configuration.md), razen če pripravljate samo odseke Markdowna ali zvezka za prevajanje s strani gostiteljskega agenta.
2. Odločite se, ali vaša aplikacija upravlja datoteke I/O.
3. Uporabite vsebinske API-je, kadar vaša aplikacija bere in zapisuje posamezne datoteke.
4. Uporabite `run_translation` , kadar naj Co-op Translator obdela repozitorij kot CLI.
5. Uporabite `run_review` po prevodu, če potrebujete deterministična preverjanja v avtomatizaciji.

| Cilj | Začetni API |
| --- | --- |
| Prevesti en niz ali datoteko Markdown | `translate_markdown_content` |
| Prevesti podatkovni tovor enega zvezka | `translate_notebook_content` |
| Prevesti eno sliko | `translate_image_content` |
| Prepustiti prevajanje odsekov Markdowna ali zvezka gostiteljskemu agentu | `start_markdown_agent_translation` ali `start_notebook_agent_translation` |
| Prepisati prevedene povezave po izbiri izhodne poti | `rewrite_markdown_paths` ali `rewrite_notebook_paths` |
| Prevesti celoten repozitorij | `run_translation` |
| Pregledati prevedeno vsebino | `run_review` |

## Primer uporabe 1: prevajanje posameznih datotek ali dokumentov

Ta potek dela uporabite, kadar že imate datoteko, medpomnilnik urejevalnika, podatkovni tovor zvezka, zahtevo MCP ali vhod za cevovod po meri. Vaša koda upravlja datoteke I/O:

1. Preberite izvorno vsebino.
2. Pokličite API za prevajanje vsebine.
3. Po želji pokličite API za prepisovanje poti, če bo prevedena vsebina shranjena v mapo s prevodi projekta.
4. V svoji aplikaciji shranite ali vrnite rezultat.

API-ji za prevajanje vsebine ne izvajajo odkrivanja projektov, ne zapisujejo metapodatkov, ne dodajajo izjav o omejitvi odgovornosti in ne prepisujejo povezav samodejno.

### Datoteka Markdown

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

Če prevedena datoteka Markdown ne bo del postavitve projekta Co-op Translator, izpustite `rewrite_markdown_paths` in prevedeni niz shranite neposredno.

### Datoteka zvezka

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

`translate_notebook_content` prevaja celice Markdown in ohrani celice, ki niso Markdown. Prepisovanje poti se uporablja samo za celice Markdown.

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

`translate_image_content` prebere izvorno sliko in vrne izrisano `PIL.Image.Image`. Ne zapisuje metapodatkov prevedene slike.

## Primer uporabe 2: prevajanje celotnega repozitorija

Ta potek dela uporabite, kadar želite, da se Pythonov API vede kot `translate` CLI. `run_translation` odkriva podprte datoteke, prevaja izbrane vrste vsebine, prepisuje poti, zapisuje izhodne datoteke, posodablja metapodatke in izvaja vzdrževalna opravila prevajanja, kot je čiščenje.

`run_translation` je priporočena vstopna točka za orkestracijo projektov. `translate_project` je izvožen kot vzdevek za združljivost z enakim delovanjem.

Prevedite datoteke Markdown v trenutnem repozitoriju v korejščino in japonščino:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

Prevedite samo zvezke iz določene korenske mape projekta:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

Ocenite obseg prevajanja, ne da bi zapisovali datoteke:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

Za izvajanje agenta uporabite izrecne nastavitve za vir, izhod, odkrivanje in kontekst:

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

`source` in `output` sta vzdevka za `root_dir` in `translations_dir`.
Skupni razreševalnik poti samodejno izključi izhodno mapo, ki je ugnezdena
znotraj vira. Kontekstni niz ali datoteka UTF-8 s kontekstom se vstavi za
obveznimi pravili za ohranitev sintakse in pred izvorno vsebino.

Besedilne datoteke prevajajte sočasno znotraj posamezne faze prevajanja:

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` mora biti pozitivno celo število; privzeta vrednost je `1`. Omejuje število aktivnih opravil
datoteka/jezik, vključno z zastarelimi prevodi in jeziki, za katere je na voljo samo README.
Slike ohranijo obstoječo sočasnost, korenske mape in skupine pa se še vedno izvajajo
zaporedno. Izberite omejitev, ki ustreza kvotam vašega ponudnika; to ni
omejevalnik hitrosti zahtev na minuto. Rezultati ostanejo povezani z vhodnim parom
datoteka/jezik, tudi če se opravila zaključijo v drugačnem vrstnem redu.

Zabeležite strukturirane dogodke napredka za integracijo:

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

Dogodki uporabljajo različico sheme `co-op.translation.event.v1`. Integracije naj se
zanašajo na stabilna polja, kot sta `type` in `stage_key`, ne pa na uporabniku vidno
besedilo konzole ali `stage_label`. Vsak dogodek vključuje `schema`, `type`,
`run_id`in `timestamp`; polja, specifična za posamezno vrsto, vključujejo datoteko in jezik,
blok ponovnega poskusa in poskus, napredek faze, ocene ter končno število prevedenih in
neuspešnih elementov. Dogodki ne vsebujejo poverilnic ponudnika, pozivov ali
vsebine prevedenih dokumentov.

Ko je nastavljeno `plan_json_path` , načrt uporablja
`co-op.translation.plan.v1`. Zabeleži razrešene poti, vključitvene in izključitvene
vzorce, jezike, nove/zastarele/trenutne pare datoteka–jezik, ocene in
ali je potreben dostop do ponudnika. Načrt za več korenskih map vsebuje `plans`
polje zapisov za posamezno korensko mapo.

Prevedite več korenskih map vsebine z enim klicem:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

Zapišite prevode v izrecno določene izhodne skupine:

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

Uporabite ogrado za posamezni jezik, kadar naj vsak jezik vsebuje ugnezdeno podmapo:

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

Če ni nastavljen nobeden od `markdown`, `notebook`, ali `images` , API prevede vse podprte vrste: Markdown, zvezke in slike.

<a id="configure-markdown-recovery-models"></a>

**Konfiguracija modelov za obnovitev Markdowna**

Podajte imena uvedb iz prvega konfiguriranega vira Azure OpenAI, da izberete
primarni in nadomestni model za prevajanje v Pythonu.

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

Če primarna uvedba dvakrat ne uspe pri preverjanjih izhodnega odseka, Co-op
Translator za ta odsek enkrat uporabi nadomestno uvedbo. Če je prevajalnik
preveril začetek odseka, pošlje samo manjkajoči del. Omejitev velja za vse datoteke
in skupine v tem izvajanju. Če je zahtevanih več jezikov, se omejitev enakomerno
razdeli, morebitni dodatni klici pa se dodelijo po vrstnem redu zahtev.
Če je jezikov več kot klicev v omejitvi, lahko vsak jezik uporabi po en klic,
dokler ima izvajanje še na voljo klice.

Če preverjanje postavitve povezav ali kode ne uspe, ponovni poskus prevede urejljive
besedilne odlomke, jih znova sestavi v izvirnem Markdownu in preveri
rezultat. Pri izrecnem usmerjanju modela Markdown preverjanje ohranja prvotni
vrstni red zaščitenih oznak povezav in kode v vsaki vrstici ter zavrne novo
kodo Markdowna, vstavljeno zunaj teh oznak.

### Ohranite sprejete človeške popravke s ponudnikom stanja prevajanja

Co-op Translator privzeto nadaljuje na ravni datotek. Dokončane datoteke z
ujemajočimi se zgoščenimi vrednostmi vira so preskočene, neuspešne datoteke pa se
ob naslednjem izvajanju znova poskusijo. Če je vir Markdowna zastarel, se celotna prevedena datoteka ustvari znova.
Trajno shranjeno stanje za nadaljevanje na ravni blokov trenutno ni na voljo. Gostovane
integracije lahko po želji posredujejo `TranslationStateProvider` za ohranitev človeških
popravkov v izvornih blokih, ki se niso spremenili.

Ponudnik zagotovi zadnji sprejeti par izvorne vsebine in/ciljne vsebine ter zabeleži vsakega novega
kandidata. Za sprejem je odgovorna integracija — na primer po združitvi zahtevka
za prevod:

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

Pri datotekah Markdown z veljavno sprejeto osnovno različico Co-op Translator poravna
vrhnje bloke Markdowna. Nespremenjeni izvorni bloki ponovno uporabijo trenutne prevedene
bloke, vključno s človeškimi popravki; spremenjeni ali dodani izvorni bloki se pošljejo
v prevod; izbrisani izvorni bloki se odstranijo. Če je poravnava dvoumna,
se je struktura ciljne vsebine spremenila, je prevod bloka neveljaven ali osnovna različica ni
na voljo, Co-op Translator varno uporabi obstoječi postopek prevajanja
celotne datoteke.

Ta API shranjuje stanje prevajanja dokumentov, ne pa pomnilnika fraz ali
odlomkov za prevajanje med dokumenti. Trenutno velja za projektno
prevajanje Markdowna. Delovanje zvezkov in slik ostaja nespremenjeno. Če podate `update=True`
, se vsebina vseeno v celoti ustvari znova.

Če ene ali več datotek ni mogoče prevesti, `run_translation` po končanem projektnem poteku dela sproži napako
`PartialTranslationError` namesto da bi sporočil uspešno izvajanje z manjkajočim izhodom. Njeni polji
in `translated`, `failed`,
opisujeta delni rezultat. Integracije naj za neuspešne datoteke ohranijo `errors` prejšnje sprejeto stanje prevoda.
prevajanja.

## Pregled prevedene vsebine

`run_review` izvede deterministična preverjanja prevoda brez poverilnic LLM ali Vision.

!!! opomba »Beta«
    `run_review` je beta API za deterministični pregled. Ne kliče ponudnikov modelov in ne zapisuje datotek, vendar se lahko sheme preverjanj in težav spreminjajo.

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

Po prevodu samo README-jev za pregled uporabite isti obseg:

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` pregleda samo `README.md` v vsaki konfigurirani korenski mapi vira,
vključno z datotekami po meri `groups` in izhodnimi mapami. Drugi dokumenti in ugnezdene datoteke
README so izključeni. Če manjka izvorni README, se sproži napaka `ValueError`; neuspešna
preverjanja prevoda sprožijo napako `RuntimeError`.

Preglejte samo datoteke, ki so se spremenile glede na osnovno referenco, in izpišite izhod v obliki GitHub Flavored Markdown:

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

## Primeri API-ja za kopiranje in lepljenje

Prevedite vsebino Markdown brez zapisovanja datotek:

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

Prevajanje Markdowna pred pošiljanjem besedila modelu zaščiti ograjene, zamaknjene in vdelane odseke kode, URL-je HTTP(S) ,
cilje fragmentov GitHub, cilje povezav in slik Markdown ter atribute HTML.
`href`/`src` Vidne oznake povezav, besedilo HTML in okoliško besedilo ostanejo prevodljivi. Imena
spremenljivk okolja, ukaze lupine, poti datotek in programske identifikatorje postavite
v odseke kode ali pa izrecno določite navodila za njihovo ohranitev prek
ali `context` .
`context_file`.

Prevedite Markdown in prepišite povezave:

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

Prevedite repozitorij iz Pythona:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

Prevedite več korenskih map:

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

Ohranite izraze iz glosarja:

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

## Javne vstopne točke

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

## API-ji za prevajanje vsebine

API-ji za prevajanje vsebine so namenjeni integracijam, ki že imajo vsebino v pomnilniku, na primer razširitvi urejevalnika, orodju MCP, procesorju zvezkov ali cevovodu po meri.

| Funkcija | Vhod | Izhod | Datoteka I/O | Opombe |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | Ne | Asinhrono. Prevaja samo vsebino Markdown. Ne prepisuje povezav, ne zapisuje metapodatkov in ne dodaja izjav o omejitvi odgovornosti. |
| `translate_notebook_content` | JSON zvezka `str` ali `dict` | JSON zvezka `str` | Ne | Asinhrono. Prevaja celice Markdown in ohrani celice, ki niso Markdown. Ne prepisuje povezav, ne zapisuje metapodatkov in ne dodaja izjav o omejitvi odgovornosti. |
| `translate_image_content` | Pot do slike | `PIL.Image.Image` | Bere samo izvorno sliko | Sinhrono. Izlušči in prevede besedilo na sliki, nato vrne upodobljeno sliko. Metapodatkov prevedene slike ne shrani. |

`translate_markdown_content` in `translate_notebook_content` sprejmeta izbirni `source_path` prek svojih možnosti. Pot se posreduje prevajalniku kot kontekst; klicatelji so še naprej odgovorni za morebitno preoblikovanje poti, specifično za projekt, po prevodu.

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

Iste možnosti je mogoče posredovati tudi kot slovarje:

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## API-ji za prevajanje s pomočjo agenta

API-ji s pomočjo agenta ne kličejo konfiguriranega ponudnika LLM iz Co-op Translator. Za prevod gostiteljskemu agentu pripravijo dele Markdowna ali zvezka, nato pa iz prevedenih delov znova sestavijo končno vsebino.

| Funkcija | Namen |
| --- | --- |
| `start_markdown_agent_translation` | Vrne samostojno opravilo Markdown z deli, pozivi in stanjem za ponovno sestavo. |
| `finish_markdown_agent_translation` | Znova sestavi Markdown iz opravila in delov, ki jih je prevedel gostiteljski agent. |
| `start_notebook_agent_translation` | Vrne opravilo zvezka z deli celic Markdown za prevod gostiteljskega agenta. |
| `finish_notebook_agent_translation` | Znova sestavi JSON zvezka, pri čemer ohrani celice kode, izhode in metapodatke. |

Ta potek dela je namenjen predvsem gostiteljem MCP. Če potrebujete prevajanje produkcijskega repozitorija, pri katerem Co-op Translator upravlja klice ponudnika, uporabite `translate_markdown_content`, `translate_notebook_content`, ali `run_translation`.

## API-ji za prepisovanje poti

API-ji za prepisovanje poti ne izvajajo prevajanja. Posodobijo povezave in poti v glavi frontmatter, ko klicatelji poznajo izvorno pot, prevedeno ciljno pot in postavitev projekta.

| Funkcija | Obseg | Opombe |
| --- | --- | --- |
| `rewrite_markdown_paths` | Telo Markdowna in frontmatter | Prepiše povezave Markdown in podprta polja poti v frontmatter za prevedeni cilj. |
| `rewrite_notebook_paths` | Celice Markdown v JSON-u zvezka | Prepiše poti Markdown v vsaki celici Markdown, celice, ki niso Markdown, pa pusti nespremenjene. |

Argument `policy` je lahko slovar z naslednjimi polji:

| Polje | Obvezno | Namen |
| --- | --- | --- |
| `language_code` | Da | Koda ciljnega jezika, na primer `"ko"` ali `"pt-BR"`. |
| `root_dir` | Ne | Korenska mapa izvornega projekta. Privzeto je `"."`. |
| `translations_dir` | Ne | Izhodna mapa za prevod besedila. Privzeto je `translations` znotraj `root_dir`. |
| `translated_images_dir` | Ne | Izhodna mapa za prevedene slike. Privzeto je `translated_images` znotraj `root_dir`. |
| `translation_types` | Ne | Omogočene vrste prevajanja. Privzeto so Markdown, zvezki in slike. |
| `lang_subdir` | Ne | Izbirna podmapa v vsaki jezikovni mapi. |

## Parametri prevajanja projekta

| Parameter | Vrsta | Privzeto | Namen |
| --- | --- | --- | --- |
| `language_codes` | `str` | Obvezno | S presledki ločene kode ciljnih jezikov, na primer `"ko ja fr"`, ali `"all"`. Kode vzdevkov se normalizirajo v kanonične vrednosti BCP 47. |
| `root_dir` | `str` | `"."` | Korenska mapa projekta za en sam cilj prevajanja. Prezre se, kadar so podani `root_dirs` ali `groups` . |
| `source` | `str \| Path \| None` | `None` | Vzdevek za `root_dir` za en sam cilj prevajanja. |
| `update` | `bool` | `False` | Izbriši in znova ustvari obstoječe prevode za izbrane jezike. |
| `images` | `bool` | `False` | Vključi prevajanje slik z uporabo [konfiguriranega ponudnika](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | Vključi prevajanje Markdowna. |
| `notebook` | `bool` | `False` | Vključi prevajanje zvezkov Jupyter. |
| `debug` | `bool` | `False` | Omogoči beleženje razhroščevanja. |
| `save_logs` | `bool` | `False` | Shrani dnevniške datoteke ravni DEBUG v mapo `logs/` . |
| `yes` | `bool` | `True` | Samodejno potrdi pozive za programsko uporabo in uporabo v CI. |
| `add_disclaimer` | `bool` | `False` | Dodaj izjave o strojnem prevodu v prevedene dokumente Markdown in zvezke. |
| `translations_dir` | `str \| None` | `None` | Mapa za izhod prevoda besedila po meri. Relativne poti se razrešijo glede na vsako korensko mapo. |
| `output` | `str \| Path \| None` | `None` | Vzdevek za `translations_dir`. |
| `image_dir` | `str \| None` | `None` | Mapa za izhod prevedenih slik po meri. Relativne poti se razrešijo glede na vsako korensko mapo. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Več korenskih map, ki uporabljajo enake nastavitve izhoda. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Izrecni `(root_dir, translations_dir)` pari. Ima prednost pred `root_dirs`. |
| `repo_url` | `str \| None` | `None` | URL repozitorija, ki se uporablja pri prikazu navodil za jezikovno tabelo v datoteki README. |
| `glossaries` | `Iterable[str] \| None` | `None` | Izrazi iz glosarja, ki naj se med prevajanjem ohranijo. Podvojeni in prazni izrazi se normalizirajo. |
| `dry_run` | `bool` | `False` | Oceni obseg prevajanja in predogleda potek migracije, ne da bi zapisoval datoteke. |
| `concurrency` | `int` | `1` | Največje število sočasnih prevodov besedilnih datotek/jezikov v posamezni fazi. Mora biti pozitivno celo število; ne spreminja sočasnosti prevajanja slik. |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | Izbirna imena uvedb Azure in proračun za obnovitev delov Markdowna za celoten zagon. |
| `include` | `Iterable[str] \| None` | `None` | Vključi izvorne poti, ki se ujemajo s katerim koli podanim vzorcem glob. |
| `exclude` | `Iterable[str] \| None` | `None` | Izključi izvorne poti, ki se ujemajo s katerim koli podanim vzorcem glob. Razrešeno izhodno drevo je vedno izključeno, kadar je ugnezdeno v izvorni mapi. |
| `context` | `str \| None` | `None` | Terminološka in slogovna navodila, uporabljena po obveznih sintaktičnih pravilih. |
| `context_file` | `str \| Path \| None` | `None` | Datoteka UTF-8 z vsebino konteksta za prevajanje. Če je nastavljen tudi `context` , se vsebina datoteke doda za njim. |
| `progress_callback` | `Callable \| None` | `None` | Sprejema `co-op.translation.event.v1` objekte. |
| `json_events_path` | `str \| Path \| None` | `None` | Zapisuje dogodke napredka v obliki NDJSON. Med poskusnim zagonom je onemogočeno. |
| `plan_json_path` | `str \| Path \| None` | `None` | Zapiše `co-op.translation.plan.v1` načrt, tudi med poskusnim zagonom. |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | Izbirni adapter za shranjevanje sprejetih osnovnih različic in kandidatov za postopne posodobitve Markdowna. Če ga izpustite, se ohrani obstoječe vedenje, ki obdela celotno datoteko. |

## Parametri pregleda

`run_review` namerno čim bolj posnema podpis `run_translation` , da lahko avtomatizacija z minimalnim razvejanjem preklaplja med poteki dela za prevajanje in pregled.

| Parameter | Vrsta | Privzeto | Namen |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | Jezikovne mape za pregled. Sprejemajo se nizi, ločeni s presledki, in iterabilni objekti. `"all"` pregleda vse odkrite jezike prevodov. |
| `root_dir` | `str` | `"."` | Korenska mapa projekta za en sam cilj pregleda. Prezre se, kadar so podani `root_dirs` ali `groups` . |
| `markdown` | `bool` | `False` | Vključi izvorne datoteke Markdown in MDX. |
| `notebook` | `bool` | `False` | Vključi izvorne datoteke zvezkov Jupyter. |
| `images` | `bool` | `False` | Rezervirano za skladnost z možnostmi prevajanja. Sklici na slike v povezavah se preverjajo v dokumentih Markdown. |
| `translations_dir` | `str \| None` | `None` | Mapa za izhod prevoda besedila po meri. Relativne poti se razrešijo glede na vsako korensko mapo. |
| `include` | `Iterable[str] \| None` | `None` | Vključi izvorne poti, ki se ujemajo s katerim koli podanim vzorcem glob. |
| `exclude` | `Iterable[str] \| None` | `None` | Izključi izvorne poti, ki se ujemajo s katerim koli podanim vzorcem glob. Ugnezdeno izhodno drevo se izključi samodejno. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Več korenskih map, ki uporabljajo enake nastavitve izhoda. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Izrecni `(root_dir, translations_dir)` pari. Ima prednost pred `root_dirs`. |
| `changed_from` | `str \| None` | `None` | Referenca Git za omejitev pregleda na spremenjene izvorne datoteke. |
| `readme_only` | `bool` | `False` | Preglej samo `README.md` v vsaki izvorni korenski mapi. Če izvorna datoteka README manjka, se sproži napaka `ValueError`. |
| `output_format` | `str` | `"text"` | Izhodna oblika pregleda. Podprte vrednosti so `"text"`, `"github"`, in `"json"`. |
| `fail_on_warnings` | `bool` | `False` | Obravnavaj opozorila kot napake poleg samih napak. |
| `debug` | `bool` | `False` | Omogoči beleženje razhroščevanja. |
| `save_logs` | `bool` | `False` | Shrani dnevniške datoteke ravni DEBUG v mapo `logs/` . |

Če ni nastavljen nobeden od parametrov `markdown`, `notebook`, ali `images` , API pregleda Markdown, zvezke in sklice na slike, kjer je to ustrezno. Pregled ne kliče ponudnika LLM in ne zahteva ključev API.

Izhodni JSON pregleda uporablja `co-op.translation.verification.v1`. Poroča o
razrešenih izvornih datotekah in jezikih, stanju in številu težav ter logičnih vrednostih za
svežino izvora, strukturo Markdowna, navidezno celovitost, zaščitene
literale in povezave, nato pa še strukturirane zapise težav. Zaznavanje manjkajočih blokov,
podvojenih blokov in sumljivega neprevedenega besedila uporablja deterministične
hevristike. Ta preverjanja opozarjajo na verjetne poškodbe ali izpuste; ne merijo
jezikovne pravilnosti ali kakovosti sloga.

## Zahteve glede konfiguracije

API-ji za prevajanje, ki uporabljajo ponudnika, pred prevajanjem zahtevajo njegovo konfiguracijo:

- Za prevajanje Markdowna in zvezkov je potreben ponudnik LLM. Konfigurirajte Azure OpenAI, OpenAI ali Anthropic.
- Za prevajanje slik se uporablja [konfigurirani ponudnik slik](configuration.md#azure-ai-vision).
- `run_translation` pred začetkom prevajanja projekta izvede osnovna preverjanja povezljivosti.
- API-ji s pomočjo agenta `start_*_agent_translation` in `finish_*_agent_translation` ne kličejo ponudnikov LLM za Co-op Translator. Gostiteljska aplikacija ali agent MCP prevede pripravljene dele.
- `rewrite_markdown_paths`, `rewrite_notebook_paths`, in `run_review` so deterministični in ne zahtevajo poverilnic ponudnika.

Obvezne spremenljivke za Azure OpenAI:

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Obvezne spremenljivke za OpenAI:

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

Obvezne spremenljivke za Anthropic:

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` in `ANTHROPIC_MAX_TOKENS` sta neobvezna. Od različice Co-op Translator 0.22.0 je Microsoft Agent Framework privzeti odjemalec modela za vse ponudnike. Začasno je še vedno mogoče izbrati Semantic Kernel z možnostjo `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`, vendar se ob tem izpiše opozorilo o opuščanju; glejte [konfiguracijo](configuration.md#model-client-backend) za načrt postopne odstranitve.

Za slike je privzeto nastavljen [GPT-6.1 Terra v Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Če želite namesto tega uporabiti ločen OCR, konfigurirajte Document Intelligence Read, kot sledi.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` je determinističen in ne zahteva konfiguracije LLM ali Azure AI Vision.

## Opombe o vedenju

- API-ji za prevajanje vsebine ločujejo prevajanje od prepisovanja poti projekta. Pokličite `rewrite_markdown_paths` ali `rewrite_notebook_paths` izrecno, kadar je treba povezave, relativne na projekt, v prevedeni vsebini prilagoditi ciljni lokaciji.
- API-ji za orkestracijo projektov dodajo prevajanju vsebine vedenje na ravni projekta, vključno z iskanjem datotek, zapisovanjem, prepisovanjem poti, metapodatki, čiščenjem in neobveznimi zavrnitvami odgovornosti.
- `run_translation` izpisuje povzetke napredka in ocen z istim poročevalnikom, podprtim z Rich, kot ga uporablja CLI. Neinteraktivni izpis se vrne na navadno besedilo.
- `dry_run=True` izračuna ocene z navideznimi posodobitvami README-ja, vendar ne zapiše README-ja ali datotek s prevodi.
- `groups` se obdelujejo zaporedno. Pred začetkom dela se izpiše skupna ocena.
- Če je izbrano prevajanje slik, manjkajoča konfiguracija Vision povzroči napako, še preden se prevajanje začne.
- Obstoječe jezikovne mape, določene z vzdevki, se zaznajo in jih je mogoče med izvajanjem preseliti v kanonična imena jezikovnih map.
- `run_review` se konča z napako ob manjkajočih prevedenih datotekah, manjkajočih ali zastarelih metapodatkih prevoda, nepravilno oblikovanih uvodnih metapodatkih Markdowna,/ograjah kode in neveljavnem prevedenem JSON-u zvezka.
- `run_review` manjkajoče lokalne cilje povezav do datotek Markdown in slik privzeto prijavi kot opozorila.

## Notranji klicni tok

API delegira na isto osnovno implementacijo, ki jo uporablja CLI:

Prevajanje:

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`, ali `translate_image_content` za prevajanje v pomnilniku.
2. `co_op_translator.api.translation.rewrite_markdown_paths` ali `rewrite_notebook_paths` za izrecno naknadno obdelavo poti.
3. `co_op_translator.api.translation.run_translation` za orkestracijo celotnega projekta.
4. `co_op_translator.config.Config`, `LLMConfig`, in `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. Namenski projektni mixini za prevajanje Markdowna, zvezkov in slik.
8. Prevajalniki za Markdown, zvezke, besedilo in slike v `co_op_translator.core`.

Pregled:

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. Deterministična preverjanja v `co_op_translator.review.checks`

Naslednji razredi so uporabni za vzdrževalce, vendar niso izvoženi kot stabilni API na ravni paketa.

| Razred | Modul | Odgovornost |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | Usklajuje prevajanje na ravni projekta, upravljanje imenikov, normalizacijo metapodatkov za posamezne jezike ter delegiranje prevajalnikom za Markdown, zvezke in slike. |
| `TranslationManager` | `co_op_translator.core.project.translation` | Izvaja asinhrono obdelavo datotek za Markdown, zvezke in slike, zaznavanje zastarelih datotek ter posodabljanje metapodatkov prevoda. |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | Usklajuje branje datotek Markdown, prevajanje vsebine, prepisovanje poti, metapodatke, zavrnitve odgovornosti in zapisovanje. |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | Usklajuje branje datotek zvezkov, prevajanje celic Markdown, prepisovanje poti, metapodatke, zavrnitve odgovornosti in zapisovanje. |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | Usklajuje iskanje izvornih slik, prevajanje slik, izhodne poti, metapodatke in zapisovanje. |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | Poišče pare prevedenih datotek Markdown, oceni kakovost prevoda in prebere metapodatke o zaupanju za postopke popravljanja prevodov z nizko stopnjo zaupanja. |
| `ReviewRunner` | `co_op_translator.review.runner` | Usklajuje deterministična preverjanja pregleda v izvornih datotekah, ciljnih jezikih in konfiguriranih korenskih imenikih prevodov. |
| `ReviewTarget` | `co_op_translator.review.targets` | Opisuje izvorni korenski imenik in izhodni imenik prevodov, ki se pregleduje za ta korenski imenik. |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | Zazna podedovane jezikovne mape z vzdevki in pripravi načrte za selitev v kanonične mape BCP 47. |
| `Config` | `co_op_translator.config.base_config` | Naloži `.env` datoteke in preveri, ali so zahtevani ponudniki LLM in izbirni ponudniki Vision konfigurirani. |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | Samodejno zazna Azure OpenAI, OpenAI ali Anthropic, preveri zahtevane okoljske spremenljivke in izvede preverjanja povezljivosti ponudnika. |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | Zazna izbranega ponudnika slik in izvede preverjanja povezljivosti za prevajanje slik. |