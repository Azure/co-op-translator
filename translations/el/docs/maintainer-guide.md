# Οδηγός συντήρησης

Αυτή η σελίδα συνοψίζει τον τρόπο με τον οποίο συνδέονται μεταξύ τους το API, το CLI και ο ιστότοπος τεκμηρίωσης.

## Όριο δημόσιου API

Το σταθερό Python API εξάγεται από:

```python
co_op_translator.api
```

Το δημόσιο API οργανώνεται σε βοηθητικές λειτουργίες μετάφρασης περιεχομένου, βοηθητικές λειτουργίες επανεγγραφής διαδρομών, ενορχήστρωση έργων και αναθεώρηση:

```python
from co_op_translator.api import (
    ImageTranslationOptions,
    MarkdownTranslationOptions,
    NotebookTranslationOptions,
    TranslationBaseline,
    TranslationStateProvider,
    TranslationUpdate,
    run_review,
    run_translation,
    rewrite_markdown_paths,
    rewrite_notebook_paths,
    translate_image_content,
    translate_markdown_content,
    translate_notebook_content,
    translate_project,
)
```

`TranslationStateProvider` είναι το όριο διατήρησης για ενσωματώσεις φιλοξενούμενων υπηρεσιών.
Πρέπει να διατηρεί τα υποψήφια αποτελέσματα που δημιουργούνται ξεχωριστά από τις αποδεκτές βάσεις αναφοράς, ώστε μια
μη συγχωνευμένη μετάφραση να μην μπορεί να γίνει η πηγή αλήθειας.

Κατά την προσθήκη νέων δημόσιων API, ενημερώστε:

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- τις σχετικές δοκιμές API στο `tests/co_op_translator/`όπως το `test_api.py` ή το `test_review_api.py`

Αποφύγετε να τεκμηριώνετε τα χαμηλότερου επιπέδου `core` modules ως σταθερό API, εκτός αν το έργο προτίθεται να τα υποστηρίζει άμεσα.

## Σημεία εισόδου CLI

Το πακέτο ορίζει τα ακόλουθα σενάρια Poetry:

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` δρομολογεί με βάση το όνομα του σεναρίου:

- `translate` καλεί `co_op_translator.cli.translate.translate_command`
- `evaluate` καλεί `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` καλεί `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` καλεί `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` παρακάμπτει `__main__.py` και καλεί `co_op_translator.mcp.server:main` απευθείας.

Κατά την προσθήκη ή την αλλαγή επιλογών CLI, ενημερώστε:

- τη σχετική `src/co_op_translator/cli/*.py` εντολή
- `docs/cli.md`
- τις δοκιμές που σχετίζονται με το CLI, αν αλλάξει η συμπεριφορά

## Διακομιστής MCP

Ο διακομιστής MCP υλοποιείται στο:

```python
co_op_translator.mcp.server
```

Ο διακομιστής περιβάλλει σκόπιμα το δημόσιο Python API αντί να καλεί τα χαμηλότερου επιπέδου `core` modules. Διατηρήστε αυτό το όριο, ώστε οι πελάτες MCP, οι καλούντες Python και το CLI να έχουν την ίδια συμπεριφορά.

Κατά την προσθήκη ή την αλλαγή εργαλείων MCP, ενημερώστε:

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` αν αλλάξει η επιφάνεια του δημόσιου API

Τα εργαλεία μετάφρασης του αποθετηρίου μπορούν να κληθούν από μοντέλα μέσω MCP και μπορούν να γράψουν σε πολλά αρχεία. Διατηρήστε το `dry_run=True` ως προεπιλογή και απαιτήστε `confirm_write=True` πριν από τη μετάφραση έργου χωρίς δοκιμαστική εκτέλεση.

## Ροή μετάφρασης

Η συνοπτική ροή μετάφρασης έργου είναι η εξής:

1. Αναλύστε τα ορίσματα CLI ή τις παραμέτρους API.
2. Επικυρώστε τη διαμόρφωση LLM με `LLMConfig`.
3. Επικυρώστε τον διαμορφωμένο πάροχο εικόνων όταν έχει επιλεγεί η μετάφραση εικόνων.
4. Κανονικοποιήστε τους κωδικούς γλωσσών.
5. Εντοπίστε ψευδώνυμα παλαιού τύπου για φακέλους γλωσσών.
6. Εκτιμήστε τον όγκο της μετάφρασης.
7. Ενημερώστε τις ενότητες γλωσσών του README/και των μαθημάτων, όπου εφαρμόζεται.
8. Αναθέστε τη μετάφραση του έργου στο `ProjectTranslator`.
9. `ProjectTranslator` αναθέτει την επεξεργασία αρχείων στο `TranslationManager`.

`TranslationManager` συντίθεται από εξειδικευμένα mixins τύπων αρχείων:

- `ProjectMarkdownTranslationMixin` χειρίζεται την ανάγνωση αρχείων Markdown, τη μετάφραση περιεχομένου, την επανεγγραφή διαδρομών, τα μεταδεδομένα, τις αποποιήσεις ευθύνης και την εγγραφή αρχείων.
- `ProjectNotebookTranslationMixin` χειρίζεται την ανάγνωση αρχείων notebook, τη μετάφραση κελιών Markdown, την επανεγγραφή διαδρομών, τα μεταδεδομένα, τις αποποιήσεις ευθύνης και την εγγραφή αρχείων.
- `ProjectImageTranslationMixin` χειρίζεται τον εντοπισμό εικόνων, την εξαγωγή κειμένου/τη μετάφραση, την εγγραφή αποδομένων εικόνων και τα μεταδεδομένα.

Τα API περιεχομένου χαμηλότερου επιπέδου παραλείπουν τη ροή εργασίας του έργου:

1. `translate_markdown_content` και `translate_notebook_content` μεταφράζουν μόνο περιεχόμενο που βρίσκεται στη μνήμη.
2. `translate_image_content` μεταφράζει κείμενο σε μία εικόνα και επιστρέφει ένα αντικείμενο αποδομένης εικόνας.
3. `rewrite_markdown_paths` και `rewrite_notebook_paths` είναι ρητά βοηθητικά εργαλεία μετεπεξεργασίας. Δεν εκτελούν μετάφραση ούτε εγγραφές στο έργο.

## Ροή αναθεώρησης

Η ντετερμινιστική ροή αναθεώρησης είναι η εξής:

1. Αναλύστε τα ορίσματα CLI ή τις παραμέτρους API.
2. Κανονικοποιήστε τους ζητούμενους κωδικούς γλωσσών.
3. Δημιουργήστε έναν ή περισσότερους στόχους αναθεώρησης από `root_dir`, `root_dirs`, ή `groups`.
4. Προαιρετικά, περιορίστε τα αρχεία προέλευσης με `--changed-from`.
5. Εκτελέστε ντετερμινιστικούς ελέγχους για τη δομή, την επικαιρότητα των μεταφράσεων, την ακεραιότητα του Markdown και τις τοπικές διαδρομές/εικόνων.
6. Εκτυπώστε είτε απλό κείμενο είτε Markdown με μορφοποίηση GitHub.
7. Τερματίστε με αποτυχία όταν εντοπιστούν σφάλματα κατά την αναθεώρηση.

Η ροή αναθεώρησης δεν απαιτεί κλειδιά API και παραμένει διαθέσιμη για τοπικούς ελέγχους ή για προαιρετική χρήση στο CI των καταναλωτών. Αυτό το αποθετήριο δεν εκτελεί `co-op-review` αυτόματα σε κάθε αίτημα έλξης.

## Ενημέρωση καρφιτσωμένων εξαρτήσεων

Αφού αλλάξετε μια εξάρτηση στο `pyproject.toml`, εκτελέστε `poetry lock` και δημιουργήστε ξανά και τα δύο αρχεία εξαγωγής με το `poetry-plugin-export`. Διατηρήστε τα hash SHA-256.

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

Διατηρήστε το `az-ai-healthcheck[vision]` και το `pyjwt[crypto]` στο `requirements.txt` αν ο εξαγωγέας παραλείψει τα πρόσθετα ονόματα. Εκτελέστε το `python -m pytest tests/test_dependency_manifests.py` για να ελέγξετε τις εκδόσεις, τα hash και τα πρόσθετα σε σχέση με το αρχείο κλειδώματος.

Τα περιβάλλοντα bootstrap για τα build, τα docs και το Poetry έχουν ξεχωριστά `requirements-*.in` αρχεία. Για να ανανεώσετε ένα από αυτά, εκτελέστε την εντολή στην αντίστοιχη `.txt` κεφαλίδα με `--upgrade`. Η εργασία fuzz χρησιμοποιεί το wheel Linux x86-64 για Python 3.12 στο `requirements-fuzz.txt`.

## Ιστότοπος τεκμηρίωσης

Ο ιστότοπος τεκμηρίωσης διαμορφώνεται από:

```text
mkdocs.yml
requirements-docs.txt
docs/
```

Ο `docs/` κατάλογος είναι η κανονική πηγή τεκμηρίωσης. Μην προσθέτετε νέους οδηγούς για τελικούς χρήστες έξω από αυτόν τον κατάλογο, εκτός αν το έργο εισάγει σκόπιμα μια ακόμη δημοσιευμένη ενότητα τεκμηρίωσης.

Δημιουργία τοπικά:

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

Τοπική προεπισκόπηση:

```bash
python -m mkdocs serve
```

Ο δημιουργημένος ιστότοπος γράφεται στο `site/`, το οποίο αγνοείται από το git.

## Ροή εργασίας GitHub Pages

`.github/workflows/docs.yml` δημιουργεί τον ιστότοπο στα αιτήματα έλξης και τον αναπτύσσει κατά τις προωθήσεις στο `main`.

Η ροή εργασίας εγκαθιστά:

```bash
pip install --require-hashes -r requirements-docs.txt
```

Η ροή εργασίας των docs εγκαθιστά μόνο την αλυσίδα εργαλείων τεκμηρίωσης. `mkdocs.yml` δείχνει `mkdocstrings` στο `src/` ώστε να είναι δυνατή η απόδοση σελίδων δημόσιου API από το δέντρο πηγαίου κώδικα χωρίς να εγκατασταθεί ολόκληρο το σύνολο εξαρτήσεων χρόνου εκτέλεσης. Αν στο μέλλον τα API docs απαιτούν εισαγωγή προαιρετικών παρόχων χρόνου εκτέλεσης κατά τη δημιουργία, ενημερώστε μαζί και τα δύο `.github/workflows/docs.yml` και αυτόν τον οδηγό.

## Πρότυπα ποιότητας τεκμηρίωσης

Πριν από τη συγχώνευση αλλαγών στην τεκμηρίωση, εκτελέστε:

```bash
python -m mkdocs build --strict
git diff --check
```

Χρησιμοποιήστε αυστηρές διαδικασίες build, ώστε οι κατεστραμμένοι σύνδεσμοι, οι μη έγκυρες καταχωρίσεις πλοήγησης και τα προβλήματα απόδοσης API να εντοπίζονται εγκαίρως.