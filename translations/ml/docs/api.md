# Python API

സ്ഥിരതയുള്ള പൊതുവായ Python API എക്സ്പോർട്ട് ചെയ്യുന്നത് `co_op_translator.api`ൽ നിന്നാണ്. മിക്ക ഇന്റഗ്രേഷനുകളും ഈ പ്രവർത്തനരീതികളിലൊന്ന് ഉപയോഗിക്കുന്നു:

| സാഹചര്യം | ഇത് ഉപയോഗിക്കേണ്ടത് | പ്രധാന API-കൾ |
| --- | --- | --- |
| വ്യക്തിഗത ഫയലുകളോ ഡോക്യുമെന്റുകളോ വിവർത്തനം ചെയ്യുക | നിങ്ങളുടെ ആപ്ലിക്കേഷൻ ഉറവിട ഉള്ളടക്കം വായിക്കുകയും, വിവർത്തനത്തിനായി Co-op Translator-നെ വിളിക്കുകയും, ഫലം എവിടെ സംരക്ഷിക്കണമെന്ന് തീരുമാനിക്കുകയും ചെയ്യുന്നു. | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| ഹോസ്റ്റ്-ഏജന്റ് വിവർത്തനത്തിനായി ഉള്ളടക്കം തയ്യാറാക്കുക | നിങ്ങളുടെ MCP ഹോസ്റ്റ് അല്ലെങ്കിൽ ആപ്ലിക്കേഷൻ മോഡൽ ഭാഗങ്ങളായി വിവർത്തനം ചെയ്യുമ്പോൾ, ഭാഗങ്ങളാക്കലും പുനർനിർമ്മാണവും Co-op Translator കൈകാര്യം ചെയ്യുന്നു. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| ഒരു മുഴുവൻ ശേഖരം വിവർത്തനം ചെയ്യുക | CLI പോലെ പ്രവർത്തിച്ച് ഫയലുകൾ കണ്ടെത്തൽ, ഔട്ട്പുട്ട് പാതകൾ, മെറ്റാഡാറ്റ, വൃത്തിയാക്കൽ, എഴുത്ത് എന്നിവ കൈകാര്യം ചെയ്യാൻ Python API വേണമെങ്കിൽ. | `run_translation` |

താഴ്ന്ന തലത്തിലുള്ള മിക്ക മൊഡ്യൂളുകളും `core`, `config`, `review`ഉം `utils` ഈ API എൻട്രി പോയിന്റുകൾ ഉപയോഗിക്കുന്ന നടപ്പാക്കൽ വിശദാംശങ്ങളാണ്.

MCP ക്ലയന്റുകൾ അതേ പൊതുവായ API ഉപയോഗിക്കുന്നത് [MCP Server](mcp.md)വഴിയാണ്. Python നേരിട്ട് വിളിക്കുമ്പോൾ ഈ പേജ് ഉപയോഗിക്കുക; Co-op Translator ഒരു ഏജന്റിനോ എഡിറ്ററിനോ ലഭ്യമാക്കുമ്പോൾ MCP ഗൈഡ് ഉപയോഗിക്കുക. CLI, Python API, MCP എന്നിവയിൽ ഏതാണ് തിരഞ്ഞെടുക്കേണ്ടതെന്ന് തീരുമാനിക്കുകയാണെങ്കിൽ, ഇതിൽ നിന്ന് ആരംഭിക്കുക [നിങ്ങളുടെ പ്രവർത്തനരീതി തിരഞ്ഞെടുക്കുക](workflows.md).

## API ഉപയോഗിച്ചുള്ള ആദ്യ പ്രവർത്തനക്രമം

Python കോഡിൽ നിന്ന് Co-op Translator വിളിക്കുന്നുവെങ്കിൽ ഇവിടെ നിന്ന് ആരംഭിക്കുക:

1. വിവരിച്ചിരിക്കുന്നതുപോലെ ഒരു LLM പ്രൊവൈഡർ കോൺഫിഗർ ചെയ്യുക [കോൺഫിഗറേഷൻ](configuration.md)ഹോസ്റ്റ്-ഏജന്റ് വിവർത്തനത്തിനായി Markdown അല്ലെങ്കിൽ നോട്ട്ബുക്ക് ഭാഗങ്ങൾ മാത്രം തയ്യാറാക്കുകയാണെങ്കിൽ ഇത് ആവശ്യമില്ല.
2. ഫയൽ I/O.
3. നിങ്ങളുടെ ആപ്ലിക്കേഷൻ വ്യക്തിഗത ഫയലുകൾ വായിക്കുകയും എഴുതുകയും ചെയ്യുന്നുവെങ്കിൽ ഉള്ളടക്ക API-കൾ ഉപയോഗിക്കുക.
4. ഉപയോഗിക്കുക `run_translation` CLI പോലെ Co-op Translator ഒരു ശേഖരം പ്രോസസ്സ് ചെയ്യണമെങ്കിൽ.
5. ഉപയോഗിക്കുക `run_review` ഓട്ടോമേഷനിൽ നിർണ്ണയാത്മക പരിശോധനകൾ ആവശ്യമാണെങ്കിൽ വിവർത്തനത്തിനു ശേഷം.

| ലക്ഷ്യം | ആരംഭിക്കാനുള്ള API |
| --- | --- |
| ഒരു Markdown സ്ട്രിങ്ങോ ഫയലോ വിവർത്തനം ചെയ്യുക | `translate_markdown_content` |
| ഒരു നോട്ട്ബുക്ക് പേലോഡ് വിവർത്തനം ചെയ്യുക | `translate_notebook_content` |
| ഒരു ചിത്രം വിവർത്തനം ചെയ്യുക | `translate_image_content` |
| Markdown അല്ലെങ്കിൽ നോട്ട്ബുക്ക് ഭാഗങ്ങൾ ഹോസ്റ്റ് ഏജന്റിനെക്കൊണ്ട് വിവർത്തനം ചെയ്യിക്കുക | `start_markdown_agent_translation` അല്ലെങ്കിൽ `start_notebook_agent_translation` |
| ഔട്ട്പുട്ട് പാത തിരഞ്ഞെടുത്തതിന് ശേഷം വിവർത്തനം ചെയ്ത ലിങ്കുകൾ പുനരെഴുതുക | `rewrite_markdown_paths` അല്ലെങ്കിൽ `rewrite_notebook_paths` |
| ഒരു മുഴുവൻ ശേഖരം വിവർത്തനം ചെയ്യുക | `run_translation` |
| വിവർത്തനം ചെയ്ത ഔട്ട്പുട്ട് പരിശോധിക്കുക | `run_review` |

## സാഹചര്യം 1: വ്യക്തിഗത ഫയലുകളോ ഡോക്യുമെന്റുകളോ വിവർത്തനം ചെയ്യുക

നിങ്ങളുടെ കൈവശം ഇതിനകം ഒരു ഫയലോ, എഡിറ്റർ ബഫറോ, നോട്ട്ബുക്ക് പേലോഡോ, MCP അഭ്യർത്ഥനയോ, കസ്റ്റം പൈപ്പ്‌ലൈൻ ഇൻപുട്ടോ ഉള്ളപ്പോൾ ഈ പ്രവർത്തനരീതി ഉപയോഗിക്കുക. ഫയൽ I/O നിങ്ങളുടെ കോഡാണ് കൈകാര്യം ചെയ്യുന്നത്:

1. ഉറവിട ഉള്ളടക്കം വായിക്കുക.
2. ഒരു ഉള്ളടക്ക വിവർത്തന API വിളിക്കുക.
3. വിവർത്തനം ചെയ്ത ഉള്ളടക്കം ഒരു പ്രോജക്റ്റ് വിവർത്തന ഫോൾഡറിൽ എഴുതുകയാണെങ്കിൽ, ഐച്ഛികമായി പാത പുനരെഴുത്ത് API വിളിക്കുക.
4. ഫലം നിങ്ങളുടെ ആപ്ലിക്കേഷനിൽ സംരക്ഷിക്കുകയോ തിരികെ നൽകുകയോ ചെയ്യുക.

ഉള്ളടക്ക വിവർത്തന API-കൾ പ്രോജക്റ്റ് ഫയലുകൾ കണ്ടെത്തുകയോ മെറ്റാഡാറ്റ എഴുതുകയോ നിരാകരണ അറിയിപ്പുകൾ ചേർക്കുകയോ ലിങ്കുകൾ സ്വയം പുനരെഴുതുകയോ ചെയ്യുന്നില്ല.

### Markdown ഫയൽ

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

വിവർത്തനം ചെയ്ത Markdown Co-op Translator പ്രോജക്റ്റ് ഘടനയിൽ ഉണ്ടാകില്ലെങ്കിൽ, `rewrite_markdown_paths` ഒഴിവാക്കി വിവർത്തനം ചെയ്ത സ്ട്രിങ് നേരിട്ട് സംരക്ഷിക്കുക.

### നോട്ട്ബുക്ക് ഫയൽ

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

`translate_notebook_content` Markdown സെല്ലുകൾ വിവർത്തനം ചെയ്യുകയും Markdown അല്ലാത്ത സെല്ലുകൾ അതേപടി നിലനിർത്തുകയും ചെയ്യുന്നു. പാത പുനരെഴുത്ത് Markdown സെല്ലുകൾക്ക് മാത്രമാണ് പ്രയോഗിക്കുന്നത്.

### ചിത്ര ഫയൽ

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

`translate_image_content` ഉറവിട ചിത്രം വായിച്ച് റെൻഡർ ചെയ്ത `PIL.Image.Image`തിരികെ നൽകുന്നു. വിവർത്തനം ചെയ്ത ചിത്ര മെറ്റാഡാറ്റ ഇതിൽ എഴുതുന്നില്ല.

## സാഹചര്യം 2: ഒരു മുഴുവൻ ശേഖരം വിവർത്തനം ചെയ്യുക

Python API-യെ `translate` CLI പോലെ പ്രവർത്തിപ്പിക്കാൻ ആഗ്രഹിക്കുന്നുവെങ്കിൽ ഈ പ്രവർത്തനരീതി ഉപയോഗിക്കുക. `run_translation` പിന്തുണയുള്ള ഫയലുകൾ കണ്ടെത്തുകയും തിരഞ്ഞെടുത്ത ഉള്ളടക്ക തരങ്ങൾ വിവർത്തനം ചെയ്യുകയും പാതകൾ പുനരെഴുതുകയും ഔട്ട്പുട്ട് ഫയലുകൾ എഴുതുകയും മെറ്റാഡാറ്റ പുതുക്കുകയും വൃത്തിയാക്കൽ പോലുള്ള വിവർത്തന പരിപാലന ജോലികൾ നടത്തുകയും ചെയ്യുന്നു.

`run_translation` പ്രോജക്റ്റ് ഓർക്കസ്ട്രേഷനായി മുൻഗണന നൽകേണ്ട എൻട്രി പോയിന്റാണ്. `translate_project` അതേ പ്രവർത്തനരീതിയുള്ള പൊരുത്തക്കേട് ഒഴിവാക്കാനുള്ള അപരനാമമായി എക്സ്പോർട്ട് ചെയ്തിരിക്കുന്നു.

നിലവിലെ ശേഖരത്തിലുള്ള Markdown ഫയലുകൾ കൊറിയൻ, ജാപ്പനീസ് ഭാഷകളിലേക്ക് വിവർത്തനം ചെയ്യുക:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

നിർദ്ദിഷ്ട പ്രോജക്റ്റ് റൂട്ടിൽ നിന്നുള്ള നോട്ട്ബുക്കുകൾ മാത്രം വിവർത്തനം ചെയ്യുക:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

ഫയലുകൾ എഴുതാതെ വിവർത്തനത്തിന്റെ അളവ് പ്രിവ്യൂ ചെയ്യുക:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

ഒരു ഏജന്റ് പ്രവർത്തനത്തിനായി ഉറവിടം, ഔട്ട്പുട്ട്, കണ്ടെത്തൽ, സന്ദർഭം എന്നിവയുടെ വ്യക്തമായ ക്രമീകരണങ്ങൾ ഉപയോഗിക്കുക:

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

`source` ഉം `output` എന്നിവ `root_dir` യുടെ അപരനാമങ്ങളാണ് `translations_dir`.
പങ്കിട്ട പാത പരിഹാര സംവിധാനം, ഉറവിടത്തിനുള്ളിൽ ഉൾപ്പെടുത്തിയിരിക്കുന്ന ഔട്ട്പുട്ട് ഡയറക്ടറിയെ സ്വയമേവ ഒഴിവാക്കുന്നു.
ഒരു സന്ദർഭ സ്ട്രിങ്ങോ UTF-8 സന്ദർഭ ഫയലോ, നിർബന്ധമായ സിന്റാക്സ് സംരക്ഷണ നിയമങ്ങൾക്ക് ശേഷവും
ഉറവിട ഉള്ളടക്കത്തിന് മുമ്പും ചേർക്കുന്നു.

ഓരോ വിവർത്തന ഘട്ടത്തിനുള്ളിൽ ടെക്സ്റ്റ് ഫയലുകൾ ഒരേസമയം വിവർത്തനം ചെയ്യുക:

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` ഒരു പോസിറ്റീവ് പൂർണ്ണസംഖ്യയായിരിക്കണം; ഡിഫോൾട്ടായി `1`ആണ്. ഇത് സജീവമായ
ഫയൽ/ഭാഷാ ജോലികൾക്ക് പരിധി നിശ്ചയിക്കുന്നു; കാലഹരണപ്പെട്ട വിവർത്തനങ്ങളും README-മാത്രമുള്ള ഭാഷകളും ഇതിൽ ഉൾപ്പെടുന്നു.
ചിത്രങ്ങളുടെ സമാന്തര പ്രവർത്തന പരിധി അതേപടി നിലനിൽക്കും; റൂട്ടുകളും ഗ്രൂപ്പുകളും ഇപ്പോഴും
ക്രമാനുഗതമായി പ്രവർത്തിക്കും. നിങ്ങളുടെ പ്രൊവൈഡറുടെ ക്വോട്ടകൾക്ക് യോജിച്ച പരിധി തിരഞ്ഞെടുക്കുക; ഇത്
മിനിറ്റിലെ അഭ്യർത്ഥനകളുടെ എണ്ണം നിയന്ത്രിക്കുന്ന സംവിധാനം അല്ല. ജോലികൾ ക്രമരഹിതമായി പൂർത്തിയായാലും ഫലങ്ങൾ അവയുടെ ഇൻപുട്ട്
ഫയൽ/ഭാഷാ ജോഡിയുമായി ബന്ധിതമായി തുടരും.

ഒരു ഇന്റഗ്രേഷനായി ഘടനാബദ്ധമായ പുരോഗതി ഇവന്റുകൾ രേഖപ്പെടുത്തുക:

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

ഇവന്റുകൾ പതിപ്പുള്ള സ്കീമ ഉപയോഗിക്കുന്നു `co-op.translation.event.v1`ഇന്റഗ്രേഷനുകൾ ആശ്രയിക്കേണ്ടത്
പോലുള്ള സ്ഥിരതയുള്ള ഫീൽഡുകളിലാണ്; `type` ഉം `stage_key`പോലുള്ള ഉപയോക്താവിനെ അഭിസംബോധന ചെയ്യുന്ന
കൺസോൾ ടെക്സ്റ്റിനെയോ `stage_label`നെയോ ആശ്രയിക്കരുത്. എല്ലാ ഇവന്റുകളിലും `schema`, `type`,
`run_id`ഉം `timestamp`ഉം ഉൾപ്പെടുന്നു; തരത്തിനനുസരിച്ചുള്ള ഫീൽഡുകളിൽ ഫയലും ഭാഷയും,
വീണ്ടും ശ്രമിച്ച ബ്ലോക്കും ശ്രമനമ്പരും, ഘട്ട പുരോഗതിയും, കണക്കുകളും, അവസാനം വിവർത്തനം ചെയ്തതും പരാജയപ്പെട്ടതുമായ എണ്ണങ്ങളും ഉൾപ്പെടുന്നു. ഇവന്റുകളിൽ പ്രൊവൈഡറുടെ ക്രെഡൻഷ്യലുകളോ പ്രോംപ്റ്റുകളോ
വിവർത്തനം ചെയ്ത ഡോക്യുമെന്റിന്റെ ഉള്ളടക്കമോ ഉണ്ടാകില്ല.
ഉണ്ടാകില്ല.

എപ്പോൾ `plan_json_path` സജ്ജമാക്കിയിട്ടുണ്ടോ, പ്ലാൻ ഉപയോഗിക്കുന്നത്
`co-op.translation.plan.v1`ആണ്. പരിഹരിച്ച പാതകൾ, ഉൾപ്പെടുത്തൽ-ഒഴിവാക്കൽ പാറ്റേണുകൾ, ഭാഷകൾ, പുതിയതും
കാലഹരണപ്പെട്ടതും/നിലവിലുള്ള ഫയൽ-ഭാഷാ ജോഡികൾ, കണക്കുകൾ,/പ്രൊവൈഡർ ആക്സസ് ആവശ്യമാണോ എന്നതും ഇത് രേഖപ്പെടുത്തുന്നു. ഒന്നിലധികം റൂട്ടുകളുള്ള പ്ലാനിൽ
ഓരോ റൂട്ടിനുമുള്ള റെക്കോർഡുകളുടെ അറേ ഉണ്ടാകും. `plans`
ഉണ്ടാകും.

ഒരു വിളിയിൽ ഒന്നിലധികം ഉള്ളടക്ക റൂട്ടുകൾ വിവർത്തനം ചെയ്യുക:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

വിവർത്തനങ്ങൾ വ്യക്തമായി നിർവചിച്ച ഔട്ട്പുട്ട് ഗ്രൂപ്പുകളിലേക്ക് എഴുതുക:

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

ഓരോ ഭാഷയ്ക്കും നെസ്റ്റഡ് ഉപഡയറക്ടറി വേണമെങ്കിൽ, ഓരോ ഭാഷയ്ക്കുമുള്ള പ്ലേസ്‌ഹോൾഡർ ഉപയോഗിക്കുക:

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

ഇവയിൽ ഒന്നും `markdown`, `notebook`അല്ലെങ്കിൽ `images` സജ്ജമാക്കിയിട്ടില്ലെങ്കിൽ, API പിന്തുണയുള്ള എല്ലാ തരങ്ങളും വിവർത്തനം ചെയ്യും: Markdown, നോട്ട്ബുക്കുകൾ, ചിത്രങ്ങൾ.

<a id="configure-markdown-recovery-models"></a>

**Markdown പുനഃപ്രാപ്തി മോഡലുകൾ കോൺഫിഗർ ചെയ്യുക**

Python വിവർത്തന പ്രവർത്തനത്തിനായി ഒരു പ്രാഥമിക മോഡലും പുനഃപ്രാപ്തി മോഡലും തിരഞ്ഞെടുക്കാൻ, ആദ്യം കോൺഫിഗർ ചെയ്ത Azure OpenAI റിസോഴ്‌സിൽ നിന്നുള്ള ഡിപ്ലോയ്‌മെന്റ് പേരുകൾ നൽകുക.
നൽകുക.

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

പ്രാഥമിക ഡിപ്ലോയ്‌മെന്റ് ഒരു ഭാഗത്തിന്റെ ഔട്ട്പുട്ട് പരിശോധനകൾ രണ്ടുതവണ പരാജയപ്പെട്ടാൽ, Co-op
Translator ആ ഭാഗത്തിനായി പുനഃപ്രാപ്തി ഡിപ്ലോയ്‌മെന്റ് ഒരിക്കൽ ഉപയോഗിക്കുന്നു. വിവർത്തകൻ
ഭാഗത്തിന്റെ തുടക്കം സ്ഥിരീകരിച്ചിട്ടുണ്ടെങ്കിൽ, കാണാതായ ഭാഗം മാത്രം അയയ്ക്കുന്നു. പരിധി
ഈ പ്രവർത്തനത്തിലെ എല്ലാ ഫയലുകൾക്കും ഗ്രൂപ്പുകൾക്കും ബാധകമാണ്. ഒന്നിലധികം ഭാഷകൾ
ആവശ്യപ്പെടുമ്പോൾ, പരിധി തുല്യമായി വിഭജിക്കുകയും അധിക വിളികൾ
അഭ്യർത്ഥനാക്രമത്തിൽ അനുവദിക്കുകയും ചെയ്യും. ഭാഷകളുടെ എണ്ണം പരിധിയെക്കാൾ കൂടുതലാണെങ്കിൽ,
പ്രവർത്തനത്തിൽ ബജറ്റ് ശേഷിക്കുന്നിടത്തോളം ഓരോ ഭാഷയ്ക്കും ഒരു വിളി ഉപയോഗിക്കാം.

ലിങ്കിന്റെയോ കോഡിന്റെയോ സ്ഥാനം സാധൂകരിക്കുന്നതിൽ പരാജയമുണ്ടാകുമ്പോൾ, വീണ്ടും ശ്രമിക്കുന്നത് എഡിറ്റ് ചെയ്യാവുന്ന
ടെക്സ്റ്റ് ഭാഗങ്ങൾ വിവർത്തനം ചെയ്ത്, അവയെ യഥാർത്ഥ Markdown-ൽ പുനഃസംയോജിപ്പിച്ച്, ഫലം സാധൂകരിക്കുന്നു.
Markdown മോഡൽ റൂട്ടിംഗ് വ്യക്തമായി നൽകിയാൽ, സാധൂകരണം ഓരോ വരിയിലുമുള്ള സംരക്ഷിത ലിങ്ക്,
കോഡ് മാർക്കറുകളുടെ യഥാർത്ഥ ക്രമം നിലനിർത്തുകയും ആ മാർക്കറുകൾക്ക് പുറത്തായി പുതുതായി
ചേർത്ത Markdown കോഡ് നിരസിക്കുകയും ചെയ്യുന്നു.

### അംഗീകരിച്ച മനുഷ്യ എഡിറ്റുകൾ വിവർത്തന നിലാ പ്രൊവൈഡർ ഉപയോഗിച്ച് സംരക്ഷിക്കുക

ഡിഫോൾട്ടായി Co-op Translator ഫയൽ തലത്തിലാണ് പുനരാരംഭിക്കുന്നത്. പൊരുത്തപ്പെടുന്ന ഉറവിട ഹാഷുകളുള്ള പൂർത്തിയായ ഫയലുകൾ
ഒഴിവാക്കപ്പെടും; പരാജയപ്പെട്ട ഫയലുകൾ അടുത്ത പ്രവർത്തനത്തിൽ വീണ്ടും ശ്രമിക്കും. Markdown ഉറവിടം പഴയതായാൽ,
വിവർത്തനം ചെയ്ത മുഴുവൻ ഫയലും വീണ്ടും സൃഷ്ടിക്കും.
ബ്ലോക്ക് തലത്തിലുള്ള സ്ഥിരപ്പെടുത്തിയ പുനരാരംഭ നില നിലവിൽ ലഭ്യമല്ല. ഹോസ്റ്റ് ചെയ്ത
ഇന്റഗ്രേഷനുകൾക്ക് ഐച്ഛികമായി ഒരു `TranslationStateProvider` നൽകി, മാറാത്ത ഉറവിട ബ്ലോക്കുകളിലെ മനുഷ്യരുടെ
എഡിറ്റുകൾ സംരക്ഷിക്കാം.

പ്രൊവൈഡർ അവസാനമായി അംഗീകരിച്ച ഉറവിട/ലക്ഷ്യ ജോഡി നൽകുകയും ഓരോ പുതിയ
സ്ഥാനാർത്ഥിയും രേഖപ്പെടുത്തുകയും ചെയ്യുന്നു. അംഗീകരിക്കണോ എന്നത് ഇന്റഗ്രേഷന്റെ ഉത്തരവാദിത്തമാണ്—ഉദാഹരണത്തിന്,
വിവർത്തന പുൾ റിക്വസ്റ്റ് ലയിപ്പിച്ചതിന് ശേഷം:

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

സാധുവായ അംഗീകരിച്ച അടിസ്ഥാനപതിപ്പുള്ള Markdown ഫയലുകൾക്കായി, Co-op Translator
ഉയർന്ന തലത്തിലുള്ള Markdown ബ്ലോക്കുകൾ പൊരുത്തപ്പെടുത്തുന്നു. മാറാത്ത ഉറവിട ബ്ലോക്കുകൾക്ക് നിലവിലെ വിവർത്തനം ചെയ്ത
ബ്ലോക്കുകൾ തന്നെ ഉപയോഗിക്കും; ആളുകൾ വരുത്തിയ എഡിറ്റുകളും ഇതിൽപ്പെടും. മാറിയതോ ചേർത്തതോ ആയ ഉറവിട ബ്ലോക്കുകൾ
വിവർത്തനത്തിന് അയയ്ക്കും; ഇല്ലാതാക്കിയ ഉറവിട ബ്ലോക്കുകൾ നീക്കംചെയ്യും. പൊരുത്തപ്പെടുത്തൽ അവ്യക്തമാണെങ്കിൽ,
ലക്ഷ്യ ഘടന മാറിയിട്ടുണ്ടെങ്കിൽ, ഒരു ബ്ലോക്ക് വിവർത്തനം അസാധുവാണെങ്കിൽ, അല്ലെങ്കിൽ അടിസ്ഥാനപതിപ്പ്
ലഭ്യമല്ലെങ്കിൽ, Co-op Translator സുരക്ഷിതമായി നിലവിലുള്ള മുഴുവൻ ഫയൽ
വിവർത്തന രീതിയിലേക്ക് മടങ്ങും.

ഈ API ഡോക്യുമെന്റ് വിവർത്തന നില സംഭരിക്കുന്നു; ഡോക്യുമെന്റുകൾക്കിടയിൽ പങ്കിടുന്ന പദപ്രയോഗമോ
ഭാഗ വിവർത്തന മെമ്മറിയോ അല്ല. നിലവിൽ ഇത് Markdown പ്രോജക്റ്റ്
വിവർത്തനത്തിന് ബാധകമാണ്. നോട്ട്ബുക്കിന്റെയും ചിത്രത്തിന്റെയും പ്രവർത്തനരീതി മാറില്ല. `update=True`
നൽകുന്നത് ഇപ്പോഴും പൂർണ്ണമായ പുനർസൃഷ്ടി ആവശ്യപ്പെടുന്നു.

ഒന്നോ അതിലധികമോ ഫയലുകൾ വിവർത്തനം ചെയ്യാൻ കഴിയുന്നില്ലെങ്കിൽ, `run_translation` പ്രോജക്റ്റ് പ്രവർത്തനക്രമം പൂർത്തിയായ ശേഷം
`PartialTranslationError` വിജയകരമായ പ്രവർത്തനമാണെന്നും ഔട്ട്പുട്ട് നഷ്ടമായിട്ടില്ലെന്നും റിപ്പോർട്ട് ചെയ്യുന്നതിനുപകരം ഒരു
ഉയർത്തുന്നു. അതിലെ `translated`, `failed`,
ഉം `errors` ഫീൽഡുകളും ഭാഗിക ഫലം വിവരിക്കുന്നു. പരാജയപ്പെട്ട ഫയലുകൾക്കായുള്ള
മുമ്പ് അംഗീകരിച്ച വിവർത്തന നില ഇന്റഗ്രേഷനുകൾ നിലനിർത്തണം.

## വിവർത്തനം ചെയ്ത ഔട്ട്പുട്ട് പരിശോധിക്കുക

`run_review` LLM അല്ലെങ്കിൽ Vision ക്രെഡൻഷ്യലുകൾ ഇല്ലാതെ നിർണ്ണയാത്മക വിവർത്തന പരിശോധനകൾ നടത്തുന്നു.

!!! കുറിപ്പ് “ബീറ്റ”
    `run_review` ഒരു ബീറ്റ നിർണ്ണയാത്മക പരിശോധന API ആണ്. ഇത് മോഡൽ പ്രൊവൈഡർമാരെ വിളിക്കുകയോ ഫയലുകൾ എഴുതുകയോ ചെയ്യുന്നില്ല; എന്നാൽ പരിശോധനകളും പ്രശ്ന സ്കീമകളും മാറിയേക്കാം.

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

README-മാത്രമുള്ള വിവർത്തനത്തിന് ശേഷം, പരിശോധനയ്ക്കും അതേ പരിധി ഉപയോഗിക്കുക:

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` ഓരോ കോൺഫിഗർ ചെയ്ത ഉറവിട റൂട്ടിലുമുള്ള `README.md` ഫയലുകൾ മാത്രം പരിശോധിക്കുന്നു;
കസ്റ്റം `groups` ഔട്ട്പുട്ട് ഡയറക്ടറികളും ഇതിൽപ്പെടുന്നു. മറ്റ് ഡോക്യുമെന്റുകളും നെസ്റ്റഡ്
README-കളും ഒഴിവാക്കപ്പെടും. ഉറവിട README ഇല്ലെങ്കിൽ `ValueError`ഉയർത്തും; പരാജയപ്പെട്ട
വിവർത്തന പരിശോധനകൾ `RuntimeError`.

ഒരു അടിസ്ഥാന റഫറൻസിനെ അപേക്ഷിച്ച് മാറിയ ഫയലുകൾ മാത്രം പരിശോധിച്ച് GitHub ഫ്ലേവർഡ് ഔട്ട്പുട്ട് പ്രിന്റ് ചെയ്യുക:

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

## പകർത്തി ഒട്ടിക്കാവുന്ന API ഉദാഹരണങ്ങൾ

ഫയലുകൾ എഴുതാതെ Markdown ഉള്ളടക്കം വിവർത്തനം ചെയ്യുക:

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

Markdown വിവർത്തനം, ടെക്സ്റ്റ് മോഡലിലേക്ക് അയയ്ക്കുന്നതിന് മുമ്പ്, വേലികെട്ടിയതും ഇൻഡന്റ് ചെയ്തതും ഇൻലൈൻ രൂപത്തിലുള്ളതുമായ കോഡ്, HTTP(S) URL-കൾ,
GitHub ഫ്രാഗ്മെന്റ് ലക്ഷ്യസ്ഥാനങ്ങൾ, Markdown ലിങ്കുകളുടെയും ചിത്രങ്ങളുടെയും ലക്ഷ്യസ്ഥാനങ്ങൾ,
`href`/`src` HTML ആട്രിബ്യൂട്ടുകൾ എന്നിവ സംരക്ഷിക്കുന്നു. ദൃശ്യമാകുന്ന ലിങ്ക്
ലേബലുകൾ, HTML ടെക്സ്റ്റ്, ചുറ്റുമുള്ള വിവരണം എന്നിവ വിവർത്തനം ചെയ്യാവുന്നതാണ്. പരിസ്ഥിതി
വേരിയബിൾ പേരുകൾ, ഷെൽ കമാൻഡുകൾ, ഫയൽ പാതകൾ, പ്രോഗ്രാമിംഗ് ഐഡന്റിഫയറുകൾ എന്നിവ കോഡ്
സ്പാനുകളിൽ വയ്ക്കുക; അല്ലെങ്കിൽ ഇവ സംരക്ഷിക്കണമെന്ന് വ്യക്തമായി നിർദേശിക്കുക `context` അല്ലെങ്കിൽ
`context_file`.

Markdown ലിങ്കുകൾ വിവർത്തനം ചെയ്ത് പുനരെഴുതുക:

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

Python-ൽ നിന്ന് ഒരു ശേഖരം വിവർത്തനം ചെയ്യുക:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

ഒന്നിലധികം റൂട്ടുകൾ വിവർത്തനം ചെയ്യുക:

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

പദാവലി പദങ്ങൾ സംരക്ഷിക്കുക:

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

## പൊതുവായ എൻട്രി പോയിന്റുകൾ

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

## ഉള്ളടക്ക വിവർത്തന API-കൾ

എഡിറ്റർ എക്സ്റ്റൻഷൻ, MCP ടൂൾ, നോട്ട്ബുക്ക് പ്രോസസർ, അല്ലെങ്കിൽ കസ്റ്റം പൈപ്പ്‌ലൈൻ പോലുള്ളവയിൽ ഉള്ളടക്കം ഇതിനകം മെമ്മറിയിലുള്ള ഇന്റഗ്രേഷനുകൾക്കായാണ് ഉള്ളടക്ക വിവർത്തന API-കൾ ഉദ്ദേശിച്ചിരിക്കുന്നത്.

| ഫംഗ്ഷൻ | ഇൻപുട്ട് | ഔട്ട്പുട്ട് | ഫയൽ I/O | കുറിപ്പുകൾ |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | ഇല്ല | അസിങ്ക്രണസ്. Markdown ഉള്ളടക്കം മാത്രം വിവർത്തനം ചെയ്യുന്നു. ലിങ്കുകൾ പുനരെഴുതുകയോ മെറ്റാഡാറ്റ എഴുതുകയോ നിരാകരണ അറിയിപ്പുകൾ ചേർക്കുകയോ ചെയ്യുന്നില്ല. |
| `translate_notebook_content` | നോട്ട്ബുക്ക് JSON `str` അല്ലെങ്കിൽ `dict` | നോട്ട്ബുക്ക് JSON `str` | ഇല്ല | അസിങ്ക്രണസ്. Markdown സെല്ലുകൾ വിവർത്തനം ചെയ്യുകയും Markdown അല്ലാത്ത സെല്ലുകൾ അതേപടി നിലനിർത്തുകയും ചെയ്യുന്നു. ലിങ്കുകൾ പുനരെഴുതുകയോ മെറ്റാഡാറ്റ എഴുതുകയോ നിരാകരണ അറിയിപ്പുകൾ ചേർക്കുകയോ ചെയ്യുന്നില്ല. |
| `translate_image_content` | ചിത്രത്തിന്റെ പാത | `PIL.Image.Image` | ഉറവിട ചിത്രം മാത്രം വായിക്കുന്നു | സമന്വയ രീതിയിൽ. ചിത്രത്തിലെ വാചകം വേർതിരിച്ചെടുത്ത് വിവർത്തനം ചെയ്ത ശേഷം റെൻഡർ ചെയ്ത ചിത്രം നൽകുന്നു. വിവർത്തനം ചെയ്ത ചിത്രത്തിന്റെ മെറ്റാഡാറ്റ ഇത് സംരക്ഷിക്കില്ല. |

`translate_markdown_content` കൂടാതെ `translate_notebook_content` ഓപ്ഷണലായി ഒരു `source_path` അവയുടെ ഓപ്ഷനുകളിലൂടെ സ്വീകരിക്കുന്നു. പാത വിവർത്തകനു സന്ദർഭമായി കൈമാറുന്നു; വിവർത്തനത്തിനു ശേഷമുള്ള പ്രോജക്റ്റ്-നിർദ്ദിഷ്ട പാത പുനരെഴുത്തിന്റെ ഉത്തരവാദിത്വം വിളിക്കുന്നവർക്കാണ്.

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

അതേ ഓപ്ഷനുകൾ ഡിക്ഷണറികളായും കൈമാറാം:

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## ഏജന്റ് സഹായത്തോടെയുള്ള വിവർത്തന API-കൾ

ഏജന്റ് സഹായത്തോടെയുള്ള API-കൾ Co-op Translator-ൽ നിന്ന് ക്രമീകരിച്ച LLM ദാതാവിനെ വിളിക്കുന്നില്ല. ഹോസ്റ്റ് ഏജന്റിന് വിവർത്തനം ചെയ്യാനായി Markdown അല്ലെങ്കിൽ നോട്ട്‌ബുക്ക് ഭാഗങ്ങൾ തയ്യാറാക്കി, വിവർത്തനം ചെയ്ത ഭാഗങ്ങളിൽ നിന്ന് അന്തിമ ഉള്ളടക്കം പുനർനിർമ്മിക്കുകയാണ് അവ ചെയ്യുന്നത്.

| ഫംഗ്ഷൻ | ഉദ്ദേശ്യം |
| --- | --- |
| `start_markdown_agent_translation` | ഭാഗങ്ങളും പ്രോംപ്റ്റുകളും പുനർനിർമ്മാണ നിലയും ഉൾക്കൊള്ളുന്ന, സ്വയംപര്യാപ്തമായ Markdown ജോബ് നൽകുന്നു. |
| `finish_markdown_agent_translation` | ജോബിൽ നിന്നും ഹോസ്റ്റ് ഏജന്റ് വിവർത്തനം ചെയ്ത ഭാഗങ്ങളിൽ നിന്നും Markdown പുനർനിർമ്മിക്കുന്നു. |
| `start_notebook_agent_translation` | ഹോസ്റ്റ് ഏജന്റ് വിവർത്തനത്തിനായി Markdown-സെൽ ഭാഗങ്ങളുള്ള നോട്ട്‌ബുക്ക് ജോബ് നൽകുന്നു. |
| `finish_notebook_agent_translation` | കോഡ് സെല്ലുകളും ഔട്ട്പുട്ടുകളും മെറ്റാഡാറ്റയും നിലനിർത്തിക്കൊണ്ട് നോട്ട്‌ബുക്ക് JSON പുനർനിർമ്മിക്കുന്നു. |

ഈ പ്രവാഹം പ്രധാനമായും MCP ഹോസ്റ്റുകൾക്കായി ഉദ്ദേശിച്ചിട്ടുള്ളതാണ്. ദാതാവിലേക്കുള്ള കോളുകൾ Co-op Translator കൈകാര്യം ചെയ്യുന്ന രീതിയിൽ പ്രൊഡക്ഷൻ റിപ്പോസിറ്ററി വിവർത്തനം വേണമെങ്കിൽ, ഉപയോഗിക്കുക `translate_markdown_content`, `translate_notebook_content`, അല്ലെങ്കിൽ `run_translation`.

## പാത പുനരെഴുത്ത് API-കൾ

പാത പുനരെഴുത്ത് API-കൾ വിവർത്തനം നടത്തുന്നില്ല. ഉറവിട പാതയും വിവർത്തനം ചെയ്ത ലക്ഷ്യ പാതയും പ്രോജക്റ്റ് ലേഔട്ടും അറിയുന്ന ശേഷം, വിളിക്കുന്നവർ ലിങ്കുകളും ഫ്രണ്ട്മാറ്റർ പാതകളും അപ്‌ഡേറ്റ് ചെയ്യുന്നു.

| ഫംഗ്ഷൻ | പരിധി | കുറിപ്പുകൾ |
| --- | --- | --- |
| `rewrite_markdown_paths` | Markdown ബോഡിയും ഫ്രണ്ട്മാറ്ററും | വിവർത്തനം ചെയ്ത ലക്ഷ്യത്തിനായുള്ള Markdown ലിങ്കുകളും പിന്തുണയ്ക്കുന്ന ഫ്രണ്ട്മാറ്റർ പാതാ ഫീൽഡുകളും പുനരെഴുതുന്നു. |
| `rewrite_notebook_paths` | നോട്ട്‌ബുക്ക് JSON-ലുള്ള Markdown സെല്ലുകൾ | ഓരോ Markdown സെല്ലിലും Markdown പാത പുനരെഴുത്ത് പ്രയോഗിക്കുകയും Markdown അല്ലാത്ത സെല്ലുകൾ മാറ്റമില്ലാതെ നിലനിർത്തുകയും ചെയ്യുന്നു. |

ഈ `policy` ആർഗ്യുമെന്റ് താഴെപ്പറയുന്ന ഫീൽഡുകളുള്ള ഒരു ഡിക്ഷണറിയായിരിക്കാം:

| ഫീൽഡ് | നിർബന്ധം | ഉദ്ദേശ്യം |
| --- | --- | --- |
| `language_code` | അതെ | പോലുള്ള ലക്ഷ്യഭാഷാ കോഡ് `"ko"` അല്ലെങ്കിൽ `"pt-BR"`. |
| `root_dir` | ഇല്ല | ഉറവിട പ്രോജക്റ്റ് റൂട്ട്. സ്ഥിരസ്ഥിതി `"."`. |
| `translations_dir` | ഇല്ല | വാചക വിവർത്തന ഔട്ട്പുട്ട് ഡയറക്ടറി. സ്ഥിരസ്ഥിതി `translations` അതിനടിയിൽ `root_dir`. |
| `translated_images_dir` | ഇല്ല | വിവർത്തനം ചെയ്ത ചിത്രങ്ങളുടെ ഔട്ട്പുട്ട് ഡയറക്ടറി. സ്ഥിരസ്ഥിതി `translated_images` അതിനടിയിൽ `root_dir`. |
| `translation_types` | ഇല്ല | പ്രവർത്തനക്ഷമമാക്കിയ വിവർത്തന തരങ്ങൾ. സ്ഥിരസ്ഥിതിയായി Markdown, നോട്ട്‌ബുക്കുകൾ, ചിത്രങ്ങൾ എന്നിവ ഉൾപ്പെടുന്നു. |
| `lang_subdir` | ഇല്ല | ഓരോ ഭാഷാ ഫോൾഡറിനുള്ളിലുമുള്ള ഓപ്ഷണൽ ഉപഡയറക്ടറി. |

## പ്രോജക്റ്റ് വിവർത്തന പാരാമീറ്ററുകൾ

| പാരാമീറ്റർ | തരം | സ്ഥിരസ്ഥിതി | ഉദ്ദേശ്യം |
| --- | --- | --- | --- |
| `language_codes` | `str` | നിർബന്ധം | പോലുള്ള, ഇടങ്ങൾ ഉപയോഗിച്ച് വേർതിരിച്ച ലക്ഷ്യഭാഷാ കോഡുകൾ `"ko ja fr"`, അല്ലെങ്കിൽ `"all"`. അപരനാമ കോഡുകൾ കാനോനിക്കൽ BCP 47 മൂല്യങ്ങളാക്കി സാധാരണവൽക്കരിക്കുന്നു. |
| `root_dir` | `str` | `"."` | ഒറ്റ വിവർത്തന ലക്ഷ്യത്തിനായുള്ള പ്രോജക്റ്റ് റൂട്ട്. നൽകിയിട്ടുണ്ടെങ്കിൽ ഇത് അവഗണിക്കും `root_dirs` അല്ലെങ്കിൽ `groups` നൽകിയിട്ടുണ്ടെങ്കിൽ. |
| `source` | `str \| Path \| None` | `None` | ഒറ്റ വിവർത്തന ലക്ഷ്യത്തിനുള്ള `root_dir` എന്നതിന്റെ അപരനാമം. |
| `update` | `bool` | `False` | തിരഞ്ഞെടുത്ത ഭാഷകളിലെ നിലവിലുള്ള വിവർത്തനങ്ങൾ ഇല്ലാതാക്കി വീണ്ടും സൃഷ്ടിക്കുക. |
| `images` | `bool` | `False` | ചിത്ര വിവർത്തനം ഉൾപ്പെടുത്തുക; ഇതിനായി [ക്രമീകരിച്ച ദാതാവ്](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | Markdown വിവർത്തനം ഉൾപ്പെടുത്തുക. |
| `notebook` | `bool` | `False` | Jupyter നോട്ട്‌ബുക്ക് വിവർത്തനം ഉൾപ്പെടുത്തുക. |
| `debug` | `bool` | `False` | ഡീബഗ് ലോഗിംഗ് പ്രവർത്തനക്ഷമമാക്കുക. |
| `save_logs` | `bool` | `False` | DEBUG-നിലയിലുള്ള ലോഗ് ഫയലുകൾ റൂട്ട് `logs/` ഡയറക്ടറിക്കുള്ളിൽ സംരക്ഷിക്കുക. |
| `yes` | `bool` | `True` | പ്രോഗ്രാമാറ്റിക്, CI ഉപയോഗങ്ങൾക്കായി പ്രോംപ്റ്റുകൾക്ക് സ്വയം സ്ഥിരീകരണം നൽകുക. |
| `add_disclaimer` | `bool` | `False` | വിവർത്തനം ചെയ്ത Markdown-ലും നോട്ട്‌ബുക്കുകളിലും മെഷീൻ വിവർത്തന നിരാകരണക്കുറിപ്പുകൾ ചേർക്കുക. |
| `translations_dir` | `str \| None` | `None` | ഇഷ്ടാനുസൃത വാചക വിവർത്തന ഔട്ട്പുട്ട് ഡയറക്ടറി. ആപേക്ഷിക പാതകൾ ഓരോ റൂട്ടിനെയും അടിസ്ഥാനമാക്കിയാണ് പരിഹരിക്കുന്നത്. |
| `output` | `str \| Path \| None` | `None` | ഇതിനുള്ള അപരനാമം `translations_dir`. |
| `image_dir` | `str \| None` | `None` | ഇഷ്ടാനുസൃത വിവർത്തനം ചെയ്ത ചിത്രങ്ങളുടെ ഔട്ട്പുട്ട് ഡയറക്ടറി. ആപേക്ഷിക പാതകൾ ഓരോ റൂട്ടിനെയും അടിസ്ഥാനമാക്കിയാണ് പരിഹരിക്കുന്നത്. |
| `root_dirs` | `Iterable[str] \| None` | `None` | ഒരേ ഔട്ട്പുട്ട് ക്രമീകരണങ്ങൾ പങ്കിടുന്ന ഒന്നിലധികം റൂട്ടുകൾ. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | വ്യക്തമായി നൽകിയ `(root_dir, translations_dir)` ജോഡികൾ. ഇതിന് മുൻഗണന ലഭിക്കും `root_dirs`. |
| `repo_url` | `str \| None` | `None` | README ഭാഷാ പട്ടികയ്ക്കുള്ള മാർഗനിർദേശം റെൻഡർ ചെയ്യുമ്പോൾ ഉപയോഗിക്കുന്ന റിപ്പോസിറ്ററി URL. |
| `glossaries` | `Iterable[str] \| None` | `None` | വിവർത്തനത്തിനിടെ മാറ്റമില്ലാതെ നിലനിർത്തേണ്ട പദാവലി. ആവർത്തിക്കുന്നതും ശൂന്യവുമായ പദങ്ങൾ സാധാരണവൽക്കരിക്കുന്നു. |
| `dry_run` | `bool` | `False` | ഫയലുകൾ എഴുതാതെ വിവർത്തനത്തിന്റെ അളവ് കണക്കാക്കുകയും മൈഗ്രേഷൻ പെരുമാറ്റം പ്രിവ്യൂ ചെയ്യുകയും ചെയ്യുക. |
| `concurrency` | `int` | `1` | ഓരോ ഘട്ടത്തിലും ഒരേസമയം പ്രവർത്തിക്കുന്ന പരമാവധി വാചക ഫയൽ/ഭാഷാ വിവർത്തനങ്ങൾ. ഇത് പോസിറ്റീവ് പൂർണ്ണസംഖ്യയായിരിക്കണം; ചിത്രങ്ങളുടെ സമകാലികത മാറ്റില്ല. |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | Markdown ഭാഗങ്ങളുടെ വീണ്ടെടുക്കലിനായി ഓപ്ഷണൽ Azure ഡിപ്ലോയ്‌മെന്റ് പേരുകളും എല്ലാ റണ്ണിനുമുള്ള ബജറ്റും. |
| `include` | `Iterable[str] \| None` | `None` | നൽകിയിട്ടുള്ള ഏതെങ്കിലും ഗ്ലോബുമായി പൊരുത്തപ്പെടുന്ന ഉറവിട പാതകൾ ഉൾപ്പെടുത്തുക. |
| `exclude` | `Iterable[str] \| None` | `None` | നൽകിയിട്ടുള്ള ഏതെങ്കിലും ഗ്ലോബുമായി പൊരുത്തപ്പെടുന്ന ഉറവിട പാതകൾ ഒഴിവാക്കുക. പരിഹരിച്ച ഔട്ട്പുട്ട് ട്രീ ഉറവിടത്തിനുള്ളിലാണെങ്കിൽ അത് എല്ലായ്പ്പോഴും ഒഴിവാക്കും. |
| `context` | `str \| None` | `None` | നിർബന്ധമായ സിന്റാക്സ് നിയമങ്ങൾക്കു ശേഷം പ്രയോഗിക്കുന്ന പദാവലി, ശൈലി മാർഗനിർദേശം. |
| `context_file` | `str \| Path \| None` | `None` | വിവർത്തന സന്ദർഭമുള്ള UTF-8 ഫയൽ. എപ്പോൾ `context` സജ്ജമാക്കിയിട്ടുണ്ടോ, ഫയലിലെ ഉള്ളടക്കം അതിന് ശേഷം ചേർക്കും. |
| `progress_callback` | `Callable \| None` | `None` | സ്വീകരിക്കുന്നത് `co-op.translation.event.v1` ഒബ്ജക്റ്റുകൾ. |
| `json_events_path` | `str \| Path \| None` | `None` | പുരോഗതി ഇവന്റുകൾ NDJSON ആയി എഴുതുന്നു. ഡ്രൈ റണ്ണിനിടെ പ്രവർത്തനരഹിതമാണ്. |
| `plan_json_path` | `str \| Path \| None` | `None` | എഴുതുന്നു `co-op.translation.plan.v1` ഒരു പ്ലാൻ; ഡ്രൈ റണ്ണിനിടെയും ഇതിൽ ഉൾപ്പെടും. |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | ക്രമേണയുള്ള Markdown അപ്‌ഡേറ്റുകൾക്കായുള്ള ഓപ്ഷണൽ അംഗീകരിച്ച-ബേസ്‌ലൈൻ, കാൻഡിഡേറ്റ് പെർസിസ്റ്റൻസ് അഡാപ്റ്റർ. ഇത് ഒഴിവാക്കിയാൽ നിലവിലുള്ള മുഴുവൻ-ഫയൽ പെരുമാറ്റം തുടരും. |

## പരിശോധനാ പാരാമീറ്ററുകൾ

`run_review` മനപ്പൂർവം ഇതിനെ അനുകരിക്കുന്നു `run_translation` സാധ്യമാകുന്നിടത്തോളം സിഗ്നേച്ചർ; അതുവഴി ഓട്ടോമേഷന് വിവർത്തന, പരിശോധനാ പ്രവാഹങ്ങൾക്കിടയിൽ കുറഞ്ഞ മാറ്റങ്ങളോടെ മാറാനാകും.

| പാരാമീറ്റർ | തരം | സ്ഥിരസ്ഥിതി | ഉദ്ദേശ്യം |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | പരിശോധിക്കേണ്ട ലക്ഷ്യഭാഷാ ഫോൾഡറുകൾ. ഇടങ്ങൾ ഉപയോഗിച്ച് വേർതിരിച്ച സ്ട്രിംഗുകളും iterable-കളും സ്വീകരിക്കുന്നു. `"all"` കണ്ടെത്തിയ എല്ലാ വിവർത്തന ഭാഷകളും പരിശോധിക്കുന്നു. |
| `root_dir` | `str` | `"."` | ഒറ്റ പരിശോധനാ ലക്ഷ്യത്തിനായുള്ള പ്രോജക്റ്റ് റൂട്ട്. നൽകിയിട്ടുണ്ടെങ്കിൽ ഇത് അവഗണിക്കും `root_dirs` അല്ലെങ്കിൽ `groups` നൽകിയിട്ടുണ്ടെങ്കിൽ. |
| `markdown` | `bool` | `False` | Markdown, MDX ഉറവിട ഫയലുകൾ ഉൾപ്പെടുത്തുക. |
| `notebook` | `bool` | `False` | Jupyter നോട്ട്‌ബുക്ക് ഉറവിട ഫയലുകൾ ഉൾപ്പെടുത്തുക. |
| `images` | `bool` | `False` | വിവർത്തന ഓപ്ഷനുകളുമായുള്ള സമാനതയ്ക്കായി മാറ്റിവെച്ചിരിക്കുന്നു. ചിത്രങ്ങളിലേക്കുള്ള ലിങ്ക് റഫറൻസുകൾ Markdown-ൽ നിന്ന് പരിശോധിക്കുന്നു. |
| `translations_dir` | `str \| None` | `None` | ഇഷ്ടാനുസൃത വാചക വിവർത്തന ഔട്ട്പുട്ട് ഡയറക്ടറി. ആപേക്ഷിക പാതകൾ ഓരോ റൂട്ടിനെയും അടിസ്ഥാനമാക്കിയാണ് പരിഹരിക്കുന്നത്. |
| `include` | `Iterable[str] \| None` | `None` | നൽകിയിട്ടുള്ള ഏതെങ്കിലും ഗ്ലോബുമായി പൊരുത്തപ്പെടുന്ന ഉറവിട പാതകൾ ഉൾപ്പെടുത്തുക. |
| `exclude` | `Iterable[str] \| None` | `None` | നൽകിയിട്ടുള്ള ഏതെങ്കിലും ഗ്ലോബുമായി പൊരുത്തപ്പെടുന്ന ഉറവിട പാതകൾ ഒഴിവാക്കുക. അകത്തുള്ള ഔട്ട്പുട്ട് ട്രീ സ്വയമേവ ഒഴിവാക്കപ്പെടും. |
| `root_dirs` | `Iterable[str] \| None` | `None` | ഒരേ ഔട്ട്പുട്ട് ക്രമീകരണങ്ങൾ പങ്കിടുന്ന ഒന്നിലധികം റൂട്ടുകൾ. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | വ്യക്തമായി നൽകിയ `(root_dir, translations_dir)` ജോഡികൾ. ഇതിന് മുൻഗണന ലഭിക്കും `root_dirs`. |
| `changed_from` | `str \| None` | `None` | പരിശോധന മാറ്റം വന്ന ഉറവിട ഫയലുകളിലേക്ക് പരിമിതപ്പെടുത്താൻ ഉപയോഗിക്കുന്ന Git റഫറൻസ്. |
| `readme_only` | `bool` | `False` | പരിശോധിക്കുക `README.md` ഓരോ ഉറവിട റൂട്ടിനുള്ളിലും മാത്രം. ഉറവിട README ഇല്ലെങ്കിൽ `ValueError`. |
| `output_format` | `str` | `"text"` | പരിശോധനാ ഔട്ട്പുട്ട് ഫോർമാറ്റ്. പിന്തുണയ്ക്കുന്ന മൂല്യങ്ങൾ `"text"`, `"github"`, കൂടാതെ `"json"`. |
| `fail_on_warnings` | `bool` | `False` | പിശകുകൾക്കൊപ്പം മുന്നറിയിപ്പുകളെയും പരാജയങ്ങളായി കണക്കാക്കുക. |
| `debug` | `bool` | `False` | ഡീബഗ് ലോഗിംഗ് പ്രവർത്തനക്ഷമമാക്കുക. |
| `save_logs` | `bool` | `False` | DEBUG-നിലയിലുള്ള ലോഗ് ഫയലുകൾ റൂട്ട് `logs/` ഡയറക്ടറിക്കുള്ളിൽ സംരക്ഷിക്കുക. |

ഇവയിൽ ഒന്നും `markdown`, `notebook`, അല്ലെങ്കിൽ `images` സജ്ജമാക്കിയിട്ടില്ലെങ്കിൽ, API Markdown, നോട്ട്‌ബുക്കുകൾ, ബാധകമായിടത്ത് ചിത്ര ലിങ്ക് റഫറൻസുകൾ എന്നിവ പരിശോധിക്കുന്നു. പരിശോധന LLM ദാതാവിനെ വിളിക്കുന്നില്ല; API കീകളും ആവശ്യമില്ല.

JSON പരിശോധനാ ഔട്ട്പുട്ട് ഉപയോഗിക്കുന്നത് `co-op.translation.verification.v1`ആണ്. ഇതിൽ റിപ്പോർട്ട് ചെയ്യുന്നത്
പരിഹരിച്ച ഉറവിട ഫയലുകളും ഭാഷകളും, നിലയും പ്രശ്നങ്ങളുടെ എണ്ണവും, ബൂളിയൻ മൂല്യങ്ങളായി
ഉറവിടത്തിന്റെ പുതുമ, Markdown ഘടന, ഉള്ളടക്കം പ്രത്യക്ഷത്തിൽ പൂർണ്ണമാണോ എന്നത്, സംരക്ഷിത
ലിറ്ററലുകൾ, ലിങ്കുകൾ എന്നിവയാണ്; തുടർന്ന് ഘടനാപരമായ പ്രശ്ന രേഖകൾ വരും. നഷ്ടപ്പെട്ട ബ്ലോക്ക്,
ആവർത്തിച്ച ബ്ലോക്ക്, സംശയാസ്പദമായി വിവർത്തനം ചെയ്യാത്ത വാചകം എന്നിവ കണ്ടെത്തുന്നത് നിർണയാത്മക
ഹ്യൂറിസ്റ്റിക്കുകൾ ഉപയോഗിച്ചാണ്. സാധ്യതയുള്ള കേടുപാടുകളോ ഒഴിവാക്കലുകളോ ഈ പരിശോധനകൾ സൂചിപ്പിക്കുന്നു; ഭാഷാപരമായ
ശരിതനിലയോ ശൈലിയുടെ ഗുണനിലവാരമോ ഇവ അളക്കുന്നില്ല.

## ക്രമീകരണ ആവശ്യകതകൾ

ദാതാവിനെ ആശ്രയിക്കുന്ന വിവർത്തന API-കൾ വിവർത്തനത്തിന് മുമ്പ് ദാതാവിന്റെ ക്രമീകരണം ആവശ്യപ്പെടുന്നു:

- Markdown, നോട്ട്‌ബുക്ക് വിവർത്തനങ്ങൾക്ക് ഒരു LLM ദാതാവ് ആവശ്യമാണ്. Azure OpenAI, OpenAI, അല്ലെങ്കിൽ Anthropic ക്രമീകരിക്കുക.
- ചിത്ര വിവർത്തനം ഉപയോഗിക്കുന്നത് [ക്രമീകരിച്ച ചിത്ര ദാതാവിനെയാണ്](configuration.md#azure-ai-vision).
- `run_translation` പ്രോജക്റ്റ് വിവർത്തനം ആരംഭിക്കുന്നതിന് മുമ്പ് ലഘുവായ കണക്റ്റിവിറ്റി പരിശോധനകൾ നടത്തുന്നു.
- ഏജന്റ് സഹായത്തോടെയുള്ള `start_*_agent_translation` കൂടാതെ `finish_*_agent_translation` API-കൾ Co-op Translator LLM ദാതാക്കളെ വിളിക്കുന്നില്ല. തയ്യാറാക്കിയ ഭാഗങ്ങൾ ഹോസ്റ്റ് ആപ്ലിക്കേഷനോ MCP ഏജന്റോ വിവർത്തനം ചെയ്യുന്നു.
- `rewrite_markdown_paths`, `rewrite_notebook_paths`, കൂടാതെ `run_review` നിർണയാത്മകമാണ്; ദാതാവിന്റെ ക്രെഡൻഷ്യലുകൾ ആവശ്യമില്ല.

ആവശ്യമായ Azure OpenAI വേരിയബിളുകൾ:

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

ആവശ്യമായ OpenAI വേരിയബിളുകൾ:

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

ആവശ്യമായ Anthropic വേരിയബിളുകൾ:

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` കൂടാതെ `ANTHROPIC_MAX_TOKENS` ഓപ്ഷണലാണ്. Co-op Translator 0.22.0 മുതൽ എല്ലാ ദാതാക്കൾക്കുമുള്ള സ്ഥിരസ്ഥിതി മോഡൽ ക്ലയന്റ് Microsoft Agent Framework ആണ്. Semantic Kernel താൽക്കാലികമായി തിരഞ്ഞെടുക്കാനാകുമെങ്കിലും `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`അങ്ങനെ ചെയ്യുമ്പോൾ ഒഴിവാക്കൽ മുന്നറിയിപ്പ് ലഭിക്കും; ഘട്ടംഘട്ടമായ നീക്കംചെയ്യൽ പദ്ധതി കാണുക [ക്രമീകരണം](configuration.md#model-client-backend) ൽ.

ചിത്രങ്ങൾക്ക് സ്ഥിരസ്ഥിതിയായി [Azure OpenAI-യിലെ GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai)ആണ്. പകരം പ്രത്യേക OCR ഉപയോഗിക്കാൻ, Document Intelligence Read ഇപ്രകാരം ക്രമീകരിക്കുക.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` നിർണയാത്മകമാണ്; ഇതിന് LLM അല്ലെങ്കിൽ Azure AI Vision കോൺഫിഗറേഷൻ ആവശ്യമില്ല.

## പ്രവർത്തനത്തെക്കുറിച്ചുള്ള കുറിപ്പുകൾ

- ഉള്ളടക്ക വിവർത്തന API-കൾ വിവർത്തനത്തെ പ്രോജക്റ്റ് പാത പുനരാലേഖനം ചെയ്യുന്നതിൽ നിന്ന് വേർതിരിച്ചുനിർത്തുന്നു. വിളിക്കുക `rewrite_markdown_paths` അല്ലെങ്കിൽ `rewrite_notebook_paths` വിവർത്തനം ചെയ്ത ഉള്ളടക്കത്തിലെ പ്രോജക്റ്റ്-ആപേക്ഷിക ലിങ്കുകൾ ലക്ഷ്യസ്ഥാനത്തിനനുസരിച്ച് ക്രമീകരിക്കേണ്ടപ്പോൾ വ്യക്തമായി.
- ഫയൽ കണ്ടെത്തൽ, എഴുത്ത്, പാത പുനരാലേഖനം, മെറ്റാഡാറ്റ, വൃത്തിയാക്കൽ, ഐച്ഛിക നിരാകരണക്കുറിപ്പുകൾ എന്നിവ ഉൾപ്പെടെ ഉള്ളടക്ക വിവർത്തനത്തിന് ചുറ്റുമുള്ള പ്രോജക്റ്റ് പ്രവർത്തനങ്ങൾ പ്രോജക്റ്റ് ഓർക്കസ്ട്രേഷൻ API-കൾ ചേർക്കുന്നു.
- `run_translation` CLI ഉപയോഗിക്കുന്ന അതേ Rich-അധിഷ്ഠിത റിപ്പോർട്ടർ വഴി പുരോഗതിയും കണക്കുകൂട്ടൽ സംഗ്രഹങ്ങളും പ്രദർശിപ്പിക്കുന്നു. ഇന്ററാക്ടീവ് അല്ലാത്ത ഔട്ട്പുട്ട് സാധാരണ ടെക്സ്റ്റിലേക്ക് മാറുന്നു.
- `dry_run=True` വിർച്വൽ README അപ്ഡേറ്റുകൾ ഉപയോഗിച്ച് കണക്കുകൾ കണക്കാക്കുന്നു; എന്നാൽ README-യോ വിവർത്തന ഫയലുകളോ എഴുതുന്നില്ല.
- `groups` ക്രമമായി പ്രോസസ്സ് ചെയ്യപ്പെടുന്നു. പ്രവർത്തനം തുടങ്ങുന്നതിന് മുമ്പ് ഒരു സംയോജിത കണക്ക് പ്രദർശിപ്പിക്കുന്നു.
- ചിത്ര വിവർത്തനം തിരഞ്ഞെടുത്തിരിക്കുമ്പോൾ, Vision കോൺഫിഗറേഷൻ ഇല്ലെങ്കിൽ വിവർത്തനം ആരംഭിക്കുന്നതിന് മുമ്പ് പിശക് ഉയർത്തും.
- നിലവിലുള്ള അപരനാമ-അധിഷ്ഠിത ഭാഷാ ഫോൾഡറുകൾ കണ്ടെത്തുകയും പ്രവർത്തനത്തിന്റെ ഭാഗമായി അവയെ കാനോനിക്കൽ ഭാഷാ ഫോൾഡർ പേരുകളിലേക്ക് മാറ്റുകയും ചെയ്യാം.
- `run_review` വിവർത്തനം ചെയ്ത ഫയലുകൾ ഇല്ലാത്തത്, വിവർത്തന മെറ്റാഡാറ്റ ഇല്ലാത്തത് അല്ലെങ്കിൽ കാലഹരണപ്പെട്ടത്, തകരാറുള്ള Markdown ഫ്രണ്ട്മാറ്റർ,/കോഡ് ഫെൻസുകൾ, അസാധുവായ വിവർത്തനം ചെയ്ത നോട്ട്ബുക്ക് JSON എന്നിവ ഉണ്ടായാൽ പരാജയപ്പെടുന്നു.
- `run_review` പ്രാദേശിക Markdown-ലെയും ചിത്ര ലിങ്കുകളിലെയും ലക്ഷ്യങ്ങൾ ഇല്ലാത്തതിനെ സ്ഥിരസ്ഥിതിയായി മുന്നറിയിപ്പുകളായി റിപ്പോർട്ട് ചെയ്യുന്നു.

## ആന്തരിക കോൾ പാത

API, CLI ഉപയോഗിക്കുന്ന അതേ കോർ ഇംപ്ലിമെന്റേഷനിലേക്ക് കൈമാറുന്നു:

വിവർത്തനം:

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`അല്ലെങ്കിൽ `translate_image_content` മെമ്മറിയിലുള്ള വിവർത്തനത്തിനായി.
2. `co_op_translator.api.translation.rewrite_markdown_paths` അല്ലെങ്കിൽ `rewrite_notebook_paths` പാതകളുടെ വ്യക്തമായ പോസ്റ്റ്-പ്രോസസ്സിംഗിനായി.
3. `co_op_translator.api.translation.run_translation` പൂർണ്ണ പ്രോജക്റ്റ് ഓർക്കസ്ട്രേഷനായി.
4. `co_op_translator.config.Config`, `LLMConfig`കൂടാതെ `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. Markdown, നോട്ട്ബുക്കുകൾ, ചിത്രങ്ങൾ എന്നിവയ്ക്കുള്ള പ്രത്യേക പ്രോജക്റ്റ് വിവർത്തന മിക്സിനുകൾ.
8. ഇതിലെ Markdown, നോട്ട്ബുക്ക്, ടെക്സ്റ്റ്, ചിത്ര വിവർത്തകർ `co_op_translator.core`.

പരിശോധന:

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. ഇതിലെ നിർണയാത്മക പരിശോധനകൾ `co_op_translator.review.checks`

പരിപാലകർക്ക് താഴെപ്പറയുന്ന ക്ലാസുകൾ പ്രയോജനകരമാണ്; എന്നാൽ പാക്കേജ്-തലത്തിലെ സ്ഥിരതയുള്ള API-യുടെ ഭാഗമായി ഇവ എക്സ്പോർട്ട് ചെയ്തിട്ടില്ല.

| ക്ലാസ് | മൊഡ്യൂൾ | ഉത്തരവാദിത്തം |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | പ്രോജക്റ്റ്-തല വിവർത്തനം, ഡയറക്ടറി മാനേജ്മെന്റ്, ഓരോ ഭാഷയിലുമുള്ള മെറ്റാഡാറ്റയുടെ സാധാരണവൽക്കരണം, Markdown, നോട്ട്ബുക്ക്, ചിത്ര വിവർത്തകരിലേക്കുള്ള കൈമാറ്റം എന്നിവ ഏകോപിപ്പിക്കുന്നു. |
| `TranslationManager` | `co_op_translator.core.project.translation` | Markdown, നോട്ട്ബുക്കുകൾ, ചിത്രങ്ങൾ, കാലഹരണപ്പെട്ടവ കണ്ടെത്തൽ, വിവർത്തന മെറ്റാഡാറ്റ അപ്ഡേറ്റുകൾ എന്നിവയ്ക്കായുള്ള അസിങ്ക്രണസ് ഫയൽ പ്രോസസ്സിംഗ് നിർവഹിക്കുന്നു. |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | Markdown ഫയലുകൾ വായിക്കൽ, ഉള്ളടക്ക വിവർത്തനം, പാത പുനരാലേഖനം, മെറ്റാഡാറ്റ, നിരാകരണക്കുറിപ്പുകൾ, എഴുത്ത് എന്നിവ ഏകോപിപ്പിക്കുന്നു. |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | നോട്ട്ബുക്ക് ഫയലുകൾ വായിക്കൽ, Markdown സെൽ വിവർത്തനം, പാത പുനരാലേഖനം, മെറ്റാഡാറ്റ, നിരാകരണക്കുറിപ്പുകൾ, എഴുത്ത് എന്നിവ ഏകോപിപ്പിക്കുന്നു. |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | ഉറവിട ചിത്രങ്ങൾ കണ്ടെത്തൽ, ചിത്ര വിവർത്തനം, ഔട്ട്പുട്ട് പാതകൾ, മെറ്റാഡാറ്റ, എഴുത്ത് എന്നിവ ഏകോപിപ്പിക്കുന്നു. |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | വിവർത്തനം ചെയ്ത Markdown ജോഡികൾ കണ്ടെത്തുകയും വിവർത്തന ഗുണനിലവാരം വിലയിരുത്തുകയും കുറഞ്ഞ ആത്മവിശ്വാസമുള്ള അറ്റകുറ്റപ്പണി പ്രവർത്തനങ്ങൾക്കായി ആത്മവിശ്വാസ മെറ്റാഡാറ്റ വായിക്കുകയും ചെയ്യുന്നു. |
| `ReviewRunner` | `co_op_translator.review.runner` | ഉറവിട ഫയലുകൾ, ലക്ഷ്യ ഭാഷകൾ, കോൺഫിഗർ ചെയ്ത വിവർത്തന റൂട്ടുകൾ എന്നിവയിലുടനീളമുള്ള നിർണയാത്മക അവലോകന പരിശോധനകൾ ഏകോപിപ്പിക്കുന്നു. |
| `ReviewTarget` | `co_op_translator.review.targets` | ഒരു ഉറവിട റൂട്ടിനായി അവലോകനം ചെയ്യുന്ന ഉറവിട റൂട്ടും വിവർത്തന ഔട്ട്പുട്ട് ഡയറക്ടറിയും വിവരിക്കുന്നു. |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | പഴയ അപരനാമ ഭാഷാ ഫോൾഡറുകൾ കണ്ടെത്തുകയും കാനോനിക്കൽ BCP 47 ഫോൾഡറുകളിലേക്കുള്ള മൈഗ്രേഷൻ പദ്ധതികൾ തയ്യാറാക്കുകയും ചെയ്യുന്നു. |
| `Config` | `co_op_translator.config.base_config` | ലോഡ് ചെയ്യുന്നു `.env` ഫയലുകൾ; ആവശ്യമായ LLM-ഉം ഐച്ഛിക Vision പ്രൊവൈഡറുകളും കോൺഫിഗർ ചെയ്തിട്ടുണ്ടോയെന്ന് പരിശോധിക്കുന്നു. |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | Azure OpenAI, OpenAI, അല്ലെങ്കിൽ Anthropic എന്നിവ സ്വയമേവ കണ്ടെത്തുകയും ആവശ്യമായ പരിസ്ഥിതി വേരിയബിളുകൾ സാധൂകരിക്കുകയും പ്രൊവൈഡർ കണക്റ്റിവിറ്റി പരിശോധനകൾ നടത്തുകയും ചെയ്യുന്നു. |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | തിരഞ്ഞെടുത്ത ചിത്ര പ്രൊവൈഡറെ കണ്ടെത്തി ചിത്ര വിവർത്തനത്തിനുള്ള കണക്റ്റിവിറ്റി പരിശോധനകൾ നടത്തുന്നു. |