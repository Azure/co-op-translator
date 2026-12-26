# Εντολές ροής εργασίας

Εκτελέστε εντολές με το περιβάλλον Python του έργου και από τη ρίζα του πηγαίου κώδικα,
εκτός αν καθορίζεται ρητά μια ρίζα. Αντικαταστήστε τις γλώσσες του παραδείγματος με την
επιλογή του χρήστη.

## Μετάφραση και συγχρονισμός αποθετηρίου

Για Markdown και σημειωματάρια στην προεπιλεγμένη `translations/<lang>/` διάταξη:

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

Χρησιμοποιήστε μόνο `-md` όταν τα σημειωματάρια είναι εκτός πεδίου εφαρμογής. Χωρίς σημαία τύπου περιεχομένου,
η μετάφραση περιλαμβάνει εικόνες και απαιτεί ρύθμιση του Vision.
Το CLI ελέγχου εξετάζει μαζί αρχεία Markdown και σημειωματάρια· χρησιμοποιήστε `run_review` με
ρητούς τύπους όταν χρειάζεται πιο περιορισμένος έλεγχος. Ο έλεγχος επιστρέφει μη μηδενικό κωδικό εξόδου
ή εγείρει `RuntimeError` Εξετάστε
τα αναφερόμενα ζητήματα προτού θεωρήσετε ότι πρόκειται για αποτυχία εκτέλεσης.

Η δεύτερη εντολή πραγματοποιεί κλήσεις στον πάροχο και εγγράφει αρχεία. Η συνήθης ενορχήστρωση
μπορεί επίσης να ενημερώσει τους πίνακες γλωσσών του README, να μετεγκαταστήσει παλιούς φακέλους γλωσσών και να
καθαρίσει ορφανές μεταφράσεις. Εξετάστε τις τελικές διαφορές. `-y` καταργεί τις διαδραστικές
προτροπές· δεν διευρύνει την εξουσιοδότηση του χρήστη.

Η δομημένη πρόοδος χρησιμοποιεί `co-op.translation.event.v1`. Διαβάστε `type`, `stage_key`,
`language`, `current_path`, `completed`, και `total` όταν υπάρχουν. Οι μετρήσεις είναι
ειδικές ανά στάδιο. Εξετάστε τα σφάλματα και τον τελικό έλεγχο, όχι μόνο το τελευταίο συμβάν.
`--dry-run` δεν δημιουργεί αρχείο συμβάντων.

Για προσαρμοσμένες διατάξεις, χρησιμοποιήστε το δημόσιο API. Αυτό λειτουργεί χωρίς εξάρτηση από νεότερες
σημαίες καταλόγου εξόδου του CLI:

```python
from co_op_translator.api import run_review, run_translation

settings = dict(
    language_codes="ko ja",
    root_dir="./docs",
    translations_dir="i18n",
    markdown=True,
)
run_translation(**settings, dry_run=True)
# After checking the preview, run these in the same environment:
run_translation(**settings, json_events_path="translation-events.ndjson")
run_translation(**settings, dry_run=True)
run_review(**settings)
```

Εξετάστε προσεκτικά τις προσαρμοσμένες διατάξεις: αν ένας διαγνωστικός έλεγχος αντιμετωπίζει τις παραγόμενες μεταφράσεις
ως αρχεία προέλευσης, εξετάστε τους κανόνες εντοπισμού και εξαιρέσεων προτού ερμηνεύσετε τον αριθμό.
Μη διαγράφετε μεταφράσεις και μην καταστέλλετε μια ολόκληρη κατηγορία προειδοποιήσεων για να περάσει ο έλεγχος.

Για υπάρχον MCP, καλέστε `run_translation` με τις ίδιες ρυθμίσεις και
`dry_run=true`. Για να εκτελέσετε ήδη εγκεκριμένες εργασίες, ορίστε `dry_run=false` και
`confirm_write=true`. Εξετάστε `ok`, `error`, και `events`. Χρησιμοποιήστε `run_review`
στη συνέχεια. Τα ονόματα των εργαλείων ενδέχεται να έχουν χώρο ονομάτων ειδικό για τον κεντρικό υπολογιστή.

## Markdown με υποβοήθηση πράκτορα

Το δημόσιο API Python και το MCP χρησιμοποιούν το ίδιο συμβόλαιο προετοιμασίας/και ολοκλήρωσης. Με Python,
αποθηκεύστε την εργασία και τα μεταφρασμένα τμήματα ως JSON UTF-8 έξω από τη σάρωση του πηγαίου κώδικα, αν
ξεχωριστές εντολές πρέπει να μοιράζονται την κατάσταση. Μην αποθηκεύετε την κατάσταση της εργασίας μόνο στη μνήμη
μεταξύ διεργασιών κελύφους.

```python
from co_op_translator.api import (
    start_markdown_agent_translation,
    finish_markdown_agent_translation,
)

job = start_markdown_agent_translation(
    document=source_text,
    language_code="ko",
    source_path="docs/guide.md",
)
# Read job["chunks"]. Translate each chunk["source"] using chunk["prompt"].
# Keep every placeholder exactly as returned. Use chunk["id"] as chunk_id.
translated_chunks = [
    {"chunk_id": chunk_id, "translated_text": translated_text}
    for chunk_id, translated_text in completed_translations
]
result = finish_markdown_agent_translation(job, translated_chunks)
# Inspect result["warnings"], then use result["content"].
```

`source_text` και `completed_translations` παραπάνω είναι το πρωτότυπο και οι πραγματικές
μεταφράσεις που παρέχονται από τον πράκτορα του κεντρικού υπολογιστή. Δεν αποτελούν αυτόματο βρόχο παρόχου.
Αν αλλάξουν οι σχετικές διαδρομές προορισμού, καλέστε `rewrite_markdown_paths`
πριν από την αποθήκευση και εξετάστε τα αναδιατυπωμένα παραδείγματα κώδικα:

```python
from co_op_translator.api import rewrite_markdown_paths

content = rewrite_markdown_paths(
    result["content"],
    source_path="docs/guide.md",
    target_path="translations/ko/docs/guide.md",
    policy={
        "language_code": "ko",
        "root_dir": ".",
        "translations_dir": "translations",
        "translation_types": ["markdown"],
    },
)
```

Με MCP, στείλτε ολόκληρο το πρωτότυπο `job` και τα μεταφρασμένα τμήματα στο
`finish_markdown_agent_translation`, και έπειτα γράψτε το επιστρεφόμενο `content`.

## Σημειωματάρια με υποβοήθηση πράκτορα

Χρησιμοποιήστε `start_notebook_agent_translation(notebook, language_code, source_path)` και
`finish_notebook_agent_translation(job, translated_chunks)` αντί γι' αυτά. Μεταφράστε
τα επιστρεφόμενα τμήματα κελιών Markdown. Διατηρήστε τα αναγνωριστικά κελιών, τον κώδικα, τις εξόδους, τους αριθμούς εκτελέσεων
και τα μεταδεδομένα του σημειωματάριου. Χρησιμοποιήστε `rewrite_notebook_paths` για αλλαγμένες διαδρομές.
Το αποτέλεσμα ολοκλήρωσης αποθηκεύει τη συμβολοσειρά JSON στο `result["notebook"]`· το Markdown
χρησιμοποιεί `result["content"]`. Εξετάστε `result["warnings"]`, αναλύστε το JSON του σημειωματάριου
και συγκρίνετε τα μη-Markdown κελιά με το πρωτότυπο.

## Ρυθμίσεις και τρέχουσα τεκμηρίωση αναφοράς

Χρησιμοποιήστε την υπάρχουσα ρύθμιση. Οι παρτίδες αποθετηρίου απαιτούν διαπιστευτήρια Azure OpenAI, OpenAI ή
Anthropic· για κείμενο εικόνων απαιτείται επίσης Azure AI Vision. Η λειτουργία πράκτορα κεντρικού υπολογιστή
παραπάνω δεν χρησιμοποιεί αυτά τα διαπιστευτήρια παρόχων.

- [Ρύθμιση παρόχου](https://azure.github.io/co-op-translator/configuration/)
- [API Python](https://azure.github.io/co-op-translator/api/)
- [Ρύθμιση MCP και εργαλεία](https://azure.github.io/co-op-translator/mcp/)
- [Αναφορά CLI](https://azure.github.io/co-op-translator/cli/)

Ανατρέξτε στη βοήθεια της εγκατεστημένης έκδοσης και σε αυτές τις αναφορές, όταν η συμπεριφορά διαφέρει.