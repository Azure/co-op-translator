# Modèle de langues du README

Co-op Translator peut gérer un tableau des langues dans un README pour les dépôts qui publient du contenu traduit.

Utilisez les marqueurs ci-dessous si vous souhaitez que Co-op Translator remplace toute la section à chaque traduction. Supprimez les marqueurs si vous préférez gérer manuellement un sous-ensemble personnalisé.

La mention d’attribution et le lien de démarrage situés au-dessus des marqueurs sont facultatifs. Ils aident les lecteurs à comprendre comment les traductions sont gérées et comment traduire leurs propres dépôts. Gardez-les en dehors des marqueurs afin que les mises à jour du tableau des langues les préservent. Lorsque vous mettez à jour un autre dépôt, suivez ses consignes de contribution et laissez ses responsables décider s’ils souhaitent inclure ce texte.

````markdown
### Multi-Language Support

#### Supported by [Co-op Translator](https://github.com/Azure/co-op-translator)

Maintain your own documentation? [Start with one README and one language](https://github.com/Azure/co-op-translator/blob/main/docs/github-actions.md#your-first-readme-translation-pr).

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabic](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarian](../bg/README.md) | [Burmese (Myanmar)](../my/README.md) | [Chinese (Simplified)](../zh-CN/README.md) | [Chinese (Traditional, Hong Kong)](../zh-HK/README.md) | [Chinese (Traditional, Macau)](../zh-MO/README.md) | [Chinese (Traditional, Taiwan)](../zh-TW/README.md) | [Croatian](../hr/README.md) | [Czech](../cs/README.md) | [Danish](../da/README.md) | [Dutch](../nl/README.md) | [Estonian](../et/README.md) | [Finnish](../fi/README.md) | [French](./README.md) | [German](../de/README.md) | [Greek](../el/README.md) | [Hebrew](../he/README.md) | [Hindi](../hi/README.md) | [Hungarian](../hu/README.md) | [Indonesian](../id/README.md) | [Italian](../it/README.md) | [Japanese](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korean](../ko/README.md) | [Lithuanian](../lt/README.md) | [Malay](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigerian Pidgin](../pcm/README.md) | [Norwegian](../no/README.md) | [Persian (Farsi)](../fa/README.md) | [Polish](../pl/README.md) | [Portuguese (Brazil)](../pt-BR/README.md) | [Portuguese (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romanian](../ro/README.md) | [Russian](../ru/README.md) | [Serbian (Cyrillic)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenian](../sl/README.md) | [Spanish](../es/README.md) | [Swahili](../sw/README.md) | [Swedish](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turkish](../tr/README.md) | [Ukrainian](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamese](../vi/README.md)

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

Personnalisez l’URL du dépôt sparse-checkout pendant la traduction :

```bash
translate -l "ko" --repo-url "https://github.com/org/repo.git"
```

Si les marqueurs sont présents, Co-op Translator peut mettre à jour le tableau généré lorsque des langues sont ajoutées ou modifiées.

Pour un README existant, vous pouvez ajouter la mention d’attribution et le lien de démarrage facultatifs au-dessus des marqueurs du tableau des langues, sans remplacer les liens vers les langues ni aucun autre contenu. Faites pointer les liens vers les langues prises en charge vers le [guide de la langue actuelle](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md).