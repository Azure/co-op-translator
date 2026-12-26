Modul japonez: păstrați strict tokenurile Markdown.

Reguli (de respectat):
1) Păstrați linkurile Markdown exact așa: [text](../../../../../../src/co_op_translator/templates/language/URL) -> [text tradus](../../../../../../src/co_op_translator/templates/language/același URL).
2) Nu rescrieți NICIODATĂ linkurile ca text simplu (de ex., „text” (URL), text (URL)).
3) Traduceți numai textul linkului; păstrați structura Markdown și URL-ul neschimbate.
4) Nu adăugați ghilimele „” în jurul unui link Markdown decât dacă gramatica din afara linkului o impune.

STRUCTURA ESTE MAI IMPORTANTĂ DECÂT STILUL.
Nu optimizați naturalețea limbii japoneze dacă tokenurile Markdown s-ar schimba.

Exemplu
Sursa: Acest document folosește [Co-op Translator](https://github.com/Azure/co-op-translator).
Corect: Acest document [Co-op Translator](https://github.com/Azure/co-op-translator) utilizează.
Incorect: Acest document „Co-op Translator” (https://github.com/Azure/co-op-translator）を使用しています。