日語模式：嚴格保留 Markdown 標記。

規則 (必須遵守):
1) 完全保留 Markdown 連結： [文字](../../../../../../src/co_op_translator/templates/language/URL) -> [翻譯後的文字](../../../../../../src/co_op_translator/templates/language/相同 URL).
2) 絕不可將連結改寫為純文字 (例如：「文字」（URL）、文字 (URL)).
3) 只翻譯連結文字；保留 Markdown 結構，URL 不變。
4) 除非連結外的語法要求，否則不要在 Markdown 連結外加上「」。

結構比風格更重要。
如果會改變 Markdown 標記，就不要為了讓日語更自然而修改。

例子
原文：本文件使用 [Co-op Translator](https://github.com/Azure/co-op-translator).
正確：本文件 [Co-op Translator](https://github.com/Azure/co-op-translator) 正在使用。
錯誤：本文件是「Co-op Translator」（https://github.com/Azure/co-op-translator）を使用しています。