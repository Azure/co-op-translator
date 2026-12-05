import pytest
from unittest.mock import AsyncMock, patch
import re
from pathlib import Path

from co_op_translator.core.llm.markdown_translator import (
    MarkdownTranslator,
    TranslationContentFilterError,
    TranslationIncompleteError,
    TranslationScriptQualityError,
)
from co_op_translator.utils.common.lang_utils import get_supported_language_codes
from co_op_translator.utils.markdown import replace_code_blocks, restore_code_blocks
from co_op_translator.utils.markdown.constants import SPLIT_DELIMITER

# A sample markdown with a code block and a link for testing.
TEST_MD_CONTENT = """
# Sample Markdown

```python
print("Hello, world!")
```"""


TEST_MD_WITH_COMMENTS = """
# Sample Markdown

```python
# First comment
print("Hello, world!")
# Second comment
```"""


TEST_MD_WITH_MERMAID = """
# Sample Markdown

```mermaid
graph TD;
    A[Start] --> B{Decision};
    B -->|Yes| C[Do it];
    B -->|No| D[Stop];
```
"""


TEST_MD_WITH_MERMAID_AND_PARAGRAPH = """
# Sample Markdown

```mermaid
graph TD
    ServerA --> KnowledgeA
    subgraph Server A
        KnowledgeA[Knowledge]
    end
```
Universal connector text.
"""


TEST_MD_WITH_DETAILS = """
# Sample Details

<details>
  <summary>TypeScript</summary>

  ```sh
  npm install @modelcontextprotocol/sdk zod
  npm install -D @types/node typescript
  ```
</details>
"""


TEST_MD_WITH_INTERNAL_LINK_IN_CODE = """
# Sample

- [Section One](#section-one)

## Section One

```md
[Example](#section-one)
```
"""


class ConcreteMarkdownTranslator(MarkdownTranslator):
    """A concrete implementation of MarkdownTranslator for testing."""

    async def _run_prompt(self, prompt, index, total):
        # This implementation should be replaced by the mock in tests
        return f"[Default Translation] {prompt}"


@pytest.fixture
def real_markdown_translator(tmp_path):
    """Creates a concrete instance of MarkdownTranslator for testing."""
    return ConcreteMarkdownTranslator(root_dir=tmp_path)


def _translate_marked_prompt_body(prompt: str, replacements: dict[str, str]) -> str:
    """Return the marked user body with requested text replacements applied."""
    _, body = prompt.split(SPLIT_DELIMITER, 1)
    for source, target in replacements.items():
        body = body.replace(source, target)
    return body


def _translate_numbered_prompt_slots(
    prompt: str,
    prefix: str,
    transform,
) -> str:
    _, user_part = prompt.split(SPLIT_DELIMITER, 1)
    marker_pattern = re.compile(rf"\b{re.escape(prefix)}_(\d+):\s*")
    matches = list(marker_pattern.finditer(user_part))
    out_lines = []
    for match_index, match in enumerate(matches):
        slot_number = match.group(1)
        text_start = match.end()
        text_end = (
            matches[match_index + 1].start()
            if match_index + 1 < len(matches)
            else len(user_part)
        )
        text = user_part[text_start:text_end].strip()
        out_lines.append(f"{prefix}_{slot_number}: {transform(text)}")
    return "\n".join(out_lines)


@pytest.mark.asyncio
async def test_generate_disclaimer_uses_packaged_language_template(
    real_markdown_translator,
):
    """Supported languages should use packaged templates without an LLM call."""

    with patch.object(
        real_markdown_translator, "_run_prompt", new_callable=AsyncMock
    ) as mock_run_prompt:
        result = await real_markdown_translator.generate_disclaimer("ja")

    assert "**免責事項**" in result
    assert "[Co-op Translator](https://github.com/Azure/co-op-translator)" in result
    mock_run_prompt.assert_not_called()


def test_disclaimer_templates_cover_supported_languages(real_markdown_translator):
    """Every supported language should have a canonical disclaimer template."""

    templates = real_markdown_translator._load_disclaimer_templates()
    co_op_link = "[Co-op Translator](https://github.com/Azure/co-op-translator)"

    assert set(get_supported_language_codes()).issubset(set(templates))
    assert all(co_op_link in templates[code] for code in get_supported_language_codes())


def test_finish_reason_stop_or_missing_is_allowed(real_markdown_translator):
    real_markdown_translator._raise_for_finish_reason("stop", 1, 1)
    real_markdown_translator._raise_for_finish_reason(None, 1, 1)


def test_finish_reason_length_is_incomplete(real_markdown_translator):
    with pytest.raises(TranslationIncompleteError):
        real_markdown_translator._raise_for_finish_reason("length", 1, 1)


def test_finish_reason_content_filter_is_separate_error(real_markdown_translator):
    with pytest.raises(TranslationContentFilterError):
        real_markdown_translator._raise_for_finish_reason("content_filter", 1, 1)


def test_finish_reason_enum_values_are_normalized(real_markdown_translator):
    class FinishReason:
        value = "stop"

    real_markdown_translator._raise_for_finish_reason(FinishReason(), 1, 1)


@pytest.mark.asyncio
async def test_generate_disclaimer_fallback_includes_markdown_safety_rules(
    real_markdown_translator,
):
    """Fallback disclaimer prompt should preserve markdown-structure rules."""

    captured_prompts = []

    async def fake_prompt(prompt, index, total):
        captured_prompts.append(prompt)
        return "Translated disclaimer"

    with (
        patch.object(
            real_markdown_translator,
            "_read_disclaimer_template_for_language",
            return_value="",
        ),
        patch.object(
            real_markdown_translator, "_run_prompt", new_callable=AsyncMock
        ) as mock_run_prompt,
    ):
        mock_run_prompt.side_effect = fake_prompt

        result = await real_markdown_translator.generate_disclaimer("ja")

    assert result == "Translated disclaimer"
    assert len(captured_prompts) == 1
    assert (
        "Preserve Markdown syntax and tokens exactly as written" in captured_prompts[0]
    )
    assert "keep Markdown link structure [text](URL)" in captured_prompts[0]
    assert "Japanese mode: preserve Markdown tokens strictly." in captured_prompts[0]
    assert "NEVER rewrite links as plain text" in captured_prompts[0]


@pytest.mark.asyncio
async def test_translate_markdown_partial_mock(real_markdown_translator, tmp_path):
    """Test the translation logic using the real code for:
    - replace_code_blocks
    - restore_code_blocks
    but mock _run_prompt to avoid calling a real external translator.

    This ensures we verify the actual internal workflow,
    while controlling the translation 'results' in _run_prompt.
    """
    # Create test file
    test_file = tmp_path / "example.md"
    test_file.write_text(TEST_MD_CONTENT)

    async def fake_prompt(prompt, index, total):
        # Return a translation that preserves markdown structure and placeholders
        # This simulates what a real translator would do with the prompt template
        if "Each line is in the form 'COMMENT_n: <text>'." in prompt:
            # Comment-only translation request for code blocks
            _, user_part = prompt.split(SPLIT_DELIMITER, 1)
            lines = [ln.strip() for ln in user_part.splitlines() if ln.strip()]
            out_lines = []
            for line in lines:
                m = re.match(r"^(COMMENT_\d+):\s*(.*)$", line)
                if not m:
                    continue
                prefix, text = m.groups()
                out_lines.append(f"{prefix}: [es]{text}[/es]")
            return "\n".join(out_lines)
        if "Sample Markdown" in prompt:
            return _translate_marked_prompt_body(
                prompt, {"# Sample Markdown": "# Ejemplo de Markdown"}
            )
        if "Disclaimer" in prompt.lower():
            return "Aviso Legal: Este es un documento traducido."
        return prompt  # Return the original prompt for any other content

    # Apply the mock directly to the instance
    with patch.object(
        real_markdown_translator, "_run_prompt", new_callable=AsyncMock
    ) as mock_run_prompt:
        mock_run_prompt.side_effect = fake_prompt

        # Execute the markdown translation
        result = await real_markdown_translator.translate_markdown(
            document=TEST_MD_CONTENT, language_code="es", source_path=test_file
        )

        # Verify that the code block content is still present in the final output
        assert (
            'print("Hello, world!")' in result
        ), "Expected the code block to remain after the placeholder/restore cycle."

        # Verify that our translation appears (in Spanish)
        assert (
            "Ejemplo de Markdown" in result
        ), "The mocked _run_prompt response should appear in the final output."

        # Verify that _run_prompt was called at least once
        assert (
            mock_run_prompt.call_count > 0
        ), "Expected at least one call to _run_prompt for the translation process."


@pytest.mark.asyncio
async def test_translate_markdown_skips_project_path_rewrite(
    real_markdown_translator,
):
    """Content-only translation should keep links as translated by the model."""

    document = "# Sample\n\n![Hero](images/hero.png)\n"

    async def fake_prompt(prompt, index, total):
        if "Disclaimer" in prompt.lower():
            return "Aviso Legal: Este es un documento traducido."
        if "# Sample" in prompt:
            _, body = prompt.split(SPLIT_DELIMITER, 1)
            return body.replace("# Sample", "# Ejemplo")
        return prompt

    with patch.object(
        real_markdown_translator, "_run_prompt", new_callable=AsyncMock
    ) as mock_run_prompt:
        mock_run_prompt.side_effect = fake_prompt

        result = await real_markdown_translator.translate_markdown(
            document,
            "es",
        )

    assert "# Ejemplo" in result
    assert "![Hero](images/hero.png)" in result
    assert "translated_images" not in result


@pytest.mark.asyncio
async def test_translate_markdown_restores_original_link_destinations(
    real_markdown_translator,
):
    document = (
        "# Links\n\n[Lesson](https://example.com/course?WT.mc_id=tracking-value)\n"
    )

    async def fake_prompt(prompt, index, total):
        _, body = prompt.split(SPLIT_DELIMITER, 1)
        assert "https://example.com/course" not in body
        return (
            body.replace("# Links", "# リンク")
            .replace("[Lesson]", "[レッスン]")
            .replace("WT.mc_id", "WT_mc_id")
        )

    with patch.object(
        real_markdown_translator, "_run_prompt", new_callable=AsyncMock
    ) as mock_run_prompt:
        mock_run_prompt.side_effect = fake_prompt
        result = await real_markdown_translator.translate_markdown(document, "ja")

    assert "# リンク" in result
    assert "[レッスン]" in result
    assert "https://example.com/course?WT.mc_id=tracking-value" in result
    assert "WT_mc_id" not in result
    assert "@@LINK_DESTINATION_" not in result


@pytest.mark.asyncio
async def test_translate_markdown_protects_frontmatter_link_destinations(
    real_markdown_translator,
):
    document = (
        "---\n"
        "title: Guide\n"
        'description: "Read [Docs](https://example.com/?WT.mc_id=frontmatter)"\n'
        "---\n"
        "# Hello\n"
    )

    async def fake_prompt(prompt, index, total):
        _, body = prompt.split(SPLIT_DELIMITER, 1)
        assert "https://example.com" not in body
        return (
            body.replace("Guide", "ガイド")
            .replace("Read", "読む")
            .replace("Hello", "こんにちは")
            .replace("WT.mc_id", "WT_mc_id")
        )

    with patch.object(
        real_markdown_translator, "_run_prompt", new_callable=AsyncMock
    ) as mock_run_prompt:
        mock_run_prompt.side_effect = fake_prompt
        result = await real_markdown_translator.translate_markdown(document, "ja")

    assert "https://example.com/?WT.mc_id=frontmatter" in result
    assert "WT_mc_id" not in result
    assert "@@LINK_DESTINATION_" not in result


@pytest.mark.asyncio
async def test_translate_markdown_preserves_code_comments(
    real_markdown_translator, tmp_path
):
    """Ensure fenced code, including comments, is preserved byte-for-byte."""
    # Create test file
    test_file = tmp_path / "example_comments.md"
    test_file.write_text(TEST_MD_WITH_COMMENTS)

    async def fake_prompt(prompt, index, total):
        if "Sample Markdown" in prompt:
            return _translate_marked_prompt_body(
                prompt, {"# Sample Markdown": "# Ejemplo de Markdown"}
            )
        if "Disclaimer" in prompt.lower():
            return "Aviso Legal: Este es un documento traducido."
        return prompt

    with patch.object(
        real_markdown_translator, "_run_prompt", new_callable=AsyncMock
    ) as mock_run_prompt:
        mock_run_prompt.side_effect = fake_prompt

        result = await real_markdown_translator.translate_markdown(
            document=TEST_MD_WITH_COMMENTS,
            language_code="es",
            source_path=test_file,
        )

    # Code line must remain intact
    assert 'print("Hello, world!")' in result

    assert "# First comment" in result
    assert "# Second comment" in result


@pytest.mark.asyncio
async def test_translate_markdown_preserves_mermaid_block(
    real_markdown_translator, tmp_path
):
    """Ensure Mermaid fenced code blocks are preserved byte-for-byte."""
    test_file = tmp_path / "example_mermaid.md"
    test_file.write_text(TEST_MD_WITH_MERMAID)

    async def fake_prompt(prompt, index, total):
        if "Sample Markdown" in prompt:
            return _translate_marked_prompt_body(
                prompt, {"# Sample Markdown": "# Ejemplo de Markdown"}
            )
        if "Disclaimer" in prompt.lower():
            return "Aviso Legal: Este es un documento traducido."
        return prompt

    with patch.object(
        real_markdown_translator, "_run_prompt", new_callable=AsyncMock
    ) as mock_run_prompt:
        mock_run_prompt.side_effect = fake_prompt

        result = await real_markdown_translator.translate_markdown(
            document=TEST_MD_WITH_MERMAID,
            language_code="es",
            source_path=test_file,
        )

    # Mermaid syntax must still be present
    assert "graph TD;" in result

    assert "A[Start] --> B{Decision};" in result
    assert "B -->|Yes| C[Do it];" in result
    assert "B -->|No| D[Stop];" in result


@pytest.mark.asyncio
async def test_translate_markdown_keeps_mermaid_closing_fence_separate_from_text(
    real_markdown_translator, tmp_path
):
    """Mermaid fence boundaries must survive translation before paragraph text."""
    test_file = tmp_path / "example_mermaid_paragraph.md"
    test_file.write_text(TEST_MD_WITH_MERMAID_AND_PARAGRAPH)

    async def fake_prompt(prompt, index, total):
        if "MERMAID_SLOT_n" in prompt:
            return _translate_numbered_prompt_slots(
                prompt, "MERMAID_SLOT", lambda text: text.replace("Knowledge", "知識")
            )
        if "Sample Markdown" in prompt:
            return _translate_marked_prompt_body(
                prompt,
                {
                    "# Sample Markdown": "# サンプル Markdown",
                    "Universal connector text.": "ユニバーサルコネクターにより",
                },
            )
        if "Disclaimer" in prompt.lower():
            return "Aviso Legal: Este es un documento traducido."
        return prompt

    with patch.object(
        real_markdown_translator, "_run_prompt", new_callable=AsyncMock
    ) as mock_run_prompt:
        mock_run_prompt.side_effect = fake_prompt

        result = await real_markdown_translator.translate_markdown(
            document=TEST_MD_WITH_MERMAID_AND_PARAGRAPH,
            language_code="ja",
            source_path=test_file,
        )

    assert "end\n```\nユニバーサルコネクターにより" in result
    assert "end```" not in result
    assert "```ユニバーサル" not in result


@pytest.mark.asyncio
async def test_translate_markdown_preserves_details_blocks(
    real_markdown_translator, tmp_path
):
    """Ensure that HTML <details>/<summary> blocks are preserved and
    their visible text can be translated while code blocks inside are
    still handled via placeholders.
    """
    test_file = tmp_path / "example_details.md"
    test_file.write_text(TEST_MD_WITH_DETAILS)

    async def fake_prompt(prompt, index, total):
        # Preserve disclaimers logic from other tests
        if "Disclaimer" in prompt.lower():
            return "Aviso Legal: Este es un documento traducido."

        # Main markdown translation: echo back content, but simulate
        # translation of the heading and summary text while preserving
        # HTML structure and any code block placeholders.
        if "Sample Details" in prompt or "<details>" in prompt:
            _, body = prompt.split(SPLIT_DELIMITER, 1)
            body = body.replace("# Sample Details", "# Ejemplo de Detalles")
            body = body.replace(
                "<summary>TypeScript</summary>",
                "<summary>TypeScript (ES)</summary>",
            )
            return body

        return prompt

    with patch.object(
        real_markdown_translator, "_run_prompt", new_callable=AsyncMock
    ) as mock_run_prompt:
        mock_run_prompt.side_effect = fake_prompt

        result = await real_markdown_translator.translate_markdown(
            document=TEST_MD_WITH_DETAILS,
            language_code="es",
            source_path=test_file,
        )

    # <details>/<summary> HTML structure should be preserved
    assert "<details>" in result
    assert "</details>" in result
    assert "<summary>TypeScript (ES)</summary>" in result

    # The shell code block content should still be present after
    # placeholder replacement and restoration.
    assert "npm install @modelcontextprotocol/sdk zod" in result


@pytest.mark.asyncio
async def test_translate_markdown_keeps_internal_links_inside_code_blocks_unchanged(
    real_markdown_translator, tmp_path
):
    """Internal-link normalization must not mutate markdown shown inside code blocks."""
    test_file = tmp_path / "example_internal_links_in_code.md"
    test_file.write_text(TEST_MD_WITH_INTERNAL_LINK_IN_CODE)

    async def fake_prompt(prompt, index, total):
        if "Disclaimer" in prompt.lower():
            return "Aviso Legal: Este es un documento traducido."

        if "# Sample" in prompt:
            return _translate_marked_prompt_body(
                prompt,
                {
                    "# Sample": "# 샘플",
                    "- [Section One](@@LINK_DESTINATION_0@@)": (
                        "- [섹션 1](@@LINK_DESTINATION_0@@)"
                    ),
                    "## Section One": "## 섹션 1",
                },
            )

        return prompt

    with patch.object(
        real_markdown_translator, "_run_prompt", new_callable=AsyncMock
    ) as mock_run_prompt:
        mock_run_prompt.side_effect = fake_prompt

        result = await real_markdown_translator.translate_markdown(
            document=TEST_MD_WITH_INTERNAL_LINK_IN_CODE,
            language_code="ko",
            source_path=test_file,
        )

    assert "- [섹션 1](#section-one)" in result
    assert "```md\n[Example](#section-one)\n```" in result


@pytest.mark.asyncio
async def test_translate_markdown_rebuilds_lines_from_collapsed_anchor_output(
    real_markdown_translator,
):
    """Line anchors allow recovery when a provider merges markdown lines."""

    document = "# Title\n\nFirst paragraph.  \nSecond paragraph.\n"

    async def fake_prompt(prompt, index, total):
        if "# Title" in prompt:
            body = _translate_marked_prompt_body(
                prompt,
                {
                    "# Title": "# Titulo",
                    "First paragraph.": "Primer parrafo.",
                    "Second paragraph.": "Segundo parrafo.",
                },
            )
            return " ".join(body.splitlines())
        return prompt

    with patch.object(
        real_markdown_translator, "_run_prompt", new_callable=AsyncMock
    ) as mock_run_prompt:
        mock_run_prompt.side_effect = fake_prompt

        result = await real_markdown_translator.translate_markdown(document, "es")

    assert result == "# Titulo\n\nPrimer parrafo.  \nSegundo parrafo.\n"
    assert "@@COOP_CHUNK_START" not in result
    assert "@@LINE_" not in result


@pytest.mark.asyncio
async def test_translate_markdown_preserves_table_across_chunk_boundary(
    real_markdown_translator,
    monkeypatch,
):
    """Joining translated chunks must not add a blank line inside a table."""

    document = (
        "| # | Lesson |\n"
        "| --- | --- |\n"
        "| 03 | Responsible AI |\n"
        "| 04 | Prompt engineering |\n"
    )
    chunks = [
        "| # | Lesson |\n| --- | --- |\n| 03 | Responsible AI |\n",
        "| 04 | Prompt engineering |\n",
    ]
    assert "".join(chunks) == document

    monkeypatch.setattr(
        "co_op_translator.core.llm.markdown_translator.process_markdown",
        lambda content, max_tokens=2600, encoding="o200k_base": chunks,
    )

    async def echo_prompt_body(prompt, index, total):
        _, body = prompt.split(SPLIT_DELIMITER, 1)
        return body

    with patch.object(
        real_markdown_translator, "_run_prompt", new_callable=AsyncMock
    ) as mock_run_prompt:
        mock_run_prompt.side_effect = echo_prompt_body
        result = await real_markdown_translator.translate_markdown(document, "ja")

    assert result == document
    assert "Responsible AI |\n\n| 04" not in result


@pytest.mark.asyncio
async def test_translate_markdown_missing_chunk_end_marker_is_incomplete(
    real_markdown_translator,
):
    """Missing envelope markers should be treated as incomplete responses."""

    calls = 0

    async def fake_prompt(prompt, index, total):
        nonlocal calls
        calls += 1
        _, body = prompt.split(SPLIT_DELIMITER, 1)
        return re.sub(r"@@COOP_CHUNK_END:[^@]+@@", "", body)

    with patch.object(
        real_markdown_translator, "_run_prompt", new_callable=AsyncMock
    ) as mock_run_prompt:
        mock_run_prompt.side_effect = fake_prompt

        with pytest.raises(TranslationIncompleteError):
            await real_markdown_translator.translate_markdown("# Title\n", "es")

    assert calls == 2


@pytest.mark.asyncio
async def test_translate_markdown_retries_incomplete_chunk_once(
    real_markdown_translator,
    tmp_path,
):
    test_file = tmp_path / "retry_once.md"
    test_file.write_text("# Retry me\n\nStable text.\n")
    calls = 0

    async def fake_prompt(prompt, index, total):
        nonlocal calls
        if "# Retry me" in prompt:
            calls += 1
            if calls == 1:
                raise TranslationIncompleteError("length")
            return _translate_marked_prompt_body(
                prompt,
                {"# Retry me": "# Reintentar", "Stable text.": "Texto estable."},
            )
        return prompt

    with patch.object(
        real_markdown_translator, "_run_prompt", new_callable=AsyncMock
    ) as mock_run_prompt:
        mock_run_prompt.side_effect = fake_prompt

        result = await real_markdown_translator.translate_markdown(
            "# Retry me\n\nStable text.\n",
            "es",
            source_path=test_file,
        )

    assert "# Reintentar" in result
    assert "Texto estable." in result
    assert calls == 2


@pytest.mark.asyncio
async def test_translate_markdown_splits_incomplete_chunk_after_retry(
    real_markdown_translator,
    monkeypatch,
    tmp_path,
):
    test_file = tmp_path / "split_retry.md"
    document = "# Needs split\n\nFirst part.\n\nSecond part.\n"
    test_file.write_text(document)
    split_max_tokens = []
    original_failures = 0

    def fake_process_markdown(content, max_tokens=2600, encoding="o200k_base"):
        split_max_tokens.append(max_tokens)
        if max_tokens == 2600:
            return [content]
        chunks = ["# Needs split\n\nFirst part.\n\n", "Second part.\n"]
        assert "".join(chunks) == content
        return chunks

    monkeypatch.setattr(
        "co_op_translator.core.llm.markdown_translator.process_markdown",
        fake_process_markdown,
    )

    async def fake_prompt(prompt, index, total):
        nonlocal original_failures
        if "First part." in prompt and "Second part." in prompt:
            original_failures += 1
            raise TranslationIncompleteError("length")
        if "First part." in prompt:
            return _translate_marked_prompt_body(
                prompt,
                {"# Needs split": "# Dividido", "First part.": "Primera parte."},
            )
        if "Second part." in prompt:
            return _translate_marked_prompt_body(
                prompt, {"Second part.": "Segunda parte."}
            )
        return prompt

    with patch.object(
        real_markdown_translator, "_run_prompt", new_callable=AsyncMock
    ) as mock_run_prompt:
        mock_run_prompt.side_effect = fake_prompt

        result = await real_markdown_translator.translate_markdown(
            document,
            "es",
            source_path=test_file,
        )

    assert result == "# Dividido\n\nPrimera parte.\n\nSegunda parte.\n"
    assert original_failures == 2
    assert split_max_tokens == [2600, 1300]


@pytest.mark.asyncio
async def test_translate_markdown_splits_at_first_missing_line(
    real_markdown_translator,
    monkeypatch,
):
    """An indivisible Markdown block should still recover from a truncated response."""

    document = "".join(f"- Source line {index}\n" for index in range(1, 9))
    split_max_tokens = []
    prompt_calls = 0

    def fake_process_markdown(content, max_tokens=2600, encoding="o200k_base"):
        split_max_tokens.append(max_tokens)
        return [content]

    monkeypatch.setattr(
        "co_op_translator.core.llm.markdown_translator.process_markdown",
        fake_process_markdown,
    )

    async def fake_prompt(prompt, index, total):
        nonlocal prompt_calls
        prompt_calls += 1
        _, body = prompt.split(SPLIT_DELIMITER, 1)
        markers = list(re.finditer(r"@@LINE_\d{4}@@", body))
        if len(markers) > 4:
            end_marker = re.search(r"@@COOP_CHUNK_END:[^@]+@@", body)
            assert end_marker is not None
            return body[: markers[4].start()] + body[end_marker.start() :]
        return body

    with patch.object(
        real_markdown_translator, "_run_prompt", new_callable=AsyncMock
    ) as mock_run_prompt:
        mock_run_prompt.side_effect = fake_prompt
        result = await real_markdown_translator.translate_markdown(document, "ta")

    assert result == document
    assert prompt_calls == 3
    assert split_max_tokens == [2600]


@pytest.mark.asyncio
async def test_translate_markdown_recovers_missing_protected_placeholder(
    real_markdown_translator,
    monkeypatch,
):
    document = "".join(
        [
            "- First line\n",
            "- Second line\n",
            "- Third line\n",
            "- Fourth line\n",
            "- Fifth line\n",
            "- Use `protected-value` here\n",
            "- Seventh line\n",
            "- Eighth line\n",
        ]
    )
    prompt_calls = 0

    def fake_process_markdown(content, max_tokens=2600, encoding="o200k_base"):
        return [content]

    monkeypatch.setattr(
        "co_op_translator.core.llm.markdown_translator.process_markdown",
        fake_process_markdown,
    )

    async def fake_prompt(prompt, index, total):
        nonlocal prompt_calls
        prompt_calls += 1
        _, body = prompt.split(SPLIT_DELIMITER, 1)
        if body.count("@@LINE_") > 4 and "@@INLINE_CODE_0@@" in body:
            return body.replace("@@INLINE_CODE_0@@", "")
        return body

    with patch.object(
        real_markdown_translator, "_run_prompt", new_callable=AsyncMock
    ) as mock_run_prompt:
        mock_run_prompt.side_effect = fake_prompt
        result = await real_markdown_translator.translate_markdown(document, "ta")

    assert result == document
    assert prompt_calls == 4


def test_protected_placeholder_error_identifies_source_line(
    real_markdown_translator,
):
    source = "first\nuse @@INLINE_CODE_44@@ here\nthird\n"
    translated = "first\nuse here\nthird\n"

    with pytest.raises(TranslationIncompleteError) as exc_info:
        real_markdown_translator._validate_protected_placeholders(
            source,
            translated,
            Path("CHANGELOG.md"),
            "1",
            source_line_start=55,
        )

    error = exc_info.value
    assert error.protected_placeholder_mismatch is True
    assert error.expected_placeholder_count == 1
    assert error.actual_placeholder_count == 0
    assert error.first_mismatched_placeholder == "@@INLINE_CODE_44@@"
    assert error.first_missing_line == 2
    assert error.first_missing_source_line == 56
    assert real_markdown_translator._incomplete_error_metadata(error) == {
        "reason": "protected_placeholder_mismatch",
        "first_missing_chunk_line": 2,
        "first_missing_source_line": 56,
        "expected_placeholder_count": 1,
        "actual_placeholder_count": 0,
        "first_mismatched_placeholder": "@@INLINE_CODE_44@@",
    }


def test_inline_code_reordering_restores_natural_chinese_order(
    real_markdown_translator,
):
    document = (
        "Use `base64.b64decode(...)` instead of downloading a `url` with "
        "`requests`.\n"
    )
    protected, placeholder_map = replace_code_blocks(document)
    translated = protected.replace(
        "Use @@INLINE_CODE_0@@ instead of downloading a "
        "@@INLINE_CODE_1@@ with @@INLINE_CODE_2@@.",
        "使用 @@INLINE_CODE_0@@，而不是通过 @@INLINE_CODE_2@@ 下载 "
        "@@INLINE_CODE_1@@。",
    )

    real_markdown_translator._validate_protected_placeholders(
        protected,
        translated,
        Path("CHANGELOG.md"),
        "1",
        source_line_start=43,
    )

    assert restore_code_blocks(translated, placeholder_map) == (
        "使用 `base64.b64decode(...)`，而不是通过 `requests` 下载 `url`。\n"
    )


def test_inline_code_reordering_within_line_preserves_exact_token_multiset(
    real_markdown_translator,
):
    source = (
        "use @@INLINE_CODE_24@@ instead of @@INLINE_CODE_25@@ with "
        "@@INLINE_CODE_26@@\n"
    )
    translated = (
        "use @@INLINE_CODE_24@@ with @@INLINE_CODE_26@@ instead of "
        "@@INLINE_CODE_25@@\n"
    )

    real_markdown_translator._validate_protected_placeholders(
        source,
        translated,
        Path("CHANGELOG.md"),
        "1",
        source_line_start=43,
    )


def test_inline_code_can_move_with_translated_text_inside_table_cell(
    real_markdown_translator,
):
    source = (
        "| @@INLINE_CODE_19@@ | Declares @@INLINE_CODE_20@@, maps env vars, "
        "defines the @@INLINE_CODE_21@@ protocol |\n"
    )
    translated = (
        "| @@INLINE_CODE_19@@ | Dichiara @@INLINE_CODE_20@@, mappa le variabili "
        "d'ambiente, definisce il protocollo @@INLINE_CODE_21@@ |\n"
    )

    real_markdown_translator._validate_protected_placeholders(
        source,
        translated,
        Path("02-scaffold-multi-agent.md"),
        "1",
        source_line_start=90,
    )


def test_inline_code_reordering_rejects_missing_table_cell_prose(
    real_markdown_translator,
):
    source = (
        "| @@INLINE_CODE_19@@ | Declares @@INLINE_CODE_20@@ and defines the "
        "@@INLINE_CODE_21@@ protocol |\n"
    )
    translated = "| @@INLINE_CODE_19@@ | @@INLINE_CODE_20@@ @@INLINE_CODE_21@@ |\n"

    with pytest.raises(TranslationIncompleteError):
        real_markdown_translator._validate_protected_placeholders(
            source,
            translated,
            Path("02-scaffold-multi-agent.md"),
            "1",
            source_line_start=90,
        )


def test_inline_code_reordering_rejects_same_count_with_duplicate_token(
    real_markdown_translator,
):
    source = "@@INLINE_CODE_24@@ @@INLINE_CODE_25@@ @@INLINE_CODE_26@@\n"
    translated = "@@INLINE_CODE_24@@ @@INLINE_CODE_24@@ @@INLINE_CODE_26@@\n"

    with pytest.raises(TranslationIncompleteError) as exc_info:
        real_markdown_translator._validate_protected_placeholders(
            source,
            translated,
            Path("CHANGELOG.md"),
            "1",
            source_line_start=43,
        )

    error = exc_info.value
    assert error.expected_placeholder_count == 3
    assert error.actual_placeholder_count == 3
    assert error.first_mismatched_placeholder == "@@INLINE_CODE_25@@"


def test_structural_placeholder_validation_rejects_duplicated_link_destination(
    real_markdown_translator,
):
    source = "[Support](@@LINK_DESTINATION_20@@)\n"
    translated = "[Support](@@LINK_DESTINATION_20@@) @@LINK_DESTINATION_20@@\n"

    with pytest.raises(TranslationIncompleteError) as exc_info:
        real_markdown_translator._validate_protected_placeholders(
            source,
            translated,
            Path("SUPPORT.md"),
            "1",
            source_line_start=6,
        )

    error = exc_info.value
    assert error.protected_placeholder_mismatch is True
    assert error.expected_placeholder_count == 1
    assert error.actual_placeholder_count == 2
    assert error.first_mismatched_placeholder == "@@LINK_DESTINATION_20@@"


@pytest.mark.parametrize(
    ("source", "translated"),
    [
        (
            "| @@INLINE_CODE_1@@ | @@INLINE_CODE_2@@ |\n",
            "| @@INLINE_CODE_2@@ | @@INLINE_CODE_1@@ |\n",
        ),
        (
            "[@@INLINE_CODE_1@@](@@LINK_DESTINATION_1@@) and "
            "[@@INLINE_CODE_2@@](@@LINK_DESTINATION_2@@)\n",
            "[@@INLINE_CODE_2@@](@@LINK_DESTINATION_1@@) and "
            "[@@INLINE_CODE_1@@](@@LINK_DESTINATION_2@@)\n",
        ),
        (
            "**@@INLINE_CODE_1@@** and @@INLINE_CODE_2@@\n",
            "**@@INLINE_CODE_2@@** and @@INLINE_CODE_1@@\n",
        ),
        (
            "_@@INLINE_CODE_1@@_ and @@INLINE_CODE_2@@\n",
            "_@@INLINE_CODE_2@@_ and @@INLINE_CODE_1@@\n",
        ),
        (
            "(@@INLINE_CODE_1@@) and @@INLINE_CODE_2@@\n",
            "(@@INLINE_CODE_2@@) and @@INLINE_CODE_1@@\n",
        ),
        (
            "$@@INLINE_CODE_1@@ + @@INLINE_CODE_2@@$\n",
            "$@@INLINE_CODE_2@@ + @@INLINE_CODE_1@@$\n",
        ),
        (
            "**@@INLINE_CODE_1@@** and @@INLINE_CODE_2@@\n",
            "@@INLINE_CODE_1@@ and **@@INLINE_CODE_2@@**\n",
        ),
    ],
)
def test_inline_code_reordering_rejects_markdown_boundary_crossing(
    real_markdown_translator,
    source,
    translated,
):
    with pytest.raises(TranslationIncompleteError):
        real_markdown_translator._validate_protected_placeholders(
            source,
            translated,
            Path("content.md"),
            "1",
            source_line_start=1,
        )


def test_inline_code_reordering_rejects_cross_line_move_with_same_global_order(
    real_markdown_translator,
):
    source = "first @@INLINE_CODE_1@@\nsecond @@INLINE_CODE_2@@\n"
    translated = "first\nsecond @@INLINE_CODE_1@@ @@INLINE_CODE_2@@\n"

    with pytest.raises(TranslationIncompleteError) as exc_info:
        real_markdown_translator._validate_protected_placeholders(
            source,
            translated,
            Path("content.md"),
            "1",
            source_line_start=1,
        )

    error = exc_info.value
    assert error.first_mismatched_placeholder == "@@INLINE_CODE_1@@"
    assert error.first_missing_line == 1
    assert error.first_missing_source_line == 1


@pytest.mark.parametrize(
    ("source", "translated"),
    [
        (
            "@@CODE_BLOCK_0@@Use @@INLINE_CODE_0@@.\n",
            "Use @@INLINE_CODE_0@@.@@CODE_BLOCK_0@@\n",
        ),
        (
            "[@@INLINE_CODE_0@@](@@LINK_DESTINATION_0@@)\n",
            "[label](@@LINK_DESTINATION_0@@) @@INLINE_CODE_0@@\n",
        ),
        (
            "@@CODE_BLOCK_0@@Use this.\n",
            "Use this.@@CODE_BLOCK_0@@\n",
        ),
    ],
)
def test_inline_code_reordering_rejects_structural_boundary_crossing(
    real_markdown_translator,
    source,
    translated,
):
    with pytest.raises(TranslationIncompleteError):
        real_markdown_translator._validate_protected_placeholders(
            source,
            translated,
            Path("content.md"),
            "1",
            source_line_start=1,
        )


def test_placeholder_validation_ignores_unrelated_lines_without_placeholders(
    real_markdown_translator,
):
    source = "**Translate me**\nUse @@INLINE_CODE_0@@ here.\n"
    translated = "Translate me\nUse @@INLINE_CODE_0@@ here.\n"

    real_markdown_translator._validate_protected_placeholders(
        source,
        translated,
        Path("content.md"),
        "1",
        source_line_start=1,
    )


def test_structural_boundary_failure_reports_the_protected_token(
    real_markdown_translator,
):
    source = "[label](@@LINK_DESTINATION_0@@)\n"
    translated = "label @@LINK_DESTINATION_0@@\n"

    with pytest.raises(TranslationIncompleteError) as exc_info:
        real_markdown_translator._validate_protected_placeholders(
            source,
            translated,
            Path("content.md"),
            "1",
            source_line_start=5,
        )

    error = exc_info.value
    assert error.first_mismatched_placeholder == "@@LINK_DESTINATION_0@@"
    assert error.first_missing_line == 1
    assert error.first_missing_source_line == 5


@pytest.mark.parametrize(
    ("source", "translated"),
    [
        (
            "| [notebook](@@LINK_DESTINATION_3@@) | Walkthrough (80 items) |\n",
            "| [notebook](@@LINK_DESTINATION_3@@) | 逐步操作指南（80 個項目） |\n",
        ),
        (
            "Read the dataset (using @@INLINE_CODE_10@@) and run @@INLINE_CODE_11@@.\n",
            "讀取資料集（使用 @@INLINE_CODE_10@@），然後執行 @@INLINE_CODE_11@@。\n",
        ),
    ],
)
def test_placeholder_validation_accepts_fullwidth_prose_parentheses(
    real_markdown_translator,
    source,
    translated,
):
    real_markdown_translator._validate_protected_placeholders(
        source,
        translated,
        Path("README.md"),
        "1",
        source_line_start=16,
    )


@pytest.mark.parametrize(
    ("source", "translated"),
    [
        (
            "[notebook](@@LINK_DESTINATION_3@@) (80 items)\n",
            "[notebook]（@@LINK_DESTINATION_3@@） （80 個項目）\n",
        ),
        (
            "[notebook](@@LINK_DESTINATION_3@@) (80 items)\n",
            "\\[notebook]（@@LINK_DESTINATION_3@@） （80 個項目）\n",
        ),
        (
            "[notebook](@@LINK_DESTINATION_3@@) (80 items)\n",
            "[notebook] （80 個項目）\n",
        ),
        (
            "(Use @@INLINE_CODE_10@@) and run @@INLINE_CODE_11@@.\n",
            "（使用 @@INLINE_CODE_11@@），然後執行 @@INLINE_CODE_10@@。\n",
        ),
    ],
)
def test_fullwidth_parentheses_do_not_hide_placeholder_structure_errors(
    real_markdown_translator,
    source,
    translated,
):
    with pytest.raises(TranslationIncompleteError):
        real_markdown_translator._validate_protected_placeholders(
            source,
            translated,
            Path("README.md"),
            "1",
            source_line_start=16,
        )


@pytest.mark.parametrize(
    ("source", "translated"),
    [
        (
            "The [model catalog](@@LINK_DESTINATION_6@@) lists models.\n",
            "[Catalogul de modele](@@LINK_DESTINATION_6@@) listează modelele.\n",
        ),
        (
            "Open the studio through [ai.azure.com](@@LINK_DESTINATION_4@@)\n",
            "[ai.azure.com](@@LINK_DESTINATION_4@@)을 통해 스튜디오에 접속하세요.\n",
        ),
        (
            "| @@INLINE_CODE_42@@ installation | [CLI](@@LINK_DESTINATION_16@@) |\n",
            "| Instalarea @@INLINE_CODE_42@@ | [CLI](@@LINK_DESTINATION_16@@) |\n",
        ),
        (
            "Run it through the [Gallery](@@LINK_DESTINATION_9@@) app (see guide).\n",
            "Verwenden Sie die App [Gallery](@@LINK_DESTINATION_9@@) (siehe Anleitung).\n",
        ),
    ],
)
def test_link_placeholder_validation_allows_localized_prose_order(
    real_markdown_translator,
    source,
    translated,
):
    real_markdown_translator._validate_protected_placeholders(
        source, translated, Path("README.md"), "1", source_line_start=16
    )


@pytest.mark.parametrize(
    ("source", "translated"),
    [
        (
            "Read the [guide](@@LINK_DESTINATION_1@@) for details.\n",
            "[Anleitung](@@LINK_DESTINATION_1@@)\n",
        ),
        (
            "| @@INLINE_CODE_1@@ installation | [Guide](@@LINK_DESTINATION_1@@) |\n",
            "| @@INLINE_CODE_1@@ | [Anleitung](@@LINK_DESTINATION_1@@) |\n",
        ),
        (
            "| @@INLINE_CODE_1@@ supports A \\| B | [Guide](@@LINK_DESTINATION_1@@) |\n",
            "| Unterstützung durch @@INLINE_CODE_1@@ für A | B | [Anleitung](@@LINK_DESTINATION_1@@) |\n",
        ),
        (
            "Read the [guide](@@LINK_DESTINATION_1@@).\n",
            "[!](@@LINK_DESTINATION_1@@) nachlesen.\n",
        ),
        (
            "Read the [guide](@@LINK_DESTINATION_1@@).\n",
            "[Anleitung](@@LINK_DESTINATION_1@@) `nachlesen`.\n",
        ),
        (
            "@@CODE_BLOCK_0@@Read the [guide](@@LINK_DESTINATION_1@@).\n",
            "Lesen Sie @@CODE_BLOCK_0@@ die [Anleitung](@@LINK_DESTINATION_1@@).\n",
        ),
        (
            "Open @@INLINE_CODE_1@@ with [tools](@@LINK_DESTINATION_1@@).\n",
            "[Werkzeuge](@@LINK_DESTINATION_1@@) für @@INLINE_CODE_1@@ öffnen.\n",
        ),
    ],
)
def test_localized_prose_does_not_hide_markdown_structure_errors(
    real_markdown_translator,
    source,
    translated,
):
    with pytest.raises(TranslationIncompleteError):
        real_markdown_translator._validate_protected_placeholders(
            source, translated, Path("README.md"), "1", source_line_start=16
        )


def test_structural_placeholder_reordering_rejects_cross_line_move(
    real_markdown_translator,
):
    source = "first @@LINK_DESTINATION_1@@\n" "second @@CODE_BLOCK_1@@\n"
    translated = "first\n" "second @@LINK_DESTINATION_1@@ @@CODE_BLOCK_1@@\n"

    with pytest.raises(TranslationIncompleteError) as exc_info:
        real_markdown_translator._validate_protected_placeholders(
            source,
            translated,
            Path("content.md"),
            "1",
            source_line_start=10,
        )

    error = exc_info.value
    assert error.first_mismatched_placeholder == "@@LINK_DESTINATION_1@@"
    assert error.first_missing_line == 1
    assert error.first_missing_source_line == 10


def test_permitted_inline_reordering_does_not_mask_later_failure_metadata(
    real_markdown_translator,
):
    source = (
        "first @@INLINE_CODE_1@@ then @@INLINE_CODE_2@@\n" "second @@INLINE_CODE_3@@\n"
    )
    translated = "first @@INLINE_CODE_2@@ then @@INLINE_CODE_1@@\n" "second\n"

    with pytest.raises(TranslationIncompleteError) as exc_info:
        real_markdown_translator._validate_protected_placeholders(
            source,
            translated,
            Path("content.md"),
            "1",
            source_line_start=20,
        )

    error = exc_info.value
    assert error.first_mismatched_placeholder == "@@INLINE_CODE_3@@"
    assert error.first_missing_line == 2
    assert error.first_missing_source_line == 21


def test_structural_placeholder_reordering_remains_invalid(
    real_markdown_translator,
):
    source = "@@CODE_BLOCK_1@@ links to @@LINK_DESTINATION_1@@\n"
    translated = "@@LINK_DESTINATION_1@@ links to @@CODE_BLOCK_1@@\n"

    with pytest.raises(TranslationIncompleteError) as exc_info:
        real_markdown_translator._validate_protected_placeholders(
            source,
            translated,
            Path("content.md"),
            "1",
            source_line_start=1,
        )

    error = exc_info.value
    assert error.expected_placeholder_count == 2
    assert error.actual_placeholder_count == 2
    assert error.first_mismatched_placeholder == "@@CODE_BLOCK_1@@"


def test_reordered_placeholder_error_identifies_source_line(
    real_markdown_translator,
):
    source = (
        "first @@INLINE_CODE_1@@\n"
        "second @@INLINE_CODE_2@@\n"
        "third @@INLINE_CODE_3@@\n"
    )
    translated = (
        "first @@INLINE_CODE_1@@\n"
        "second @@INLINE_CODE_3@@\n"
        "third @@INLINE_CODE_2@@\n"
    )

    with pytest.raises(TranslationIncompleteError) as exc_info:
        real_markdown_translator._validate_protected_placeholders(
            source,
            translated,
            Path("CHANGELOG.md"),
            "1",
            source_line_start=100,
        )

    error = exc_info.value
    assert error.expected_placeholder_count == 3
    assert error.actual_placeholder_count == 3
    assert error.first_mismatched_placeholder == "@@INLINE_CODE_2@@"
    assert error.first_missing_line == 2
    assert error.first_missing_source_line == 101


def test_incomplete_anchor_error_identifies_terminal_suffix(
    real_markdown_translator,
):
    chunk = "first\nsecond\nthird\n"
    anchors = real_markdown_translator._add_chunk_anchors(chunk, "2")
    translated = anchors.text.replace("@@LINE_0003@@ third\n", "")

    with pytest.raises(TranslationIncompleteError) as exc_info:
        real_markdown_translator._strip_chunk_anchors(
            translated,
            anchors,
            Path("CHANGELOG.md"),
            "2",
            source_line_start=50,
        )

    error = exc_info.value
    assert error.expected_line_count == 3
    assert error.actual_line_count == 2
    assert error.first_missing_line == 3
    assert error.first_missing_source_line == 52
    assert error.terminal_suffix_omission is True
    assert "first missing chunk line is 3" in str(error)
    assert "source line 52" in str(error)
    assert real_markdown_translator._incomplete_error_metadata(error) == {
        "reason": "terminal_suffix_omission",
        "expected_line_count": 3,
        "actual_line_count": 2,
        "first_missing_chunk_line": 3,
        "first_missing_source_line": 52,
    }


def test_first_missing_line_split_is_lossless(real_markdown_translator):
    chunk = "first\nsecond\nthird\nfourth\n"

    subchunks = real_markdown_translator._split_chunk_at_line(chunk, 3)

    assert subchunks == ["first\nsecond\n", "third\nfourth\n"]
    assert "".join(subchunks) == chunk


def test_line_fallback_preserves_content_and_prefers_paragraph_boundary(
    real_markdown_translator,
):
    chunk = "first\nsecond\n\nthird\nfourth\nfifth\n"

    subchunks = real_markdown_translator._split_chunk_by_lines(chunk)

    assert subchunks == ["first\nsecond\n\n", "third\nfourth\nfifth\n"]
    assert "".join(subchunks) == chunk


@pytest.mark.asyncio
async def test_translate_markdown_does_not_split_content_filter_errors(
    real_markdown_translator,
    monkeypatch,
    tmp_path,
):
    test_file = tmp_path / "content_filter.md"
    document = "# Blocked\n"
    test_file.write_text(document)
    split_max_tokens = []

    def fake_process_markdown(content, max_tokens=2600, encoding="o200k_base"):
        split_max_tokens.append(max_tokens)
        return [content]

    monkeypatch.setattr(
        "co_op_translator.core.llm.markdown_translator.process_markdown",
        fake_process_markdown,
    )

    async def fake_prompt(prompt, index, total):
        raise TranslationContentFilterError("content_filter")

    with patch.object(
        real_markdown_translator, "_run_prompt", new_callable=AsyncMock
    ) as mock_run_prompt:
        mock_run_prompt.side_effect = fake_prompt

        with pytest.raises(TranslationContentFilterError):
            await real_markdown_translator.translate_markdown(
                document,
                "es",
                source_path=test_file,
            )

    assert split_max_tokens == [2600]


@pytest.mark.asyncio
async def test_translate_markdown_full_integration(real_markdown_translator, tmp_path):
    """A full integration test that avoids mocking _run_prompt at all.
    This only works if the abstract _run_prompt has a default implementation
    or if real_markdown_translator is a fully realized subclass."""
    # Create test file
    test_file = tmp_path / "example_full.md"
    test_file.write_text(TEST_MD_CONTENT)

    try:
        result = await real_markdown_translator.translate_markdown(
            document=TEST_MD_CONTENT, language_code="es", source_path=test_file
        )
    except NotImplementedError:
        pytest.skip(
            "Skipping because _run_prompt is not implemented in the base class."
        )

    assert (
        'print("Hello, world!")' in result
    ), "Even in a full integration scenario, the code block should remain."
    assert (
        "@@LINE_" not in result
    ), "Expected chunk line anchors to be stripped from the output."


# --- Script quality validation -------------------------------------------

MNI_SOURCE_CHUNK = (
    "Co-op Translator automates the translation of Markdown files and images "
    "into many languages.\n"
    "It preserves formatting, links and code blocks such as `pip install`.\n"
)
MNI_TRANSLATED_LINE_1 = (
    "Co-op Translator ꯅꯥ Markdown ꯐꯥꯏꯜ ꯑꯃꯁꯨꯡ ꯐꯣꯇꯣꯁꯤꯡ ꯑꯁꯤ ꯂꯣꯜꯇꯥꯡ ꯀꯌꯥ ꯗ "
    "ꯑꯣꯇꯣꯃꯦꯇꯤꯛ ꯑꯣꯏꯅ ꯄꯥꯟꯗꯝ ꯄꯤꯔꯤ꯫"
)
MNI_TRANSLATED_LINE_2 = (
    "ꯃꯁꯤꯅ ꯐꯣꯔꯃꯦꯇꯤꯡ, ꯂꯤꯡꯛꯁ ꯑꯃꯁꯨꯡ `pip install` ꯒꯨꯝꯕ ꯀꯣꯗ ꯕ꯭ꯂꯣꯛꯁꯤꯡ ꯐꯛꯅꯔꯛꯅ ꯊꯝꯃꯤ꯫"
)
MNI_REPLACEMENTS = {
    "Co-op Translator automates the translation of Markdown files and images "
    "into many languages.": MNI_TRANSLATED_LINE_1,
    "It preserves formatting, links and code blocks such as `pip install`.": (
        MNI_TRANSLATED_LINE_2
    ),
}


async def _translate_single_chunk(
    translator, chunk, language_code, language_name, tmp_path
):
    return await translator._translate_chunk_with_recovery(
        chunk,
        language_code,
        language_name,
        False,
        tmp_path / "README.md",
        chunk_label="1",
        index=1,
        total=1,
        split_depth=0,
        source_line_start=1,
    )


@pytest.mark.asyncio
async def test_script_quality_rejects_untranslated_english_for_mni(
    real_markdown_translator, tmp_path
):
    """English returned for Manipuri is retried once, then fails without splitting."""

    async def english_passthrough(prompt, index, total):
        return _translate_marked_prompt_body(prompt, {})

    with patch.object(
        real_markdown_translator, "_run_prompt", new_callable=AsyncMock
    ) as mock_run_prompt:
        mock_run_prompt.side_effect = english_passthrough
        with pytest.raises(TranslationScriptQualityError) as exc_info:
            await _translate_single_chunk(
                real_markdown_translator,
                MNI_SOURCE_CHUNK,
                "mni",
                "Manipuri (Meitei Mayek)",
                tmp_path,
            )

    assert mock_run_prompt.call_count == MarkdownTranslator.CHUNK_RETRY_ATTEMPTS + 1
    assert exc_info.value.result.required_share == 0
    metadata = exc_info.value.metadata()
    assert metadata["reason"] == "script_quality"
    assert metadata["script_reason"] == "insufficient_required_script"
    assert metadata["required_share"] == 0
    assert "not written in the expected script for 'mni'" in str(exc_info.value)


@pytest.mark.asyncio
async def test_script_quality_accepts_meitei_mayek_for_mni(
    real_markdown_translator, tmp_path
):
    async def meitei_prompt(prompt, index, total):
        return _translate_marked_prompt_body(prompt, MNI_REPLACEMENTS)

    with patch.object(
        real_markdown_translator, "_run_prompt", new_callable=AsyncMock
    ) as mock_run_prompt:
        mock_run_prompt.side_effect = meitei_prompt
        result = await _translate_single_chunk(
            real_markdown_translator,
            MNI_SOURCE_CHUNK,
            "mni",
            "Manipuri (Meitei Mayek)",
            tmp_path,
        )

    assert mock_run_prompt.call_count == 1
    assert MNI_TRANSLATED_LINE_1 in result
    assert "`pip install`" in result


@pytest.mark.asyncio
async def test_script_quality_retry_recovers_when_second_attempt_is_valid(
    real_markdown_translator, tmp_path
):
    calls = []

    async def flaky_prompt(prompt, index, total):
        calls.append(prompt)
        if len(calls) == 1:
            return _translate_marked_prompt_body(prompt, {})
        return _translate_marked_prompt_body(prompt, MNI_REPLACEMENTS)

    with patch.object(
        real_markdown_translator, "_run_prompt", new_callable=AsyncMock
    ) as mock_run_prompt:
        mock_run_prompt.side_effect = flaky_prompt
        result = await _translate_single_chunk(
            real_markdown_translator,
            MNI_SOURCE_CHUNK,
            "mni",
            "Manipuri (Meitei Mayek)",
            tmp_path,
        )

    assert mock_run_prompt.call_count == 2
    assert MNI_TRANSLATED_LINE_2 in result


def _drop_anchor_line(body: str, line_marker: str) -> str:
    """Simulate a model that omits one anchored line from its response."""
    return "".join(
        line for line in body.splitlines(keepends=True) if line_marker not in line
    )


@pytest.mark.asyncio
async def test_script_quality_rejects_english_prefix_before_suffix_recovery(
    real_markdown_translator, tmp_path
):
    """An English prefix with an omitted last line must not be saved (regression).

    Before the fix, only the retranslated suffix was script-checked and the
    untranslated prefix was concatenated in front of it.
    """
    prompts = []

    async def english_prefix_missing_suffix(prompt, index, total):
        prompts.append(prompt)
        body = _translate_marked_prompt_body(prompt, {})
        if "@@LINE_0002@@" in body:
            return _drop_anchor_line(body, "@@LINE_0002@@")
        return _translate_marked_prompt_body(prompt, MNI_REPLACEMENTS)

    with patch.object(
        real_markdown_translator, "_run_prompt", new_callable=AsyncMock
    ) as mock_run_prompt:
        mock_run_prompt.side_effect = english_prefix_missing_suffix
        with pytest.raises(TranslationScriptQualityError) as exc_info:
            await _translate_single_chunk(
                real_markdown_translator,
                MNI_SOURCE_CHUNK,
                "mni",
                "Manipuri (Meitei Mayek)",
                tmp_path,
            )

    # Same-chunk retry only; the suffix-only recovery never ran.
    assert mock_run_prompt.call_count == MarkdownTranslator.CHUNK_RETRY_ATTEMPTS + 1
    assert all("@@LINE_0002@@" in prompt for prompt in prompts)
    assert exc_info.value.result.required_share == 0
    assert "not written in the expected script for 'mni'" in str(exc_info.value)


@pytest.mark.asyncio
async def test_script_quality_allows_suffix_recovery_for_valid_prefix(
    real_markdown_translator, tmp_path
):
    """A Meitei Mayek prefix with an omitted last line still recovers the suffix."""

    async def meitei_prefix_missing_suffix(prompt, index, total):
        body = _translate_marked_prompt_body(prompt, MNI_REPLACEMENTS)
        if "@@LINE_0002@@" in body:
            return _drop_anchor_line(body, "@@LINE_0002@@")
        return body

    with patch.object(
        real_markdown_translator, "_run_prompt", new_callable=AsyncMock
    ) as mock_run_prompt:
        mock_run_prompt.side_effect = meitei_prefix_missing_suffix
        result = await _translate_single_chunk(
            real_markdown_translator,
            MNI_SOURCE_CHUNK,
            "mni",
            "Manipuri (Meitei Mayek)",
            tmp_path,
        )

    # Full chunk, same-chunk retry, then the suffix alone.
    assert mock_run_prompt.call_count == MarkdownTranslator.CHUNK_RETRY_ATTEMPTS + 2
    assert MNI_TRANSLATED_LINE_1 in result
    assert MNI_TRANSLATED_LINE_2 in result
    assert "automates the translation" not in result


# Each of these is below the 20-letter floor on its own; joined they make a
# 20-letter chunk that is only 50% Meitei Mayek.
SHORT_ENGLISH_LINE = "Hello world"
SHORT_MEITEI_LINE = "ꯃꯅꯤꯄꯨꯔꯤ ꯂꯣꯟ"


def _anchor_count(body: str) -> int:
    return len(re.findall(r"@@LINE_\d{4}@@", body))


@pytest.mark.asyncio
async def test_script_quality_checks_joined_result_after_suffix_recovery(
    real_markdown_translator, tmp_path
):
    """Short English prefix + short Meitei suffix is rejected once joined (regression)."""
    chunk = "First source line.\nSecond source line.\n"

    async def short_english_prefix(prompt, index, total):
        body = _translate_marked_prompt_body(
            prompt,
            {
                "First source line.": SHORT_ENGLISH_LINE,
                "Second source line.": SHORT_MEITEI_LINE,
            },
        )
        if "@@LINE_0002@@" in body:
            return _drop_anchor_line(body, "@@LINE_0002@@")
        return body

    with patch.object(
        real_markdown_translator, "_run_prompt", new_callable=AsyncMock
    ) as mock_run_prompt:
        mock_run_prompt.side_effect = short_english_prefix
        with pytest.raises(TranslationScriptQualityError) as exc_info:
            await _translate_single_chunk(
                real_markdown_translator,
                chunk,
                "mni",
                "Manipuri (Meitei Mayek)",
                tmp_path,
            )

    # Full chunk, same-chunk retry, then the suffix alone; the join is rejected.
    assert mock_run_prompt.call_count == MarkdownTranslator.CHUNK_RETRY_ATTEMPTS + 2
    assert exc_info.value.result.letters == 20
    assert exc_info.value.result.required_share == 0.5


@pytest.mark.asyncio
async def test_script_quality_checks_joined_result_after_split_recovery(
    real_markdown_translator, tmp_path
):
    """Sub-chunks that pass individually are rejected once reassembled (regression)."""
    chunk = "First source line.\nSecond source line.\nThird source line.\n"

    async def omit_middle_line_then_short_pieces(prompt, index, total):
        body = _translate_marked_prompt_body(
            prompt,
            {
                "First source line.": SHORT_ENGLISH_LINE,
                "Second source line.": "Third",
                "Third source line.": SHORT_MEITEI_LINE,
            },
        )
        if _anchor_count(body) == 3:
            # Non-terminal omission forces the split path.
            return _drop_anchor_line(body, "@@LINE_0002@@")
        return body

    with patch.object(
        real_markdown_translator, "_run_prompt", new_callable=AsyncMock
    ) as mock_run_prompt:
        mock_run_prompt.side_effect = omit_middle_line_then_short_pieces
        with pytest.raises(TranslationScriptQualityError) as exc_info:
            await _translate_single_chunk(
                real_markdown_translator,
                chunk,
                "mni",
                "Manipuri (Meitei Mayek)",
                tmp_path,
            )

    assert mock_run_prompt.call_count > MarkdownTranslator.CHUNK_RETRY_ATTEMPTS + 1
    assert exc_info.value.result.letters == 25
    assert exc_info.value.result.required_share == 0.4


@pytest.mark.asyncio
async def test_script_quality_is_skipped_for_languages_without_policy(
    real_markdown_translator, tmp_path
):
    """Languages without a script_quality block keep today's behaviour."""

    async def english_passthrough(prompt, index, total):
        return _translate_marked_prompt_body(prompt, {})

    with patch.object(
        real_markdown_translator, "_run_prompt", new_callable=AsyncMock
    ) as mock_run_prompt:
        mock_run_prompt.side_effect = english_passthrough
        result = await _translate_single_chunk(
            real_markdown_translator, MNI_SOURCE_CHUNK, "ko", "Korean", tmp_path
        )

    assert mock_run_prompt.call_count == 1
    assert "automates the translation" in result
