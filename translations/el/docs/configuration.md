# Διαμόρφωση

Το Co-op Translator απαιτεί έναν πάροχο μοντέλου γλώσσας. Η μετάφραση εικόνων χρειάζεται επίσης έναν [πάροχο εικόνων](#azure-ai-vision).

Η διαμόρφωση διαβάζεται από μεταβλητές περιβάλλοντος. Για τοπικά έργα, τοποθετήστε τις σε ένα `.env` αρχείο στη ρίζα του έργου.

Για τη ρύθμιση πόρων Azure, ανατρέξτε στην ενότητα [Ρύθμιση Azure AI](azure-ai-setup.md).

## Ρύθμιση τοπικού περιβάλλοντος εκτέλεσης

Χρησιμοποιήστε ένα εικονικό περιβάλλον πριν εκτελέσετε το CLI τοπικά. Το Co-op Translator υποστηρίζει Python 3.11 έως 3.14.

Για κανονική χρήση του CLI, εγκαταστήστε το δημοσιευμένο πακέτο μέσα σε ένα εικονικό περιβάλλον:

### Windows (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install co-op-translator
translate --help
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install co-op-translator
translate --help
```

### Ανάπτυξη του αποθετηρίου

Για ανάπτυξη του αποθετηρίου, εγκαταστήστε τις εξαρτήσεις από τη ρίζα του έργου:

```bash
poetry install
poetry run translate --help
```

Αφού γίνει διαθέσιμο το CLI, διαμορφώστε έναν πάροχο μοντέλου γλώσσας στο `.env`.

## Επιλογή παρόχου

Το εργαλείο εντοπίζει αυτόματα τους παρόχους με την εξής σειρά:

1. Azure OpenAI
2. OpenAI
3. Anthropic

Η μετάφραση απαιτεί διαπιστευτήρια παρόχου, εκτός από προεπισκοπήσεις όπως `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`, ενώ τα `run_review` είναι ντετερμινιστικές λειτουργίες συντήρησης και δεν απαιτούν διαπιστευτήρια παρόχου.

## Backend πελάτη μοντέλου

Από το Co-op Translator 0.22.0 και μετά, τα Azure OpenAI, OpenAI και Anthropic χρησιμοποιούν από προεπιλογή το Microsoft Agent Framework. Δεν απαιτείται ρύθμιση backend για κανονική χρήση.

Το Semantic Kernel παραμένει προσωρινά διαθέσιμο για λόγους συμβατότητας. Για να το επιλέξετε ρητά, ορίστε:

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

Η χρήση του Semantic Kernel εμφανίζει προειδοποίηση κατάργησης. Το πακέτο σχεδιάζεται να μεταφέρει το Semantic Kernel σε προαιρετική εξάρτηση στην έκδοση 0.23.0 και να καταργήσει την ενσωμάτωση στην έκδοση 0.24.0, ανάλογα με τα αποτελέσματα συμβατότητας και τα σχόλια των χρηστών. Το Anthropic απαιτεί `agent-framework`· η ρητή επιλογή του `semantic-kernel` με το Anthropic αποτυγχάνει με σφάλμα διαμόρφωσης. Οι μη έγκυρες τιμές προκαλούν αποτυχία κατά την αρχικοποίηση του μεταφραστή που χρησιμοποιεί πάροχο, αντί να γίνεται σιωπηρά μετάβαση σε εναλλακτική επιλογή. Παρακολουθήστε την ανάπτυξη και αναφέρετε τυχόν εμπόδια στο [ζήτημα στο GitHub #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

Χρησιμοποιήστε το Azure OpenAI όταν το μοντέλο σας έχει αναπτυχθεί στο Azure AI Foundry ή στην υπηρεσία Azure OpenAI.

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Ο έλεγχος συνδεσιμότητας χρησιμοποιεί το endpoint, το κλειδί API, την έκδοση API και το όνομα ανάπτυξης πριν ξεκινήσει η μετάφραση.

## OpenAI

Χρησιμοποιήστε το OpenAI όταν καλείτε απευθείας το API του OpenAI.

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` είναι απαραίτητο, επειδή ο μεταφραστής χρειάζεται ένα ρητά καθορισμένο μοντέλο συνομιλίας για τις κλήσεις API.

Αφήστε τα `OPENAI_ORG_ID` και `OPENAI_BASE_URL` χωρίς τιμή για την προεπιλεγμένη ρύθμιση. Προσθέστε αναγνωριστικό οργανισμού μόνο αν το χρειάζεται ο λογαριασμός σας ή βασική διεύθυνση URL μόνο όταν χρησιμοποιείτε προσαρμοσμένο endpoint. Μην αντιγράφετε τιμές-σύμβολα κράτησης θέσης για προαιρετικές ρυθμίσεις.

## Anthropic Claude

Χρησιμοποιήστε το Anthropic όταν καλείτε απευθείας το API του Claude. Δημιουργήστε ένα [κλειδί API Anthropic](https://platform.claude.com/docs/en/get-started) και επιλέξτε ένα υποστηριζόμενο [αναγνωριστικό μοντέλου Claude](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` και `ANTHROPIC_MODEL` είναι απαραίτητα. Δεν χρειάζεται να ορίσετε το `CO_OP_TRANSLATOR_MODEL_CLIENT`· το Agent Framework είναι το προεπιλεγμένο backend.

Αφήστε το `ANTHROPIC_BASE_URL` χωρίς τιμή για το API Anthropic. Ορίστε το μόνο όταν χρησιμοποιείτε προσαρμοσμένο endpoint.

`ANTHROPIC_MAX_TOKENS` έχει ως προεπιλογή `8192`, αφήνοντας περιθώριο για πυκνά σε διακριτικά σκριπτ, όπως το Meitei Mayek. Μειώστε την τιμή αν το μοντέλο σας ή το συμβατό με Anthropic endpoint περιορίζει την έξοδο σε χαμηλότερη τιμή.

## Azure AI Vision

Η μετάφραση εικόνων χρησιμοποιεί από προεπιλογή το [GPT-6.1 Terra στο Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Χρησιμοποιεί την ανάπτυξη συνομιλίας Terra ή, για διαφορετικό μοντέλο κειμένου, την ανάπτυξη με το όνομα `gpt-6.1-terra`. Ορίστε το `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` για προσαρμοσμένη ανάπτυξη. Τα ξεχωριστά κλειδιά OCR δεν αλλάζουν την προεπιλογή.

Για ξεχωριστό OCR, διαμορφώστε το Document Intelligence Read παράλληλα με τον υπάρχοντα πάροχο κειμένου (Azure OpenAI, OpenAI ή Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

Ο παλαιού τύπου πάροχος απαιτεί `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`. Η Microsoft θα αποσύρει το Image Analysis 4.0 στις **25 Σεπτεμβρίου 2028**. [Δείτε τα βήματα μετεγκατάστασης](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Αν επιλεγεί μετάφραση εικόνων με `-img`, `images=True`, ή χωρίς φίλτρο τύπου περιεχομένου, το εργαλείο επικυρώνει τη διαμόρφωση του Vision πριν ξεκινήσει η μετάφραση.

## Πολλαπλά σύνολα διαπιστευτηρίων

Το επίπεδο διαμόρφωσης υποστηρίζει πολλαπλά σύνολα διαπιστευτηρίων, προσθέτοντας το ίδιο επίθημα με δείκτη στις μεταβλητές:

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"

AZURE_OPENAI_API_KEY_2="..."
AZURE_OPENAI_ENDPOINT_2="https://<resource-2>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_2="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_2="<deployment-2>"
AZURE_OPENAI_API_VERSION_2="2024-12-01-preview"
```

Κάθε σύνολο πρέπει να είναι πλήρες. Ο έλεγχος εύρυθμης λειτουργίας επιλέγει ένα λειτουργικό σύνολο πριν συνεχιστεί η μετάφραση.

Τα OpenAI και Anthropic υποστηρίζουν την ίδια σύμβαση επιθημάτων. Διατηρήστε την ίδια κατάληξη για κάθε μεταβλητή ενός συνόλου διαπιστευτηρίων, συμπεριλαμβανομένων προαιρετικών τιμών όπως `OPENAI_BASE_URL_1` ή `ANTHROPIC_BASE_URL_1`.

## Απαιτήσεις εντολών

| Εντολή ή API | Απαιτείται LLM | Απαιτείται Vision | Σημειώσεις |
| --- | --- | --- | --- |
| `translate -md` | Ναι | Όχι | Μεταφράζει μόνο Markdown. |
| `translate -nb` | Ναι | Όχι | Μεταφράζει μόνο notebooks. |
| `translate -img` | Ναι | Ναι | Μεταφράζει μόνο εικόνες. |
| `translate` χωρίς σημαίες τύπου | Ναι | Ναι | Η προεπιλεγμένη λειτουργία περιλαμβάνει Markdown, notebooks και εικόνες. |
| `evaluate` | Ναι | Όχι | Χρησιμοποιεί αξιολόγηση LLM, εκτός αν έχει επιλεγεί το `--fast` . |
| `migrate-links` | Όχι | Όχι | Εκτελεί τοπική μετεγκατάσταση συνδέσμων χωρίς κλήσεις σε πάροχο. |
| `co-op-review` | Όχι | Όχι | Εκτελεί ντετερμινιστικούς ελέγχους δομής μετάφρασης, επικαιρότητας, Markdown, notebook και τοπικών συνδέσμων. |
| `run_translation(markdown=True)` | Ναι | Όχι | Προγραμματιστική μετάφραση Markdown. |
| `run_translation(images=True)` | Ναι | Ναι | Προγραμματιστική μετάφραση εικόνων. |
| `run_review(...)` | Όχι | Όχι | Προγραμματιστικός ντετερμινιστικός έλεγχος. |

## Κατάλογοι εξόδου

Προεπιλεγμένη έξοδος μετάφρασης κειμένου:

```text
translations/<language-code>/<source-relative-path>
```

Προεπιλεγμένη έξοδος μεταφρασμένων εικόνων:

```text
translated_images/<language-code>/<source-relative-path>
```

Το Python API μπορεί να παρακάμψει αυτούς τους καταλόγους με τα `translations_dir` και `image_dir`.