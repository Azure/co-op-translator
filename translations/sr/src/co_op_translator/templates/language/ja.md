Јапански режим: строго очувајте Markdown токене.

Правила (којих се морате придржавати):
1) Markdown везе задржите тачно онаквима какве јесу: [текст](../../../../../../src/co_op_translator/templates/language/URL) -> [преведени текст](../../../../../../src/co_op_translator/templates/language/исти URL).
2) НИКАДА не преписујте везе као обичан текст (нпр. „текст“ (URL), текст (URL)).
3) Преводите само текст везе; задржите Markdown структуру и URL непромењеним.
4) Немојте додавати наводнике „“ око Markdown везе, осим ако то граматика изван везе не захтева.

СТРУКТУРА ЈЕ ВАЖНИЈА ОД СТИЛА.
Немојте побољшавати природност јапанског ако би се тиме променили Markdown токени.

Пример
Извор: Овај документ користи [Co-op Translator](https://github.com/Azure/co-op-translator).
Тачно: Овај документ [Co-op Translator](https://github.com/Azure/co-op-translator) користи.
Нетачно: Овај документ је „Co-op Translator“ (https://github.com/Azure/co-op-translator）を使用しています。