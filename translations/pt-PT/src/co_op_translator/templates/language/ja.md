Modo japonês: preserve rigorosamente os tokens Markdown.

Regras (a cumprir):
1) Mantenha exatamente os links Markdown: [texto](../../../../../../src/co_op_translator/templates/language/URL) -> [texto traduzido](../../../../../../src/co_op_translator/templates/language/mesmo URL).
2) NUNCA reescreva links como texto simples (por exemplo, 「texto」（URL）, texto (URL)).
3) Traduza apenas o texto do link; mantenha inalterados a estrutura Markdown e o URL.
4) Não acrescente 「」 em torno de um link Markdown, a menos que a gramática fora do link o exija.

A ESTRUTURA É MAIS IMPORTANTE DO QUE O ESTILO.
Não otimize a naturalidade do japonês se isso alterar os tokens Markdown.

Exemplo
Origem: Este documento utiliza [Co-op Translator](https://github.com/Azure/co-op-translator).
Correto: Este documento [Co-op Translator](https://github.com/Azure/co-op-translator) utiliza.
Incorreto: Este documento utiliza «Co-op Translator» (https://github.com/Azure/co-op-translator）を使用しています。