# API Python

Το σταθερό δημόσιο API Python εξάγεται από το `co_op_translator.api`. Οι περισσότερες ενσωματώσεις χρησιμοποιούν μία από τις ακόλουθες ροές εργασίας:

| Σενάριο | Χρησιμοποιήστε το όταν | Κύρια API |
| --- | --- | --- |
| Μετάφραση μεμονωμένων αρχείων ή εγγράφων | Η εφαρμογή σας διαβάζει το αρχικό περιεχόμενο, καλεί το Co-op Translator για μετάφραση και αποφασίζει πού θα αποθηκεύσει το αποτέλεσμα. | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Προετοιμασία περιεχομένου για μετάφραση από host agent | Ο host MCP ή το μοντέλο της εφαρμογής σας θα μεταφράσει τα τμήματα, ενώ το Co-op Translator θα αναλάβει τον διαχωρισμό και την ανασύνθεσή τους. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Μετάφραση ολόκληρου αποθετηρίου | Θέλετε το API Python να λειτουργεί όπως το CLI και να αναλαμβάνει τον εντοπισμό, τις διαδρομές εξόδου, τα μεταδεδομένα, τον καθαρισμό και τις εγγραφές. | `run_translation` |

Οι περισσότερες μονάδες χαμηλότερου επιπέδου κάτω από το `core`, `config`, `review`, καθώς και το `utils` είναι λεπτομέρειες υλοποίησης που χρησιμοποιούνται από αυτά τα σημεία εισόδου του API.

Οι πελάτες MCP χρησιμοποιούν το ίδιο δημόσιο API μέσω του [Διακομιστής MCP](mcp.md). Χρησιμοποιήστε αυτήν τη σελίδα όταν καλείτε απευθείας την Python και τον οδηγό MCP όταν εκθέτετε το Co-op Translator σε έναν agent ή επεξεργαστή. Αν επιλέγετε μεταξύ CLI, API Python και MCP, ξεκινήστε από το [Επιλογή ροής εργασίας](workflows.md).

## Ροή API για πρώτη χρήση

Ξεκινήστε εδώ αν καλείτε το Co-op Translator από κώδικα Python:

1. Διαμορφώστε έναν πάροχο LLM όπως περιγράφεται στην ενότητα [Διαμόρφωση](configuration.md), εκτός αν απλώς προετοιμάζετε τμήματα Markdown ή notebook για μετάφραση από host agent.
2. Αποφασίστε αν η εφαρμογή σας διαχειρίζεται την είσοδο//έξοδο.
3. Χρησιμοποιήστε τα API περιεχομένου όταν η εφαρμογή σας διαβάζει και γράφει μεμονωμένα αρχεία.
4. Χρησιμοποιήστε το `run_translation` όταν το Co-op Translator πρέπει να επεξεργαστεί ένα αποθετήριο όπως το CLI.
5. Χρησιμοποιήστε το `run_review` μετά τη μετάφραση, αν χρειάζεστε ντετερμινιστικούς ελέγχους στον αυτοματισμό.

| Στόχος | API για να ξεκινήσετε |
| --- | --- |
| Μετάφραση μίας συμβολοσειράς ή ενός αρχείου Markdown | `translate_markdown_content` |
| Μετάφραση ενός payload notebook | `translate_notebook_content` |
| Μετάφραση μίας εικόνας | `translate_image_content` |
| Ανάθεση της μετάφρασης τμημάτων Markdown ή notebook σε host agent | `start_markdown_agent_translation` ή `start_notebook_agent_translation` |
| Επαναγραφή μεταφρασμένων συνδέσμων μετά την επιλογή διαδρομής εξόδου | `rewrite_markdown_paths` ή `rewrite_notebook_paths` |
| Μετάφραση ολόκληρου αποθετηρίου | `run_translation` |
| Έλεγχος μεταφρασμένου αποτελέσματος | `run_review` |

## Σενάριο 1: Μετάφραση μεμονωμένων αρχείων ή εγγράφων

Χρησιμοποιήστε αυτήν τη ροή εργασίας όταν έχετε ήδη ένα αρχείο, ένα buffer επεξεργαστή, ένα payload notebook, ένα αίτημα MCP ή είσοδο προσαρμοσμένης διοχέτευσης. Ο κώδικάς σας διαχειρίζεται την είσοδο//έξοδο:

1. Διαβάστε το αρχικό περιεχόμενο.
2. Καλέστε ένα API μετάφρασης περιεχομένου.
3. Προαιρετικά, καλέστε ένα API επαναγραφής διαδρομών αν το μεταφρασμένο περιεχόμενο πρόκειται να γραφτεί σε φάκελο μετάφρασης έργου.
4. Αποθηκεύστε ή επιστρέψτε το αποτέλεσμα από την εφαρμογή σας.

Τα API μετάφρασης περιεχομένου δεν εκτελούν εντοπισμό έργων, δεν γράφουν μεταδεδομένα, δεν προσθέτουν αποποιήσεις ευθύνης και δεν επαναγράφουν αυτόματα συνδέσμους.

### Αρχείο Markdown

```python
import asyncio
from pathlib import Path

from co_op_translator.api import (
    rewrite_markdown_paths,
    translate_markdown_content,
)


async def main() -> None:
    source_path = Path("docs/guide.md")
    target_path = Path("translations/ko/docs/guide.md")

    translated = await translate_markdown_content(
        source_path.read_text(encoding="utf-8"),
        "ko",
        {"source_path": source_path},
    )

    rewritten = rewrite_markdown_paths(
        translated,
        source_path=source_path,
        target_path=target_path,
        policy={
            "language_code": "ko",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["markdown", "images"],
        },
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten, encoding="utf-8")


asyncio.run(main())
```

Αν το μεταφρασμένο Markdown δεν θα βρίσκεται σε διάταξη έργου Co-op Translator, παραλείψτε το `rewrite_markdown_paths` και αποθηκεύστε απευθείας τη μεταφρασμένη συμβολοσειρά.

### Αρχείο notebook

```python
import asyncio
from pathlib import Path

from co_op_translator.api import (
    rewrite_notebook_paths,
    translate_notebook_content,
)


async def main() -> None:
    source_path = Path("docs/tutorial.ipynb")
    target_path = Path("translations/ja/docs/tutorial.ipynb")

    translated_json = await translate_notebook_content(
        source_path.read_text(encoding="utf-8"),
        "ja",
        {"source_path": source_path},
    )

    rewritten_json = rewrite_notebook_paths(
        translated_json,
        source_path=source_path,
        target_path=target_path,
        policy={
            "language_code": "ja",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["notebook", "images"],
        },
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten_json, encoding="utf-8")


asyncio.run(main())
```

`translate_notebook_content` μεταφράζει τα κελιά Markdown και διατηρεί τα μη-Markdown κελιά. Η επαναγραφή διαδρομών εφαρμόζεται μόνο στα κελιά Markdown.

### Αρχείο εικόνας

```python
from pathlib import Path

from co_op_translator.api import translate_image_content

source_path = Path("docs/images/hero.png")
target_path = Path("translated_images/fr/hero.png")

translated_image = translate_image_content(
    source_path,
    "fr",
    {
        "root_dir": ".",
        "fast_mode": False,
    },
)

target_path.parent.mkdir(parents=True, exist_ok=True)
translated_image.save(target_path)
```

`translate_image_content` διαβάζει την αρχική εικόνα και επιστρέφει ένα αποδοσμένο `PIL.Image.Image`. Δεν γράφει μεταδεδομένα μεταφρασμένης εικόνας.

## Σενάριο 2: Μετάφραση ολόκληρου αποθετηρίου

Χρησιμοποιήστε αυτήν τη ροή εργασίας όταν θέλετε το API Python να λειτουργεί όπως το `translate` CLI. `run_translation` εντοπίζει τα υποστηριζόμενα αρχεία, μεταφράζει επιλεγμένους τύπους περιεχομένου, επαναγράφει διαδρομές, γράφει αρχεία εξόδου, ενημερώνει μεταδεδομένα και εκτελεί εργασίες συντήρησης μετάφρασης, όπως καθαρισμό.

`run_translation` είναι το προτεινόμενο σημείο εισόδου για την ενορχήστρωση έργων. `translate_project` εξάγεται ως ψευδώνυμο συμβατότητας με την ίδια συμπεριφορά.

Μεταφράστε αρχεία Markdown του τρέχοντος αποθετηρίου στα κορεατικά και τα ιαπωνικά:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

Μεταφράστε μόνο notebook από μια συγκεκριμένη ρίζα έργου:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

Προεπισκόπηση του όγκου μετάφρασης χωρίς εγγραφή αρχείων:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

Χρησιμοποιήστε ρητές ρυθμίσεις προέλευσης, εξόδου, εντοπισμού και πλαισίου για εκτέλεση agent:

```python
run_translation(
    language_codes="ko ja",
    source="docs",
    output="docs/i18n",
    include=["guides/**/*.md"],
    exclude=["archive/**"],
    markdown=True,
    context_file="translation-context.md",
    dry_run=True,
    plan_json_path="artifacts/translation-plan.json",
)
```

`source` και `output` είναι ψευδώνυμα των `root_dir` και `translations_dir`.
Ο κοινόχρηστος επιλυτής διαδρομών εξαιρεί αυτόματα έναν κατάλογο εξόδου που βρίσκεται ένθετα
μέσα στην προέλευση. Μια συμβολοσειρά πλαισίου ή ένα αρχείο πλαισίου UTF-8 εισάγεται μετά
τους υποχρεωτικούς κανόνες διατήρησης σύνταξης και πριν από το αρχικό περιεχόμενο.

Μεταφράστε τα αρχεία κειμένου ταυτόχρονα σε κάθε στάδιο μετάφρασης:

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` πρέπει να είναι θετικός ακέραιος και η προεπιλεγμένη τιμή είναι `1`. Ορίζει το ανώτατο όριο των ενεργών εργασιών
αρχείου/και γλώσσας, συμπεριλαμβανομένων παρωχημένων μεταφράσεων και γλωσσών μόνο για README.
Οι εικόνες διατηρούν τον υπάρχοντα βαθμό ταυτόχρονης εκτέλεσής τους, ενώ οι ρίζες και οι ομάδες εξακολουθούν να εκτελούνται
διαδοχικά. Επιλέξτε όριο που να τηρεί τις ποσοστώσεις του παρόχου σας· αυτό δεν είναι περιοριστής ρυθμού
αιτημάτων ανά λεπτό. Τα αποτελέσματα παραμένουν συσχετισμένα με το αρχείο εισόδου τους
και/το αντίστοιχο ζεύγος γλωσσών, ακόμη κι αν οι εργασίες ολοκληρωθούν εκτός σειράς.

Καταγράψτε δομημένα συμβάντα προόδου για μια ενσωμάτωση:

```python
from co_op_translator.api import TranslationEvent, run_translation


def on_event(event: TranslationEvent) -> None:
    payload = event.to_dict()
    # Store payload in your job-event table or stream it to your UI.


run_translation(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    progress_callback=on_event,
)
```

Τα συμβάντα χρησιμοποιούν το εκδοσιοποιημένο σχήμα `co-op.translation.event.v1`. Οι ενσωματώσεις θα πρέπει να
βασίζονται σε σταθερά πεδία, όπως τα `type` και `stage_key`, και όχι σε κείμενο
κονσόλας που προορίζεται για τον χρήστη ή στο `stage_label`. Κάθε συμβάν περιλαμβάνει τα `schema`, `type`,
`run_id`, καθώς και τα `timestamp`· τα πεδία ανά τύπο περιλαμβάνουν αρχείο και γλώσσα,
μπλοκ επανάληψης και προσπάθεια, πρόοδο σταδίου, εκτιμήσεις και τελικούς αριθμούς μεταφρασμένων και
αποτυχημένων στοιχείων. Τα συμβάντα δεν περιέχουν διαπιστευτήρια παρόχου, προτροπές ή
περιεχόμενα μεταφρασμένων εγγράφων.

Όταν έχει οριστεί το `plan_json_path` , το πλάνο χρησιμοποιεί το
`co-op.translation.plan.v1`. Καταγράφει τις επιλυμένες διαδρομές, τα μοτίβα συμπερίληψης και εξαίρεσης,
τις γλώσσες, τα νέα/και τα παρωχημένα/ζεύγη αρχείου-γλώσσας, εκτιμήσεις και
αν απαιτείται πρόσβαση στον πάροχο. Ένα πλάνο πολλαπλών ριζών περιέχει έναν `plans`
πίνακα εγγραφών ανά ρίζα.

Μεταφράστε πολλές ρίζες περιεχομένου σε μία κλήση:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

Γράψτε τις μεταφράσεις σε ρητές ομάδες εξόδου:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ja",
    markdown=True,
    groups=[
        ("./course-a", "./localized/course-a"),
        ("./course-b", "./localized/course-b"),
    ],
)
```

Χρησιμοποιήστε ένα υποκατάστατο ανά γλώσσα όταν κάθε γλώσσα πρέπει να περιέχει έναν ένθετο υποκατάλογο:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    groups=[
        ("./course", "./translations/<lang>/course"),
    ],
)
```

Αν δεν έχει οριστεί κανένα από τα `markdown`, `notebook`ή `images` , το API μεταφράζει όλους τους υποστηριζόμενους τύπους: Markdown, notebook και εικόνες.

<a id="configure-markdown-recovery-models"></a>

**Διαμόρφωση μοντέλων ανάκτησης για Markdown**

Περάστε τα ονόματα ανάπτυξης από τον πρώτο διαμορφωμένο πόρο Azure OpenAI για να επιλέξετε
ένα κύριο μοντέλο και ένα μοντέλο ανάκτησης για μια εκτέλεση μετάφρασης Python.

```python
from co_op_translator.api import MarkdownModelOptions, run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    markdown_models=MarkdownModelOptions(
        primary_deployment="markdown-primary",
        recovery_deployment="markdown-recovery",
        max_recovery_calls=20,
    ),
)
```

Όταν η ανάπτυξη του κύριου μοντέλου αποτύχει δύο φορές στους ελέγχους εξόδου του τμήματος, το Co-op
Translator χρησιμοποιεί μία φορά την ανάπτυξη ανάκτησης για αυτό το τμήμα. Αν ο μεταφραστής
έχει επαληθεύσει την αρχή του τμήματος, στέλνει μόνο το τμήμα που λείπει. Ο προϋπολογισμός
ισχύει για όλα τα αρχεία και τις ομάδες αυτής της εκτέλεσης. Όταν ζητούνται πολλές γλώσσες,
ο προϋπολογισμός κατανέμεται ισόποσα, ενώ τυχόν επιπλέον κλήσεις διατίθενται με
τη σειρά των αιτημάτων. Αν ο αριθμός των γλωσσών υπερβαίνει τον προϋπολογισμό, κάθε γλώσσα
μπορεί να χρησιμοποιήσει μία κλήση, εφόσον υπάρχει ακόμη διαθέσιμος προϋπολογισμός στην εκτέλεση.

Όταν αποτύχει η επικύρωση της τοποθέτησης συνδέσμων ή κώδικα, η επανάληψη μεταφράζει τα επεξεργάσιμα
τμήματα κειμένου, τα ανασυνθέτει στο αρχικό Markdown και επικυρώνει το
αποτέλεσμα. Με ρητή δρομολόγηση μοντέλου Markdown, η επικύρωση διατηρεί την αρχική
σειρά των προστατευμένων δεικτών συνδέσμων και κώδικα σε κάθε γραμμή και απορρίπτει νέο
κώδικα Markdown που προστέθηκε έξω από αυτούς τους δείκτες.

### Διατήρηση αποδεκτών ανθρώπινων αλλαγών με πάροχο κατάστασης μετάφρασης

Από προεπιλογή, το Co-op Translator συνεχίζει σε επίπεδο αρχείου. Τα ολοκληρωμένα αρχεία με
αντίστοιχα hash προέλευσης παραλείπονται, ενώ τα αποτυχημένα αρχεία επαναλαμβάνονται στην επόμενη
εκτέλεση. Όταν μια πηγή Markdown είναι παρωχημένη, δημιουργείται ξανά ολόκληρο το μεταφρασμένο αρχείο.
Η αποθηκευμένη κατάσταση συνέχισης σε επίπεδο μπλοκ δεν είναι προς το παρόν διαθέσιμη. Οι φιλοξενούμενες
ενσωματώσεις μπορούν προαιρετικά να περάσουν ένα `TranslationStateProvider` για να διατηρούν τις ανθρώπινες
αλλαγές σε μπλοκ προέλευσης που δεν έχουν αλλάξει.

Ο πάροχος παρέχει το τελευταίο αποδεκτό ζεύγος προέλευσης και/στόχου και καταγράφει κάθε νέο
υποψήφιο αποτέλεσμα. Η αποδοχή παραμένει ευθύνη της ενσωμάτωσης — για παράδειγμα,
μετά τη συγχώνευση ενός αιτήματος έλξης μετάφρασης:

```python
from pathlib import Path

from co_op_translator.api import (
    TranslationBaseline,
    TranslationUpdate,
    run_translation,
)


class DatabaseTranslationState:
    def load_baseline(
        self,
        *,
        source_path: Path,
        translation_path: Path,
        language_code: str,
    ) -> TranslationBaseline | None:
        row = load_accepted_translation(
            source_path=source_path,
            translation_path=translation_path,
            language_code=language_code,
        )
        if row is None:
            return None
        return TranslationBaseline(
            source_text=row.source_text,
            target_text=row.target_text,
            revision=row.accepted_revision,
        )

    def record_candidate(
        self,
        *,
        source_path: Path,
        translation_path: Path,
        language_code: str,
        source_text: str,
        target_text: str,
        update: TranslationUpdate,
    ) -> None:
        save_translation_candidate(
            source_path=source_path,
            translation_path=translation_path,
            language_code=language_code,
            source_text=source_text,
            target_text=target_text,
            mode=update.mode,
            fallback_reason=update.fallback_reason,
        )


run_translation(
    language_codes="ko",
    root_dir="./course",
    markdown=True,
    translation_state_provider=DatabaseTranslationState(),
)
```

Για αρχεία Markdown με έγκυρη αποδεκτή γραμμή βάσης, το Co-op Translator ευθυγραμμίζει
τα ανώτατου επιπέδου μπλοκ Markdown. Τα αμετάβλητα μπλοκ προέλευσης επαναχρησιμοποιούν τα τρέχοντα μεταφρασμένα
μπλοκ, συμπεριλαμβανομένων των αλλαγών που έκαναν άνθρωποι· τα τροποποιημένα ή νέα μπλοκ προέλευσης αποστέλλονται
για μετάφραση· τα διαγραμμένα μπλοκ προέλευσης αφαιρούνται. Αν η ευθυγράμμιση είναι αμφίσημη,
η δομή-στόχος έχει αλλάξει, μια μετάφραση μπλοκ δεν είναι έγκυρη ή δεν υπάρχει γραμμή βάσης,
το Co-op Translator επιστρέφει με ασφάλεια στην υπάρχουσα διαδικασία
μετάφρασης ολόκληρου του αρχείου.

Αυτό το API αποθηκεύει την κατάσταση μετάφρασης εγγράφων, όχι μια δια-document μνήμη
μετάφρασης φράσεων ή τμημάτων. Προς το παρόν εφαρμόζεται στη μετάφραση έργων
Markdown. Η συμπεριφορά για notebook και εικόνες δεν αλλάζει. Αν περάσετε το `update=True`
εξακολουθεί να ζητείται πλήρης αναδημιουργία.

Αν η μετάφραση ενός ή περισσότερων αρχείων αποτύχει, το `run_translation` προκαλεί ένα
`PartialTranslationError` μετά την ολοκλήρωση της ροής εργασίας του έργου, αντί να
αναφέρει επιτυχημένη εκτέλεση με ελλιπή έξοδο. Τα πεδία του `translated`, `failed`,
και του `errors` περιγράφουν το μερικό αποτέλεσμα. Οι ενσωματώσεις θα πρέπει να διατηρούν την
προηγούμενη αποδεκτή κατάσταση μετάφρασης για τα αρχεία που απέτυχαν.

## Έλεγχος μεταφρασμένου αποτελέσματος

`run_review` εκτελεί ντετερμινιστικούς ελέγχους μετάφρασης χωρίς διαπιστευτήρια LLM ή Vision.

!!! σημείωση «Beta»
    `run_review` είναι ένα beta API ντετερμινιστικού ελέγχου. Δεν καλεί παρόχους μοντέλων ούτε γράφει αρχεία, αλλά τα σχήματα ελέγχων και ζητημάτων ενδέχεται να εξελιχθούν.

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

Μετάφραση μόνο README· χρησιμοποιήστε το ίδιο εύρος για τον έλεγχο:

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` ελέγχει μόνο τα `README.md` κάτω από κάθε διαμορφωμένη ρίζα προέλευσης,
συμπεριλαμβανομένων προσαρμοσμένων `groups` και καταλόγων εξόδου. Εξαιρούνται άλλα έγγραφα και ένθετα
README. Αν λείπει το README προέλευσης, προκαλείται το `ValueError`· αποτυχημένοι
έλεγχοι μετάφρασης προκαλούν το `RuntimeError`.

Ελέγξτε μόνο τα αρχεία που άλλαξαν σε σχέση με ένα βασικό ref και εκτυπώστε έξοδο συμβατή με GitHub:

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    changed_from="origin/main",
    output_format="github",
)
```

## Παραδείγματα API για αντιγραφή και επικόλληση

Μεταφράστε περιεχόμενο Markdown χωρίς εγγραφή αρχείων:

```python
import asyncio

from co_op_translator.api import translate_markdown_content


async def main() -> None:
    translated = await translate_markdown_content(
        "# Hello\n\nWelcome to the course.",
        "ko",
    )
    print(translated)


asyncio.run(main())
```

Η μετάφραση Markdown προστατεύει τα περιφραγμένα, τα με εσοχή και τα ενσωματωμένα τμήματα κώδικα, τα URL HTTP(S) και
τους προορισμούς αποσπασμάτων GitHub, τους προορισμούς συνδέσμων και εικόνων Markdown και τα χαρακτηριστικά HTML, πριν από την αποστολή του κειμένου στο μοντέλο. Οι ορατές ετικέτες συνδέσμων
`href`/`src` κειμένου, το κείμενο HTML και το περιβάλλον πεζό κείμενο παραμένουν μεταφράσιμα. Τοποθετήστε τα ονόματα μεταβλητών περιβάλλοντος,
τις εντολές κελύφους, τις διαδρομές αρχείων και τα αναγνωριστικά προγραμματισμού σε μπλοκ κώδικα,
ή δώστε ρητές οδηγίες διατήρησης μέσω του
ή του `context` .
`context_file`.

Μεταφράστε και επαναγράψτε συνδέσμους Markdown:

```python
import asyncio

from co_op_translator.api import rewrite_markdown_paths, translate_markdown_content


async def main() -> None:
    translated = await translate_markdown_content(
        "[Setup](../setup.md)\n\n![Hero](images/hero.png)",
        "ko",
        {"source_path": "docs/guide.md"},
    )
    rewritten = rewrite_markdown_paths(
        translated,
        source_path="docs/guide.md",
        target_path="translations/ko/docs/guide.md",
        policy={
            "language_code": "ko",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["markdown", "images"],
        },
    )
    print(rewritten)


asyncio.run(main())
```

Μεταφράστε ένα αποθετήριο από Python:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

Μεταφράστε πολλές ρίζες:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=[
        "./docs",
        "./labs",
    ],
)
```

Διατηρήστε τους όρους του γλωσσαρίου:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    markdown=True,
    glossaries=[
        "Co-op Translator",
        "Azure AI Foundry",
        "GitHub Actions",
    ],
)
```

## Δημόσια σημεία εισόδου

```python
from co_op_translator.api import (
    ImageTranslationOptions,
    MarkdownTranslationOptions,
    NotebookTranslationOptions,
    TranslationBaseline,
    TranslationStateProvider,
    TranslationUpdate,
    finish_markdown_agent_translation,
    finish_notebook_agent_translation,
    run_review,
    run_translation,
    rewrite_markdown_paths,
    rewrite_notebook_paths,
    start_markdown_agent_translation,
    start_notebook_agent_translation,
    translate_image_content,
    translate_markdown_content,
    translate_notebook_content,
    translate_project,
)
```

::: co_op_translator.api.translate_markdown_content

::: co_op_translator.api.translate_notebook_content

::: co_op_translator.api.translate_image_content

::: co_op_translator.api.start_markdown_agent_translation

::: co_op_translator.api.finish_markdown_agent_translation

::: co_op_translator.api.start_notebook_agent_translation

::: co_op_translator.api.finish_notebook_agent_translation

::: co_op_translator.api.rewrite_markdown_paths

::: co_op_translator.api.rewrite_notebook_paths

::: co_op_translator.api.MarkdownTranslationOptions

::: co_op_translator.api.NotebookTranslationOptions

::: co_op_translator.api.ImageTranslationOptions

::: co_op_translator.api.TranslationBaseline

::: co_op_translator.api.TranslationStateProvider

::: co_op_translator.api.TranslationUpdate

::: co_op_translator.api.run_translation

::: co_op_translator.api.translate_project

::: co_op_translator.api.run_review

## API μετάφρασης περιεχομένου

Τα API μετάφρασης περιεχομένου προορίζονται για ενσωματώσεις που έχουν ήδη το περιεχόμενο στη μνήμη, όπως μια επέκταση επεξεργαστή, ένα εργαλείο MCP, ένας επεξεργαστής notebook ή μια προσαρμοσμένη διοχέτευση.

| Συνάρτηση | Είσοδος | Έξοδος | Είσοδος//έξοδος | Σημειώσεις |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | Όχι | Ασύγχρονη. Μεταφράζει μόνο περιεχόμενο Markdown. Δεν επαναγράφει συνδέσμους, δεν γράφει μεταδεδομένα και δεν προσθέτει αποποιήσεις ευθύνης. |
| `translate_notebook_content` | JSON notebook `str` ή `dict` | JSON notebook `str` | Όχι | Ασύγχρονη. Μεταφράζει τα κελιά Markdown και διατηρεί τα μη-Markdown κελιά. Δεν επαναγράφει συνδέσμους, δεν γράφει μεταδεδομένα και δεν προσθέτει αποποιήσεις ευθύνης. |
| `translate_image_content` | Διαδρομή εικόνας | `PIL.Image.Image` | Διαβάζει μόνο την εικόνα προέλευσης | Σύγχρονη. Εξάγει και μεταφράζει το κείμενο της εικόνας και, στη συνέχεια, επιστρέφει μια αποδομένη εικόνα. Δεν αποθηκεύει μεταφρασμένα μεταδεδομένα εικόνας. |

`translate_markdown_content` και `translate_notebook_content` δέχονται προαιρετικό `source_path` μέσω των επιλογών τους. Η διαδρομή μεταβιβάζεται ως περιβάλλον στον μεταφραστή· οι καλούντες παραμένουν υπεύθυνοι για τυχόν αναδιατύπωση διαδρομών που αφορά συγκεκριμένο έργο μετά τη μετάφραση.

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

Οι ίδιες επιλογές μπορούν να μεταβιβαστούν και ως λεξικά:

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## API μετάφρασης με υποβοήθηση πράκτορα

Τα API με υποβοήθηση πράκτορα δεν καλούν τον ρυθμισμένο πάροχο LLM από το Co-op Translator. Προετοιμάζουν τμήματα Markdown ή notebook για μετάφραση από έναν πράκτορα-οικοδεσπότη και, στη συνέχεια, ανασυνθέτουν το τελικό περιεχόμενο από τα μεταφρασμένα τμήματα.

| Συνάρτηση | Σκοπός |
| --- | --- |
| `start_markdown_agent_translation` | Επιστρέφει μια αυτοτελή εργασία Markdown με τμήματα, προτροπές και κατάσταση ανασύνθεσης. |
| `finish_markdown_agent_translation` | Ανασυνθέτει Markdown από μια εργασία και τμήματα μεταφρασμένα από τον πράκτορα-οικοδεσπότη. |
| `start_notebook_agent_translation` | Επιστρέφει μια εργασία notebook με τμήματα κελιών Markdown για μετάφραση από τον πράκτορα-οικοδεσπότη. |
| `finish_notebook_agent_translation` | Ανασυνθέτει το JSON του notebook διατηρώντας τα κελιά κώδικα, τις εξόδους και τα μεταδεδομένα. |

Αυτή η ροή εργασίας προορίζεται κυρίως για κεντρικούς υπολογιστές MCP. Αν χρειάζεστε μετάφραση αποθετηρίου παραγωγής με το Co-op Translator να διαχειρίζεται τις κλήσεις παρόχων, χρησιμοποιήστε `translate_markdown_content`, `translate_notebook_content`ή `run_translation`.

## API επανεγγραφής διαδρομών

Τα API επανεγγραφής διαδρομών δεν εκτελούν μετάφραση. Ενημερώνουν τους συνδέσμους και τις διαδρομές frontmatter αφού οι καλούντες γνωρίζουν τη διαδρομή προέλευσης, τη διαδρομή του μεταφρασμένου προορισμού και τη διάταξη του έργου.

| Συνάρτηση | Εμβέλεια | Σημειώσεις |
| --- | --- | --- |
| `rewrite_markdown_paths` | Σώμα Markdown και frontmatter | Επανεγγράφει συνδέσμους Markdown και υποστηριζόμενα πεδία διαδρομών frontmatter για έναν μεταφρασμένο προορισμό. |
| `rewrite_notebook_paths` | Κελιά Markdown σε JSON notebook | Εφαρμόζει επανεγγραφή διαδρομών Markdown σε κάθε κελί Markdown και αφήνει τα κελιά που δεν είναι Markdown αμετάβλητα. |

Το όρισμα `policy` μπορεί να είναι λεξικό με τα εξής πεδία:

| Πεδίο | Υποχρεωτικό | Σκοπός |
| --- | --- | --- |
| `language_code` | Ναι | Κωδικός γλώσσας-στόχου, όπως `"ko"` ή `"pt-BR"`. |
| `root_dir` | Όχι | Ριζικός κατάλογος έργου προέλευσης. Η προεπιλογή είναι `"."`. |
| `translations_dir` | Όχι | Κατάλογος εξόδου μετάφρασης κειμένου. Η προεπιλογή είναι `translations` κάτω από `root_dir`. |
| `translated_images_dir` | Όχι | Κατάλογος εξόδου μεταφρασμένων εικόνων. Η προεπιλογή είναι `translated_images` κάτω από `root_dir`. |
| `translation_types` | Όχι | Ενεργοποιημένοι τύποι μετάφρασης. Η προεπιλογή είναι Markdown, notebooks και εικόνες. |
| `lang_subdir` | Όχι | Προαιρετικός υποκατάλογος μέσα σε κάθε φάκελο γλώσσας. |

## Παράμετροι μετάφρασης έργου

| Παράμετρος | Τύπος | Προεπιλογή | Σκοπός |
| --- | --- | --- | --- |
| `language_codes` | `str` | Υποχρεωτικό | Κωδικοί γλωσσών-στόχων διαχωρισμένοι με κενά, όπως `"ko ja fr"`, ή `"all"`. Οι κωδικοί-ψευδώνυμα κανονικοποιούνται στις κανονικές τιμές BCP 47. |
| `root_dir` | `str` | `"."` | Ριζικός κατάλογος έργου για έναν μεμονωμένο στόχο μετάφρασης. Αγνοείται όταν παρέχονται τα `root_dirs` ή `groups` . |
| `source` | `str \| Path \| None` | `None` | Ψευδώνυμο για το `root_dir` για έναν μεμονωμένο στόχο μετάφρασης. |
| `update` | `bool` | `False` | Διαγράφει και δημιουργεί ξανά τις υπάρχουσες μεταφράσεις για τις επιλεγμένες γλώσσες. |
| `images` | `bool` | `False` | Συμπερίληψη μετάφρασης εικόνων με τον [ρυθμισμένο πάροχο](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | Συμπερίληψη μετάφρασης Markdown. |
| `notebook` | `bool` | `False` | Συμπερίληψη μετάφρασης Jupyter notebook. |
| `debug` | `bool` | `False` | Ενεργοποίηση καταγραφής εντοπισμού σφαλμάτων. |
| `save_logs` | `bool` | `False` | Αποθήκευση αρχείων καταγραφής επιπέδου DEBUG στον ριζικό κατάλογο `logs/` . |
| `yes` | `bool` | `True` | Αυτόματη επιβεβαίωση προτροπών για προγραμματιστική χρήση και χρήση CI. |
| `add_disclaimer` | `bool` | `False` | Προσθήκη αποποιήσεων ευθύνης μηχανικής μετάφρασης σε μεταφρασμένα Markdown και notebooks. |
| `translations_dir` | `str \| None` | `None` | Προσαρμοσμένος κατάλογος εξόδου μετάφρασης κειμένου. Οι σχετικές διαδρομές επιλύονται σε σχέση με κάθε ρίζα. |
| `output` | `str \| Path \| None` | `None` | Ψευδώνυμο για το `translations_dir`. |
| `image_dir` | `str \| None` | `None` | Προσαρμοσμένος κατάλογος εξόδου μεταφρασμένων εικόνων. Οι σχετικές διαδρομές επιλύονται σε σχέση με κάθε ρίζα. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Πολλαπλές ρίζες με κοινές ρυθμίσεις εξόδου. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Ρητά `(root_dir, translations_dir)` ζεύγη. Υπερισχύει του `root_dirs`. |
| `repo_url` | `str \| None` | `None` | URL αποθετηρίου που χρησιμοποιείται κατά την απόδοση οδηγιών για τον πίνακα γλωσσών του README. |
| `glossaries` | `Iterable[str] \| None` | `None` | Όροι γλωσσαρίου που πρέπει να διατηρηθούν κατά τη μετάφραση. Οι διπλότυποι και οι κενοί όροι κανονικοποιούνται. |
| `dry_run` | `bool` | `False` | Εκτίμηση του όγκου μετάφρασης και προεπισκόπηση της συμπεριφοράς μετεγκατάστασης χωρίς εγγραφή αρχείων. |
| `concurrency` | `int` | `1` | Μέγιστος αριθμός ταυτόχρονων μεταφράσεων αρχείων κειμένου/γλώσσας σε κάθε στάδιο. Πρέπει να είναι θετικός ακέραιος· δεν αλλάζει τον παραλληλισμό εικόνων. |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | Προαιρετικά ονόματα αναπτύξεων Azure και προϋπολογισμός για ολόκληρη την εκτέλεση για την ανάκτηση τμημάτων Markdown. |
| `include` | `Iterable[str] \| None` | `None` | Συμπερίληψη διαδρομών προέλευσης που αντιστοιχούν σε οποιοδήποτε από τα παρεχόμενα μοτίβα glob. |
| `exclude` | `Iterable[str] \| None` | `None` | Εξαίρεση διαδρομών προέλευσης που αντιστοιχούν σε οποιοδήποτε από τα παρεχόμενα μοτίβα glob. Το επιλυμένο δέντρο εξόδου εξαιρείται πάντα όταν βρίσκεται μέσα στο δέντρο προέλευσης. |
| `context` | `str \| None` | `None` | Οδηγίες ορολογίας και ύφους που εφαρμόζονται μετά τους υποχρεωτικούς κανόνες σύνταξης. |
| `context_file` | `str \| Path \| None` | `None` | Αρχείο UTF-8 που περιέχει το μεταφραστικό πλαίσιο. Όταν έχει οριστεί και το `context` , το περιεχόμενο του αρχείου προστίθεται μετά από αυτό. |
| `progress_callback` | `Callable \| None` | `None` | Λαμβάνει `co-op.translation.event.v1` αντικείμενα. |
| `json_events_path` | `str \| Path \| None` | `None` | Εγγράφει συμβάντα προόδου σε μορφή NDJSON. Απενεργοποιείται κατά τη δοκιμαστική εκτέλεση. |
| `plan_json_path` | `str \| Path \| None` | `None` | Εγγράφει ένα `co-op.translation.plan.v1` σχέδιο, ακόμη και κατά τη δοκιμαστική εκτέλεση. |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | Προαιρετικός προσαρμογέας διατήρησης αποδεκτής βάσης και υποψηφίων για σταδιακές ενημερώσεις Markdown. Αν παραλειφθεί, διατηρείται η υπάρχουσα συμπεριφορά πλήρους αρχείου. |

## Παράμετροι ελέγχου

`run_review` σκόπιμα αντικατοπτρίζει την υπογραφή του `run_translation` όπου είναι δυνατό, ώστε οι αυτοματισμοί να μπορούν να εναλλάσσονται μεταξύ ροών εργασίας μετάφρασης και ελέγχου με ελάχιστη διακλάδωση.

| Παράμετρος | Τύπος | Προεπιλογή | Σκοπός |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | Φάκελοι γλωσσών-στόχων προς έλεγχο. Γίνονται δεκτές συμβολοσειρές με διαχωρισμό διαστημάτων και επαναλήψιμες συλλογές. `"all"` ελέγχει κάθε γλώσσα μετάφρασης που εντοπίζεται. |
| `root_dir` | `str` | `"."` | Ριζικός κατάλογος έργου για έναν μεμονωμένο στόχο ελέγχου. Αγνοείται όταν παρέχονται τα `root_dirs` ή `groups` . |
| `markdown` | `bool` | `False` | Συμπερίληψη αρχείων προέλευσης Markdown και MDX. |
| `notebook` | `bool` | `False` | Συμπερίληψη αρχείων προέλευσης Jupyter notebook. |
| `images` | `bool` | `False` | Διατηρείται για συμβατότητα με τις επιλογές μετάφρασης. Οι αναφορές συνδέσμων προς εικόνες ελέγχονται από το Markdown. |
| `translations_dir` | `str \| None` | `None` | Προσαρμοσμένος κατάλογος εξόδου μετάφρασης κειμένου. Οι σχετικές διαδρομές επιλύονται σε σχέση με κάθε ρίζα. |
| `include` | `Iterable[str] \| None` | `None` | Συμπερίληψη διαδρομών προέλευσης που αντιστοιχούν σε οποιοδήποτε από τα παρεχόμενα μοτίβα glob. |
| `exclude` | `Iterable[str] \| None` | `None` | Εξαίρεση διαδρομών προέλευσης που αντιστοιχούν σε οποιοδήποτε από τα παρεχόμενα μοτίβα glob. Το ένθετο δέντρο εξόδου εξαιρείται αυτόματα. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Πολλαπλές ρίζες με κοινές ρυθμίσεις εξόδου. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Ρητά `(root_dir, translations_dir)` ζεύγη. Υπερισχύει του `root_dirs`. |
| `changed_from` | `str \| None` | `None` | Αναφορά Git που περιορίζει τον έλεγχο στα αρχεία προέλευσης που έχουν αλλάξει. |
| `readme_only` | `bool` | `False` | Έλεγχος μόνο του `README.md` κάτω από κάθε ρίζα προέλευσης. Αν λείπει το README προέλευσης, προκύπτει `ValueError`. |
| `output_format` | `str` | `"text"` | Μορφή εξόδου ελέγχου. Υποστηριζόμενες τιμές είναι οι `"text"`, `"github"`, και `"json"`. |
| `fail_on_warnings` | `bool` | `False` | Αντιμετώπιση των προειδοποιήσεων ως αποτυχιών, επιπλέον των σφαλμάτων. |
| `debug` | `bool` | `False` | Ενεργοποίηση καταγραφής εντοπισμού σφαλμάτων. |
| `save_logs` | `bool` | `False` | Αποθήκευση αρχείων καταγραφής επιπέδου DEBUG στον ριζικό κατάλογο `logs/` . |

Αν δεν έχει οριστεί κανένα από τα `markdown`, `notebook`ή `images` , το API ελέγχει Markdown, notebooks και αναφορές συνδέσμων εικόνων, όπου αυτό είναι εφαρμόσιμο. Ο έλεγχος δεν καλεί πάροχο LLM και δεν απαιτεί κλειδιά API.

Η έξοδος ελέγχου JSON χρησιμοποιεί `co-op.translation.verification.v1`. Αναφέρει
τα επιλυμένα αρχεία προέλευσης και τις γλώσσες, τις καταστάσεις και τον αριθμό ζητημάτων, καθώς και τιμές boolean για
την επικαιρότητα της προέλευσης, τη δομή Markdown, την εμφανή πληρότητα, τα προστατευμένα
κυριολεκτικά στοιχεία και τους συνδέσμους, ακολουθούμενα από δομημένες εγγραφές ζητημάτων. Ο εντοπισμός ελλειπόντων τμημάτων,
διπλότυπων τμημάτων και ύποπτου αμετάφραστου πεζού κειμένου βασίζεται σε ντετερμινιστικές
ευρετικές μεθόδους. Αυτοί οι έλεγχοι επισημαίνουν πιθανές αλλοιώσεις ή παραλείψεις· δεν μετρούν
τη γλωσσική ορθότητα ή την ποιότητα του ύφους.

## Απαιτήσεις διαμόρφωσης

Τα API μετάφρασης που χρησιμοποιούν παρόχους απαιτούν διαμόρφωση παρόχου πριν από τη μετάφραση:

- Η μετάφραση Markdown και notebook απαιτεί πάροχο LLM. Διαμορφώστε Azure OpenAI, OpenAI ή Anthropic.
- Η μετάφραση εικόνων χρησιμοποιεί τον [ρυθμισμένο πάροχο εικόνων](configuration.md#azure-ai-vision).
- `run_translation` εκτελεί ελαφρούς ελέγχους συνδεσιμότητας πριν ξεκινήσει η μετάφραση του έργου.
- Τα API με υποβοήθηση πράκτορα `start_*_agent_translation` και `finish_*_agent_translation` δεν καλούν τους παρόχους LLM του Co-op Translator. Η εφαρμογή-οικοδεσπότης ή ο πράκτορας MCP μεταφράζει τα προετοιμασμένα τμήματα.
- `rewrite_markdown_paths`, `rewrite_notebook_paths`και `run_review` είναι ντετερμινιστικά και δεν απαιτούν διαπιστευτήρια παρόχου.

Απαιτούμενες μεταβλητές Azure OpenAI:

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Απαιτούμενες μεταβλητές OpenAI:

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

Απαιτούμενες μεταβλητές Anthropic:

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` και `ANTHROPIC_MAX_TOKENS` είναι προαιρετικά. Το Microsoft Agent Framework είναι ο προεπιλεγμένος πελάτης μοντέλου για όλους τους παρόχους από την έκδοση Co-op Translator 0.22.0. Το Semantic Kernel μπορεί ακόμη να επιλεγεί προσωρινά με το `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`, αλλά αυτό προκαλεί προειδοποίηση κατάργησης· ανατρέξτε στη [διαμόρφωση](configuration.md#model-client-backend) για το σταδιακό σχέδιο κατάργησης.

Οι εικόνες χρησιμοποιούν από προεπιλογή το [GPT-6.1 Terra στο Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Για να χρησιμοποιήσετε ξεχωριστό OCR, διαμορφώστε το Document Intelligence Read ως εξής.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` είναι ντετερμινιστικό και δεν απαιτεί ρύθμιση LLM ή Azure AI Vision.

## Σημειώσεις συμπεριφοράς

- Τα API μετάφρασης περιεχομένου διαχωρίζουν τη μετάφραση από την αναδιατύπωση των διαδρομών του έργου. Καλέστε `rewrite_markdown_paths` ή `rewrite_notebook_paths` ρητά όταν χρειάζεται να προσαρμοστούν οι σχετικοί με το έργο σύνδεσμοι του μεταφρασμένου περιεχομένου για μια θέση-στόχο.
- Τα API ενορχήστρωσης έργου προσθέτουν λειτουργίες έργου στη μετάφραση περιεχομένου, όπως εντοπισμό αρχείων, εγγραφές, αναδιατύπωση διαδρομών, μεταδεδομένα, εκκαθάριση και προαιρετικές αποποιήσεις ευθύνης.
- `run_translation` εμφανίζει αναφορές προόδου και εκτιμήσεων μέσω του ίδιου αναφορέα που βασίζεται στο Rich και χρησιμοποιείται από το CLI. Σε μη διαδραστική έξοδο γίνεται εναλλακτικά χρήση απλού κειμένου.
- `dry_run=True` υπολογίζει εκτιμήσεις χρησιμοποιώντας εικονικές ενημερώσεις του README, αλλά δεν γράφει στο README ούτε στα αρχεία μετάφρασης.
- `groups` υποβάλλονται σε επεξεργασία διαδοχικά. Πριν από την έναρξη της εργασίας εκτυπώνεται μία συνολική εκτίμηση.
- Όταν επιλέγεται η μετάφραση εικόνων, η απουσία ρύθμισης του Vision προκαλεί σφάλμα πριν ξεκινήσει η μετάφραση.
- Εντοπίζονται υπάρχοντες φάκελοι γλωσσών που βασίζονται σε ψευδώνυμα και μπορούν να μεταφερθούν σε κανονικά ονόματα φακέλων γλωσσών κατά την εκτέλεση.
- `run_review` αποτυγχάνει όταν λείπουν μεταφρασμένα αρχεία ή μεταδεδομένα μετάφρασης, όταν αυτά είναι παρωχημένα, όταν η επικεφαλίδα frontmatter Markdown είναι κακοσχηματισμένη/τα μπλοκ κώδικα και όταν το μεταφρασμένο JSON σημειωματάριου δεν είναι έγκυρο.
- `run_review` αναφέρει ως προειδοποιήσεις από προεπιλογή τους στόχους τοπικών συνδέσμων Markdown και εικόνων που λείπουν.

## Εσωτερική ροή κλήσεων

Το API αναθέτει την εργασία στην ίδια βασική υλοποίηση που χρησιμοποιείται από το CLI:

Μετάφραση:

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`, ή `translate_image_content` για μετάφραση στη μνήμη.
2. `co_op_translator.api.translation.rewrite_markdown_paths` ή `rewrite_notebook_paths` για ρητή μετεπεξεργασία διαδρομών.
3. `co_op_translator.api.translation.run_translation` για πλήρη ενορχήστρωση έργου.
4. `co_op_translator.config.Config`, `LLMConfig`, και `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. Εξειδικευμένα mixin μετάφρασης έργου για Markdown, σημειωματάρια και εικόνες.
8. μεταφραστές Markdown, σημειωματάριων, κειμένου και εικόνων στο `co_op_translator.core`.

Έλεγχος:

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. ντετερμινιστικοί έλεγχοι στο `co_op_translator.review.checks`

Οι παρακάτω κλάσεις είναι χρήσιμες για τους συντηρητές, αλλά δεν εξάγονται ως σταθερό API σε επίπεδο πακέτου.

| Κλάση | Μονάδα | Αρμοδιότητα |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | Συντονίζει τη μετάφραση σε επίπεδο έργου, τη διαχείριση καταλόγων, την κανονικοποίηση μεταδεδομένων ανά γλώσσα και την ανάθεση εργασιών στους μεταφραστές Markdown, σημειωματάριων και εικόνων. |
| `TranslationManager` | `co_op_translator.core.project.translation` | Εκτελεί την ασύγχρονη επεξεργασία αρχείων για Markdown, σημειωματάρια και εικόνες, τον εντοπισμό παρωχημένων στοιχείων και τις ενημερώσεις μεταδεδομένων μετάφρασης. |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | Ενορχηστρώνει την ανάγνωση αρχείων Markdown, τη μετάφραση περιεχομένου, την αναδιατύπωση διαδρομών, τα μεταδεδομένα, τις αποποιήσεις ευθύνης και τις εγγραφές. |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | Ενορχηστρώνει την ανάγνωση αρχείων σημειωματάριων, τη μετάφραση κελιών Markdown, την αναδιατύπωση διαδρομών, τα μεταδεδομένα, τις αποποιήσεις ευθύνης και τις εγγραφές. |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | Ενορχηστρώνει τον εντοπισμό εικόνων προέλευσης, τη μετάφραση εικόνων, τις διαδρομές εξόδου, τα μεταδεδομένα και τις εγγραφές. |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | Εντοπίζει ζεύγη μεταφρασμένου και αρχικού Markdown, αξιολογεί την ποιότητα μετάφρασης και διαβάζει μεταδεδομένα εμπιστοσύνης για ροές εργασίας επιδιόρθωσης μεταφράσεων χαμηλής εμπιστοσύνης. |
| `ReviewRunner` | `co_op_translator.review.runner` | Συντονίζει ντετερμινιστικούς ελέγχους αναθεώρησης σε αρχεία προέλευσης, γλώσσες-στόχους και διαμορφωμένες ρίζες μετάφρασης. |
| `ReviewTarget` | `co_op_translator.review.targets` | Περιγράφει μια ρίζα προέλευσης και τον κατάλογο εξόδου μετάφρασης που ελέγχεται για αυτήν τη ρίζα. |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | Εντοπίζει φακέλους γλωσσών με παλιά ψευδώνυμα και προετοιμάζει σχέδια μετεγκατάστασης σε κανονικούς φακέλους BCP 47. |
| `Config` | `co_op_translator.config.base_config` | Φορτώνει `.env` αρχεία και ελέγχει αν έχουν ρυθμιστεί οι απαιτούμενοι πάροχοι LLM και οι προαιρετικοί πάροχοι Vision. |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | Ανιχνεύει αυτόματα το Azure OpenAI, το OpenAI ή το Anthropic, επικυρώνει τις απαιτούμενες μεταβλητές περιβάλλοντος και εκτελεί ελέγχους συνδεσιμότητας παρόχου. |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | Ανιχνεύει τον επιλεγμένο πάροχο εικόνων και εκτελεί ελέγχους συνδεσιμότητας για τη μετάφραση εικόνων. |