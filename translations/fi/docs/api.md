# Python-rajapinta

Vakaa julkinen Python-rajapinta viedään moduulista `co_op_translator.api`. Useimmat integraatiot käyttävät jotakin seuraavista työnkuluista:

| Käyttötapaus | Käytä tätä, kun | Keskeiset rajapinnat |
| --- | --- | --- |
| Yksittäisten tiedostojen tai asiakirjojen kääntäminen | Sovelluksesi lukee lähdesisällön, kutsuu Co-op Translatoria käännöstä varten ja päättää, minne tulos tallennetaan. | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Sisällön valmistelu isäntäagentin käännettäväksi | MCP-isäntäsi tai sovellusmallisi kääntää tekstilohkot, ja Co-op Translator huolehtii lohkojen jakamisesta ja kokoamisesta. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Koko tietovaraston kääntäminen | Haluat Python-rajapinnan toimivan CLI:n tavoin ja huolehtivan tiedostojen etsinnästä, tulostuspoluista, metatiedoista, siivouksesta ja kirjoittamisesta. | `run_translation` |

Useimmat alemman tason moduulit moduulin `core`, `config`, `review`alla sekä moduuli `utils` ovat näiden rajapinnan aloituspisteiden käyttämiä toteutuksen yksityiskohtia.

MCP-asiakkaat käyttävät samaa julkista rajapintaa [MCP-palvelimen](mcp.md)kautta. Käytä tätä sivua, kun kutsut Pythonia suoraan, ja MCP-opasta, kun tarjoat Co-op Translatorin agentille tai editorille. Jos pohdit CLI:n, Python-rajapinnan ja MCP:n välisiä eroja, aloita sivulta [Valitse työnkulku](workflows.md).

## Ensimmäinen API-työnkulku

Aloita tästä, jos kutsut Co-op Translatoria Python-koodista:

1. Määritä LLM-palveluntarjoaja kohdassa [Määritys](configuration.md), ellet ainoastaan valmistele Markdown- tai muistikirjalohkoja isäntäagentin käännettäväksi.
2. Päätä, hallitseeko sovelluksesi tiedoston I/O:ta.
3. Käytä sisältörajapintoja, kun sovelluksesi lukee ja kirjoittaa yksittäisiä tiedostoja.
4. Käytä `run_translation` , kun Co-op Translatorin pitäisi käsitellä tietovarastoa CLI:n tavoin.
5. Käytä `run_review` käännöksen jälkeen, jos tarvitset automaatiossa deterministisiä tarkistuksia.

| Tavoite | Aloita tällä rajapinnalla |
| --- | --- |
| Yhden Markdown-merkkijonon tai -tiedoston kääntäminen | `translate_markdown_content` |
| Yhden muistikirjan sisällön kääntäminen | `translate_notebook_content` |
| Yhden kuvan kääntäminen | `translate_image_content` |
| Anna isäntäagentin kääntää Markdown- tai muistikirjalohkot | `start_markdown_agent_translation` tai `start_notebook_agent_translation` |
| Käännettyjen linkkien uudelleenkirjoitus tulostuspolun valinnan jälkeen | `rewrite_markdown_paths` tai `rewrite_notebook_paths` |
| Koko tietovaraston kääntäminen | `run_translation` |
| Käännetyn tulosteen tarkistaminen | `run_review` |

## Käyttötapaus 1: yksittäisten tiedostojen tai asiakirjojen kääntäminen

Käytä tätä työnkulkua, kun sinulla on jo tiedosto, editorin puskuri, muistikirjan sisältö, MCP-pyyntö tai mukautetun putken syöte. Koodisi hallitsee tiedoston I/O:ta:

1. Lue lähdesisältö.
2. Kutsu sisällön käännösrajapintaa.
3. Kutsu tarvittaessa polkujen uudelleenkirjoitusrajapintaa, jos käännetty sisältö tallennetaan projektin käännöskansioon.
4. Tallenna tulos sovelluksestasi tai palauta se siitä.

Sisällön käännösrajapinnat eivät etsi projektin tiedostoja, kirjoita metatietoja, lisää vastuuvapauslausekkeita eivätkä kirjoita linkkejä automaattisesti uudelleen.

### Markdown-tiedosto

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

Jos käännettyä Markdownia ei tallenneta Co-op Translator -projektin hakemistorakenteeseen, ohita `rewrite_markdown_paths` ja tallenna käännetty merkkijono suoraan.

### Muistikirjatiedosto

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

`translate_notebook_content` kääntää Markdown-solut ja säilyttää muut solut ennallaan. Polkujen uudelleenkirjoitusta käytetään vain Markdown-soluihin.

### Kuvatiedosto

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

`translate_image_content` lukee lähdekuvan ja palauttaa renderöidyn `PIL.Image.Image`. Se ei kirjoita käännettyjä kuvan metatietoja.

## Käyttötapaus 2: koko tietovaraston kääntäminen

Käytä tätä työnkulkua, kun haluat Python-rajapinnan toimivan `translate` CLI:n `run_translation` tavoin. Se etsii tuetut tiedostot, kääntää valitut sisältötyypit, kirjoittaa polut uudelleen, kirjoittaa tulostiedostot, päivittää metatiedot ja suorittaa käännöksen ylläpitotehtäviä, kuten siivouksen.

`run_translation` on suositeltu projektin orkestroinnin aloituspiste. `translate_project` on viety yhteensopivuusaliaksena, jolla on sama toiminta.

Käännä nykyisen tietovaraston Markdown-tiedostot koreaksi ja japaniksi:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

Käännä vain tietyn projektin juuren muistikirjat:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

Esikatsele käännösmäärää kirjoittamatta tiedostoja:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

Määritä agentin suoritukselle lähde, tuloste, tiedostojen etsintä ja konteksti:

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

`source` ja `output` ovat aliaksia kohteille `root_dir` ja `translations_dir`.
Yhteinen polunratkaisin sulkee automaattisesti pois tulostehakemiston, jos se sijaitsee
lähdehakemiston sisällä. Kontekstimerkkijono tai UTF-8-koodattu kontekstitiedosto lisätään
pakollisten syntaksin säilytyssääntöjen jälkeen ja ennen lähdesisältöä.

Käännä tekstitiedostoja samanaikaisesti kunkin käännösvaiheen sisällä:

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` on oltava positiivinen kokonaisluku; oletusarvo on `1`. Se rajoittaa aktiivisten
tiedosto-/ja kielitöiden määrää, myös vanhentuneiden käännösten ja vain README-tiedostoja sisältävien kielten osalta.
Kuvien samanaikaisuuden hallinta säilyy ennallaan, ja juuret sekä ryhmät suoritetaan edelleen
peräkkäin. Valitse palveluntarjoajasi kiintiöihin sopiva raja; tämä ei ole
pyyntömäärän minuutissa rajoittava mekanismi. Tulokset pysyvät yhteydessä syötteen
tiedosto-/ja kielipariin, vaikka työt valmistuisivat eri järjestyksessä.

Kirjaa integraation etenemistä rakenteisina tapahtumina:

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

Tapahtumat noudattavat versioitua skeemaa `co-op.translation.event.v1`. Integraatioiden tulee
perustua vakaisiin kenttiin, kuten `type` ja `stage_key`, ei käyttäjälle näkyvään
konsolitekstiin tai `stage_label`. Jokainen tapahtuma sisältää kentät `schema`, `type`,
`run_id`ja `timestamp`; tyypin mukaan määräytyviä kenttiä ovat tiedosto ja kieli,
uudelleenyrityslohko ja yritys, vaiheen eteneminen, arviot sekä käännettyjen ja
epäonnistuneiden tiedostojen lopulliset määrät. Tapahtumat eivät sisällä palveluntarjoajan tunnistetietoja, kehotteita eivätkä
käännettyjen asiakirjojen sisältöä.

Kun `plan_json_path` on määritetty, suunnitelmassa käytetään
`co-op.translation.plan.v1`. Siihen kirjataan ratkaistut polut, sisällytys- ja poissulkemiskuviot, kielet, uudet,
vanhentuneet ja/nykyiset/tiedosto- ja kieliparit, arviot sekä
se, tarvitaanko palveluntarjoajan käyttöoikeuksia. Usean juuren suunnitelma sisältää `plans`
juurikohtaisista tietueista koostuvan taulukon.

Käännä yhdellä kutsulla useita sisältöjuuria:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

Kirjoita käännökset määritettyihin tulosteryhmiin:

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

Käytä kielikohtaista paikkamerkkiä, kun kunkin kielen sisällä tarvitaan alihakemisto:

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

Jos mitään seuraavista ei ole määritetty: `markdown`, `notebook`, tai `images` , rajapinta kääntää kaikki tuetut tyypit: Markdownin, muistikirjat ja kuvat.

<a id="configure-markdown-recovery-models"></a>

**Markdown-palautumismallien määrittäminen**

Välitä nimet ensimmäisessä määritetyssä Azure OpenAI -resurssissa olevista käyttöönotoista valitaksesi
ensisijaisen mallin ja palautumismallin Python-käännösajolle.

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

Jos ensisijainen käyttöönotto ei läpäise lohkon tulosteen tarkistuksia kahdesti, Co-op
Translator käyttää kyseisen lohkon palautumiskäyttöönottoa kerran. Jos kääntäjä
on vahvistanut lohkon alun, sille lähetetään vain puuttuva osa. Budjettia
sovelletaan kaikkiin tämän ajon tiedostoihin ja ryhmiin. Kun pyydetään useita kieliä,
budjetti jaetaan tasan, ja ylimääräiset kutsut kohdistetaan
pyyntöjärjestyksessä. Jos kieliä on enemmän kuin budjetti sallii, kukin kieli
voi käyttää yhden kutsun niin kauan kuin ajon budjetissa on varaa.

Kun linkkien tai koodin sijoittelun tarkistus epäonnistuu, uudelleenyritys kääntää muokattavat
tekstijaksot, kokoaa ne uudelleen alkuperäiseen Markdowniin ja tarkistaa
tuloksen. Kun käytössä on nimenomainen Markdown-mallin reititys, tarkistus säilyttää suojattujen linkki- ja koodimerkkien
alkuperäisen järjestyksen kullakin rivillä ja hylkää uuden
Markdown-koodin, joka on lisätty näiden merkkien ulkopuolelle.

### Säilytä hyväksytyt ihmisen tekemät muokkaukset käännöstilan tarjoajan avulla

Oletusarvoisesti Co-op Translator jatkaa tiedostotasolla. Valmiit tiedostot, joiden
lähdetiiviste täsmää, ohitetaan, ja epäonnistuneita tiedostoja yritetään uudelleen seuraavalla
ajokerralla. Kun Markdown-lähde on vanhentunut, koko käännetty tiedosto luodaan uudelleen.
Tallennettua lohkotason jatkamistilaa ei ole tällä hetkellä saatavilla. Isännöidyt
integraatiot voivat halutessaan välittää `TranslationStateProvider` säilyttääkseen muutokset lähdelohkoissa, jotka eivät ole muuttuneet.
muokkausten säilyttämiseksi

Tarjoaja toimittaa viimeksi hyväksytyn lähde- ja/kohdeparin ja tallentaa jokaisen uuden
ehdokkaan. Hyväksyminen on edelleen integraation vastuulla – esimerkiksi
käännöksen pull requestin yhdistämisen jälkeen:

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

Kun Markdown-tiedostolla on kelvollinen hyväksytty lähtötaso, Co-op Translator kohdistaa
ylätason Markdown-lohkot. Muuttumattomissa lähdelohkoissa käytetään uudelleen nykyisiä käännettyjä
lohkoja, mukaan lukien ihmisten tekemät muokkaukset; muuttuneet tai lisätyt lähdelohkot lähetetään
käännettäviksi; poistetut lähdelohkot poistetaan. Jos kohdistus on epäselvä,
kohderakenne on muuttunut, lohkon käännös on virheellinen tai lähtötasoa ei ole
saatavilla, Co-op Translator siirtyy turvallisesti takaisin nykyiseen koko tiedoston
käännöspolkuun.

Tämä rajapinta tallentaa asiakirjan käännöstilan, ei asiakirjojen välistä ilmausten tai
jaksojen käännösmuistia. Sitä käytetään tällä hetkellä Markdown-projektin
kääntämiseen. Muistikirjojen ja kuvien toiminta ei muutu. Parametrin `update=True`
välittäminen pyytää silti koko tiedoston uudelleenluontia.

Jos yhden tai useamman tiedoston kääntäminen epäonnistuu, `run_translation` nostaa
`PartialTranslationError` projektityönkulun päätyttyä sen sijaan, että
ilmoittaisi ajon onnistuneeksi tulosteen puuttumisesta huolimatta. Sen `translated`, `failed`,
ja `errors` kentät kuvaavat osittaista tulosta. Integraatioiden tulee säilyttää
epäonnistuneiden tiedostojen aiempi hyväksytty käännöstila.

## Käännetyn tulosteen tarkistaminen

`run_review` suorittaa deterministiset käännöstarkistukset ilman LLM- tai Vision-tunnistetietoja.

!!! huomautus ”Beeta”
    `run_review` on beeta-asteella oleva deterministinen tarkistusrajapinta. Se ei kutsu mallipalveluntarjoajia eikä kirjoita tiedostoja, mutta tarkistukset ja ongelmien skeemat voivat muuttua.

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

Käytä README-tiedoston kääntämisen jälkeen samaa laajuutta tarkistukseen:

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` tarkistaa vain `README.md` kunkin määritetyn lähdejuuren alta,
mukautetut `groups` ja tulostehakemistot mukaan lukien. Muut asiakirjat ja sisäkkäiset
README-tiedostot jätetään pois. Puuttuva lähde-README aiheuttaa virheen `ValueError`; epäonnistuneet
käännöstarkistukset aiheuttavat virheen `RuntimeError`.

Tarkista vain perustason viiteen verrattuna muuttuneet tiedostot ja tulosta GitHub-muotoiltu tulos:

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

## API-esimerkkejä kopioitavaksi

Käännä Markdown-sisältöä kirjoittamatta tiedostoja:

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

Markdown-käännös suojaa aidatut, sisennetyt ja tekstinsisäiset koodit, HTTP-(S) URL-osoitteet,
GitHubin fragmenttikohteet, Markdown-linkkien ja -kuvien kohteet sekä
`href`/`src` HTML-määritteet ennen tekstin lähettämistä mallille. Näkyvät linkkien
nimet, HTML-teksti ja ympäröivä proosa voidaan edelleen kääntää. Sijoita ympäristömuuttujien nimet,
komentotulkin komennot, tiedostopolut ja ohjelmointitunnisteet koodijaksoihin
tai anna nimenomaiset säilytysohjeet parametrilla `context` tai
`context_file`.

Käännä Markdown ja kirjoita linkit uudelleen:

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

Käännä tietovarasto Pythonista:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

Käännä useita juuria:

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

Säilytä sanaston termit:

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

## Julkiset aloituspisteet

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

## Sisällön käännösrajapinnat

Sisällön käännösrajapinnat on tarkoitettu integraatioille, joilla on jo sisältöä muistissa, kuten editorilaajennukselle, MCP-työkalulle, muistikirjan käsittelijälle tai mukautetulle putkelle.

| Funktio | Syöte | Tuloste | Tiedoston I/O | Huomautukset |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | Ei | Asynkroninen. Kääntää vain Markdown-sisällön. Se ei kirjoita linkkejä uudelleen, kirjoita metatietoja eikä lisää vastuuvapauslausekkeita. |
| `translate_notebook_content` | Muistikirjan JSON `str` tai `dict` | Muistikirjan JSON `str` | Ei | Asynkroninen. Kääntää Markdown-solut ja säilyttää muut solut ennallaan. Se ei kirjoita linkkejä uudelleen, kirjoita metatietoja eikä lisää vastuuvapauslausekkeita. |
| `translate_image_content` | Kuvan polku | `PIL.Image.Image` | Lukee vain lähdekuvan | Synkroninen. Poimii ja kääntää kuvan tekstin ja palauttaa renderöidyn kuvan. Ei tallenna käännetyn kuvan metatietoja. |

`translate_markdown_content` ja `translate_notebook_content` hyväksyvät valinnaisen `source_path` asetustensa kautta. Polku välitetään kääntäjälle kontekstina; kutsujat vastaavat itse mahdollisesta projektikohtaisesta polun uudelleenkirjoituksesta käännöksen jälkeen.

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

Samat asetukset voi välittää myös sanakirjoina:

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## Agentin avustamat käännös-API:t

Agentin avustamat API:t eivät kutsu Co-op Translatorin määritettyä LLM-palveluntarjoajaa. Ne valmistelevat Markdown- tai muistikirjan osia isäntäagentin käännettäviksi ja kokoavat sitten lopullisen sisällön käännetyistä osista.

| Funktio | Käyttötarkoitus |
| --- | --- |
| `start_markdown_agent_translation` | Palauttaa itsenäisen Markdown-työn, joka sisältää osat, kehotteet ja uudelleenkokoamistilan. |
| `finish_markdown_agent_translation` | Kokoaa Markdownin uudelleen työn ja isäntäagentin kääntämien osien perusteella. |
| `start_notebook_agent_translation` | Palauttaa muistikirjatyön, joka sisältää Markdown-solujen osat isäntäagentin käännettäviksi. |
| `finish_notebook_agent_translation` | Kokoaa muistikirjan JSONin uudelleen säilyttäen koodisolut, tulosteet ja metatiedot. |

Tämä työnkulku on tarkoitettu pääasiassa MCP-isännille. Jos tarvitset tuotantokäyttöön tarkoitettua repositorion käännöstä, jossa Co-op Translator hallitsee palveluntarjoajien kutsuja, käytä `translate_markdown_content`, `translate_notebook_content`, tai `run_translation`.

## Polkujen uudelleenkirjoitus-API:t

Polkujen uudelleenkirjoitus-API:t eivät käännä mitään. Ne päivittävät linkit ja etumetadatassa olevat polut sen jälkeen, kun kutsuja tietää lähdepolun, käännetyn kohdepolun ja projektin rakenteen.

| Funktio | Kohde | Huomautukset |
| --- | --- | --- |
| `rewrite_markdown_paths` | Markdownin runko ja etumetadata | Kirjoittaa uudelleen Markdown-linkit ja tuetut etumetadatan polkukentät käännettyä kohdetta varten. |
| `rewrite_notebook_paths` | Muistikirjan JSONin Markdown-solut | Käyttää Markdown-polkujen uudelleenkirjoitusta jokaiseen Markdown-soluun ja jättää muut kuin Markdown-solut ennalleen. |

-argumentti `policy` voi olla sanakirja, jossa on seuraavat kentät:

| Kenttä | Pakollinen | Käyttötarkoitus |
| --- | --- | --- |
| `language_code` | Kyllä | Kohdekielen koodi, kuten `"ko"` tai `"pt-BR"`. |
| `root_dir` | Ei | Lähdeprojektin juurihakemisto. Oletusarvo on `"."`. |
| `translations_dir` | Ei | Tekstikäännösten tuloshakemisto. Oletusarvo on `translations` hakemiston alla `root_dir`. |
| `translated_images_dir` | Ei | Käännettyjen kuvien tuloshakemisto. Oletusarvo on `translated_images` hakemiston alla `root_dir`. |
| `translation_types` | Ei | Käytössä olevat käännöstyypit. Oletusarvoina Markdown, muistikirjat ja kuvat. |
| `lang_subdir` | Ei | Valinnainen alihakemisto kunkin kielihakemiston alla. |

## Projektin käännösparametrit

| Parametri | Tyyppi | Oletusarvo | Käyttötarkoitus |
| --- | --- | --- | --- |
| `language_codes` | `str` | Pakollinen | Välilyönneillä erotetut kohdekielten koodit, kuten `"ko ja fr"`, tai `"all"`. Alias-koodit normalisoidaan kanonisiksi BCP 47 -arvoiksi. |
| `root_dir` | `str` | `"."` | Yhden käännöskohteen projektin juurihakemisto. Ohitetaan, kun `root_dirs` tai `groups` annetaan. |
| `source` | `str \| Path \| None` | `None` | Alias kohteelle `root_dir` yhden käännöskohteen tapauksessa. |
| `update` | `bool` | `False` | Poistaa ja luo uudelleen valittujen kielten olemassa olevat käännökset. |
| `images` | `bool` | `False` | Sisällytä kuvien käännös käyttäen [määritettyä palveluntarjoajaa](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | Sisällytä Markdown-käännös. |
| `notebook` | `bool` | `False` | Sisällytä Jupyter-muistikirjojen käännös. |
| `debug` | `bool` | `False` | Ota käyttöön virheenkorjauksen lokitus. |
| `save_logs` | `bool` | `False` | Tallenna DEBUG-tason lokitiedostot juurihakemiston `logs/` hakemistoon. |
| `yes` | `bool` | `True` | Vahvista kehotteet automaattisesti ohjelmallisessa käytössä ja CI-käytössä. |
| `add_disclaimer` | `bool` | `False` | Lisää käännettyihin Markdown-tiedostoihin ja muistikirjoihin konekäännöstä koskevat vastuuvapauslausekkeet. |
| `translations_dir` | `str \| None` | `None` | Mukautettu tekstikäännösten tuloshakemisto. Suhteelliset polut ratkaistaan kunkin juurihakemiston perusteella. |
| `output` | `str \| Path \| None` | `None` | Alias kohteelle `translations_dir`. |
| `image_dir` | `str \| None` | `None` | Mukautettu käännettyjen kuvien tuloshakemisto. Suhteelliset polut ratkaistaan kunkin juurihakemiston perusteella. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Useita juurihakemistoja, joilla on samat tulostusasetukset. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Määritetyt `(root_dir, translations_dir)` parit. Ohittaa kohdan `root_dirs`. |
| `repo_url` | `str \| None` | `None` | Repositorion URL-osoite, jota käytetään README-tiedoston kielitaulukkoa koskevien ohjeiden muodostamisessa. |
| `glossaries` | `Iterable[str] \| None` | `None` | Sanastotermit, jotka säilytetään käännöksessä. Kaksoiskappaleet ja tyhjät termit normalisoidaan. |
| `dry_run` | `bool` | `False` | Arvioi käännösmäärä ja esikatsele siirron toimintaa kirjoittamatta tiedostoja. |
| `concurrency` | `int` | `1` | Samanaikaisten tekstitiedostojen/kielikäännösten enimmäismäärä kussakin vaiheessa. Arvon on oltava positiivinen kokonaisluku; se ei muuta kuvien rinnakkaisuutta. |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | Valinnaiset Azure-käyttöönottonimet ja Markdown-osien palautuksen koko suorituksen kattava budjetti. |
| `include` | `Iterable[str] \| None` | `None` | Sisällytä lähdepolut, jotka vastaavat jotakin annetuista glob-kuvioista. |
| `exclude` | `Iterable[str] \| None` | `None` | Jätä pois lähdepolut, jotka vastaavat jotakin annetuista glob-kuvioista. Ratkaistu tulospuu jätetään aina pois, jos se sijaitsee lähteen sisällä. |
| `context` | `str \| None` | `None` | Pakollisten syntaksisääntöjen jälkeen sovellettavat terminologia- ja tyyliohjeet. |
| `context_file` | `str \| Path \| None` | `None` | UTF-8-koodattu tiedosto, joka sisältää käännöskontekstin. Kun myös `context` on määritetty, tiedoston sisältö lisätään sen perään. |
| `progress_callback` | `Callable \| None` | `None` | Vastaanottaa `co-op.translation.event.v1` -objekteja. |
| `json_events_path` | `str \| Path \| None` | `None` | Kirjoittaa edistymistapahtumat NDJSON-muodossa. Ei käytössä kuivakäynnistyksen aikana. |
| `plan_json_path` | `str \| Path \| None` | `None` | Kirjoittaa `co-op.translation.plan.v1` suunnitelman, myös kuivakäynnistyksen aikana. |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | Valinnainen hyväksytyn vertailutason ja ehdokastulosten tallennussovitin Markdownin vaiheittaisia päivityksiä varten. Jos se jätetään pois, nykyinen koko tiedoston käsittely säilyy. |

## Tarkistuksen parametrit

`run_review` on tarkoituksella mahdollisimman pitkälti samanlainen kuin `run_translation` allekirjoitus, jotta automaatio voi siirtyä käännös- ja tarkistustyönkulkujen välillä haarautumista minimoiden.

| Parametri | Tyyppi | Oletusarvo | Käyttötarkoitus |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | Tarkistettavat kohdekielihakemistot. Hyväksytään välilyönneillä erotetut merkkijonot ja iteroitavat arvot. `"all"` tarkistaa kaikki löydetyt käännöskielet. |
| `root_dir` | `str` | `"."` | Yhden tarkistuskohteen projektin juurihakemisto. Ohitetaan, kun `root_dirs` tai `groups` annetaan. |
| `markdown` | `bool` | `False` | Sisällytä Markdown- ja MDX-lähdetiedostot. |
| `notebook` | `bool` | `False` | Sisällytä Jupyter-muistikirjojen lähdetiedostot. |
| `images` | `bool` | `False` | Varattu käännösasetusten yhdenmukaisuuden vuoksi. Kuvaviitteisiin johtavat linkit tarkistetaan Markdownista. |
| `translations_dir` | `str \| None` | `None` | Mukautettu tekstikäännösten tuloshakemisto. Suhteelliset polut ratkaistaan kunkin juurihakemiston perusteella. |
| `include` | `Iterable[str] \| None` | `None` | Sisällytä lähdepolut, jotka vastaavat jotakin annetuista glob-kuvioista. |
| `exclude` | `Iterable[str] \| None` | `None` | Jätä pois lähdepolut, jotka vastaavat jotakin annetuista glob-kuvioista. Sisäkkäinen tulospuu jätetään pois automaattisesti. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Useita juurihakemistoja, joilla on samat tulostusasetukset. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Määritetyt `(root_dir, translations_dir)` parit. Ohittaa kohdan `root_dirs`. |
| `changed_from` | `str \| None` | `None` | Git-viite, jolla tarkistus rajataan muutettuihin lähdetiedostoihin. |
| `readme_only` | `bool` | `False` | Tarkista vain `README.md` kunkin lähdejuurihakemiston alta. Jos lähteen README-tiedosto puuttuu, nostetaan `ValueError`. |
| `output_format` | `str` | `"text"` | Tarkistustulosten muoto. Tuetut arvot ovat `"text"`, `"github"`, ja `"json"`. |
| `fail_on_warnings` | `bool` | `False` | Käsittele varoituksia virheinä virheiden lisäksi. |
| `debug` | `bool` | `False` | Ota käyttöön virheenkorjauksen lokitus. |
| `save_logs` | `bool` | `False` | Tallenna DEBUG-tason lokitiedostot juurihakemiston `logs/` hakemistoon. |

Jos yhtäkään seuraavista `markdown`, `notebook`, tai `images` ei ole määritetty, API tarkistaa Markdownin, muistikirjat ja kuvaviitteet soveltuvin osin. Tarkistus ei kutsu LLM-palveluntarjoajaa eikä vaadi API-avaimia.

JSON-tarkistustuloste käyttää muotoa `co-op.translation.verification.v1`. Se ilmoittaa
ratkaistut lähdetiedostot ja kielet, tilan ja ongelmien määrät sekä totuusarvot, jotka kuvaavat
lähteen ajantasaisuutta, Markdown-rakennetta, ilmeistä täydellisyyttä, suojattuja
kirjaimellisia merkkijonoja ja linkkejä. Lisäksi se sisältää rakenteiset ongelmatietueet. Puuttuvien osioiden,
kaksoisosioiden ja epäilyttävän kääntämättömän proosan tunnistaminen perustuu deterministisiin
heuristiikkoihin. Tarkistukset nostavat esiin todennäköisiä vaurioita tai puutteita; ne eivät mittaa
kielellistä oikeellisuutta tai tyylin laatua.

## Määritysvaatimukset

Palveluntarjoajaa käyttävät käännös-API:t vaativat palveluntarjoajan määrityksen ennen kääntämistä:

- Markdownin ja muistikirjojen käännös vaatii LLM-palveluntarjoajan. Määritä Azure OpenAI, OpenAI tai Anthropic.
- Kuvien käännös käyttää [määritettyä kuvapalveluntarjoajaa](configuration.md#azure-ai-vision).
- `run_translation` suorittaa kevyet yhteystarkistukset ennen projektin käännöksen aloittamista.
- Agentin avustamat `start_*_agent_translation` ja `finish_*_agent_translation` API:t eivät kutsu Co-op Translatorin LLM-palveluntarjoajia. Isäntäsovellus tai MCP-agentti kääntää valmistellut osat.
- `rewrite_markdown_paths`, `rewrite_notebook_paths`, ja `run_review` ovat deterministisiä eivätkä vaadi palveluntarjoajan tunnistetietoja.

Vaaditut Azure OpenAI -muuttujat:

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Vaaditut OpenAI-muuttujat:

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

Vaaditut Anthropic-muuttujat:

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` ja `ANTHROPIC_MAX_TOKENS` ovat valinnaisia. Microsoft Agent Framework on kaikkien palveluntarjoajien oletusmalliasiakas Co-op Translatorin versiosta 0.22.0 alkaen. Semantic Kernel voidaan edelleen valita tilapäisesti asetuksella `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`, mutta tämä aiheuttaa käytöstäpoistovaroituksen; katso [määrityksen](configuration.md#model-client-backend) vaiheittaisen poistamisen suunnitelma.

Kuvien oletusmallina on [GPT-6.1 Terra Azure OpenAIssa](azure-ai-setup.md#translate-images-with-azure-openai). Jos haluat käyttää sen sijaan erillistä OCR:ää, määritä Document Intelligence Read seuraavasti.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` on deterministinen eikä edellytä LLM:n tai Azure AI Visionin määrityksiä.

## Toimintaa koskevia huomioita

- Sisällön käännösrajapinnat pitävät kääntämisen erillään projektipolkujen uudelleenkirjoituksesta. Kutsu `rewrite_markdown_paths` tai `rewrite_notebook_paths` nimenomaisesti, kun käännetyn sisällön projektisuhteiset linkit on mukautettava kohdesijaintiin.
- Projektin orkestrointirajapinnat lisäävät sisällön kääntämiseen projektikohtaista toimintaa, kuten tiedostojen etsimisen, kirjoittamisen, polkujen uudelleenkirjoituksen, metatiedot, siivouksen ja valinnaiset vastuuvapauslausekkeet.
- `run_translation` tulostaa edistymis- ja arvioyhteenvedot samalla Rich-pohjaisella raportointityökalulla kuin CLI. Ei-vuorovaikutteisessa tulosteessa käytetään pelkkää tekstiä.
- `dry_run=True` laskee arviot README-tiedoston virtuaalisten päivitysten perusteella, mutta ei kirjoita README-tiedostoa eikä käännöstiedostoja.
- `groups` käsitellään peräkkäin. Yhdistetty arvio tulostetaan ennen työn aloittamista.
- Kun kuvien kääntäminen on valittu, puuttuva Vision-määritys aiheuttaa virheen ennen kääntämisen alkamista.
- Olemassa olevat aliaspohjaiset kielikansiot tunnistetaan, ja ne voidaan ajon yhteydessä siirtää kanonisiin kielikansioiden nimiin.
- `run_review` epäonnistuu, jos käännettyjä tiedostoja puuttuu, käännösmetadata puuttuu tai on vanhentunutta taikka Markdown-etumetadata on virheellistä/koodiaitauksia tai käännetyn muistikirjan JSON on virheellistä.
- `run_review` ilmoittaa oletusarvoisesti varoituksina puuttuvista paikallisista Markdown- ja kuvakohteista.

## Sisäinen kutsupolku

Rajapinta delegoi työn samaan ydintoteutukseen, jota CLI käyttää:

Kääntäminen:

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`, tai `translate_image_content` muistissa tapahtuvaan kääntämiseen.
2. `co_op_translator.api.translation.rewrite_markdown_paths` tai `rewrite_notebook_paths` nimenomaiseen polkujen jälkikäsittelyyn.
3. `co_op_translator.api.translation.run_translation` täyden projektin orkestrointiin.
4. `co_op_translator.config.Config`, `LLMConfig`, ja `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. Kohdennetut projektikäännöksen mixinit Markdownille, muistikirjoille ja kuville.
8. Markdown-, muistikirja-, teksti- ja kuvakääntäjät hakemistossa `co_op_translator.core`.

Tarkistus:

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. Deterministiset tarkistukset hakemistossa `co_op_translator.review.checks`

Seuraavat luokat ovat hyödyllisiä ylläpitäjille, mutta niitä ei viedä pakettitason vakaana rajapintana.

| Luokka | Moduuli | Vastuualue |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | Koordinoi projektitason kääntämistä, hakemistojen hallintaa, kielikohtaisten metatietojen normalisointia sekä delegointia Markdown-, muistikirja- ja kuvakääntäjille. |
| `TranslationManager` | `co_op_translator.core.project.translation` | Suorittaa asynkronisen tiedostonkäsittelyn Markdownille, muistikirjoille ja kuville, tunnistaa vanhentuneet käännökset sekä päivittää käännösmetatiedot. |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | Orkestroi Markdown-tiedostojen lukemisen, sisällön kääntämisen, polkujen uudelleenkirjoituksen, metatiedot, vastuuvapauslausekkeet ja kirjoittamisen. |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | Orkestroi muistikirjatiedostojen lukemisen, Markdown-solujen kääntämisen, polkujen uudelleenkirjoituksen, metatiedot, vastuuvapauslausekkeet ja kirjoittamisen. |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | Orkestroi lähdekuvien etsimisen, kuvien kääntämisen, tulostuspolut, metatiedot ja kirjoittamisen. |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | Etsii käännetyt Markdown-parit, arvioi käännöksen laatua ja lukee luottamusmetatiedot heikon luottamuksen käännösten korjaustyönkulkuja varten. |
| `ReviewRunner` | `co_op_translator.review.runner` | Koordinoi deterministisiä tarkistuksia lähdetiedostojen, kohdekielten ja määritettyjen käännösjuurten välillä. |
| `ReviewTarget` | `co_op_translator.review.targets` | Kuvaa lähdejuuren ja kyseisen juuren osalta tarkistettavan käännösten tulostushakemiston. |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | Tunnistaa vanhat aliaskielikansiot ja valmistelee kanonisten BCP 47 -kansioiden siirtosuunnitelmat. |
| `Config` | `co_op_translator.config.base_config` | Lataa `.env` tiedostot ja tarkistaa, onko vaaditut LLM- ja valinnaiset Vision-palveluntarjoajat määritetty. |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | Tunnistaa Azure OpenAI-, OpenAI- tai Anthropic-palveluntarjoajan automaattisesti, tarkistaa vaaditut ympäristömuuttujat ja suorittaa palveluntarjoajan yhteystestit. |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | Tunnistaa valitun kuvapalveluntarjoajan ja suorittaa kuvien kääntämisen yhteystestit. |