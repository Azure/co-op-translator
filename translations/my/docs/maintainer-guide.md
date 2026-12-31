# ထိန်းသိမ်းသူ လမ်းညွှန်

ဤစာမျက်နှာတွင် API၊ CLI နှင့် documentation site တို့ အပြန်အလှန်ချိတ်ဆက်လုပ်ဆောင်ပုံကို အကျဉ်းချုပ်ဖော်ပြထားသည်။

## အများပြည်သူသုံး API နယ်နိမိတ်

တည်ငြိမ်သော Python API ကို အောက်ပါတည်နေရာမှ export လုပ်ထားသည်။

```python
co_op_translator.api
```

အများပြည်သူသုံး API ကို အကြောင်းအရာဘာသာပြန်ခြင်းဆိုင်ရာ helper များ၊ လမ်းကြောင်းပြန်လည်ရေးသားခြင်းဆိုင်ရာ helper များ၊ ပရောဂျက်စီမံဆောင်ရွက်မှုနှင့် ပြန်လည်စစ်ဆေးမှုတို့အဖြစ် ဖွဲ့စည်းထားသည်။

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

`TranslationStateProvider` သည် hosted integration များအတွက် ဒေတာသိမ်းဆည်းမှုဆိုင်ရာ နယ်နိမိတ်ဖြစ်သည်။
၎င်းသည် ထုတ်လုပ်ထားသော အဆိုပြုဘာသာပြန်ချက်များကို လက်ခံပြီးသား အခြေခံဘာသာပြန်ချက်များနှင့် သီးခြားထားရမည်၊ သို့မှသာ
ပေါင်းစည်းမထားသော ဘာသာပြန်ချက်သည် အမှန်တရား၏ မူရင်းရင်းမြစ် မဖြစ်လာနိုင်ပါ။

အများပြည်သူသုံး API အသစ်များ ထည့်သွင်းသည့်အခါ အောက်ပါတို့ကို အပ်ဒိတ်လုပ်ပါ။

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- သက်ဆိုင်ရာ API စမ်းသပ်မှုများကို `tests/co_op_translator/`အောက်ရှိ၊ ဥပမာ `test_api.py` သို့မဟုတ် `test_review_api.py`

အောက်ခြေအဆင့်ရှိ `core` မော်ဂျူးများကို တည်ငြိမ်သော API အဖြစ် မှတ်တမ်းတင်ခြင်းကို ရှောင်ပါ။ ပရောဂျက်က ၎င်းတို့ကို တိုက်ရိုက်ပံ့ပိုးရန် ရည်ရွယ်ထားမှသာ မှတ်တမ်းတင်ပါ။

## CLI စတင်ဝင်ပေါက်များ

ဤ Poetry package တွင် အောက်ပါ script များကို သတ်မှတ်ထားသည်။

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` script အမည်အလိုက် လမ်းကြောင်းခွဲပေးသည်။

- `translate` ကို ခေါ်သည် `co_op_translator.cli.translate.translate_command`
- `evaluate` ကို ခေါ်သည် `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` ကို ခေါ်သည် `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` ကို ခေါ်သည် `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` ကို ကျော်လွှားပြီး `__main__.py` ကို ခေါ်သည် `co_op_translator.mcp.server:main` တိုက်ရိုက်။

CLI ရွေးချယ်စရာများ ထည့်သွင်းခြင်း သို့မဟုတ် ပြောင်းလဲခြင်းပြုလုပ်သည့်အခါ အောက်ပါတို့ကို အပ်ဒိတ်လုပ်ပါ။

- သက်ဆိုင်ရာ `src/co_op_translator/cli/*.py` command
- `docs/cli.md`
- လုပ်ဆောင်ပုံ ပြောင်းလဲပါက CLI နှင့်သက်ဆိုင်သော စမ်းသပ်မှုများ

## MCP server

MCP server ကို အောက်ပါတည်နေရာတွင် အကောင်အထည်ဖော်ထားသည်။

```python
co_op_translator.mcp.server
```

server သည် အောက်ခြေအဆင့်ရှိ `core` မော်ဂျူးများကို ခေါ်သုံးမည့်အစား အများပြည်သူသုံး Python API ကို ရည်ရွယ်ချက်ရှိရှိ wrapper လုပ်ထားသည်။ MCP client များ၊ Python ခေါ်ဆိုသူများနှင့် CLI တို့က တူညီသော လုပ်ဆောင်ပုံကို မျှဝေသုံးစွဲနိုင်ရန် ဤနယ်နိမိတ်ကို မပျက်မကွက် ထိန်းသိမ်းပါ။

MCP tool များ ထည့်သွင်းခြင်း သို့မဟုတ် ပြောင်းလဲခြင်းပြုလုပ်သည့်အခါ အောက်ပါတို့ကို အပ်ဒိတ်လုပ်ပါ။

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` အများပြည်သူသုံး API မျက်နှာပြင် ပြောင်းလဲပါက

Repository ဘာသာပြန်ကိရိယာများကို MCP မှတစ်ဆင့် မော်ဒယ်က ခေါ်သုံးနိုင်ပြီး ဖိုင်အများအပြားကို ရေးသားနိုင်သည်။ `dry_run=True` ကို ပုံမှန်ရွေးချယ်စရာအဖြစ် ထားပြီး `confirm_write=True` ပရောဂျက်ကို dry-run မဟုတ်ဘဲ ဘာသာမပြန်မီ လိုအပ်စေပါ။

## ဘာသာပြန်လုပ်ငန်းစဉ်

ပရောဂျက်ဘာသာပြန်ခြင်း၏ အဆင့်မြင့်လုပ်ငန်းစဉ်မှာ အောက်ပါအတိုင်းဖြစ်သည်။

1. CLI argument များ သို့မဟုတ် API parameter များကို ခွဲခြမ်းစိတ်ဖြာပါ။
2. LLM ဖွဲ့စည်းပုံကို `LLMConfig`.
3. ဖြင့် အတည်ပြုပါ။ ရုပ်ပုံဘာသာပြန်ခြင်းကို ရွေးချယ်ထားပါက သတ်မှတ်ထားသော ရုပ်ပုံပံ့ပိုးသူကို အတည်ပြုပါ။
4. ဘာသာစကားကုဒ်များကို စံပုံစံပြောင်းပါ။
5. ယခင်သုံးစွဲခဲ့သော ဘာသာစကားဖိုင်တွဲ alias များကို ရှာဖွေပါ။
6. ဘာသာပြန်ရမည့် ပမာဏကို ခန့်မှန်းပါ။
7. သက်ဆိုင်ပါက README ၏ ဘာသာစကား/နှင့် course အပိုင်းများကို အပ်ဒိတ်လုပ်ပါ။
8. ပရောဂျက်ဘာသာပြန်ခြင်းကို `ProjectTranslator`.
9. `ProjectTranslator` က ဖိုင်များကို စီမံလုပ်ဆောင်ရန် လွှဲပေးသည် `TranslationManager`.

`TranslationManager` ကို သီးသန့်တာဝန်ယူသော file-type mixin များဖြင့် ဖွဲ့စည်းထားသည်။

- `ProjectMarkdownTranslationMixin` Markdown ဖိုင်များကို ဖတ်ခြင်း၊ အကြောင်းအရာဘာသာပြန်ခြင်း၊ လမ်းကြောင်းပြန်လည်ရေးသားခြင်း၊ metadata နှင့် disclaimer များ စီမံခြင်း၊ ဖိုင်များရေးသားခြင်းတို့ကို ကိုင်တွယ်သည်။
- `ProjectNotebookTranslationMixin` notebook ဖိုင်များကို ဖတ်ခြင်း၊ Markdown cell များကို ဘာသာပြန်ခြင်း၊ လမ်းကြောင်းပြန်လည်ရေးသားခြင်း၊ metadata နှင့် disclaimer များ စီမံခြင်း၊ ဖိုင်များရေးသားခြင်းတို့ကို ကိုင်တွယ်သည်။
- `ProjectImageTranslationMixin` ပုံများကို ရှာဖွေခြင်း၊ စာသားထုတ်ယူခြင်း/ဘာသာပြန်ခြင်း၊ ပုံဖော်ထားသောပုံများကို ရေးသားခြင်းနှင့် metadata စီမံခြင်းတို့ကို ကိုင်တွယ်သည်။

အောက်ခြေအဆင့်ရှိ အကြောင်းအရာ API များသည် ပရောဂျက်လုပ်ငန်းစဉ်ကို ကျော်လွှားသည်။

1. `translate_markdown_content` နှင့် `translate_notebook_content` မှတ်ဉာဏ်အတွင်းရှိ အကြောင်းအရာကိုသာ ဘာသာပြန်သည်။
2. `translate_image_content` ပုံတစ်ပုံတည်းရှိ စာသားကို ဘာသာပြန်ပြီး ပုံဖော်ထားသောပုံ object ကို ပြန်ပေးသည်။
3. `rewrite_markdown_paths` နှင့် `rewrite_notebook_paths` တို့သည် ဘာသာပြန်ခြင်းနှင့် ပရောဂျက်ဖိုင်များရေးသားခြင်း မလုပ်သော၊ သီးခြားလုပ်ဆောင်သည့် နောက်ဆက်တွဲအကူအညီများဖြစ်သည်။

## ပြန်လည်စစ်ဆေးမှုလုပ်ငန်းစဉ်

သတ်မှတ်ရလဒ်တူညီသော ပြန်လည်စစ်ဆေးမှုလုပ်ငန်းစဉ်မှာ အောက်ပါအတိုင်းဖြစ်သည်။

1. CLI argument များ သို့မဟုတ် API parameter များကို ခွဲခြမ်းစိတ်ဖြာပါ။
2. တောင်းဆိုထားသော ဘာသာစကားကုဒ်များကို စံပုံစံပြောင်းပါ။
3. အောက်ပါတို့မှ ပြန်လည်စစ်ဆေးမည့် target တစ်ခု သို့မဟုတ် တစ်ခုထက်ပို၍ တည်ဆောက်ပါ။ `root_dir`, `root_dirs`, သို့မဟုတ် `groups`.
4. ရွေးချယ်နိုင်သလို၊ `--changed-from`.
5. ဖြင့် မူရင်းဖိုင်များကို ကန့်သတ်ပါ။ ဖွဲ့စည်းပုံ၊ ဘာသာပြန်ချက်၏ အသစ်ဖြစ်မှု၊ Markdown မှန်ကန်မှု၊ ဒေသတွင်းလင့်ခ်များနှင့်/ပုံလမ်းကြောင်းများအတွက် သတ်မှတ်စည်းမျဉ်းအတိုင်း စစ်ဆေးပါ။
6. စာသားရလဒ် သို့မဟုတ် GitHub-flavored Markdown ကို ပြသပါ။
7. ပြန်လည်စစ်ဆေးမှုတွင် အမှားများတွေ့ရှိပါက မအောင်မြင်ကြောင်းဖြင့် ထွက်ပါ။

ပြန်လည်စစ်ဆေးမှုလုပ်ငန်းစဉ်တွင် API key များ မလိုအပ်ဘဲ ဒေသတွင်းစစ်ဆေးမှုများ သို့မဟုတ် ရွေးချယ်အသုံးပြုသည့် consumer CI အတွက် ဆက်လက်အသုံးပြုနိုင်သည်။ ဤ repository သည် `co-op-review` pull request တိုင်းတွင် အလိုအလျောက် မလုပ်ဆောင်ပါ။

## သတ်မှတ်ထားသော dependency များကို အပ်ဒိတ်လုပ်ခြင်း

dependency တစ်ခုကို `pyproject.toml`တွင် ပြောင်းလဲပြီးနောက်၊ `poetry lock` ကို လုပ်ဆောင်ပြီး export နှစ်ခုလုံးကို `poetry-plugin-export`ဖြင့် ပြန်ထုတ်ပါ။ SHA-256 hash များကို ထိန်းသိမ်းပါ။

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

ကို `az-ai-healthcheck[vision]` နှင့် `pyjwt[crypto]` တို့ကို `requirements.txt` တွင် ထည့်သွင်းထားပါ။ exporter က အပိုအမည်များကို ချန်လှပ်ထားပါက ထည့်သွင်းပါ။ `python -m pytest tests/test_dependency_manifests.py` ကို လုပ်ဆောင်၍ version များ၊ hash များနှင့် အပိုပစ္စည်းများကို lock file နှင့် တိုက်စစ်ပါ။

build၊ docs နှင့် Poetry bootstrap ပတ်ဝန်းကျင်တို့တွင် သီးခြား `requirements-*.in` ဖိုင်များရှိသည်။ တစ်ခုကို ပြန်လည်ပြင်ဆင်ရန် သက်ဆိုင်ရာ `.txt` ခေါင်းစဉ်တွင် ဖော်ပြထားသော command ကို `--upgrade`ဖြင့် လုပ်ဆောင်ပါ။ fuzz job သည် Python 3.12 အတွက် Linux x86-64 wheel ကို `requirements-fuzz.txt`.

## Documentation site

docs site ကို အောက်ပါတို့ဖြင့် စီစဉ်သတ်မှတ်ထားသည်။

```text
mkdocs.yml
requirements-docs.txt
docs/
```

ဤ `docs/` ဖိုင်တွဲသည် documentation ၏ တရားဝင်မူရင်းနေရာဖြစ်သည်။ ပရောဂျက်က ထုတ်ဝေသည့် အခြား documentation နေရာတစ်ခုကို ရည်ရွယ်ချက်ရှိရှိ မိတ်ဆက်ခြင်းမရှိပါက အသုံးပြုသူများအတွက် လမ်းညွှန်အသစ်များကို ဤဖိုင်တွဲအပြင်တွင် မထည့်ပါနှင့်။

စက်တွင်းတွင် တည်ဆောက်ရန်-

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

စက်တွင်းတွင် အစမ်းကြည့်ရန်-

```bash
python -m mkdocs serve
```

ထုတ်လုပ်ထားသော site ကို `site/`တွင် ရေးသားထားပြီး git မှ လျစ်လျူရှုထားသည်။

## GitHub Pages workflow

`.github/workflows/docs.yml` သည် pull request များတွင် site ကို တည်ဆောက်ပြီး push လုပ်သည့်အခါ `main`.

သို့ တင်ပို့သည်။ Workflow က အောက်ပါတို့ကို ထည့်သွင်းသည်။

```bash
pip install --require-hashes -r requirements-docs.txt
```

docs workflow သည် documentation toolchain ကိုသာ ထည့်သွင်းသည်။ `mkdocs.yml` က ညွှန်ပြသည် `mkdocstrings` သို့ `src/` သို့မှသာ runtime dependency အစုအဝေးတစ်ခုလုံးကို မထည့်သွင်းဘဲ source tree မှ အများပြည်သူသုံး API စာမျက်နှာများကို render လုပ်နိုင်သည်။ အနာဂတ် API docs များကို build လုပ်စဉ် optional runtime provider များကို import လုပ်ရန် လိုအပ်လာပါက `.github/workflows/docs.yml` နှင့် ဤလမ်းညွှန်ကို အတူတကွ အပ်ဒိတ်လုပ်ပါ။

## Docs အရည်အသွေးစံနှုန်း

documentation ပြောင်းလဲမှုများကို merge မလုပ်မီ အောက်ပါတို့ကို လုပ်ဆောင်ပါ။

```bash
python -m mkdocs build --strict
git diff --check
```

လင့်ခ်ပျက်ခြင်း၊ လမ်းညွှန်မှုစာရင်း မမှန်ခြင်းနှင့် API rendering ပြဿနာများကို စောစီးစွာ ရှာဖွေတွေ့ရှိနိုင်ရန် တင်းကျပ်သော build များကို အသုံးပြုပါ။