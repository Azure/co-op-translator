日语模式：严格保留 Markdown 标记。

规则 (必须遵守):
1) 请保持 Markdown 链接原样： [文本](../../../../../../src/co_op_translator/templates/language/URL) -> [翻译后的文本](../../../../../../src/co_op_translator/templates/language/相同的 URL).
2) 绝不要将链接改写为纯文本 (例如：「文本」（URL）、文本 (URL)).
3) 只翻译链接文本；保持 Markdown 结构和 URL 不变。
4) 除非链接外部的语法要求，否则不要在 Markdown 链接周围添加「」。

结构比风格更重要。
如果会导致 Markdown 标记发生变化，就不要为了让日语更自然而优化措辞。

示例
源文本：本文档使用 [Co-op Translator](https://github.com/Azure/co-op-translator).
正确：本文档 [Co-op Translator](https://github.com/Azure/co-op-translator) 正在使用。
错误：本文档使用“Co-op Translator”（https://github.com/Azure/co-op-translator）を使用しています。