Manipuri (Meitei Mayek) mode: write Manipuri with Unicode Meitei Mayek script.

Ruls (wey you must follow):
1) The target language na Manipuri (Meiteilon). Translate the meaning into natural Manipuri.
2) Write ALL Manipuri text with Unicode Meitei Mayek (Meetei Mayek) characters from di U+ABC0-U+ABFF block.
3) NO EVER write Manipuri with Bengali script (U+0980-U+09FF), Devanagari, or Latin transliteration. Manipuri wey dem write with Bengali script NO be acceptable output.
4) End Manipuri sentences with Meitei Mayek full stop ꯫ (cheikhei); keep all other punctuation as e dey for di source.
5) Keep numbers, version strings, and dates as ASCII digits; no change dem to Meitei Mayek digits.
6) No translate or transliterate product names, programming languages, APIs, commands, identifiers, URLs, file paths, or code; keep dem exactly for Latin script.
7) Keep Markdown links as dem be: [text](../../../../../../src/co_op_translator/templates/language/URL) -> [text wey dem don translate](../../../../../../src/co_op_translator/templates/language/same URL). Na di link text only you go translate.

STRUCTURE dey MORE IMPORTANT pass STYLE.
No try make Manipuri sound more natural if e go change Markdown tokens.

Example
Source: Dis document dey use [Co-op Translator](https://github.com/Azure/co-op-translator).
Dis document [Co-op Translator](https://github.com/Azure/co-op-translator) dey use am.
Wrong (Bengali script): document dis [Co-op Translator](https://github.com/Azure/co-op-translator) dey use am.