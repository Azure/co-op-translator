# Modelo de idiomas do README

O Co-op Translator pode manter uma tabela de idiomas do README para repositórios que publicam conteúdo traduzido.

Use os marcadores abaixo quando quiser que o Co-op Translator substitua a seção inteira a cada execução de tradução. Remova os marcadores se preferir manter manualmente um subconjunto personalizado.

A atribuição e o link para começar acima dos marcadores são opcionais. Eles ajudam os leitores a descobrir como as traduções são mantidas e como traduzir seus próprios repositórios. Mantenha-os fora dos marcadores para que as atualizações da tabela de idiomas os preservem. Ao atualizar outro repositório, siga as diretrizes de contribuição dele e deixe que seus mantenedores decidam se querem incluir este texto.

````markdown
### Multi-Language Support

#### Supported by [Co-op Translator](https://github.com/Azure/co-op-translator)

Maintain your own documentation? [Start with one README and one language](https://github.com/Azure/co-op-translator/blob/main/docs/github-actions.md#your-first-readme-translation-pr).

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabic](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarian](../bg/README.md) | [Burmese (Myanmar)](../my/README.md) | [Chinese (Simplified)](../zh-CN/README.md) | [Chinese (Traditional, Hong Kong)](../zh-HK/README.md) | [Chinese (Traditional, Macau)](../zh-MO/README.md) | [Chinese (Traditional, Taiwan)](../zh-TW/README.md) | [Croatian](../hr/README.md) | [Czech](../cs/README.md) | [Danish](../da/README.md) | [Dutch](../nl/README.md) | [Estonian](../et/README.md) | [Finnish](../fi/README.md) | [French](../fr/README.md) | [German](../de/README.md) | [Greek](../el/README.md) | [Hebrew](../he/README.md) | [Hindi](../hi/README.md) | [Hungarian](../hu/README.md) | [Indonesian](../id/README.md) | [Italian](../it/README.md) | [Japanese](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korean](../ko/README.md) | [Lithuanian](../lt/README.md) | [Malay](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigerian Pidgin](../pcm/README.md) | [Norwegian](../no/README.md) | [Persian (Farsi)](../fa/README.md) | [Polish](../pl/README.md) | [Portuguese (Brazil)](./README.md) | [Portuguese (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romanian](../ro/README.md) | [Russian](../ru/README.md) | [Serbian (Cyrillic)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenian](../sl/README.md) | [Spanish](../es/README.md) | [Swahili](../sw/README.md) | [Swedish](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turkish](../tr/README.md) | [Ukrainian](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamese](../vi/README.md)

> **Prefer to Clone Locally?**
>
> This repository includes many language translations, which can significantly increase download size. To clone without translations, use sparse checkout:
>
> ```bash
> git clone --filter=blob:none --sparse https://github.com/org/repo.git
> cd repo
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```

<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->
````

Personalize a URL do repositório de sparse-checkout durante a tradução:

```bash
translate -l "ko" --repo-url "https://github.com/org/repo.git"
```

Se os marcadores estiverem presentes, o Co-op Translator poderá atualizar a tabela gerada quando idiomas forem adicionados ou alterados.

Em um README existente, você pode adicionar a atribuição opcional e o link para começar acima dos marcadores da tabela de idiomas, sem substituir os links de idiomas nem outro conteúdo. Aponte os links de idiomas compatíveis para o [guia do idioma atual](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md).