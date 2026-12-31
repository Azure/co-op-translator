# README-Sprachvorlage

Co-op Translator kann eine README-Sprachtabelle für Repositories pflegen, die übersetzte Inhalte veröffentlichen.

Verwende die folgenden Markierungen, wenn Co-op Translator bei jedem Übersetzungslauf den gesamten Abschnitt ersetzen soll. Entferne die Markierungen, wenn du lieber manuell eine benutzerdefinierte Teilmenge pflegen möchtest.

Der Hinweis auf die Urheberschaft und der Link für den Einstieg oberhalb der Markierungen sind optional. Sie helfen Leserinnen und Lesern dabei, zu erfahren, wie Übersetzungen gepflegt werden und wie sie ihre eigenen Repositories übersetzen können. Belasse sie außerhalb der Markierungen, damit Aktualisierungen der Sprachtabelle sie erhalten. Wenn du ein anderes Repository aktualisierst, befolge dessen Richtlinien für Beiträge und überlasse es den Maintainerinnen und Maintainers, zu entscheiden, ob dieser Text aufgenommen werden soll.

````markdown
### Multi-Language Support

#### Supported by [Co-op Translator](https://github.com/Azure/co-op-translator)

Maintain your own documentation? [Start with one README and one language](https://github.com/Azure/co-op-translator/blob/main/docs/github-actions.md#your-first-readme-translation-pr).

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabic](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarian](../bg/README.md) | [Burmese (Myanmar)](../my/README.md) | [Chinese (Simplified)](../zh-CN/README.md) | [Chinese (Traditional, Hong Kong)](../zh-HK/README.md) | [Chinese (Traditional, Macau)](../zh-MO/README.md) | [Chinese (Traditional, Taiwan)](../zh-TW/README.md) | [Croatian](../hr/README.md) | [Czech](../cs/README.md) | [Danish](../da/README.md) | [Dutch](../nl/README.md) | [Estonian](../et/README.md) | [Finnish](../fi/README.md) | [French](../fr/README.md) | [German](./README.md) | [Greek](../el/README.md) | [Hebrew](../he/README.md) | [Hindi](../hi/README.md) | [Hungarian](../hu/README.md) | [Indonesian](../id/README.md) | [Italian](../it/README.md) | [Japanese](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korean](../ko/README.md) | [Lithuanian](../lt/README.md) | [Malay](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigerian Pidgin](../pcm/README.md) | [Norwegian](../no/README.md) | [Persian (Farsi)](../fa/README.md) | [Polish](../pl/README.md) | [Portuguese (Brazil)](../pt-BR/README.md) | [Portuguese (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romanian](../ro/README.md) | [Russian](../ru/README.md) | [Serbian (Cyrillic)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenian](../sl/README.md) | [Spanish](../es/README.md) | [Swahili](../sw/README.md) | [Swedish](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turkish](../tr/README.md) | [Ukrainian](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamese](../vi/README.md)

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

Passe die Repository-URL für den Sparse-Checkout während der Übersetzung an:

```bash
translate -l "ko" --repo-url "https://github.com/org/repo.git"
```

Wenn die Markierungen vorhanden sind, kann Co-op Translator die generierte Tabelle aktualisieren, sobald Sprachen hinzugefügt oder geändert werden.

Bei einer vorhandenen README kannst du den optionalen Hinweis auf die Urheberschaft und den Link für den Einstieg oberhalb der Markierungen der Sprachtabelle hinzufügen, ohne die Sprachlinks oder andere Inhalte zu ersetzen. Verweise Links zu unterstützten Sprachen auf den [aktuellen Sprachleitfaden](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md).