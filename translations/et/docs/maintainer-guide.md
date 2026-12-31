# Hooldaja juhend

See leht võtab kokku, kuidas API, CLI ja dokumentatsiooni veebisait on omavahel seotud.

## Avaliku API piir

Stabiilne Python API eksporditakse järgmisest:

```python
co_op_translator.api
```

Avalik API koosneb sisu tõlkimise abifunktsioonidest, radade ümberkirjutamise abifunktsioonidest, projekti töövoo juhtimisest ja ülevaatusest:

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

`TranslationStateProvider` on majutatud integratsioonide püsivuspiir.
See peab hoidma loodud kandidaadid vastuvõetud lähteandmetest eraldi, et
ühendamata tõlge ei saaks tõeallikaks.

Uute avalike API-de lisamisel uuenda järgmist:

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- asjakohased API testid kataloogis `tests/co_op_translator/`näiteks `test_api.py` või `test_review_api.py`

Väldi madalama taseme `core` moodulite dokumenteerimist stabiilse API-na, välja arvatud juhul, kui projekt kavatseb neid otseselt toetada.

## CLI sisenemispunktid

Pakett määratleb järgmised Poetry skriptid:

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` suunab käivituse skripti nime järgi:

- `translate` kutsub välja `co_op_translator.cli.translate.translate_command`
- `evaluate` kutsub välja `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` kutsub välja `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` kutsub välja `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` jätab vahele `__main__.py` ja kutsub välja `co_op_translator.mcp.server:main` otse.

CLI suvandite lisamisel või muutmisel uuenda järgmist:

- asjakohane `src/co_op_translator/cli/*.py` käsk
- `docs/cli.md`
- CLI-ga seotud testid, kui käitumine muutub

## MCP-server

MCP-server on rakendatud failis:

```python
co_op_translator.mcp.server
```

Server kasutab teadlikult avalikku Python API-t, mitte madalama taseme `core` mooduleid. Hoia see piir alles, et MCP kliendid, Pythoni kasutajad ja CLI käituksid ühtmoodi.

MCP tööriistade lisamisel või muutmisel uuenda järgmist:

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` kui avaliku API pind muutub

Hoidla tõlketööriistu saab MCP kaudu käivitada mudel ning need võivad kirjutada paljudesse failidesse. Hoia `dry_run=True` vaikeseadena ja nõua `confirm_write=True` enne projektis tõlkimist, kui kuivkäivituse režiim pole sisse lülitatud.

## Tõlkevoog

Projekti tõlkimise üldine töövoog on järgmine:

1. Parsi CLI argumendid või API parameetrid.
2. Valideeri LLM-i konfiguratsioon funktsiooniga `LLMConfig`.
3. Kui valitud on piltide tõlkimine, valideeri seadistatud pildipakkuja.
4. Normaliseeri keelekoodid.
5. Tuvasta pärandkeelte kaustade alias'ed.
6. Hinda tõlke mahtu.
7. Uuenda README keelte/kursuste jaotisi, kui see on asjakohane.
8. Delegeeri projekti tõlkimine funktsioonile `ProjectTranslator`.
9. `ProjectTranslator` delegeerib failide töötlemise funktsioonile `TranslationManager`.

`TranslationManager` koosneb sihipärastest failitüübi mixin'idest:

- `ProjectMarkdownTranslationMixin` tegeleb Markdown-failide lugemise, sisu tõlkimise, radade ümberkirjutamise, metaandmete, lahtiütluste ja failide kirjutamisega.
- `ProjectNotebookTranslationMixin` tegeleb märkmikufailide lugemise, Markdowni lahtrite tõlkimise, radade ümberkirjutamise, metaandmete, lahtiütluste ja failide kirjutamisega.
- `ProjectImageTranslationMixin` tegeleb piltide leidmise ja teksti eraldamisega/ning tõlkimise, töödeldud piltide kirjutamise ja metaandmetega.

Madalama taseme sisu-API-d jätavad projekti töövoo vahele:

1. `translate_markdown_content` ja `translate_notebook_content` tõlgivad ainult mälus olevat sisu.
2. `translate_image_content` tõlgib ühe pildi teksti ja tagastab töödeldud pildiobjekti.
3. `rewrite_markdown_paths` ja `rewrite_notebook_paths` on selgesõnalised järeltöötluse abifunktsioonid. Need ei tõlgi ega kirjuta midagi projekti.

## Ülevaatuse voog

Deterministlik ülevaatuse töövoog on järgmine:

1. Parsi CLI argumendid või API parameetrid.
2. Normaliseeri soovitud keelekoodid.
3. Koosta üks või mitu ülevaatuse sihtmärki järgmiste põhjal: `root_dir`, `root_dirs`, või `groups`.
4. Soovi korral piira lähtefaile suvandiga `--changed-from`.
5. Käivita deterministlikud kontrollid struktuuri, tõlgete ajakohasuse, Markdowni tervikluse ning kohalike linkide/ja pilditeede osas.
6. Väljasta tulemus kas lihttekstina või GitHubi Markdownina.
7. Lõpeta veakoodiga, kui ülevaatusel leitakse vigu.

Ülevaatuse töövoog ei vaja API võtmeid ning on endiselt saadaval kohalike kontrollide või valikulise tarbijate CI jaoks. See hoidla ei käivita funktsiooni `co-op-review` automaatselt iga tõmbetaotluse korral.

## Fikseeritud versiooniga sõltuvuste uuendamine

Pärast sõltuvuse muutmist failis `pyproject.toml`, käivita `poetry lock` ja loo mõlemad ekspordifailid uuesti käsuga `poetry-plugin-export`. Säilita SHA-256 räsid.

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

Jäta `az-ai-healthcheck[vision]` ja `pyjwt[crypto]` faili `requirements.txt` juhuks, kui eksportija jätab lisanimed välja. Käivita `python -m pytest tests/test_dependency_manifests.py` versioonide, räside ja lisade kontrollimiseks lukustusfaili alusel.

Ehitamise, dokumentatsiooni ja Poetry alglaadimiskeskkondadel on eraldi `requirements-*.in` failid. Ühe värskendamiseks käivita vastava jaotise päises olev käsk `.txt` abil `--upgrade`. Fuzz-töö kasutab Python 3.12 jaoks mõeldud Linuxi x86-64 wheel'i failis `requirements-fuzz.txt`.

## Dokumentatsiooni veebisait

Dokumentatsiooni veebisaidi konfiguratsioon on määratud failides:

```text
mkdocs.yml
requirements-docs.txt
docs/
```

Kaust `docs/` on dokumentatsiooni ametlik lähteallikas. Ära lisa sellesse kausta uusi lõppkasutajatele mõeldud juhendeid, välja arvatud juhul, kui projekt loob teadlikult veel ühe avaldatud dokumentatsioonipinna.

Loo kohapeal:

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

Vaata kohapeal eelvaadet:

```bash
python -m mkdocs serve
```

Loodud sait kirjutatakse asukohta `site/`, mille git eirab.

## GitHub Pagesi töövoog

`.github/workflows/docs.yml` ehitab saidi tõmbetaotlustes ja juurutab selle tõugetel harusse `main`.

Töövoog installib järgmise:

```bash
pip install --require-hashes -r requirements-docs.txt
```

Dokumentatsiooni töövoog installib ainult dokumentatsiooni tööriistakomplekti. `mkdocs.yml` viitab `mkdocstrings` asukohale `src/` et avaliku API lehti saaks lähtepuust renderdada ilma kogu käitusaja sõltuvuste komplekti installimata. Kui tulevane API dokumentatsioon nõuab ehitamise ajal valikuliste käitusaegsete pakkujate importimist, uuenda mõlemat: `.github/workflows/docs.yml` ja seda juhendit.

## Dokumentatsiooni kvaliteedinõuded

Enne dokumentatsioonimuudatuste ühendamist käivita:

```bash
python -m mkdocs build --strict
git diff --check
```

Kasuta rangeid ehitusi, et katkised lingid, vigased navigeerimiskirjed ja API renderdamise probleemid tuleksid varakult ilmsiks.