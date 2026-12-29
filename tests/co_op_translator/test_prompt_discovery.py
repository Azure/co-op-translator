import json

import pytest

from co_op_translator.utils.common.files.discovery import filter_files
from co_op_translator.utils.markdown.recovery import MarkdownProseSlots


def test_prompt_discovery(tmp_path):
    prompts = tmp_path / "src/co_op_translator/templates/language"
    prompts.mkdir(parents=True)
    template = prompts / "ja.md"
    template.write_text("[translated text](same URL)", encoding="utf-8")
    guide = tmp_path / "docs/language/ja.md"
    guide.parent.mkdir(parents=True)
    guide.write_text("Japanese guide", encoding="utf-8")
    assert filter_files(tmp_path, set(), ".md") == [guide]
    assert filter_files(
        tmp_path,
        set(),
        ".md",
        include_patterns=[template.relative_to(tmp_path).as_posix()],
    ) == [template]


@pytest.mark.parametrize("prefix", ["  > 1. ", "> > 2) ", "> 3. [x] ", "1. "])
def test_quoted_list_marker_is_outside_persian_prose(prefix):
    slots = MarkdownProseSlots.from_source(prefix + "Press **F5**.")
    assert slots.fragments["1"] == "Press"
    response = json.dumps({**slots.fragments, "1": "کلید"})
    assert slots.render(response) == prefix + "کلید **F5**."
