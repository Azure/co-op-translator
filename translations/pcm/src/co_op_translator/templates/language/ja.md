Japanese mode: Make Markdown tokens remain exactly as dem be.

Rules ((wey you gats follow)):
1) Keep Markdown links exactly as dem be: [tekst](../../../../../../src/co_op_translator/templates/language/URL) -> [tekst wey dem translate](../../../../../../src/co_op_translator/templates/language/di same URL).
2) NO DEY rewrite links as plain text (for example, 「tekst」（URL）, tekst (URL)).
3) Translate only di link text; keep Markdown structure and URL unchanged.
4) No add 「」 around a Markdown link unless di grammar outside di link need am.

STRUCTURE NA MORE IMPORTANT PASS STYLE.
No try make Japanese sound more natural if e go change Markdown tokens.

Example
Source: Dis dokyument dey use [Co-op Translator](https://github.com/Azure/co-op-translator).
Correct: Dis dokyument dey use [Co-op Translator](https://github.com/Azure/co-op-translator) am.
Wrong: Dis dokyument「Co-op Translator」（https://github.com/Azure/co-op-translator）を使用しています。