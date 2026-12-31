# నిర్వహణదారుల మార్గదర్శిని

ఈ పేజీ API, CLI మరియు డాక్యుమెంటేషన్ సైట్ పరస్పరం ఎలా అనుసంధానించబడ్డాయో సంక్షిప్తంగా వివరిస్తుంది.

## పబ్లిక్ API సరిహద్దు

స్థిరమైన Python API ఇక్కడి నుంచి ఎగుమతి చేయబడుతుంది:

```python
co_op_translator.api
```

పబ్లిక్ API కంటెంట్ అనువాద సహాయకాలు, పాత్ పునర్రచన సహాయకాలు, ప్రాజెక్ట్ నిర్వహణ మరియు సమీక్షగా వ్యవస్థీకరించబడింది:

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

`TranslationStateProvider` హోస్ట్ చేయబడిన ఇంటిగ్రేషన్‌ల కోసం స్థిరమైన నిల్వ సరిహద్దు.
ఇది రూపొందించిన అభ్యర్థులను ఆమోదించిన బేస్‌లైన్‌ల నుంచి వేరుగా ఉంచాలి, తద్వారా
విలీనం కాని అనువాదం మూల సత్యంగా మారదు.

కొత్త పబ్లిక్ APIలను జోడించేటప్పుడు, వీటిని నవీకరించండి:

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- సంబంధిత API పరీక్షలు ఇక్కడ `tests/co_op_translator/`, ఉదాహరణకు `test_api.py` లేదా `test_review_api.py`

దిగువ-స్థాయి `core` మాడ్యూళ్లను స్థిరమైన APIగా డాక్యుమెంట్ చేయకండి; ప్రాజెక్ట్ వాటికి నేరుగా మద్దతు ఇవ్వాలని భావిస్తే తప్ప.

## CLI ఎంట్రీ పాయింట్లు

ప్యాకేజీ ఈ Poetry స్క్రిప్ట్‌లను నిర్వచిస్తుంది:

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` స్క్రిప్ట్ పేరును బట్టి పంపిణీ చేస్తుంది:

- `translate` ను పిలుస్తుంది `co_op_translator.cli.translate.translate_command`
- `evaluate` ను పిలుస్తుంది `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` ను పిలుస్తుంది `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` ను పిలుస్తుంది `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` ను దాటవేసి `__main__.py` ను పిలుస్తుంది `co_op_translator.mcp.server:main` నేరుగా.

CLI ఎంపికలను జోడించేటప్పుడు లేదా మార్చేటప్పుడు, వీటిని నవీకరించండి:

- సంబంధిత `src/co_op_translator/cli/*.py` కమాండ్
- `docs/cli.md`
- ప్రవర్తన మారితే, CLI-సంబంధిత పరీక్షలు

## MCP సర్వర్

MCP సర్వర్ ఇక్కడ అమలు చేయబడింది:

```python
co_op_translator.mcp.server
```

సర్వర్ ఉద్దేశపూర్వకంగా దిగువ-స్థాయి `core` మాడ్యూళ్లను పిలవకుండా, పబ్లిక్ Python APIని చుట్టి ఉపయోగిస్తుంది. MCP క్లయింట్లు, Python కాలర్లు మరియు CLI ఒకే ప్రవర్తనను పంచుకునేలా ఈ సరిహద్దును యథాతథంగా ఉంచండి.

MCP టూల్స్‌ను జోడించేటప్పుడు లేదా మార్చేటప్పుడు, వీటిని నవీకరించండి:

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` పబ్లిక్ API ఉపరితలం మారితే

రిపాజిటరీ అనువాద సాధనాలను MCP ద్వారా మోడల్‌లు పిలవగలవు, అలాగే అవి అనేక ఫైళ్లలో మార్పులు చేయగలవు. దీన్ని డిఫాల్ట్‌గా ఉంచండి `dry_run=True` ను డిఫాల్ట్‌గా ఉంచి, అవసరం చేయండి `confirm_write=True` డ్రై-రన్ కాని ప్రాజెక్ట్ అనువాదానికి ముందు.

## అనువాద ప్రక్రియ

ప్రాజెక్ట్ అనువాదం యొక్క ఉన్నత-స్థాయి ప్రక్రియ ఇలా ఉంటుంది:

1. CLI ఆర్గ్యుమెంట్‌లు లేదా API పారామీటర్‌లను పార్స్ చేయండి.
2. తో LLM కాన్ఫిగరేషన్‌ను ధృవీకరించండి `LLMConfig`.
3. చిత్ర అనువాదాన్ని ఎంచుకున్నప్పుడు, కాన్ఫిగర్ చేసిన చిత్ర ప్రొవైడర్‌ను ధృవీకరించండి.
4. భాషా కోడ్‌లను సాధారణీకరించండి.
5. పాత భాషా ఫోల్డర్ అలియాస్‌లను గుర్తించండి.
6. అనువాద పరిమాణాన్ని అంచనా వేయండి.
7. README భాషా/కోర్సు విభాగాలను వర్తించినప్పుడు నవీకరించండి.
8. ప్రాజెక్ట్ అనువాదాన్ని అప్పగించండి `ProjectTranslator`.
9. `ProjectTranslator` ఫైల్ ప్రాసెసింగ్‌ను అప్పగిస్తుంది `TranslationManager`.

`TranslationManager` ప్రత్యేక ఫైల్-రకం మిక్సిన్‌లతో కూడి ఉంటుంది:

- `ProjectMarkdownTranslationMixin` Markdown ఫైల్‌లను చదవడం, కంటెంట్ అనువాదం, పాత్ పునర్రచన, మెటాడేటా, నిరాకరణ ప్రకటనలు మరియు రాయడం నిర్వహిస్తుంది.
- `ProjectNotebookTranslationMixin` నోట్‌బుక్ ఫైల్‌లను చదవడం, Markdown సెల్‌ల అనువాదం, పాత్ పునర్రచన, మెటాడేటా, నిరాకరణ ప్రకటనలు మరియు రాయడం నిర్వహిస్తుంది.
- `ProjectImageTranslationMixin` చిత్రాలను కనుగొనడం, వచనాన్ని వెలికితీయడం/అనువాదం, రెండర్ చేసిన చిత్రాలను రాయడం మరియు మెటాడేటాను నిర్వహిస్తుంది.

దిగువ-స్థాయి కంటెంట్ APIలు ప్రాజెక్ట్ వర్క్‌ఫ్లోను దాటవేస్తాయి:

1. `translate_markdown_content` మరియు `translate_notebook_content` మెమరీలోని కంటెంట్‌ను మాత్రమే అనువదిస్తాయి.
2. `translate_image_content` ఒకే చిత్రంలోని వచనాన్ని అనువదించి, రెండర్ చేసిన చిత్ర ఆబ్జెక్ట్‌ను అందిస్తుంది.
3. `rewrite_markdown_paths` మరియు `rewrite_notebook_paths` స్పష్టమైన పోస్ట్-ప్రాసెసింగ్ సహాయకాలు. ఇవి అనువాదం చేయవు, ప్రాజెక్ట్‌లో మార్పులూ రాయవు.

## సమీక్ష ప్రక్రియ

నిర్ణయాత్మక సమీక్ష ప్రక్రియ ఇలా ఉంటుంది:

1. CLI ఆర్గ్యుమెంట్‌లు లేదా API పారామీటర్‌లను పార్స్ చేయండి.
2. అభ్యర్థించిన భాషా కోడ్‌లను సాధారణీకరించండి.
3. దీని నుంచి ఒకటి లేదా అంతకంటే ఎక్కువ సమీక్ష లక్ష్యాలను రూపొందించండి `root_dir`, `root_dirs`, లేదా `groups`.
4. ఐచ్ఛికంగా మూల ఫైళ్లను పరిమితం చేయండి `--changed-from`.
5. నిర్మాణం, అనువాద తాజాదనం, Markdown సమగ్రత, స్థానిక లింక్/చిత్ర మార్గాల కోసం నిర్ణయాత్మక తనిఖీలు నిర్వహించండి.
6. వచన అవుట్‌పుట్ లేదా GitHub-శైలి Markdownను ప్రింట్ చేయండి.
7. సమీక్షలో లోపాలు కనుగొనబడితే వైఫల్య స్థితితో నిష్క్రమించండి.

సమీక్ష ప్రక్రియకు API కీలు అవసరం లేదు; స్థానిక తనిఖీలు లేదా ఐచ్ఛిక వినియోగదారు CI కోసం ఇది అందుబాటులో ఉంటుంది. ఈ రిపాజిటరీ ప్రతి పుల్ రిక్వెస్ట్‌లో `co-op-review` స్వయంచాలకంగా అమలు చేయబడదు.

## పిన్ చేసిన డిపెండెన్సీలను నవీకరించడం

లో డిపెండెన్సీని మార్చిన తర్వాత `pyproject.toml`, అమలు చేయండి `poetry lock` మరియు రెండు ఎగుమతులను మళ్లీ రూపొందించండి `poetry-plugin-export`. SHA-256 హాష్‌లను ఉంచండి.

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

ను ఉంచండి `az-ai-healthcheck[vision]` మరియు `pyjwt[crypto]` లో `requirements.txt` ఎగుమతిదారు అదనపు పేర్లను వదిలేస్తే. అమలు చేయండి `python -m pytest tests/test_dependency_manifests.py` లాక్ ఫైల్‌తో సంస్కరణలు, హాష్‌లు మరియు అదనపు అంశాలను తనిఖీ చేయడానికి.

బిల్డ్, డాక్స్ మరియు Poetry బూట్‌స్ట్రాప్ వాతావరణాలకు వేర్వేరు `requirements-*.in` ఫైళ్లు ఉంటాయి. వాటిలో ఒకదాన్ని నవీకరించడానికి, సంబంధిత `.txt` హెడర్‌లోని కమాండ్‌ను అమలు చేయండి `--upgrade`. fuzz జాబ్ Python 3.12 కోసం Linux x86-64 వీల్‌ను ఇందులో ఉపయోగిస్తుంది `requirements-fuzz.txt`.

## డాక్యుమెంటేషన్ సైట్

డాక్స్ సైట్‌ను వీటితో కాన్ఫిగర్ చేస్తారు:

```text
mkdocs.yml
requirements-docs.txt
docs/
```

ఈ `docs/` డైరెక్టరీనే ప్రామాణిక డాక్యుమెంటేషన్ మూలం. ప్రాజెక్ట్ ఉద్దేశపూర్వకంగా మరో ప్రచురిత డాక్యుమెంటేషన్ ఉపరితలాన్ని ప్రవేశపెట్టకపోతే, ఈ డైరెక్టరీ వెలుపల కొత్త తుది వినియోగదారు మార్గదర్శకాలను జోడించవద్దు.

స్థానికంగా బిల్డ్ చేయండి:

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

స్థానికంగా ప్రివ్యూ చేయండి:

```bash
python -m mkdocs serve
```

రూపొందించిన సైట్ ఇక్కడ రాయబడుతుంది `site/`, దీనిని git విస్మరిస్తుంది.

## GitHub Pages వర్క్‌ఫ్లో

`.github/workflows/docs.yml` పుల్ రిక్వెస్ట్‌లలో సైట్‌ను బిల్డ్ చేసి, పుష్‌లలో దీనికి డిప్లాయ్ చేస్తుంది `main`.

వర్క్‌ఫ్లో వీటిని ఇన్‌స్టాల్ చేస్తుంది:

```bash
pip install --require-hashes -r requirements-docs.txt
```

డాక్స్ వర్క్‌ఫ్లో డాక్యుమెంటేషన్ టూల్‌చెయిన్‌ను మాత్రమే ఇన్‌స్టాల్ చేస్తుంది. `mkdocs.yml` దీన్ని సూచిస్తుంది `mkdocstrings` వద్దకు `src/` ద్వారా, పూర్తి రన్‌టైమ్ డిపెండెన్సీ సమూహాన్ని ఇన్‌స్టాల్ చేయకుండా, మూల ట్రీ నుంచి పబ్లిక్ API పేజీలను రెండర్ చేయవచ్చు. భవిష్యత్తులో API డాక్స్‌కు బిల్డ్ సమయంలో ఐచ్ఛిక రన్‌టైమ్ ప్రొవైడర్‌లను దిగుమతి చేసుకోవాల్సి వస్తే, `.github/workflows/docs.yml` మరియు ఈ మార్గదర్శిని రెండింటినీ కలిపి నవీకరించండి.

## డాక్స్ నాణ్యతా ప్రమాణం

డాక్యుమెంటేషన్ మార్పులను విలీనం చేయడానికి ముందు, అమలు చేయండి:

```bash
python -m mkdocs build --strict
git diff --check
```

విరిగిన లింక్‌లు, చెల్లని నావిగేషన్ ఎంట్రీలు మరియు API రెండరింగ్ సమస్యలు ముందుగానే గుర్తించి విఫలమయ్యేలా strict builds ఉపయోగించండి.