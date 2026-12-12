"""Exercise the Markdown metadata parser with arbitrary UTF-8 and JSON fragments."""

import sys

import atheris

with atheris.instrument_imports():
    from co_op_translator.utils.common.metadata_utils import (
        extract_content_without_metadata,
        extract_metadata_from_content,
        format_metadata_comment,
    )


def test_one_input(data: bytes) -> None:
    text = data.decode("utf-8", errors="replace")
    for comment in (
        text,
        f"<!-- {text} -->",
        f"<!--\nCO_OP_TRANSLATOR_METADATA:\n{text}\n-->\n",
    ):
        assert isinstance(extract_metadata_from_content(comment), dict)

    metadata = {"source_file": text, "language_code": "ko"}
    document = format_metadata_comment(metadata) + text
    assert extract_content_without_metadata(document) == text
    assert extract_metadata_from_content(document) == metadata


if __name__ == "__main__":
    atheris.Setup(sys.argv, test_one_input)
    atheris.Fuzz()
