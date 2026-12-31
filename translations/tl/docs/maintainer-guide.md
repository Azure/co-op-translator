# Gabay ng Tagapangasiwa

Binubuod ng pahinang ito kung paano magkakaugnay ang API, CLI, at site ng dokumentasyon.

## Hangganan ng pampublikong API

Iniluluwas ang matatag na Python API mula sa:

```python
co_op_translator.api
```

Nakaayos ang pampublikong API sa mga helper para sa pagsasalin ng nilalaman, muling pagsulat ng mga path, koordinasyon ng proyekto, at pagsusuri:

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

`TranslationStateProvider` ang hangganan ng persistence para sa mga hosted integration.
Dapat nitong ihiwalay ang mga nabuong kandidato sa mga tinanggap na baseline upang
hindi maging pinagmumulan ng katotohanan ang isang hindi pa pinagsamang salin.

Kapag nagdaragdag ng mga bagong pampublikong API, i-update ang:

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- ang mga kaugnay na API test sa ilalim ng `tests/co_op_translator/`, gaya ng `test_api.py` o `test_review_api.py`

Iwasang idokumento ang mga mas mababang antas na `core` module bilang matatag na API maliban kung nilalayong direktang suportahan ng proyekto ang mga ito.

## Mga entry point ng CLI

Itinatakda ng package ang mga Poetry script na ito:

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` nagdidispatso batay sa pangalan ng script:

- `translate` tumatawag sa `co_op_translator.cli.translate.translate_command`
- `evaluate` tumatawag sa `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` tumatawag sa `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` tumatawag sa `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` nilalaktawan ang `__main__.py` at direktang tumatawag sa `co_op_translator.mcp.server:main` .

Kapag nagdaragdag o nagbabago ng mga opsyon sa CLI, i-update ang:

- ang kaugnay na `src/co_op_translator/cli/*.py` command
- `docs/cli.md`
- mga test na may kaugnayan sa CLI, kung nagbabago ang gawi

## MCP server

Ipinapatupad ang MCP server sa:

```python
co_op_translator.mcp.server
```

Sadyang binabalot ng server ang pampublikong Python API sa halip na tumawag sa mga mas mababang antas na `core` module. Panatilihin ang hangganang ito upang magkapareho ang gawi para sa mga MCP client, tumatawag mula sa Python, at CLI.

Kapag nagdaragdag o nagbabago ng mga MCP tool, i-update ang:

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` kung nagbabago ang saklaw ng pampublikong API

Maaaring tawagin ng mga modelo sa pamamagitan ng MCP ang mga tool sa pagsasalin ng repositoryo, at maaari itong magsulat sa maraming file. Panatilihin ang `dry_run=True` bilang default at hingin ang `confirm_write=True` bago magsalin ng proyekto nang hindi naka-dry-run.

## Daloy ng pagsasalin

Ganito ang mataas na antas na daloy ng pagsasalin ng proyekto:

1. I-parse ang mga argumento ng CLI o parameter ng API.
2. Patunayan ang configuration ng LLM gamit ang `LLMConfig`.
3. Patunayan ang naka-configure na image provider kapag pinili ang pagsasalin ng larawan.
4. I-normalize ang mga code ng wika.
5. Tukuyin ang mga alias ng legacy na folder ng wika.
6. Tantiyahin ang dami ng pagsasalin.
7. I-update ang mga seksyon ng wika ng README/at ng kurso kung naaangkop.
8. Iatas ang pagsasalin ng proyekto sa `ProjectTranslator`.
9. `ProjectTranslator` itinatalaga ang pagproseso ng file sa `TranslationManager`.

`TranslationManager` binubuo mula sa mga nakatuong file-type mixin:

- `ProjectMarkdownTranslationMixin` namamahala sa pagbasa ng mga Markdown file, pagsasalin ng nilalaman, muling pagsulat ng mga path, metadata, disclaimer, at pagsusulat.
- `ProjectNotebookTranslationMixin` namamahala sa pagbasa ng mga notebook file, pagsasalin ng mga Markdown cell, muling pagsulat ng mga path, metadata, disclaimer, at pagsusulat.
- `ProjectImageTranslationMixin` namamahala sa pagtuklas ng larawan, pagkuha ng teksto/pagsasalin, pagsusulat ng mga na-render na larawan, at metadata.

Nilalaktawan ng mga mas mababang antas na API ng nilalaman ang daloy ng trabaho ng proyekto:

1. `translate_markdown_content` at `translate_notebook_content` nagsasalin lamang ng nilalamang nasa memorya.
2. `translate_image_content` nagsasalin ng teksto sa iisang larawan at nagbabalik ng na-render na object ng larawan.
3. `rewrite_markdown_paths` at `rewrite_notebook_paths` ay mga tahasang helper para sa post-processing. Hindi sila nagsasalin o nagsusulat sa proyekto.

## Daloy ng pagsusuri

Ganito ang deterministikong daloy ng pagsusuri:

1. I-parse ang mga argumento ng CLI o parameter ng API.
2. I-normalize ang mga hiniling na code ng wika.
3. Bumuo ng isa o higit pang target ng pagsusuri mula sa `root_dir`, `root_dirs`, o `groups`.
4. Opsyonal na limitahan ang mga source file gamit ang `--changed-from`.
5. Patakbuhin ang mga deterministikong pagsusuri para sa istruktura, pagiging bago ng salin, integridad ng Markdown, at mga lokal na path ng link/at larawan.
6. I-print ang output bilang teksto o Markdown na naka-format para sa GitHub.
7. Lumabas nang may pagkabigo kapag may nakitang error sa pagsusuri.

Hindi nangangailangan ng mga API key ang daloy ng pagsusuri at nananatili itong magagamit para sa mga lokal na pagsusuri o kusang-loob na CI ng consumer. Hindi pinapatakbo ng repositoryong ito ang `co-op-review` nang awtomatiko sa bawat pull request.

## Pag-update ng mga naka-pin na dependency

Pagkatapos magpalit ng dependency sa `pyproject.toml`, patakbuhin ang `poetry lock` at buuing muli ang dalawang export gamit ang `poetry-plugin-export`. Panatilihin ang mga SHA-256 hash.

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

Panatilihin ang `az-ai-healthcheck[vision]` at `pyjwt[crypto]` sa `requirements.txt` kung hindi isasama ng exporter ang mga karagdagang pangalan. Patakbuhin ang `python -m pytest tests/test_dependency_manifests.py` upang suriin ang mga bersyon, hash, at karagdagang dependency ayon sa lock file.

Magkakahiwalay ang mga `requirements-*.in` file para sa build, docs, at Poetry bootstrap environment. Para i-refresh ang isa, patakbuhin ang command sa kaukulang `.txt` header gamit ang `--upgrade`. Ginagamit ng fuzz job ang Linux x86-64 wheel para sa Python 3.12 sa `requirements-fuzz.txt`.

## Site ng dokumentasyon

Naka-configure ang site ng dokumentasyon sa pamamagitan ng:

```text
mkdocs.yml
requirements-docs.txt
docs/
```

Ang `docs/` directory ang pangunahing pinagmumulan ng dokumentasyon. Huwag magdagdag ng mga bagong gabay para sa end user sa labas ng directory na ito maliban kung sadyang magtatatag ang proyekto ng isa pang pampublikong dokumentasyon.

Buuin nang lokal:

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

Silipin nang lokal:

```bash
python -m mkdocs serve
```

Isinusulat ang nabuong site sa `site/`, na hindi sinusubaybayan ng git.

## Daloy ng GitHub Pages

`.github/workflows/docs.yml` binubuo ang site sa mga pull request at inilalathala ito kapag may mga push sa `main`.

Ini-install ng workflow ang:

```bash
pip install --require-hashes -r requirements-docs.txt
```

Ang toolchain lamang para sa dokumentasyon ang ini-install ng docs workflow. `mkdocs.yml` nakaturo `mkdocstrings` sa `src/` upang ma-render ang mga pahina ng pampublikong API mula sa source tree nang hindi ini-install ang buong hanay ng mga runtime dependency. Kung mangailangan sa hinaharap ang mga API doc ng pag-import ng mga opsyonal na runtime provider habang nagbu-build, i-update nang magkasama ang `.github/workflows/docs.yml` at ang gabay na ito.

## Pamantayan sa kalidad ng dokumentasyon

Bago pagsamahin ang mga pagbabago sa dokumentasyon, patakbuhin ang:

```bash
python -m mkdocs build --strict
git diff --check
```

Gumamit ng mga strict build upang maagap na mabigo kapag may sirang link, di-wastong entry sa navigation, o problema sa pag-render ng API.