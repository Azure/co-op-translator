# Python API

Stabili viešoji Python API eksportuojama iš `co_op_translator.api`. Dauguma integracijų naudoja vieną iš šių darbo eigų:

| Scenarijus | Kada naudoti | Pagrindinės API |
| --- | --- | --- |
| Versti atskirus failus ar dokumentus | Jūsų programa nuskaito šaltinio turinį, iškviečia Co-op Translator vertimui ir nusprendžia, kur išsaugoti rezultatą. | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Paruošti turinį vertimui naudojant pagrindinio kompiuterio agentą | Jūsų MCP pagrindinis kompiuteris arba programos modelis vers dalis, o Co-op Translator pasirūpins jų skaidymu ir sujungimu. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Versti visą saugyklą | Norite, kad Python API veiktų kaip CLI ir pasirūpintų failų paieška, išvesties keliais, metaduomenimis, valymu ir įrašymu. | `run_translation` |

Dauguma žemesnio lygmens modulių, esančių `core`, `config`, `review`ir `utils` yra įgyvendinimo detalės, kurias naudoja šie API įėjimo taškai.

MCP klientai naudoja tą pačią viešąją API per [MCP Server](mcp.md). Naudokite šį puslapį tiesiogiai iškviesdami Python, o MCP vadovą – kai Co-op Translator teikiate agentui ar redaktoriui. Jei renkatės tarp CLI, Python API ir MCP, pradėkite nuo skyriaus [Pasirinkite darbo eigą](workflows.md).

## Pirmasis API naudojimo procesas

Pradėkite čia, jei Co-op Translator iškviečiate iš Python kodo:

1. Sukonfigūruokite LLM teikėją, kaip aprašyta skyriuje [Konfigūracija](configuration.md), nebent tik ruošiate Markdown arba bloknotų dalis vertimui pagrindinio kompiuterio agentu.
2. Nuspręskite, ar jūsų programa pati tvarko failų I/O.
3. Naudokite turinio API, kai jūsų programa nuskaito ir įrašo atskirus failus.
4. Naudokite `run_translation` , kai Co-op Translator turėtų apdoroti saugyklą kaip CLI.
5. Naudokite `run_review` po vertimo, jei automatizacijoje reikia deterministinių patikrų.

| Tikslas | Nuo kurios API pradėti |
| --- | --- |
| Versti vieną Markdown eilutę arba failą | `translate_markdown_content` |
| Versti vieno bloknoto duomenis | `translate_notebook_content` |
| Versti vieną vaizdą | `translate_image_content` |
| Leisti pagrindinio kompiuterio agentui versti Markdown arba bloknoto dalis | `start_markdown_agent_translation` arba `start_notebook_agent_translation` |
| Perrašyti išverstų nuorodų kelius pasirinkus išvesties kelią | `rewrite_markdown_paths` arba `rewrite_notebook_paths` |
| Versti visą saugyklą | `run_translation` |
| Peržiūrėti išverstą išvestį | `run_review` |

## 1 scenarijus: atskirų failų ar dokumentų vertimas

Naudokite šią darbo eigą, kai jau turite failą, redaktoriaus buferį, bloknoto duomenis, MCP užklausą arba pasirinktinės konvejerinės sistemos įvestį. Jūsų kodas tvarko failų I/O:

1. Nuskaitykite šaltinio turinį.
2. Iškvieskite turinio vertimo API.
3. Jei išverstą turinį rašysite į projekto vertimų aplanką, pasirinktinai iškvieskite kelių perrašymo API.
4. Išsaugokite arba grąžinkite rezultatą iš savo programos.

Turinio vertimo API neieško failų projekte, nerašo metaduomenų, neprideda atsakomybės apribojimų ir automatiškai neperrašo nuorodų.

### Markdown failas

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

Jei išverstas Markdown nebus saugomas Co-op Translator projekto struktūroje, praleiskite `rewrite_markdown_paths` ir išsaugokite išverstą eilutę tiesiogiai.

### Bloknoto failas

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

`translate_notebook_content` verčia Markdown langelius ir išsaugo ne Markdown langelius. Kelių perrašymas taikomas tik Markdown langeliams.

### Vaizdo failas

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

`translate_image_content` nuskaito šaltinio vaizdą ir grąžina atvaizduotą `PIL.Image.Image`. Ji neįrašo išversto vaizdo metaduomenų.

## 2 scenarijus: visos saugyklos vertimas

Naudokite šią darbo eigą, kai norite, kad Python API veiktų kaip `translate` CLI. `run_translation` aptinka palaikomus failus, verčia pasirinktų tipų turinį, perrašo kelius, įrašo išvesties failus, atnaujina metaduomenis ir atlieka vertimo priežiūros užduotis, pvz., išvalymą.

`run_translation` yra rekomenduojamas projekto orkestravimo įėjimo taškas. `translate_project` eksportuojamas kaip su ta pačia elgsena suderinamas pseudonimas.

Išverskite dabartinės saugyklos Markdown failus į korėjiečių ir japonų kalbas:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

Versti tik bloknotus iš nurodytos projekto šakninės direktorijos:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

Peržiūrėti vertimo apimtį neįrašant failų:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

Agentui skirtam vykdymui aiškiai nurodyti šaltinio, išvesties, aptikimo ir konteksto parametrus:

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

`source` ir `output` yra `root_dir` ir `translations_dir`.
Bendro naudojimo kelių sprendiklis automatiškai neįtraukia išvesties katalogo, esančio
šaltinio katalogo viduje. Konteksto eilutė arba UTF-8 koduotės konteksto failas įterpiamas po
privalomų sintaksės išsaugojimo taisyklių ir prieš šaltinio turinį.

Versti tekstinius failus lygiagrečiai kiekviename vertimo etape:

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` turi būti teigiamas sveikasis skaičius; numatytoji reikšmė yra `1`. Jis riboja aktyvių
failo/kalbos užduočių skaičių, įskaitant pasenusius vertimus ir tik README kalbas.
Vaizdams išlaikomas esamas lygiagretumas, o šakniniai katalogai ir grupės vis tiek vykdomi
nuosekliai. Pasirinkite jūsų teikėjo kvotas atitinkančią ribą; tai nėra
užklausų per minutę dažnio ribotuvas. Rezultatai ir toliau susiejami su įvesties
failo/ir kalbos pora, net jei užduotys baigiamos ne eilės tvarka.

Integracijai registruoti struktūrizuotus eigos įvykius:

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

Įvykiai naudoja versijuotą schemą `co-op.translation.event.v1`. Integracijos turėtų
remtis stabiliais laukais, pvz., `type` ir `stage_key`, o ne naudotojui skirtais
konsolės tekstais ar `stage_label`. Kiekviename įvykyje yra `schema`, `type`,
`run_id`, ir `timestamp`; konkretaus tipo laukuose pateikiamas failas ir kalba,
pakartojimo blokas ir bandymas, etapo eiga, įverčiai bei galutinis išverstų ir
nepavykusių elementų skaičius. Įvykiuose nėra teikėjo kredencialų, užklausų ar
išverstų dokumentų turinio.

Kai nustatyta `plan_json_path` , plane naudojama
`co-op.translation.plan.v1`. Jame įrašomi išspręsti keliai, įtraukimo ir neįtraukimo
šablonai, kalbos, naujos,/pasenusios,/dabartinės failo ir kalbos poros, įverčiai ir
ar reikalinga prieiga prie teikėjo. Kelių šakninių katalogų plane yra `plans`
kiekvieno šakninio katalogo įrašų masyvas.

Vienu iškvietimu versti kelių turinio šakninių katalogų turinį:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

Įrašyti vertimus į aiškiai nurodytas išvesties grupes:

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

Naudoti kiekvienai kalbai skirtą pakaitinę reikšmę, kai kiekvienos kalbos turinyje turi būti įdėtas poaplankis:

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

Jei nenustatytas nė vienas iš `markdown`, `notebook`, ar `images` , API verčia visus palaikomus tipus: Markdown, bloknotus ir vaizdus.

<a id="configure-markdown-recovery-models"></a>

**Konfigūruoti Markdown atkūrimo modelius**

Perduokite pirmojo sukonfigūruoto Azure OpenAI ištekliaus diegimo pavadinimus, kad pasirinktumėte
pagrindinį ir atkūrimo modelį Python vertimo vykdymui.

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

Jei pagrindinio modelio diegimas du kartus nepraeina dalies išvesties patikros, Co-op
Translator tai daliai vieną kartą panaudoja atkūrimo diegimą. Jei vertėjas
patikrino dalies pradžią, siunčiama tik trūkstama jos dalis. Užklausų biudžetas
taikomas visiems šio vykdymo failams ir grupėms. Kai prašoma versti į kelias kalbas,
biudžetas padalijamas po lygiai, o papildomi iškvietimai skiriami pagal
užklausų eiliškumą. Jei kalbų daugiau nei biudžete numatyta, kiekvienai kalbai
gali būti skirtas vienas iškvietimas, kol vykdymo biudžete dar yra lėšų.

Nepavykus patikrinti nuorodų ar kodo vietos, pakartotinio bandymo metu verčiami
redaguojami teksto fragmentai, jie vėl sujungiami į pradinį Markdown ir tikrinamas
rezultatas. Kai Markdown modeliui aiškiai parenkamas maršrutas, tikrinant išsaugoma pradinė
apsaugotų nuorodų ir kodo žymeklių tvarka kiekvienoje eilutėje ir atmetamas naujas
Markdown kodas, įterptas už šių žymeklių ribų.

### Išsaugoti priimtus žmonių atliktus pakeitimus naudojant vertimo būsenos teikėją

Pagal numatytuosius nustatymus Co-op Translator tęsia darbą failų lygmeniu. Užbaigti failai, kurių
šaltinio maišos reikšmės sutampa, praleidžiami, o nepavykusius failus bandoma versti iš naujo
kitą kartą. Kai Markdown šaltinis pasensta, visas išverstas failas sugeneruojamas iš naujo.
Išsaugota blokų lygmens tęstinio vykdymo būsena šiuo metu nepasiekiama. Priglobtos
integracijos pasirinktinai gali perduoti `TranslationStateProvider` žmonių atliktiems pakeitimams išsaugoti
nepakitusiuose šaltinio blokuose.

Teikėjas pateikia paskutinę priimtą šaltinio ir/paskirties kalbos porą ir įrašo kiekvieną naują
kandidatą. Už priėmimą atsako integracija, pavyzdžiui, ji gali jį priimti
sujungus vertimo užklausą:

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

Markdown failams su tinkamu priimtu baziniu variantu Co-op Translator sulygina
aukščiausio lygmens Markdown blokus. Nepakitusiems šaltinio blokams pakartotinai naudojami dabartiniai išversti
blokai, įskaitant žmonių atliktus pakeitimus; pakeisti arba pridėti šaltinio blokai siunčiami
versti; panaikinti šaltinio blokai pašalinami. Jei sulyginti neįmanoma vienareikšmiškai,
pasikeitė paskirties struktūra, bloko vertimas netinkamas arba bazinis variantas
nepasiekiamas, Co-op Translator saugiai grįžta prie esamo viso failo
vertimo būdo.

Ši API saugo dokumentų vertimo būseną, o ne skirtingiems dokumentams bendrą frazių ar
segmentų vertimo atmintį. Šiuo metu ji taikoma Markdown projektų
vertimui. Bloknotų ir vaizdų veikimas nesikeičia. Perdavus `update=True`
vis tiek prašoma sugeneruoti visą failą iš naujo.

Jei nepavyksta išversti vieno ar daugiau failų, `run_translation` iškelia
`PartialTranslationError` baigus projekto darbo eigą, užuot
pateikusi sėkmingo vykdymo rezultatą, nors išvesties trūksta. Jos `translated`, `failed`,
ir `errors` laukuose aprašomas dalinis rezultatas. Integracijos turėtų išsaugoti
ankstesnę priimtą nepavykusių failų vertimo būseną.

## Išverstų rezultatų peržiūra

`run_review` atlieka deterministines vertimo patikras be LLM arba Vision kredencialų.

!!! pastaba „Beta“
    `run_review` yra beta versijos deterministinė peržiūros API. Ji nekviečia modelių teikėjų ir neįrašo failų, tačiau patikrų ir problemų schemos gali keistis.

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

Išvertę tik README failus, peržiūrai naudokite tą pačią aprėptį:

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` peržiūri tik `README.md` kiekviename sukonfigūruotame šaltinio šakniniame kataloge esančius failus,
įskaitant pasirinktinius `groups` ir išvesties katalogus. Kiti dokumentai ir įdėtieji
README failai neįtraukiami. Jei šaltinio README nerandamas, iškeliama `ValueError`; nepavykus
vertimo patikroms, iškeliama `RuntimeError`.

Peržiūrėti tik failus, pakeistus nuo bazinės nuorodos, ir pateikti GitHub stiliaus išvestį:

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

## API pavyzdžiai, kuriuos galima kopijuoti ir įklijuoti

Versti Markdown turinį neįrašant failų:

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

Verčiant Markdown, prieš siunčiant tekstą modeliui apsaugomi aptverti, įtraukti ir eilutėje esantys kodo fragmentai, HTTP(S) URL,
GitHub fragmentų paskirties vietos, Markdown nuorodų ir vaizdų paskirties vietos bei
`href`/`src` HTML atributai. Matomus nuorodų
pavadinimus, HTML tekstą ir aplinkinį tekstą galima versti. Aplinkos
kintamųjų pavadinimus, apvalkalo komandas, failų kelius ir programavimo identifikatorius įrašykite į kodo
atkarpas arba pateikite aiškias išsaugojimo gaires naudodami `context` arba
`context_file`.

Versti ir perrašyti Markdown nuorodas:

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

Versti saugyklą iš Python:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

Versti kelis šakninius katalogus:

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

Išsaugoti žodynėlio terminus:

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

## Viešieji įėjimo taškai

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

## Turinio vertimo API

Turinio vertimo API skirtos integracijoms, kurios jau turi turinį atmintyje, pavyzdžiui, redaktoriaus plėtiniui, MCP įrankiui, bloknotų procesoriui ar pasirinktinei konvejerinei sistemai.

| Funkcija | Įvestis | Išvestis | Failų I/O | Pastabos |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | Ne | Asinchroninė. Verčia tik Markdown turinį. Ji neperrašo nuorodų, neįrašo metaduomenų ir neprideda atsakomybės apribojimų. |
| `translate_notebook_content` | Bloknoto JSON `str` arba `dict` | Bloknoto JSON `str` | Ne | Asinchroninė. Verčia Markdown langelius ir išsaugo ne Markdown langelius. Ji neperrašo nuorodų, neįrašo metaduomenų ir neprideda atsakomybės apribojimų. |
| `translate_image_content` | Vaizdo kelias | `PIL.Image.Image` | Nuskaito tik šaltinio vaizdą | Sinchroninis. Ištraukia ir išverčia vaizdo tekstą, tada pateikia atvaizduotą vaizdą. Neišsaugo išversto vaizdo metaduomenų. |

`translate_markdown_content` ir `translate_notebook_content` priima pasirenkamą `source_path` per jų parinktis. Kelias perduodamas vertėjui kaip kontekstas; iškvietėjai patys atsako už bet kokį konkrečiam projektui skirtą kelio pakeitimą po vertimo.

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

Tos pačios parinktys gali būti perduodamos kaip žodynai:

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## Vertimo naudojant agentą API

Vertimo naudojant agentą API nekviečia Co-op Translator sukonfigūruoto LLM teikėjo. Jos paruošia Markdown arba bloknotų dalis, kurias išverčia pagrindinė programa, tada iš išverstų dalių atkuria galutinį turinį.

| Funkcija | Paskirtis |
| --- | --- |
| `start_markdown_agent_translation` | Pateikia savarankišką Markdown užduotį su dalimis, raginimais ir atkūrimo būsena. |
| `finish_markdown_agent_translation` | Atkuria Markdown iš užduoties ir pagrindinės programos agento išverstų dalių. |
| `start_notebook_agent_translation` | Pateikia bloknoto užduotį su Markdown langelių dalimis, kurias išverčia pagrindinis agentas. |
| `finish_notebook_agent_translation` | Atkuria bloknoto JSON, išsaugodama kodo langelius, išvestis ir metaduomenis. |

Ši darbo eiga daugiausia skirta MCP pagrindinėms programoms. Jei reikia paruoštos naudoti saugyklos vertimo funkcijos, kai Co-op Translator valdo teikėjo iškvietimus, naudokite `translate_markdown_content`, `translate_notebook_content`arba `run_translation`.

## Kelių perrašymo API

Kelių perrašymo API neatlieka vertimo. Jos atnaujina nuorodas ir priekinių metaduomenų kelius, kai iškvietėjai žino šaltinio kelią, išversto tikslo kelią ir projekto struktūrą.

| Funkcija | Aprėptis | Pastabos |
| --- | --- | --- |
| `rewrite_markdown_paths` | Markdown tekstas ir priekiniai metaduomenys | Perrašo Markdown nuorodas ir palaikomus priekinių metaduomenų kelio laukus išverstam tikslui. |
| `rewrite_notebook_paths` | Markdown langeliai bloknoto JSON faile | Taiko Markdown kelių perrašymą kiekvienam Markdown langeliui, o ne Markdown langelius palieka nepakeistus. |

Argumentas `policy` gali būti žodynas su šiais laukais:

| Laukas | Privalomas | Paskirtis |
| --- | --- | --- |
| `language_code` | Taip | Tikslinės kalbos kodas, pavyzdžiui, `"ko"` arba `"pt-BR"`. |
| `root_dir` | Ne | Šaltinio projekto šaknis. Numatytoji reikšmė yra `"."`. |
| `translations_dir` | Ne | Teksto vertimų išvesties katalogas. Numatytoji reikšmė yra `translations` po `root_dir`. |
| `translated_images_dir` | Ne | Išverstų vaizdų išvesties katalogas. Numatytoji reikšmė yra `translated_images` po `root_dir`. |
| `translation_types` | Ne | Įjungti vertimo tipai. Pagal numatytuosius nustatymus įjungtas Markdown, bloknotų ir vaizdų vertimas. |
| `lang_subdir` | Ne | Pasirenkamas pakatalogis kiekviename kalbos aplanke. |

## Projekto vertimo parametrai

| Parametras | Tipas | Numatytoji reikšmė | Paskirtis |
| --- | --- | --- | --- |
| `language_codes` | `str` | Privalomas | Tarpais atskirti tikslinių kalbų kodai, pavyzdžiui, `"ko ja fr"`, arba `"all"`. Alternatyvūs kodai normalizuojami į kanonines BCP 47 reikšmes. |
| `root_dir` | `str` | `"."` | Projekto šaknis vienam vertimo tikslui. Ignoruojama, kai `root_dirs` arba `groups` pateikiami. |
| `source` | `str \| Path \| None` | `None` | Alternatyvus pavadinimas, skirtas `root_dir` vienam vertimo tikslui. |
| `update` | `bool` | `False` | Panaikinti esamus pasirinktų kalbų vertimus ir sukurti juos iš naujo. |
| `images` | `bool` | `False` | Įtraukti vaizdų vertimą naudojant [sukonfigūruotą teikėją](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | Įtraukti Markdown vertimą. |
| `notebook` | `bool` | `False` | Įtraukti Jupyter bloknotų vertimą. |
| `debug` | `bool` | `False` | Įjungti derinimo žurnalų rašymą. |
| `save_logs` | `bool` | `False` | Įrašyti DEBUG lygio žurnalo failus į šakninį `logs/` katalogą. |
| `yes` | `bool` | `True` | Automatiškai patvirtinti raginimus, kai naudojama programiškai arba CI aplinkoje. |
| `add_disclaimer` | `bool` | `False` | Pridėti mašininio vertimo atsakomybės atsisakymo tekstą į išverstus Markdown failus ir bloknotus. |
| `translations_dir` | `str \| None` | `None` | Pasirinktinis tekstinių vertimų išvesties katalogas. Santykiniai keliai sprendžiami kiekvienos šaknies atžvilgiu. |
| `output` | `str \| Path \| None` | `None` | Alternatyvus pavadinimas, skirtas `translations_dir`. |
| `image_dir` | `str \| None` | `None` | Pasirinktinis išverstų vaizdų išvesties katalogas. Santykiniai keliai sprendžiami kiekvienos šaknies atžvilgiu. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Kelios šaknys, kurioms taikomos tos pačios išvesties nuostatos. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Aiškiai nurodytos `(root_dir, translations_dir)` poros. Turi pirmenybę prieš `root_dirs`. |
| `repo_url` | `str \| None` | `None` | Saugyklos URL, naudojamas atvaizduojant README kalbų lentelės gaires. |
| `glossaries` | `Iterable[str] \| None` | `None` | Terminų žodyno terminai, kuriuos reikia išsaugoti verčiant. Pasikartojantys ir tušti terminai normalizuojami. |
| `dry_run` | `bool` | `False` | Įvertinti vertimo apimtį ir peržiūrėti perkėlimo veikimą neįrašant failų. |
| `concurrency` | `int` | `1` | Didžiausias vienu metu verčiamų tekstinių failų/kalbų vertimų skaičius kiekviename etape. Turi būti teigiamas sveikasis skaičius; vaizdų vertimo lygiagretumo nekeičia. |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | Pasirenkami Azure diegimo pavadinimai ir visam vykdymui taikomas Markdown dalių atkūrimo biudžetas. |
| `include` | `Iterable[str] \| None` | `None` | Įtraukti šaltinio kelius, atitinkančius bet kurią pateiktą glob išraišką. |
| `exclude` | `Iterable[str] \| None` | `None` | Neįtraukti šaltinio kelių, atitinkančių bet kurią pateiktą glob išraišką. Išspręstas išvesties medis visada neįtraukiamas, jei jis yra šaltinio medžio poaplankis. |
| `context` | `str \| None` | `None` | Terminijos ir stiliaus gairės, taikomos po privalomų sintaksės taisyklių. |
| `context_file` | `str \| Path \| None` | `None` | UTF-8 failas, kuriame pateikiamas vertimo kontekstas. Kai `context` taip pat nurodytas, failo turinys pridedamas po jo. |
| `progress_callback` | `Callable \| None` | `None` | Priima `co-op.translation.event.v1` objektus. |
| `json_events_path` | `str \| Path \| None` | `None` | Įrašo eigos įvykius NDJSON formatu. Bandomojo vykdymo metu išjungta. |
| `plan_json_path` | `str \| Path \| None` | `None` | Įrašo `co-op.translation.plan.v1` planą, taip pat ir bandomojo vykdymo metu. |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | Pasirenkamas patvirtintos pradinės versijos ir kandidato išsaugojimo adapteris laipsniškiems Markdown atnaujinimams. Jo nenurodžius, išlieka esamas viso failo apdorojimas. |

## Peržiūros parametrai

`run_review` sąmoningai kuo tiksliau atitinka `run_translation` signatūrą, kad automatizavimas galėtų minimaliomis sąlygomis persijungti tarp vertimo ir peržiūros darbo eigų.

| Parametras | Tipas | Numatytoji reikšmė | Paskirtis |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | Peržiūrimi tikslinių kalbų aplankai. Priimamos tarpais atskirtos eilutės ir iteruojami objektai. `"all"` peržiūri visas rastas vertimo kalbas. |
| `root_dir` | `str` | `"."` | Projekto šaknis vienam peržiūros tikslui. Ignoruojama, kai `root_dirs` arba `groups` pateikiami. |
| `markdown` | `bool` | `False` | Įtraukti Markdown ir MDX šaltinio failus. |
| `notebook` | `bool` | `False` | Įtraukti Jupyter bloknotų šaltinio failus. |
| `images` | `bool` | `False` | Rezervuota suderinamumui su vertimo parinktimis. Vaizdų nuorodos tikrinamos iš Markdown failų. |
| `translations_dir` | `str \| None` | `None` | Pasirinktinis tekstinių vertimų išvesties katalogas. Santykiniai keliai sprendžiami kiekvienos šaknies atžvilgiu. |
| `include` | `Iterable[str] \| None` | `None` | Įtraukti šaltinio kelius, atitinkančius bet kurią pateiktą glob išraišką. |
| `exclude` | `Iterable[str] \| None` | `None` | Neįtraukti šaltinio kelių, atitinkančių bet kurią pateiktą glob išraišką. Įdėtasis išvesties medis automatiškai neįtraukiamas. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Kelios šaknys, kurioms taikomos tos pačios išvesties nuostatos. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Aiškiai nurodytos `(root_dir, translations_dir)` poros. Turi pirmenybę prieš `root_dirs`. |
| `changed_from` | `str \| None` | `None` | Git nuoroda, naudojama apriboti peržiūrą iki pakeistų šaltinio failų. |
| `readme_only` | `bool` | `False` | Peržiūrėti tik `README.md` kiekvienoje šaltinio šaknyje. Jei nėra šaltinio README, pateikiama klaida `ValueError`. |
| `output_format` | `str` | `"text"` | Peržiūros išvesties formatas. Palaikomos reikšmės: `"text"`, `"github"`ir `"json"`. |
| `fail_on_warnings` | `bool` | `False` | Įspėjimus laikyti klaidomis, ne tik klaidas. |
| `debug` | `bool` | `False` | Įjungti derinimo žurnalų rašymą. |
| `save_logs` | `bool` | `False` | Įrašyti DEBUG lygio žurnalo failus į šakninį `logs/` katalogą. |

Jei nenustatytas nė vienas iš `markdown`, `notebook`, arba `images` , API peržiūri Markdown, bloknotus ir, kai taikoma, vaizdų nuorodas. Peržiūros metu LLM teikėjas nekviečiamas ir API raktų nereikia.

JSON peržiūros išvestyje naudojamas `co-op.translation.verification.v1`. Joje pateikiama
išspręsti šaltinio failai ir kalbos, būsenų bei problemų skaičiai, taip pat loginės reikšmės, nurodančios
šaltinio aktualumą, Markdown struktūrą, tariamą išsamumą, apsaugotus
literalius tekstus ir nuorodas, o po jų – struktūrizuoti problemų įrašai. Trūkstamų blokų,
pasikartojančių blokų ir įtartinai neišversto teksto aptikimui naudojamos deterministinės
euristikos. Šie patikrinimai žymi galimus pažeidimus ar praleidimus, bet nevertina
kalbinio taisyklingumo ar stiliaus kokybės.

## Konfigūracijos reikalavimai

Prieš verčiant, vertimo API, naudojančioms teikėjus, reikia sukonfigūruoti teikėją:

- Markdown ir bloknotų vertimui reikalingas LLM teikėjas. Sukonfigūruokite Azure OpenAI, OpenAI arba Anthropic.
- Vaizdų vertimui naudojamas [sukonfigūruotas vaizdų teikėjas](configuration.md#azure-ai-vision).
- `run_translation` prieš pradedant projekto vertimą atlieka lengvus ryšio patikrinimus.
- Vertimo naudojant agentą `start_*_agent_translation` ir `finish_*_agent_translation` API nekviečia Co-op Translator LLM teikėjų. Paruoštas dalis išverčia pagrindinė programa arba MCP agentas.
- `rewrite_markdown_paths`, `rewrite_notebook_paths`, ir `run_review` yra deterministinės ir joms nereikia teikėjo prisijungimo duomenų.

Būtini Azure OpenAI kintamieji:

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Būtini OpenAI kintamieji:

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

Būtini Anthropic kintamieji:

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` ir `ANTHROPIC_MAX_TOKENS` nuo Co-op Translator 0.22.0 versijos visiems teikėjams pagal numatytuosius nustatymus naudojama Microsoft Agent Framework modelio kliento biblioteka. Kol kas vis dar galima pasirinkti Semantic Kernel naudojant `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`, tačiau taip darant pateikiamas įspėjimas apie nebenaudojamą funkciją; žr. [konfigūraciją](configuration.md#model-client-backend) laipsniško pašalinimo planą.

Pagal numatytuosius nustatymus vaizdams naudojamas [GPT-6.1 Terra sistemoje Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Jei vietoj jo norite naudoti atskirą OCR, sukonfigūruokite Document Intelligence Read taip.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` yra deterministinis ir nereikalauja LLM ar Azure AI Vision konfigūracijos.

## Veikimo pastabos

- Turinio vertimo API atskiria vertimą nuo projekto kelių perrašymo. Aiškiai iškvieskite `rewrite_markdown_paths` arba `rewrite_notebook_paths` kai verčiamame turinyje reikia pakoreguoti su projektu susijusias nuorodas pagal tikslinę vietą.
- Projektų orkestravimo API prie turinio vertimo prideda projektų funkcijas, įskaitant failų paiešką, įrašymą, kelių perrašymą, metaduomenis, valymą ir pasirenkamus atsakomybės apribojimus.
- `run_translation` spausdina eigos ir sąmatų suvestines naudodama tą pačią Rich pagrįstą ataskaitų teikimo priemonę kaip CLI. Neinteraktyvioje aplinkoje pateikiamas paprastas tekstas.
- `dry_run=True` apskaičiuoja sąmatas naudodama virtualius README atnaujinimus, tačiau neįrašo nei README, nei vertimo failų.
- `groups` apdorojami nuosekliai. Prieš pradedant darbą pateikiama bendra sąmata.
- Pasirinkus vaizdų vertimą, jei trūksta Vision konfigūracijos, prieš pradedant vertimą pateikiama klaida.
- Esami kalbų aplankai su alternatyviais pavadinimais aptinkami ir vykdymo metu gali būti perkelti į kanoninius kalbų aplankų pavadinimus.
- `run_review` neveikia, jei trūksta išverstų failų, vertimo metaduomenų arba jie pasenę, Markdown pradžios metaduomenys netaisyklingi/kodo blokų ribos arba išversto bloknoto JSON netaisyklingas.
- `run_review` pagal numatytuosius nustatymus praneša kaip įspėjimus apie trūkstamus vietinius Markdown ir vaizdų nuorodų tikslus.

## Vidinis iškvietimų kelias

API deleguoja darbą tai pačiai pagrindinei realizacijai, kurią naudoja CLI:

Vertimas:

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`, arba `translate_image_content` vertimui atmintyje.
2. `co_op_translator.api.translation.rewrite_markdown_paths` arba `rewrite_notebook_paths` aiškiai nurodytam kelių apdorojimui po vertimo.
3. `co_op_translator.api.translation.run_translation` visai projektų orkestracijai.
4. `co_op_translator.config.Config`, `LLMConfig`, ir `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. specializuoti projektų vertimo mišiniai, skirti Markdown, bloknotams ir vaizdams.
8. Markdown, bloknotų, teksto ir vaizdų vertikliai, esantys `co_op_translator.core`.

Peržiūra:

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. deterministinės patikros, esančios `co_op_translator.review.checks`

Toliau nurodytos klasės naudingos prižiūrėtojams, tačiau nėra eksportuojamos kaip stabilios paketo lygmens API dalis.

| Klasė | Modulis | Paskirtis |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | Koordinuoja projektų lygmens vertimą, katalogų tvarkymą, kiekvienos kalbos metaduomenų normalizavimą ir delegavimą Markdown, bloknotų bei vaizdų vertikliams. |
| `TranslationManager` | `co_op_translator.core.project.translation` | Atlieka asinchroninį failų apdorojimą: apdoroja Markdown, bloknotus ir vaizdus, aptinka pasenusius duomenis bei atnaujina vertimo metaduomenis. |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | Orkestruoja Markdown failų skaitymą, turinio vertimą, kelių perrašymą, metaduomenis, atsakomybės apribojimus ir įrašymą. |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | Orkestruoja bloknotų failų skaitymą, Markdown langelių vertimą, kelių perrašymą, metaduomenis, atsakomybės apribojimus ir įrašymą. |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | Orkestruoja šaltinio vaizdų paiešką, vaizdų vertimą, išvesties kelius, metaduomenis ir įrašymą. |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | Randa išverstų Markdown failų poras, vertina vertimo kokybę ir nuskaito patikimumo metaduomenis, skirtus mažo patikimumo vertimų taisymo darbo eigoms. |
| `ReviewRunner` | `co_op_translator.review.runner` | Koordinuoja deterministines peržiūros patikras visuose šaltinio failuose, tikslinėse kalbose ir sukonfigūruotuose vertimų kataloguose. |
| `ReviewTarget` | `co_op_translator.review.targets` | Aprašo šaltinio šakninį katalogą ir šiame kataloge peržiūrimą vertimų išvesties katalogą. |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | Aptinka senus kalbų aplankus su alternatyviais pavadinimais ir parengia kanoninių BCP 47 aplankų perkėlimo planus. |
| `Config` | `co_op_translator.config.base_config` | Įkelia `.env` failus ir tikrina, ar sukonfigūruoti būtini LLM ir pasirinktiniai Vision teikėjai. |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | Automatiškai aptinka Azure OpenAI, OpenAI arba Anthropic, patikrina būtinuosius aplinkos kintamuosius ir vykdo teikėjo ryšio patikras. |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | Aptinka pasirinktą vaizdų teikėją ir vykdo vaizdų vertimo ryšio patikras. |