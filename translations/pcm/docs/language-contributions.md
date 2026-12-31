# Wetin You Fit Do to Improve Language

Wetin you sabi about language fit help improve Co-op Translator. Start with one example, one correction wey you suggest, and explanation through the [form for feedback on translation](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml). You no need write code or pay for model run.

## From report to improvement wey everybody fit use

1. One contributor go provide source excerpt, im translation, and context.
2. One language reviewer go check the meaning, how natural e sound, and whether the suggestion depend on one particular locale or course.
3. One maintainer go decide whether the fix suppose dey for the source course, shared language instruction, terminology configuration, or translation code.
4. For shared rule, one maintainer go compare outputs before and after the change on the example wey dem report and other examples wey no relate. Contributors fit review these outputs without running the tool demself.
5. The PR wey come out go link the report and give credit to the people wey provide examples and review. Deployment or regeneration for repositories wey use am na separate step.

Report no go automatically change prompts or regenerate course translations. Corrections wey concern one course suppose remain connected to the course repository. No assume say manual edit go survive later retranslation; confirm how e dey work for that workflow.

## Example wey don dey: Japanese Markdown links

The [Japanese instruction file](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/templates/language/ja.md) tell the model make e translate link text but preserve Markdown syntax and the link destination. For example, link wey dem write as `[text](../../../docs/URL)` no suppose turn to `「text」（URL）`.

This na focused example of language rule wey illustration of correct and incorrect output support. E no prove say prompt instructions alone dey guarantee correct Markdown.

The [Markdown prompt builder](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/utils/markdown/prompts.py) loads `templates/language/<language_code>.md` am using language code wey dem turn to lowercase and trim. If file no dey, e go use the common instructions. This na how the Markdown prompt path dey work; no assume say every image or other translation path dey use the same instructions.

The [prompt tests](https://github.com/Azure/co-op-translator/blob/main/tests/co_op_translator/utils/markdown/test_prompts.py) check say the Japanese instructions dey inside. This verify how dem assemble the prompt, no be translation quality.

## Wetin suppose dey inside language rule?

Suggest correction wey get narrow scope and people fit repeat, with source example, expected behavior, and counterexample wey show when the rule no suppose apply. Preserve meaning, placeholders, code, URLs, and document structure. No turn one person style preference or terminology from one course into rule for everybody.

The current [glossary implementation](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/glossary.py) dey protect terms make dem no translate am. E no be terminology dictionary wey show source term and target term. Discuss how new terminology behavior go work before you promise am to contributors.

## Community example: report about Japanese product name

For [report #527](https://github.com/Azure/co-op-translator/issues/527), @hyoshioka0128 identify one Japanese translation wey change the product name `Co-op Translator` go `Co-op 翻訳`. The report include link to the document wey get the problem and screenshot, so e easy to find the problem.

The contributor still link one [related course PR](https://github.com/microsoft/AZD-for-beginners/pull/109). For the issue discussion, the maintainer acknowledge the report and suggest say dem investigate why the name change, including terminology protection, glossary behavior, and the translation path.

This show how small report fit support investigation wey pass one wording correction. E no be confirmed result from before/reach after or proof say the Japanese Markdown-link instructions above fix this product-name issue.

You fit contribute the same way: share the original text, current translation, correction wey you suggest, and why e matter. Add document link or screenshot if e go help. You no need diagnose the cause or write prompt before you report am.

## How to check am before adopting rule

Use the same source samples, translator revision, provider/model, and generation settings for baseline and candidate runs, and change only the proposed instruction. Record the actual prompt change and outputs; repeat examples when necessary to separate consistent effect from output variability. Include the failure wey dem report, different contexts, and examples wey already translate well.

| Sample | Source/context | Baseline output | Candidate output | Reviewer assessment |
| --- | --- | --- | --- | --- |
| Failure wey dem report | To collect | No run am | No run am | Pending |
| Counterexample | To collect | No run am | No run am | Pending |
| Example wey no change | To collect | No run am | No run am | Pending |

Check structural invariants separately from language judgments. Successful prompt-loading test no be quality evaluation, and one exact expected sentence no be the only correct translation. If context, model runs, or language review no dey, leave the proposal pending instead of claiming say dem don fix the issue.