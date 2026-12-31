Modo japonês: preserve rigorosamente os tokens Markdown.

Regras (devem ser seguidas):
1) Mantenha os links Markdown exatamente como estão: [texto](../../../../../../src/co_op_translator/templates/language/URL) -> [texto traduzido](../../../../../../src/co_op_translator/templates/language/mesmo URL).
2) NUNCA reescreva links como texto simples (por exemplo, 「texto」（URL）, texto (URL)).
3) Traduza apenas o texto do link; mantenha a estrutura Markdown e o URL inalterados.
4) Não adicione 「」 ao redor de um link Markdown, a menos que a gramática fora do link exija isso.

A ESTRUTURA É MAIS IMPORTANTE QUE O ESTILO.
Não otimize a naturalidade do japonês se isso alterar os tokens Markdown.

Exemplo
Fonte: Este documento usa [Co-op Translator](https://github.com/Azure/co-op-translator).
Correto: Este documento usa [Co-op Translator](https://github.com/Azure/co-op-translator) .
Incorreto: Este documento usa「Co-op Translator」（https://github.com/Azure/co-op-translator）を使用しています。