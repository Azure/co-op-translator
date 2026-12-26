# Microsoft Repositories for Beginners

Dis page na for people wey dey maintain Microsoft "For Beginners" repositories wey dey use the shared "Other Courses" README section.

Most Co-op Translator users no need dis page.

## Make the Other Courses Section Sync Automatically

Put these markers around the "Other Courses" section for your README:

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

Every time Co-op Translator run through CLI or GitHub Actions, e go replace the content wey dey between the markers with the packaged template.

## Update the Shared Template

The template source dey here:

```text
src/co_op_translator/templates/other_courses.md
```

To update the shared content:

1. Edit the template.
2. Open a pull request to Co-op Translator.
3. After dem release the change, run Co-op Translator for the target repository.

## Notice About Sparse Checkout

Big course repositories fit cost plenty to clone when dem include many translated outputs. You fit add dis notice to the generated language sections:

```markdown
> **Prefer to Clone Locally?**
>
> This repository includes many language translations, which can significantly increase download size. To clone without translations, use sparse checkout:
>
> ```bash
> git clone --filter=blob:none --sparse https://github.com/org/repo.git
> cd repo
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
```