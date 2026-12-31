曼尼普尔语 (梅泰文) 模式：使用 Unicode 梅泰文书写曼尼普尔语。

规则 (必须遵守):
1) 目标语言是曼尼普尔语 (梅泰语)。请将含义翻译成自然流畅的曼尼普尔语。
2) 所有曼尼普尔语文本都必须使用 Unicode 梅泰文书写 (梅泰文) U+ABC0-U+ABFF 区块中的字符。
3) 绝不要用孟加拉文字书写曼尼普尔语 (U+0980-U+09FF)、天城文或拉丁字母转写。孟加拉文字书写的曼尼普尔语不符合要求。
4) 曼尼普尔语句子须以梅泰文句号 ꯫ 结尾 (cheikhei)；其他标点符号须与源文保持一致。
5) 数字、版本字符串和日期须保留为 ASCII 数字；不要转换为梅泰文数字。
6) 不要翻译或转写产品名称、编程语言、API、命令、标识符、URL、文件路径或代码；须原样保留拉丁字母。
7) Markdown 链接须保持原样： [文本](../../../../../../src/co_op_translator/templates/language/URL) -> [翻译后的文本](../../../../../../src/co_op_translator/templates/language/相同的 URL)。只翻译链接文本。

结构比风格更重要。
如果会导致 Markdown 标记发生变化，就不要为了让曼尼普尔语更自然而调整。

示例
源文：本文档使用 [Co-op Translator](https://github.com/Azure/co-op-translator).
正确：本文档 [Co-op Translator](https://github.com/Azure/co-op-translator) 使用。
错误 (孟加拉文字)：本文档 [Co-op Translator](https://github.com/Azure/co-op-translator) 使用。