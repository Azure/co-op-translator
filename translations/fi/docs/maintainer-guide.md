# Ylläpitäjän opas

Tällä sivulla kuvataan, miten API, CLI ja dokumentaatiosivusto liittyvät toisiinsa.

## Julkisen API:n rajapinta

Vakaa Python-API viedään seuraavista:

```python
co_op_translator.api
```

Julkinen API koostuu sisällön käännösapufunktioista, polkujen uudelleenkirjoitusapufunktioista, projektin orkestroinnista ja tarkistuksesta:

```python
from co_op_translator.api import (
    ImageTranslationOptions,
    MarkdownTranslationOptions,
    NotebookTranslationOptions,
    TranslationBaseline,
    TranslationStateProvider,
    TranslationUpdate,
    run_review,
    run_translation,
    rewrite_markdown_paths,
    rewrite_notebook_paths,
    translate_image_content,
    translate_markdown_content,
    translate_notebook_content,
    translate_project,
)
```

`TranslationStateProvider` on isännöityjen integraatioiden pysyvyysrajapinta.
Sen on pidettävä luodut ehdotukset erillään hyväksytyistä lähtötasoista, jotta
yhdistämättömästä käännöksestä ei voi tulla totuuden lähdettä.

Kun lisäät uusia julkisia API-rajapintoja, päivitä seuraavat:

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- asiaankuuluvat API-testit hakemistossa `tests/co_op_translator/`, kuten `test_api.py` tai `test_review_api.py`

Vältä dokumentoimasta alemman tason `core` moduuleja vakaana API:na, ellei projektin ole tarkoitus tukea niitä suoraan.

## CLI:n käynnistyspisteet

Paketti määrittelee seuraavat Poetry-skriptit:

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` jakaa suorituksen skriptin nimen perusteella:

- `translate` kutsuu `co_op_translator.cli.translate.translate_command`
- `evaluate` kutsuu `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` kutsuu `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` kutsuu `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` ohittaa `__main__.py` ja kutsuu `co_op_translator.mcp.server:main` suoraan.

Kun lisäät tai muutat CLI-valintoja, päivitä seuraavat:

- asiaankuuluva `src/co_op_translator/cli/*.py` komento
- `docs/cli.md`
- CLI:hin liittyvät testit, jos toiminta muuttuu

## MCP-palvelin

MCP-palvelin on toteutettu seuraavassa:

```python
co_op_translator.mcp.server
```

Palvelin kietoo tarkoituksella julkisen Python-API:n alemman tason kutsumisen sijaan `core` moduuleihin. Säilytä tämä rajaus, jotta MCP-asiakkaat, Python-kutsujat ja CLI toimivat samalla tavalla.

Kun lisäät tai muutat MCP-työkaluja, päivitä seuraavat:

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` jos julkisen API:n pinta muuttuu

Tietovaraston käännöstyökalut ovat kutsuttavissa MCP:n kautta ja voivat kirjoittaa useita tiedostoja. Pidä `dry_run=True` oletuksena ja edellytä `confirm_write=True` ennen projektin kääntämistä ilman kuivaharjoittelua.

## Käännöksen työnkulku

Projektin korkean tason käännöstyönkulku on seuraava:

1. Jäsennä CLI-argumentit tai API-parametrit.
2. Vahvista LLM-määritys komennolla `LLMConfig`.
3. Vahvista määritetty kuvantarjoaja, kun kuvien käännös on valittuna.
4. Normalisoi kielikoodit.
5. Tunnista vanhat kielikansion aliakset.
6. Arvioi käännöksen määrä.
7. Päivitä README-tiedoston kieli-/ja kurssiosiot tarvittaessa.
8. Delegoi projektin kääntäminen kohteelle `ProjectTranslator`.
9. `ProjectTranslator` delegoi tiedostojen käsittelyn kohteelle `TranslationManager`.

`TranslationManager` koostuu tarkoitukseen rajatuista tiedostotyyppikohtaisista mixineistä:

- `ProjectMarkdownTranslationMixin` käsittelee Markdown-tiedostojen lukemisen, sisällön kääntämisen, polkujen uudelleenkirjoituksen, metatiedot, vastuuvapauslausekkeet ja kirjoittamisen.
- `ProjectNotebookTranslationMixin` käsittelee muistikirjatiedostojen lukemisen, Markdown-solujen kääntämisen, polkujen uudelleenkirjoituksen, metatiedot, vastuuvapauslausekkeet ja kirjoittamisen.
- `ProjectImageTranslationMixin` käsittelee kuvien etsimisen ja tekstin poiminnan/kääntämisen, renderöityjen kuvien kirjoittamisen ja metatiedot.

Alemman tason sisältö-API:t ohittavat projektin työnkulun:

1. `translate_markdown_content` ja `translate_notebook_content` kääntävät vain muistissa olevaa sisältöä.
2. `translate_image_content` kääntää yksittäisen kuvan tekstin ja palauttaa renderöidyn kuvaobjektin.
3. `rewrite_markdown_paths` ja `rewrite_notebook_paths` ovat nimenomaisia jälkikäsittelyapufunktioita. Ne eivät käännä eivätkä kirjoita projektiin.

## Tarkistuksen työnkulku

Deterministinen tarkistuksen työnkulku on seuraava:

1. Jäsennä CLI-argumentit tai API-parametrit.
2. Normalisoi pyydetyt kielikoodit.
3. Muodosta yksi tai useampi tarkistuskohde kohteesta `root_dir`, `root_dirs`, tai `groups`.
4. Rajaa lähdetiedostoja tarvittaessa komennolla `--changed-from`.
5. Suorita deterministiset rakenteen, käännöksen ajantasaisuuden, Markdown-eheyden sekä paikallisten linkkien/ja kuvapolkujen tarkistukset.
6. Tulosta joko tekstimuotoinen tuloste tai GitHub-muotoinen Markdown.
7. Poistu virhekoodilla, jos tarkistuksessa löytyy virheitä.

Tarkistuksen työnkulku ei vaadi API-avaimia, ja se on käytettävissä paikallisiin tarkistuksiin tai vapaaehtoiseen kuluttajan CI-putkeen. Tämä tietovarasto ei suorita sitä `co-op-review` automaattisesti jokaisessa pull requestissa.

## Kiinnitettyjen riippuvuuksien päivittäminen

Kun muutat riippuvuutta tiedostossa `pyproject.toml`, suorita `poetry lock` ja luo molemmat viennit uudelleen komennolla `poetry-plugin-export`. Säilytä SHA-256-tiivisteet.

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

Säilytä `az-ai-healthcheck[vision]` ja `pyjwt[crypto]` tiedostossa `requirements.txt` jos viejä jättää ylimääräiset nimet pois. Suorita `python -m pytest tests/test_dependency_manifests.py` tarkistaaksesi versiot, tiivisteet ja lisäosat lukitustiedostoa vasten.

Koonti-, dokumentaatio- ja Poetry-käynnistysympäristöillä on erilliset `requirements-*.in` tiedostot. Päivitä niistä yksi suorittamalla vastaavan `.txt` otsikon komento komennolla `--upgrade`. Fuzz-tehtävä käyttää Linuxin x86-64-wheel-pakettia Python 3.12:lle hakemistossa `requirements-fuzz.txt`.

## Dokumentaatiosivusto

Dokumentaatiosivuston määritys on seuraavassa:

```text
mkdocs.yml
requirements-docs.txt
docs/
```

Hakemisto `docs/` on dokumentaation ensisijainen lähde. Älä lisää uusia loppukäyttäjille tarkoitettuja oppaita tämän hakemiston ulkopuolelle, ellei projektissa oteta tarkoituksella käyttöön toista julkaistua dokumentaatiokokonaisuutta.

Koosta paikallisesti:

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

Esikatsele paikallisesti:

```bash
python -m mkdocs serve
```

Luotu sivusto kirjoitetaan kohteeseen `site/`, jonka git ohittaa.

## GitHub Pages -työnkulku

`.github/workflows/docs.yml` koostaa sivuston pull requesteissa ja ottaa sen käyttöön push-tapahtumissa kohteeseen `main`.

Työnkulku asentaa seuraavat:

```bash
pip install --require-hashes -r requirements-docs.txt
```

Dokumentaation työnkulku asentaa vain dokumentaatiotyökalut. `mkdocs.yml` osoittaa `mkdocstrings` kohteeseen `src/` jotta julkisen API:n sivut voidaan renderöidä lähdepuusta asentamatta kaikkia ajonaikaisia riippuvuuksia. Jos tuleva API-dokumentaatio edellyttää valinnaisten ajonaikaisten tarjoajien tuomista koonnin aikana, päivitä sekä `.github/workflows/docs.yml` että tämä opas.

## Dokumentaation laatukriteerit

Suorita ennen dokumentaatiomuutosten yhdistämistä seuraavat komennot:

```bash
python -m mkdocs build --strict
git diff --check
```

Käytä tiukkoja koonteja, jotta rikkinäiset linkit, virheelliset navigointimerkinnät ja API:n renderöintiongelmat havaitaan varhaisessa vaiheessa.