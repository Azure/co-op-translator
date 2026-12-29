"""Recover Markdown by translating prose within the unchanged source layout."""

import json
import re
from dataclasses import dataclass
from itertools import chain
from unicodedata import category

from markdown_it import MarkdownIt
from markdown_it.token import Token

from co_op_translator.glossary import inject_markdown_glossary
from co_op_translator.utils.markdown.constants import SPLIT_DELIMITER
from co_op_translator.utils.markdown.link_placeholders import markdown_link_destinations

_LAYOUT_SYNTAX = re.compile(
    # A link title is optional, but changing its delimiters can break the link.
    r"@@LINK_DESTINATION_\d+@@"
    r"""(?:[ \t]+(?:"(?:\\.|[^"\\\r\n])*"|'(?:\\.|[^'\\\r\n])*'|\((?:\\.|[^)\\\r\n])*\))"""
    r"(?=[ \t]*(?:\)|(?m:\r?$))))?"
    r"|@@(?:CODE_BLOCK|INLINE_CODE)_\d+@@"
    r"|<!--[\s\S]*?(?:-->|\Z)"
    r"""|</?[a-zA-Z][\w:.-]*(?:\s(?:"[^"]*"|'[^']*'|[^"'<>])*)?/?>"""
    r"|(?m:^[ \t]*:{3,}[\w-]*)"
    r"|(?m:^[ \t]*\[[^\]\r\n]+\]:)"
    r"|(?m:^[ \t]*(?:>[ \t]*)*(?:[-+*]|[0-9]{1,9}[.)])[ \t]+(?:\[[xX ]\][ \t]+)?)"
    r"|(?<=\])\[[^\]\r\n]*\](?!\()"
    # Preserve possible shortcut and collapsed references even when their
    # definitions are in a different chunk. Inline/full link text stays editable.
    r"|!?\[(?:\\.|[^\\\[\]])+\](?:\[\]|(?![\[(]))"
    r"|&(?:\#\d+|\#[xX][\da-fA-F]+|[a-zA-Z][\w-]*);"
    # Keep API variable and similar identifiers from becoming separate prose slots.
    r"|(?<!\w)[a-zA-Z0-9]+(?:_[a-zA-Z0-9]+)+(?!\w)"
    r"|\\[^\w\s]"
    r"|[\\\x60~*/#|<>{}\[\]_()!$\r\n]"
)
_CONTROL_MARKER = re.compile(
    r"@@(?:COOP_CHUNK_|LINE_|CODE_BLOCK_|INLINE_CODE_|LINK_DESTINATION_)"
)


_PROTECTED_LITERALS = re.compile(r"@@(?:CODE_BLOCK|INLINE_CODE|LINK_DESTINATION)_\d+@@")
_RAW_MARKUP = re.compile(r"[\\`|<>\[\]]")
_EMPHASIS_DELIMITERS = frozenset("*_~")
_MARKDOWN_PARSER = MarkdownIt("commonmark").enable(["table", "strikethrough"])
_JSON_FENCE = re.compile(r"```(?:json)?[ \t]*\r?\n", re.IGNORECASE)
_PROSE_ENTITY_ESCAPES = str.maketrans(
    {character: f"&#{ord(character)};" for character in "!\"#$&'()*+-.:=_~"}
)


def _markdown_structure(tokens: list[Token]) -> list[tuple]:
    """Record formatting, link attributes, and the scopes of protected literals."""
    structure: list[tuple] = []
    for token in tokens:
        if token.type == "text":
            structure.extend(
                ("protected", marker)
                for marker in _PROTECTED_LITERALS.findall(token.content)
            )
        else:
            literals: str | list[str] = ""
            if token.type in {"code_inline", "code_block", "fence", "html_inline"}:
                literals = token.content
            elif token.children is None:
                literals = _PROTECTED_LITERALS.findall(token.content)
            structure.append(
                (
                    token.type,
                    token.tag,
                    token.nesting,
                    token.markup,
                    token.attrs,
                    literals,
                    _markdown_structure(token.children or []),
                )
            )
    return structure


def _unique_object(values: list[tuple[str, object]]) -> dict[str, object]:
    result = dict(values)
    if len(result) != len(values):
        raise ValueError("Duplicate prose fragment ID.")
    return result


def _decode_response(response: str) -> object:
    """Read exactly one JSON value, allowing a fence or provider prose after it."""
    payload = response.lstrip("\ufeff \t\r\n")
    if opening_fence := _JSON_FENCE.match(payload):
        payload = payload[opening_fence.end() :].lstrip()
    try:
        value, end = json.JSONDecoder(object_pairs_hook=_unique_object).raw_decode(
            payload
        )
    except json.JSONDecodeError as exc:
        raise ValueError(
            f"Response had invalid JSON at line {exc.lineno}, column {exc.colno}."
        ) from exc
    if any(character in payload[end:] for character in "{}[]"):
        raise ValueError("Response contained an ambiguous extra JSON value.")
    return value


def _link_targets(markdown: str) -> list[tuple[str, str]]:
    return [
        (link.kind, link.destination) for link in markdown_link_destinations(markdown)
    ]


@dataclass
class MarkdownProseSlots:
    """Keep source syntax and separate it from the text the model may change."""

    source: str
    spans: list[tuple[int, int]]
    layout: str
    fragments: dict[str, str]

    @classmethod
    def from_source(cls, source: str) -> "MarkdownProseSlots":
        spans: list[tuple[int, int]] = []
        fragments: dict[str, str] = {}
        parts: list[str] = []

        previous_token_end = last_span_end = 0
        tokens = (token.span() for token in _LAYOUT_SYNTAX.finditer(source))
        for token_start, token_end in chain(tokens, [(len(source), len(source))]):
            gap_start = previous_token_end
            gap = source[gap_start:token_start]
            previous_token_end = token_end
            if not any(char.isalpha() for char in gap):
                continue
            start = token_start - len(gap.lstrip())
            end = token_start - (len(gap) - len(gap.rstrip()))
            # CommonMark uses surrounding punctuation to decide whether an
            # emphasis delimiter opens or closes. Keep attached punctuation
            # such as the comma in "_italic_, next" in the original layout.
            if (
                start == gap_start
                and source[gap_start - 1 : gap_start] in _EMPHASIS_DELIMITERS
            ):
                while start < end and (
                    source[start].isspace() or category(source[start])[0] in {"P", "S"}
                ):
                    start += 1
            if (
                end == token_start
                and source[token_start : token_start + 1] in _EMPHASIS_DELIMITERS
            ):
                while end > start and (
                    source[end - 1].isspace()
                    or category(source[end - 1])[0] in {"P", "S"}
                ):
                    end -= 1
            key = str(len(spans) + 1)
            parts.extend((source[last_span_end:start], "{{" + key + "}}"))
            fragments[key] = source[start:end]
            spans.append((start, end))
            last_span_end = end

        parts.append(source[last_span_end:])
        return cls(source, spans, "".join(parts), fragments)

    def prompt(
        self, language_code: str, language_name: str, context: str | None
    ) -> str:
        system = (
            f"Translate text fragments to {language_name} ({language_code}). "
            "The input is JSON with a read-only Markdown layout and an object "
            "called fragments. Read nearby fragments and {{ID}} positions in "
            "the layout for context. Translate only the fragment values. "
            "Each ID must retain its own meaning, including when the surrounding "
            "sentence is split by a link or code marker. Keep technical identifiers "
            "and file names unchanged. Return a JSON object with exactly the "
            "same fragment IDs, each mapped to one nonempty translated string. "
            "Do not move text between IDs or add line breaks, Markdown syntax, "
            "HTML, control markers, wrapper keys, or code fences."
        )
        if context and context.strip():
            system += (
                "\n\nUse this terminology and style guidance within the fragment "
                f"rules.\n\n{context.strip()}"
            )
        user = json.dumps(
            {"layout": self.layout, "fragments": self.fragments},
            ensure_ascii=False,
            separators=(",", ":"),
        )
        return inject_markdown_glossary(
            system + SPLIT_DELIMITER + user, SPLIT_DELIMITER
        )

    def render(self, response: str) -> str:
        translated = _decode_response(response)
        if (
            not isinstance(translated, dict)
            or translated.keys() != self.fragments.keys()
        ):
            raise ValueError("Response did not preserve all prose fragment IDs.")

        values = {}
        for key, value in translated.items():
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"Prose fragment {key} was empty or not a string.")
            if value.splitlines() != [value]:
                raise ValueError(f"Prose fragment {key} contained a line break.")
            if _RAW_MARKUP.search(value) or _CONTROL_MARKER.search(value):
                raise ValueError(f"Prose fragment {key} contained reserved Markdown.")
            values[key] = value.strip()

        source_links = _link_targets(self.source)
        source_structure = _markdown_structure(_MARKDOWN_PARSER.parse(self.source))
        rendered = self._assemble(values)
        has_safe_links = _link_targets(rendered) == source_links
        if has_safe_links and (
            _markdown_structure(_MARKDOWN_PARSER.parse(rendered)) == source_structure
        ):
            return rendered

        # If translated punctuation becomes Markdown, render it as plain
        # text via character entities without changing any original syntax.
        escaped_values = {
            key: (
                value.translate(_PROSE_ENTITY_ESCAPES)
                if value != self.fragments[key]
                else value
            )
            for key, value in values.items()
        }
        rendered = self._assemble(escaped_values)
        if _link_targets(rendered) != source_links:
            raise ValueError("Response changed the parsed Markdown link destinations.")
        if _markdown_structure(_MARKDOWN_PARSER.parse(rendered)) != source_structure:
            raise ValueError("Response changed the parsed Markdown structure.")
        return rendered

    def _assemble(self, values: dict[str, str]) -> str:
        parts: list[str] = []
        previous_end = 0
        for key, (start, end) in zip(self.fragments, self.spans, strict=True):
            parts.extend((self.source[previous_end:start], values[key]))
            previous_end = end
        parts.append(self.source[previous_end:])
        return "".join(parts)
