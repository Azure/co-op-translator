# Mwongozo wa Wasimamizi

Ukurasa huu unatoa muhtasari wa jinsi API, CLI, na tovuti ya nyaraka zinavyounganishwa.

## Mpaka wa API ya umma

API thabiti ya Python inasafirishwa kutoka:

```python
co_op_translator.api
```

API ya umma imepangwa katika visaidizi vya kutafsiri maudhui, visaidizi vya kubadilisha njia, uratibu wa miradi, na ukaguzi:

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

`TranslationStateProvider` ndiyo mpaka wa uhifadhi wa data kwa miunganisho inayopangishwa.
Lazima itenganishe mapendekezo yaliyotengenezwa na misingi iliyokubaliwa ili
tafsiri ambayo haijaunganishwa isiwe chanzo cha ukweli.

Unapoongeza API mpya za umma, sasisha:

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- majaribio husika ya API chini ya `tests/co_op_translator/`, kama vile `test_api.py` au `test_review_api.py`

Epuka kuweka nyaraka za kiwango cha chini `core` moduli kama API thabiti isipokuwa mradi unakusudia kuzisaidia moja kwa moja.

## Sehemu za kuingilia za CLI

Kifurushi kinafafanua hati hizi za Poetry:

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` husambaza kulingana na jina la hati:

- `translate` huita `co_op_translator.cli.translate.translate_command`
- `evaluate` huita `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` huita `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` huita `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` hupita `__main__.py` na huita `co_op_translator.mcp.server:main` moja kwa moja.

Unapoongeza au kubadilisha chaguo za CLI, sasisha:

- zinazohusika `src/co_op_translator/cli/*.py` amri
- `docs/cli.md`
- majaribio yanayohusiana na CLI, ikiwa tabia itabadilika

## Seva ya MCP

Seva ya MCP imetekelezwa katika:

```python
co_op_translator.mcp.server
```

Seva hufunika API ya umma ya Python kimakusudi badala ya kuita `core` moduli. Dumisha mpaka huu ili wateja wa MCP, wapigaji wa Python, na CLI watumie tabia ileile.

Unapoongeza au kubadilisha zana za MCP, sasisha:

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` ikiwa uso wa API ya umma utabadilika

Zana za kutafsiri hazina ya msimbo zinaweza kuitwa na modeli kupitia MCP na zinaweza kuandika faili nyingi. Hakikisha `dry_run=True` ndiyo chaguo-msingi na uhitaji `confirm_write=True` kabla ya tafsiri ya mradi isiyo ya dry-run.

## Mtiririko wa tafsiri

Mtiririko wa kiwango cha juu wa tafsiri ya mradi ni:

1. Changanua hoja za CLI au vigezo vya API.
2. Thibitisha usanidi wa LLM kwa kutumia `LLMConfig`.
3. Thibitisha mtoa huduma wa picha aliyesanidiwa wakati tafsiri ya picha imechaguliwa.
4. Sawazisha misimbo ya lugha.
5. Tambua lakabu za zamani za folda za lugha.
6. Kadiria kiasi cha tafsiri.
7. Sasisha sehemu za lugha za README/na kozi inapohusika.
8. Kabidhi tafsiri ya mradi kwa `ProjectTranslator`.
9. `ProjectTranslator` hukabidhi uchakataji wa faili kwa `TranslationManager`.

`TranslationManager` huundwa kwa kuunganisha mixin maalumu za aina za faili:

- `ProjectMarkdownTranslationMixin` hushughulikia usomaji wa faili za Markdown, tafsiri ya maudhui, kubadilisha njia, metadata, kanusho, na uandishi.
- `ProjectNotebookTranslationMixin` hushughulikia usomaji wa faili za daftari, tafsiri ya seli za Markdown, kubadilisha njia, metadata, kanusho, na uandishi.
- `ProjectImageTranslationMixin` hushughulikia ugunduzi wa picha, utoaji wa maandishi/na tafsiri, uandishi wa picha zilizotolewa, na metadata.

API za maudhui za kiwango cha chini hupita mtiririko wa kazi wa mradi:

1. `translate_markdown_content` na `translate_notebook_content` hutafsiri maudhui ya kumbukumbu pekee.
2. `translate_image_content` hutafsiri maandishi katika picha moja na kurudisha kipengee cha picha kilichotolewa.
3. `rewrite_markdown_paths` na `rewrite_notebook_paths` ni visaidizi vya wazi vya uchakataji wa baadae. Havifanyi tafsiri wala kuandika kwenye mradi.

## Mtiririko wa ukaguzi

Mtiririko thabiti wa ukaguzi ni:

1. Changanua hoja za CLI au vigezo vya API.
2. Sawazisha misimbo ya lugha iliyoombwa.
3. Tengeneza lengo moja au zaidi za ukaguzi kutoka `root_dir`, `root_dirs`, au `groups`.
4. Kwa hiari punguza faili chanzo kwa kutumia `--changed-from`.
5. Tekeleza ukaguzi thabiti wa muundo, uhalisia wa tafsiri, uadilifu wa Markdown, na viungo vya ndani/na njia za picha.
6. Chapisha matokeo kama maandishi au Markdown ya mtindo wa GitHub.
7. Toka kwa hitilafu iwapo makosa ya ukaguzi yatapatikana.

Mtiririko wa ukaguzi hauhitaji funguo za API na unabaki kupatikana kwa ukaguzi wa ndani au CI ya watumiaji wanaochagua kujiunga. Hazina hii haiendeshi `co-op-review` kiotomatiki kwa kila ombi la kuvuta.

## Kusasisha vitegemezi vilivyobandikwa

Baada ya kubadilisha kitegemezi katika `pyproject.toml`, endesha `poetry lock` na uzalishe upya exports zote mbili kwa kutumia `poetry-plugin-export`. Hifadhi heshi za SHA-256.

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

Hifadhi `az-ai-healthcheck[vision]` na `pyjwt[crypto]` katika `requirements.txt` ikiwa exporter itaacha majina ya ziada. Endesha `python -m pytest tests/test_dependency_manifests.py` ili kukagua matoleo, heshi na vipengee vya ziada dhidi ya faili ya lock.

Mazingira ya ujenzi, nyaraka na uanzishaji wa Poetry yana faili tofauti za `requirements-*.in` . Ili kuonyesha upya moja, endesha amri iliyo kwenye `.txt` kichwa husika kwa kutumia `--upgrade`. Kazi ya fuzz hutumia wheel ya Linux x86-64 ya Python 3.12 katika `requirements-fuzz.txt`.

## Tovuti ya nyaraka

Tovuti ya nyaraka imesanidiwa kupitia:

```text
mkdocs.yml
requirements-docs.txt
docs/
```

Saraka ya `docs/` ndiyo chanzo rasmi cha nyaraka. Usiongeze miongozo mipya ya watumiaji wa mwisho nje ya saraka hii isipokuwa mradi uanzishe kwa makusudi sehemu nyingine ya nyaraka iliyochapishwa.

Jenga ndani ya kompyuta:

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

Onyesha hakikisho ndani ya kompyuta:

```bash
python -m mkdocs serve
```

Tovuti iliyozalishwa huandikwa katika `site/`, ambayo git huipuuza.

## Mchakato wa GitHub Pages

`.github/workflows/docs.yml` hujenga tovuti kwenye maombi ya kuvuta na kuipeleka wakati wa push kwenda `main`.

Mchakato huu husakinisha:

```bash
pip install --require-hashes -r requirements-docs.txt
```

Mchakato wa nyaraka husakinisha tu zana za nyaraka. `mkdocs.yml` huelekeza `mkdocstrings` kwenye `src/` ili kurasa za API ya umma ziweze kuonyeshwa kutoka kwenye mti wa chanzo bila kusakinisha seti kamili ya vitegemezi vya wakati wa utekelezaji. Ikiwa nyaraka za API za baadaye zitahitaji kuleta watoa huduma wa hiari wakati wa ujenzi, sasisha zote mbili `.github/workflows/docs.yml` na mwongozo huu pamoja.

## Kiwango cha ubora wa nyaraka

Kabla ya kuunganisha mabadiliko ya nyaraka, endesha:

```bash
python -m mkdocs build --strict
git diff --check
```

Tumia miundo thabiti ili viungo vilivyovunjika, vipengee batili vya urambazaji, na matatizo ya uonyeshaji wa API yashughulikiwe mapema.