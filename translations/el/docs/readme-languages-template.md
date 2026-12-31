# Πρότυπο γλωσσών README

Το Co-op Translator μπορεί να διατηρεί έναν πίνακα γλωσσών README για αποθετήρια που δημοσιεύουν μεταφρασμένο περιεχόμενο.

Χρησιμοποιήστε τους παρακάτω δείκτες όταν θέλετε το Co-op Translator να αντικαθιστά ολόκληρη την ενότητα σε κάθε εκτέλεση μετάφρασης. Αφαιρέστε τους δείκτες αν προτιμάτε να διατηρείτε χειροκίνητα ένα προσαρμοσμένο υποσύνολο.

Η αναφορά συντελεστών και ο σύνδεσμος έναρξης που βρίσκονται πάνω από τους δείκτες είναι προαιρετικά. Βοηθούν τους αναγνώστες να μάθουν πώς συντηρούνται οι μεταφράσεις και πώς να μεταφράσουν τα δικά τους αποθετήρια. Διατηρήστε τα έξω από τους δείκτες, ώστε οι ενημερώσεις του πίνακα γλωσσών να τα διατηρούν. Όταν ενημερώνετε ένα άλλο αποθετήριο, ακολουθήστε τις οδηγίες συνεισφοράς του και αφήστε τους συντηρητές του να επιλέξουν αν θα συμπεριλάβουν αυτό το κείμενο.

````markdown
### Multi-Language Support

#### Supported by [Co-op Translator](https://github.com/Azure/co-op-translator)

Maintain your own documentation? [Start with one README and one language](https://github.com/Azure/co-op-translator/blob/main/docs/github-actions.md#your-first-readme-translation-pr).

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabic](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarian](../bg/README.md) | [Burmese (Myanmar)](../my/README.md) | [Chinese (Simplified)](../zh-CN/README.md) | [Chinese (Traditional, Hong Kong)](../zh-HK/README.md) | [Chinese (Traditional, Macau)](../zh-MO/README.md) | [Chinese (Traditional, Taiwan)](../zh-TW/README.md) | [Croatian](../hr/README.md) | [Czech](../cs/README.md) | [Danish](../da/README.md) | [Dutch](../nl/README.md) | [Estonian](../et/README.md) | [Finnish](../fi/README.md) | [French](../fr/README.md) | [German](../de/README.md) | [Greek](./README.md) | [Hebrew](../he/README.md) | [Hindi](../hi/README.md) | [Hungarian](../hu/README.md) | [Indonesian](../id/README.md) | [Italian](../it/README.md) | [Japanese](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korean](../ko/README.md) | [Lithuanian](../lt/README.md) | [Malay](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigerian Pidgin](../pcm/README.md) | [Norwegian](../no/README.md) | [Persian (Farsi)](../fa/README.md) | [Polish](../pl/README.md) | [Portuguese (Brazil)](../pt-BR/README.md) | [Portuguese (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romanian](../ro/README.md) | [Russian](../ru/README.md) | [Serbian (Cyrillic)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenian](../sl/README.md) | [Spanish](../es/README.md) | [Swahili](../sw/README.md) | [Swedish](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turkish](../tr/README.md) | [Ukrainian](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamese](../vi/README.md)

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

Εξατομικεύστε τη διεύθυνση URL του αποθετηρίου sparse-checkout κατά τη μετάφραση:

```bash
translate -l "ko" --repo-url "https://github.com/org/repo.git"
```

Αν υπάρχουν οι δείκτες, το Co-op Translator μπορεί να ενημερώνει τον πίνακα που δημιουργήθηκε όταν προστίθενται ή αλλάζουν γλώσσες.

Σε ένα υπάρχον README, μπορείτε να προσθέσετε την προαιρετική αναφορά συντελεστών και τον σύνδεσμο έναρξης πάνω από τους δείκτες του πίνακα γλωσσών, χωρίς να αντικαταστήσετε τους συνδέσμους γλωσσών ή άλλο περιεχόμενό του. Ορίστε τους συνδέσμους των υποστηριζόμενων γλωσσών να οδηγούν στον [οδηγό της τρέχουσας γλώσσας](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md).