# Plantilla de idiomas del README

Co-op Translator puede mantener una tabla de idiomas en el README de los repositorios que publican contenido traducido.

Usa los marcadores siguientes si quieres que Co-op Translator reemplace toda la sección en cada ejecución de traducción. Elimina los marcadores si prefieres mantener manualmente un subconjunto personalizado.

La atribución y el enlace para empezar que aparecen encima de los marcadores son opcionales. Ayudan a los lectores a descubrir cómo se mantienen las traducciones y cómo traducir sus propios repositorios. Déjalos fuera de los marcadores para que las actualizaciones de la tabla de idiomas los conserven. Al actualizar otro repositorio, sigue sus pautas de contribución y deja que sus responsables decidan si incluyen este texto.

````markdown
### Multi-Language Support

#### Supported by [Co-op Translator](https://github.com/Azure/co-op-translator)

Maintain your own documentation? [Start with one README and one language](https://github.com/Azure/co-op-translator/blob/main/docs/github-actions.md#your-first-readme-translation-pr).

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabic](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarian](../bg/README.md) | [Burmese (Myanmar)](../my/README.md) | [Chinese (Simplified)](../zh-CN/README.md) | [Chinese (Traditional, Hong Kong)](../zh-HK/README.md) | [Chinese (Traditional, Macau)](../zh-MO/README.md) | [Chinese (Traditional, Taiwan)](../zh-TW/README.md) | [Croatian](../hr/README.md) | [Czech](../cs/README.md) | [Danish](../da/README.md) | [Dutch](../nl/README.md) | [Estonian](../et/README.md) | [Finnish](../fi/README.md) | [French](../fr/README.md) | [German](../de/README.md) | [Greek](../el/README.md) | [Hebrew](../he/README.md) | [Hindi](../hi/README.md) | [Hungarian](../hu/README.md) | [Indonesian](../id/README.md) | [Italian](../it/README.md) | [Japanese](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korean](../ko/README.md) | [Lithuanian](../lt/README.md) | [Malay](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigerian Pidgin](../pcm/README.md) | [Norwegian](../no/README.md) | [Persian (Farsi)](../fa/README.md) | [Polish](../pl/README.md) | [Portuguese (Brazil)](../pt-BR/README.md) | [Portuguese (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romanian](../ro/README.md) | [Russian](../ru/README.md) | [Serbian (Cyrillic)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenian](../sl/README.md) | [Spanish](./README.md) | [Swahili](../sw/README.md) | [Swedish](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turkish](../tr/README.md) | [Ukrainian](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamese](../vi/README.md)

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

Personaliza la URL del repositorio de sparse-checkout durante la traducción:

```bash
translate -l "ko" --repo-url "https://github.com/org/repo.git"
```

Si los marcadores están presentes, Co-op Translator puede actualizar la tabla generada cuando se agreguen o cambien idiomas.

En un README existente, puedes agregar la atribución opcional y el enlace para empezar encima de los marcadores de la tabla de idiomas, sin reemplazar los enlaces a idiomas ni ningún otro contenido. Dirige los enlaces a los idiomas admitidos a la [guía del idioma actual](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md).