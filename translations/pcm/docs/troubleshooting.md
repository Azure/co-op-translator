# How to Fix Problems

Use dis page when translation run work when e no suppose, e fail during configuration, or e produce output wey need person check.

## Start Here

1. First run one focused command, like `translate -l "ko" -md`.
2. Add `-d` for debug logs for console.
3. Add `-s` to save debug logs inside `<root-dir>/logs/`.
4. Run `co-op-review` after translation to check say e dey up-to-date, e get correct structure, and local links dey work.

```bash
translate -l "ko" -md -d -s
co-op-review -l "ko"
```

## Configuration Errors

### No Language Model Provider

Error:

```text
No language model configuration found.
```

Fix:

- Set up Azure OpenAI, OpenAI, or Anthropic.
- Check say the variables dey for the environment wey the command dey run inside.
- For local use, put dem inside `.env` for the project root.

See [Configuration](configuration.md).

### Warning About Image Analysis Retirement

The warning mean say image translation dey use Azure Vision Image Analysis 4.0. Microsoft go retire am on September 25, 2028. You fit continue to make existing calls until dem retire am. [Choose another provider](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) for your local environment and CI workflows.

### Image Provider Credentials Missing

- For Document Intelligence Read, set `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`, `AZURE_AI_SERVICE_API_KEY` and `AZURE_AI_SERVICE_ENDPOINT`.
- For the default GPT-6.1 Terra provider, check the Azure OpenAI credentials and deployment. If deployment no dey, check `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` on the resource wey you configure.
- To translate text only, use `-md`, `-nb` or both.

### Key or Endpoint No Correct

Signs fit include `401`, permission errors wey hide details, or errors when e try access endpoint.

Fix:

- Make sure say the key belong to the same Azure resource as the endpoint.
- Make sure say the resource support the image provider wey you choose when you dey use `-img`.
- Make sure say Azure OpenAI deployment name and API version match your deployment.
- Run am with debug logs: `translate -l "ko" -md -d -s`.

## No File Get Translation

Common reasons:

- The flags wey you choose no match your files.
- Translated files already dey there.
- Source files dey inside folders wey the command exclude.
- The command dey run from the wrong project root.

Checks:

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -nb --dry-run
translate -l "ko" -img --dry-run
```

Use `--root-dir` when you run the command outside the project root.

## Link No Behave as Expected

How links dey change depend on the content types wey you choose:

- `-nb` included: notebook links fit point to translated notebooks.
- `-nb` excluded: notebook links fit still point to source notebooks.
- `-img` included: image links fit point to translated images.
- `-img` excluded: image links fit still point to source images.

Run full content translation if all internal links suppose prefer translated outputs:

```bash
translate -l "ko" -md -nb -img
```

Run link review after translation:

```bash
co-op-review -l "ko"
```

## Markdown No Render Well

If translated Markdown no render well:

- Check say frontmatter start and end with `---`.
- Check say the number of code fences match for source and translated files.
- Run `co-op-review` to catch common structure problems.
- Translate the particular file again if the output don spoil.

```bash
co-op-review -l "ko" --format github
```

## GitHub Action Run but E No Create Pull Request

If `peter-evans/create-pull-request` report say the branch no dey ahead of base, the workflow no find any files to commit.

Possible reasons:

- The translation run no produce any changes.
- `.gitignore` no include `translations/`, `translated_images/`, or translated notebooks.
- `add-paths` no match the output folders wey the command generate.
- The translation step stop early.

Fixes:

1. Check say generated files dey inside `translations/` or `translated_images/`.
2. Check say `.gitignore` no ignore generated outputs.
3. Use matching `add-paths`:

   ```yaml
   with:
     add-paths: |
       translations/
       translated_images/
   ```

4. Temporarily add debug flags to the translate command:

   ```bash
   translate -l "ko" -md -d -s
   ```

5. Check say workflow permissions include:

   ```yaml
   permissions:
     contents: write
     pull-requests: write
   ```

## Translation Quality

Machine translations fit need person to review dem. Use `evaluate` only if you want experimental quality scoring and workflows to fix low-confidence translations.

!!! warning "Experimental"
    `evaluate` fit use checks wey follow rules and checks wey use LLM, and the scoring model and metadata behavior fit change. No put am for required CI gates unless your workflow ready for changes.

For CI checks wey always give the same result, use `co-op-review` instead.