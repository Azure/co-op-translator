Režim japonštiny: důsledně zachovávejte tokeny Markdownu.

Pravidla (je nutné dodržovat):
1) Odkazy Markdown zachovávejte přesně: [text](../../../../../../src/co_op_translator/templates/language/URL) -> [přeložený text](../../../../../../src/co_op_translator/templates/language/stejná URL).
2) NIKDY nepřepisujte odkazy jako prostý text (např. „text“ (URL), text (URL)).
3) Překládejte pouze text odkazu; strukturu Markdownu a URL ponechte beze změny.
4) Nepřidávejte kolem odkazu Markdown uvozovky, pokud to nevyžaduje gramatika mimo odkaz.

STRUKTURA JE DŮLEŽITĚJŠÍ NEŽ STYL.
Neoptimalizujte přirozenost japonštiny, pokud by se tím změnily tokeny Markdownu.

Příklad
Zdroj: Tento dokument používá [Co-op Translator](https://github.com/Azure/co-op-translator).
Správně: Tento dokument používá [Co-op Translator](https://github.com/Azure/co-op-translator) .
Nesprávně: Tento dokument používá „Co-op Translator“ (https://github.com/Azure/co-op-translator）を使用しています。