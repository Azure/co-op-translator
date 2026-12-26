# Use Co-op Translator wit an AI agent

Translate repository documentation, den keep am current as di source dey change.
Di Co-op Translator skill give agent steps to check di scope, preview
di work, translate am, and check di result.

## Wen to use am

| Request | Use Co-op Translator? |
| --- | --- |
| Translate linked Markdown lessons go several languages | Yes: keep di repository layout and review di output. |
| Refresh existing translations after merge | Yes: find missing or outdated files and skip translations wey no change. |
| Translate notebook while keeping code cells and outputs | Yes: use di agent-assisted content API or configured provider. |
| Check whether translations still fresh without calling model | Yes: run deterministic review. |
| Translate one short sentence for chat | Most times, you no need any tool. |
| Localize application UI strings for resource bundles | Use workflow for that resource format. |

No fixed document-size limit dey. Useful signs na when you get multiple
files or languages, links and code wey must remain as dem be during translation, and repeated
updates. Even small repository fit benefit from synchronization.

## Install di skill

Di package dey inside
[`plugins/co-op-translator`](https://github.com/Azure/co-op-translator/tree/main/plugins/co-op-translator).
E get portable plugin manifest and one skill. E need agent wey get access to
local files and commands. E no include Python, model credentials, or
MCP server.

### Codex plugin

From checkout wey get di plugin, register im marketplace and install:

```bash
codex plugin marketplace add .
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Once di package dey available for di upstream default branch, remote install
fit use:

```bash
codex plugin marketplace add Azure/co-op-translator --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
```

Di sparse paths limit di checkout to only di marketplace and plugin files. Add
`--ref <branch-or-tag>` wen you dey test package before e reach di default
branch.

Open new agent session after installation. For supported desktop client,
di repository marketplace go show di plugin too for plugin browser.
If changes no show, reload di client as e dey described for im plugin docs.

### Other clients wey support Agent Skills

Copy di complete `plugins/co-op-translator/skills/co-op-translator` directory
go inside skill location wey your client support. Keep `references/` am wit
`SKILL.md`. Follow di client installation instructions; putting skill
somewhere for repository no mean say di client go load am.

For clients wey use MCP, di existing [MCP server](mcp.md) dey provide di same
translation APIs. Configure am separately if you want tool calls instead of
local Python commands.

## Ask di agent make e translate

For di first time wey you dey use di Codex plugin directly:

```text
Use $co-op-translator:co-op-translator to translate this repository's Markdown
docs into Korean and Japanese. Preview the work, run the translation, and check
the results.
```

Codex call plugin skills `plugin-name:skill-name`. If na di
standalone skill you copy instead, im name na `co-op-translator`. Use di name wey
your client skill picker show.

Then try request wey no mention di product name:

```text
The English docs changed after the merge. Sync the existing Korean and Japanese
translations and show any remaining issues.
```

Di skill allow implicit invocation. Whether dem select am depend on di
host, di request, and di other skills wey dey available. Installation make di skill
available; e no guarantee say dem go select am for every translation request.

## Choose who go make di model calls

| Mode | Wetin go happen | Credentials |
| --- | --- | --- |
| Repository batch | Co-op Translator find files, call provider, write translations and freshness metadata. | [Azure OpenAI, OpenAI, or Anthropic](configuration.md) |
| Agent-assisted content | Di host agent translate prepared Markdown or notebook chunks; Co-op Translator put di content back together. | No separate Co-op Translator LLM key |
| Review or dry run | Co-op Translator check local files or estimate di work. | No provider credentials |

Agent subscription no provide provider credentials for repository
batches. Agent-assisted content no create repository sync metadata.
Agent-assisted translation still dey use di host agent model allowance.
Repository batches dey use di configured provider billing and quota. Review and
dry runs no make translation model calls, but asking agent to run dem
still dey use part of di agent allowance.
Image text translation dey use di [configured image provider](configuration.md#azure-ai-vision). See di [API](api.md) and [MCP examples](mcp.md) to see di exact contracts.

Normal synchronization go translate outdated files again and fit overwrite wording wey people don accept.
Review di diff. Integrations wey preserve accepted edits fit
use di optional [translation state provider](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Make di workflow clear for repository wey dey use am

If your repository already dey use Co-op Translator, add short instruction to
di agent guidance wey your client really dey read. For example:

```text
For repository documentation translation or synchronization, use the
co-op-translator skill when available. Keep our existing source root, language
selection, and output layout. Preview the work, run the authorized translation,
then review freshness and run our documentation checks.
```

Na routing hint for that repository. E no install di package or
register di skill globally.

## Discovery before installation

Dem na separate steps:

1. **Find di project.** Documentation wey people fit search, package metadata, links from
   repositories wey dey use am, and published directory listing give agents ways
   to come across Co-op Translator.
2. **Install or enable di integration.** User or agent load di skill through
   supported installation path.
3. **Select am for task.** Di host fit see im description and choose am for
   request wey match.

README change by itself no fit make every agent discover and install tool. Di
repository marketplace na distribution path, no be public directory listing.
To publish for public directory, you need separate submission and review. See
[plugin maintenance](agent-plugin-maintenance.md) for packaging and validation.