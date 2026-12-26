# Modello di README per le lingue

Co-op Translator può gestire una tabella delle lingue nel README dei repository che pubblicano contenuti tradotti.

Usa i marcatori seguenti se vuoi che Co-op Translator sostituisca l’intera sezione a ogni esecuzione della traduzione. Rimuovi i marcatori se preferisci gestire manualmente un sottoinsieme personalizzato.

L’attribuzione e il link introduttivo sopra i marcatori sono facoltativi. Aiutano i lettori a scoprire come vengono gestite le traduzioni e come tradurre i propri repository. Lasciali fuori dai marcatori, così gli aggiornamenti della tabella delle lingue li conserveranno. Quando aggiorni un altro repository, segui le relative linee guida per i contributi e lascia che siano i manutentori a decidere se includere questo testo.

````markdown
### Multi-Language Support

#### Supported by [Co-op Translator](https://github.com/Azure/co-op-translator)

Maintain your own documentation? [Start with one README and one language](https://github.com/Azure/co-op-translator/blob/main/docs/github-actions.md#your-first-readme-translation-pr).

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabic](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarian](../bg/README.md) | [Burmese (Myanmar)](../my/README.md) | [Chinese (Simplified)](../zh-CN/README.md) | [Chinese (Traditional, Hong Kong)](../zh-HK/README.md) | [Chinese (Traditional, Macau)](../zh-MO/README.md) | [Chinese (Traditional, Taiwan)](../zh-TW/README.md) | [Croatian](../hr/README.md) | [Czech](../cs/README.md) | [Danish](../da/README.md) | [Dutch](../nl/README.md) | [Estonian](../et/README.md) | [Finnish](../fi/README.md) | [French](../fr/README.md) | [German](../de/README.md) | [Greek](../el/README.md) | [Hebrew](../he/README.md) | [Hindi](../hi/README.md) | [Hungarian](../hu/README.md) | [Indonesian](../id/README.md) | [Italian](./README.md) | [Japanese](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korean](../ko/README.md) | [Lithuanian](../lt/README.md) | [Malay](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigerian Pidgin](../pcm/README.md) | [Norwegian](../no/README.md) | [Persian (Farsi)](../fa/README.md) | [Polish](../pl/README.md) | [Portuguese (Brazil)](../pt-BR/README.md) | [Portuguese (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romanian](../ro/README.md) | [Russian](../ru/README.md) | [Serbian (Cyrillic)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenian](../sl/README.md) | [Spanish](../es/README.md) | [Swahili](../sw/README.md) | [Swedish](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turkish](../tr/README.md) | [Ukrainian](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamese](../vi/README.md)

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

Personalizza l’URL del repository sparse-checkout durante la traduzione:

```bash
translate -l "ko" --repo-url "https://github.com/org/repo.git"
```

Se i marcatori sono presenti, Co-op Translator può aggiornare la tabella generata quando vengono aggiunte o modificate delle lingue.

Per un README esistente, puoi aggiungere l’attribuzione facoltativa e il link introduttivo sopra i marcatori della tabella delle lingue, senza sostituire i link alle lingue o altri contenuti. Indirizza i link alle lingue supportate alla [guida per la lingua corrente](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md).