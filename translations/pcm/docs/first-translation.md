# Translate, edit, and review one small project

Start with two short Markdown files and one target language. You go see where dem dey write translations, wetin dey happen when di source change, and how to check di result.

## Results wey dem record

Dem run di example on September 19, 2026 with Co-op Translator 0.21.0 and Azure OpenAI (`gpt-5-mini`). Dem run di CLI commands wey dem no change through Click's `CliRunner` using di built wheel and Python dependencies wey don already dey.

| Step | Result |
| --- | --- |
| Preview | Exit 0; no model translation requested |
| First translation | Exit 0; 27.36 seconds |
| First review | Exit 0 |
| Edit README and review am | Exit 1; e detect say translation don stale |
| Update translation | Exit 0; 22.17 seconds |
| Review after update | Exit 0; no errors or warnings |
| Guide wey no change | Bytes before and after README update na di same |
| Run am again | Exit 0; hashes for all translation files na di same |

Na measurements from individual runs be dis; dem no be performance guarantees. Setup time no dey inside, and dem no measure provider billing. Even when nothing change, a run fit still check provider health.

Check di [first translation](../../../docs/assets/demo/before.txt), [updated translation](../../../docs/assets/demo/after.txt), [full translation diff](../../../docs/assets/demo/update.diff), [stale review](../../../docs/assets/demo/review-stale.txt), [final review](../../../docs/assets/demo/review-after.txt), and di [run details](../../../docs/assets/demo/results.json). Full-file translation fit change other wording, as di captured diff show. Di two text artifacts still get di disclaimer wey dem generate.

Human review still matter: di captured update use `[사용 가이드](guide.md)을`; di Korean particle suppose be `[사용 가이드](guide.md)를`. Di text artifacts keep dis output as e be instead of showing edited translation like say na model output. Di structural review pass even with dis wording issue.

## 1. Prepare one small folder

Use Python 3.11–3.14 and di [virtual environment setup](configuration.md#local-runtime-setup). Di version pin wey dey below go reproduce di recorded 0.21.0 example; e no be di version we recommend for new project. For new setup, follow di configuration guide. [Agent workflows](agents.md) need 0.22.0 or newer.

To reproduce dis example, install di version dem record:

```bash
python -m pip install co-op-translator==0.21.0
mkdir translation-demo
cd translation-demo
git init
```

Download [README.txt](../../../docs/assets/demo/README.txt) and [guide.txt](../../../docs/assets/demo/guide.txt) go inside dis folder, and save dem as `README.md` and `guide.md`. Dem na small fictional project documents; you no need install any application.

Di README get one code block and link wey go to `guide.md`. Na dis be di last sentence:

```text
Notes are saved locally.
```

Keep only dis two source documents inside dis folder. All di commands wey follow go run inside `translation-demo` and dem dey work for Bash and PowerShell.

## 2. Preview without credentials

```bash
translate -l "ko" -md --dry-run
```

Di preview go estimate di translation work without calling any model or writing translations. Token estimates no be billing quote. Di first run suppose identify both Markdown files as new work.

## 3. Choose provider and translate

Set up one provider using di [configuration guide](configuration.md): Azure OpenAI, OpenAI, or Anthropic. You no need Azure account to translate text with OpenAI or Anthropic. You no need image services for dis example.

If you dey use local `.env` file, add `.env` to di `.gitignore`for dis folder. Translation calls use your provider account and fit bring charges.

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Open `translations/ko/README.md` and `translations/ko/guide.md`. Check di Korean wording, di code block, and di link from di translated README go di translated guide. Di output wording dey vary depending on di model.

`co-op-review` dey check freshness, structure, and local links. If e pass, e no mean say linguistic accuracy don get certify. Fix any reported errors before you continue.

Record di successful baseline with Git (configure your Git identity first if you need am):

```bash
git add README.md guide.md translations
git commit -m "Record initial Korean translation"
```

## 4. Change di source

Inside `README.md`, replace `Notes are saved locally.` with:

```text
Notes are saved locally as Markdown files.
```

Leave `guide.md` as e be. Then run:

```bash
co-op-review -l "ko"
translate -l "ko" -md --dry-run
```

Di review suppose report say di README translation don stale and exit unsuccessfully. Na dis be di expected state for di middle of di process. Di preview suppose identify work for di README wey change.

## 5. Update and check di diff

```bash
translate -l "ko" -md
git diff -- README.md translations/ko/README.md
git diff -- translations/ko/guide.md
co-op-review -l "ko"
```

Check di real diff: di default CLI go translate di changed file again, so di model fit also revise other wording inside dat file. Di guide wey no change suppose get no diff. Di review no suppose report say di README don stale again; investigate any other findings instead of ignoring dem.

To preserve human Markdown edits block by block, you need optional translation state provider inside di [Python API](api.md). Di CLI commands no enable am.

## 6. Run am again without changes

Commit di updated source and translation:

```bash
git add README.md translations
git commit -m "Update Korean translation after source edit"
translate -l "ko" -md
git diff --exit-code -- translations
```

When translations dey current and configuration no change, di translator go skip di files. Di last Git command suppose show no diff and exit successfully.

## Wetin to do next

- [Translate only README and open pull request](github-actions.md#your-first-readme-translation-pr).
- [Choose CLI, Python API, or MCP](workflows.md).
- [Report translation problem without coding](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml).