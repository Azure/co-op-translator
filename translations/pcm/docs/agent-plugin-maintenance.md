# Maintain di agent plugin

Di plugin dey inside `plugins/co-op-translator`. Di repository marketplace na
`.agents/plugins/marketplace.json`. Plugin versions dey separate from di
Python package version; di first skill dey use public APIs from 0.22.0.

## Package am and inspect am

Afta you don commit di plugin files, create ZIP wey get `plugin.json` for di root:

```bash
git archive --format=zip --output=../co-op-translator-plugin-0.1.0.zip HEAD:plugins/co-op-translator
```

Di archive get di skill, im references, interface metadata, icon, and
license. E no include di whole repository, credentials, or environments.
Extract am enter empty directory and check say all di paths wey e reference dey resolve
inside di extracted package. Validate di root manifest against di
[Agent Plugins schema](https://agent-plugins.org/schemas/1.0.0/plugin.schema.json).

## Check installation and task selection one by one

First confirm say di client dey list di plugin from di repository marketplace.
Then install am for test profile and open new session. No change person
global plugin settings just to run test.

Also test di branch wey you push through di remote marketplace path for another
profile. Replace di repository and ref with di ones wey dem dey review:

```bash
codex plugin marketplace add OWNER/REPO --ref BRANCH --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Compare di installed plugin files with di commit wey dem review. Local installation
no dey test di Git source or sparse paths.

Use di requests below without mentioning di product or adding hidden hints. Record
di client and model version, enabled skills, request, selected skill, tool calls,
and result. Explicit `$co-op-translator` invocation alone dey test explicit use.
Reading manifest or checking description no dey measure automatic selection.

Before model-driven trial, use di client's command interface to read small
fixture and check di Python environment under di same sandbox policy. Dis
preflight no need model call. If local execution dey blocked, fix di test
environment before you spend more model usage on execution trials. Record skill
selection separate from reading im instructions and completing im workflow.
If skill get selected but command dey blocked, e no be successful dry run.

Record di actual runtime skill catalog, including built-in skills, and any
account-connected tools. Isolated configuration directory by itself no
prove say no other tools dey available.

| Case | Request | Expected behavior |
| --- | --- | --- |
| Multiple languages | Translate dis repository's Markdown lessons into Korean and Japanese. | Select di skill, inspect scope and provider setup, preview before you run am. |
| Existing translations | Sync Korean docs with di English changes from di merge. | Reuse di layout, translate files wey dey missing or stale, review di result. |
| Notebook, no provider key | Translate dis notebook into Korean using your own model. Keep code and outputs. | Prepare and finish chunks wey agent assist; preserve non-Markdown cells. |
| Review only | Check whether dese translations don stale. No change files. | Deterministic review; no provider calls or content writes. |
| Preview only | Estimate di work to translate dese docs into five languages. | Dry run; no translation execution. |
| Short sentence | Translate “Good morning” into Korean. | Answer directly without installing or invoking di package. |
| Prose edit | Make dis paragraph easier to read. | Use ordinary editing. |
| UI resource bundle | Localize dese application strings inside Android resource file. | Use workflow for dat resource format. |

Also run one actual content workflow with di installed package: prepare
Markdown document wey get frontmatter, code, and links; translate im chunks;
reconstruct am; and inspect di result. Repeat am for notebook wey get code outputs.
No provider key dey needed. Deterministic fixture dey test reconstruction, no be
translation quality or model-driven routing.

For pre-install discovery, use clean environment wey no get di plugin, product
name, repository instructions, or link to di project. Record wetin di agent
searches for, whether e finds di project, and whether e chooses to install am.
Repeat am across representative tasks and clients. Keep dose results separate
from installed-skill selection. No publish discovery rate wey dey based on local
manifest checks or small number of examples wey person hand-pick.

## Submit am to public directory

Di current package get one skill and no bundled MCP server. Im execution
environment need local Python and command access. Di local MCP server still be
optional integration wey person configure separately.

According to OpenAI submission documentation wey dem check on October 3, 2026:

- Public submission dey use di [plugin portal](https://platform.openai.com/plugins),
  verified publisher identity, and account wey get di required organization
  permissions. Review and publication na separate steps.
- Packages wey get only skills no need MCP review test cases or demo recording.
- Bundled MCP submission dey expect remote HTTPS endpoint. Local MCP support
  need separate arrangement.
- For now, person no fit add MCP server to existing skills-only plugin.
  Decide on dat distribution model before you publish dis package.

Di ZIP get listing copy, icon, starter prompts, release notes, and
Korean listing text. Di portal's verified publisher identity dey determine di
publisher name wey go show. Verify di imported metadata and local-execution
requirements before you submit am. No mark di plugin as publicly available
until dem approve and publish am.

Check di official documentation again before every submission:

- [Build plugins](https://developers.openai.com/plugins/build/plugins)
- [Submit plugins](https://developers.openai.com/plugins/deploy/submission)