# Αποθετήρια Microsoft Beginners

Αυτή η σελίδα απευθύνεται στους συντηρητές αποθετηρίων Microsoft «For Beginners» που χρησιμοποιούν την κοινόχρηστη ενότητα «Other Courses» του README.

Οι περισσότεροι χρήστες του Co-op Translator δεν χρειάζονται αυτήν τη σελίδα.

## Αυτόματος συγχρονισμός της ενότητας Other Courses

Προσθέστε αυτούς τους δείκτες γύρω από την ενότητα «Other Courses» στο README σας:

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

Κάθε φορά που εκτελείται το Co-op Translator μέσω CLI ή GitHub Actions, αντικαθιστά το περιεχόμενο ανάμεσα στους δείκτες με το ενσωματωμένο πρότυπο.

## Ενημέρωση του κοινόχρηστου προτύπου

Η πηγή του προτύπου βρίσκεται στη διεύθυνση:

```text
src/co_op_translator/templates/other_courses.md
```

Για να ενημερώσετε το κοινόχρηστο περιεχόμενο:

1. Επεξεργαστείτε το πρότυπο.
2. Υποβάλετε ένα αίτημα έλξης στο Co-op Translator.
3. Αφού δημοσιευτεί η αλλαγή, εκτελέστε το Co-op Translator στο αποθετήριο-στόχο.

## Επισήμανση για το Sparse Checkout

Τα μεγάλα αποθετήρια μαθημάτων μπορεί να απαιτούν σημαντικούς πόρους για την κλωνοποίησή τους, όταν περιλαμβάνουν πολλά μεταφρασμένα αποτελέσματα. Μπορείτε να συμπεριλάβετε αυτήν την επισήμανση στις ενότητες γλωσσών που δημιουργούνται:

```markdown
> **Prefer to Clone Locally?**
>
> This repository includes many language translations, which can significantly increase download size. To clone without translations, use sparse checkout:
>
> ```bash
> git clone --filter=blob:none --sparse https://github.com/org/repo.git
> cd repo
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
```