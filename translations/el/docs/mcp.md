# Διακομιστής MCP

Το Co-op Translator περιλαμβάνει έναν διακομιστή Model Context Protocol για πράκτορες, επεξεργαστές και προγράμματα-πελάτες συμβατά με MCP.

Για την προεπιλεγμένη τοπική ρύθμιση, οι χρήστες δεν χρειάζεται να διατηρούν ξεχωριστό διακομιστή σε λειτουργία χειροκίνητα. Ρυθμίζουν το πρόγραμμα-πελάτη MCP και αυτό εκκινεί `co-op-translator-mcp` αυτόματα μέσω `stdio` όταν χρειάζεται τα εργαλεία του Co-op Translator.

Αν αποφασίζετε μεταξύ CLI, Python API και MCP, ξεκινήστε με τη σελίδα [Επιλέξτε τη ροή εργασίας σας](workflows.md).

Χρησιμοποιήστε το MCP όταν θέλετε ένας πράκτορας ή επεξεργαστής να καλεί απευθείας το Co-op Translator:

| Στόχος χρήστη | Εργαλεία MCP |
| --- | --- |
| Μετάφραση ενός εγγράφου Markdown, σημειωματαρίου ή εικόνας | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| Μετάφραση περιεχομένου Markdown ή σημειωματαρίου με το μοντέλο του πράκτορα-οικοδεσπότη | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Επανεγγραφή συνδέσμων σε μεταφρασμένο Markdown ή σημειωματάριο μετά την επιλογή της διαδρομής εξόδου | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Μετάφραση ολόκληρου αποθετηρίου όπως με το CLI | `run_translation`, `translate_project` |
| Έλεγχος μεταφρασμένης εξόδου χωρίς διαπιστευτήρια LLM | `run_review` |
| Επιθεώρηση δυνατοτήτων και κατάστασης περιβάλλοντος | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

Ο διακομιστής MCP περιβάλλει το ίδιο δημόσιο Python API που τεκμηριώνεται στο [Python API](api.md). Τα εργαλεία που βασίζονται σε παρόχους χρησιμοποιούν τους ίδιους ρυθμισμένους παρόχους με το CLI και το Python API. Τα εργαλεία με υποβοήθηση πράκτορα προετοιμάζουν τμήματα για μετάφραση από τον πράκτορα-οικοδεσπότη MCP και, στη συνέχεια, χρησιμοποιούν το Co-op Translator για να ανασυνθέσουν το τελικό Markdown ή σημειωματάριο.

## Βήμα 1: Εγκατάσταση και ρύθμιση του Co-op Translator

Εγκαταστήστε το Co-op Translator στο περιβάλλον Python που θα χρησιμοποιήσει το πρόγραμμα-πελάτη MCP:

```bash
pip install co-op-translator
```

Για τοπική ανάπτυξη από αυτό το αποθετήριο, εγκαταστήστε το πακέτο σε επεξεργάσιμη λειτουργία:

```bash
pip install -e .
```

Επιλέξτε τη λειτουργία μετάφρασης που θα χρησιμοποιήσει το πρόγραμμα-πελάτη MCP:

| Λειτουργία | Χρήση για | Διαπιστευτήρια |
| --- | --- | --- |
| Με βάση πάροχο | Το Co-op Translator καλεί `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, ή `run_translation`. | Η μετάφραση απαιτεί Azure OpenAI, OpenAI ή Anthropic. Η μετάφραση εικόνων απαιτεί επίσης πάροχο εικόνων. |
| Με υποβοήθηση πράκτορα | Ο πράκτορας-οικοδεσπότης MCP μεταφράζει τα τμήματα που επιστρέφονται από `start_markdown_agent_translation` ή `start_notebook_agent_translation`. | Δεν απαιτούνται διαπιστευτήρια παρόχου LLM του Co-op Translator για τμήματα Markdown ή σημειωματαρίου. Η μετάφραση εικόνων δεν υποστηρίζεται ακόμη στη λειτουργία με υποβοήθηση πράκτορα. |

Αν ξεκινάτε με μετάφραση Markdown ή σημειωματαρίου μέσα σε έναν πράκτορα όπως το Codex ή το Claude Code, ξεκινήστε με τη λειτουργία με υποβοήθηση πράκτορα. Χρησιμοποιήστε τη λειτουργία με βάση πάροχο όταν θέλετε το ίδιο το Co-op Translator να καλεί τους ρυθμισμένους παρόχους σας, όταν μεταφράζετε εικόνες ή όταν εκτελείτε μετάφραση σε επίπεδο αποθετηρίου όπως με το CLI.

Ρυθμίστε έναν πάροχο για ροές εργασίας που βασίζονται σε πάροχο:

```bash
# Azure OpenAI
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"

# Or OpenAI
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"

# Or Anthropic
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

Οι εικόνες χρησιμοποιούν από προεπιλογή το [GPT-6.1 Terra στο Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Για να χρησιμοποιήσετε ξεχωριστό OCR, ρυθμίστε το Document Intelligence Read ως εξής.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! σημείωση
    Η λειτουργία με υποβοήθηση πράκτορα υποστηρίζει προς το παρόν Markdown και κελιά Markdown σημειωματαρίων. Η μετάφραση εικόνων εξακολουθεί να χρησιμοποιεί τη διοχέτευση εικόνων που βασίζεται σε πάροχο, με τον επιλεγμένο πάροχο εικόνων.

## Βήμα 2: Ρύθμιση του προγράμματος-πελάτη MCP

Για τη συνήθη τοπική `stdio` ρύθμιση, προσθέστε το Co-op Translator στη διαμόρφωση του προγράμματος-πελάτη MCP. Το πρόγραμμα-πελάτης θα εκκινεί και θα τερματίζει αυτόματα τη διεργασία.

Διαμόρφωση εγκατεστημένου πακέτου:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "co-op-translator-mcp",
      "args": []
    }
  }
}
```

Διαμόρφωση από αντίγραφο πηγαίου κώδικα στα Windows:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "C:\\Users\\you\\dev\\co-op-translator\\.venv\\Scripts\\python.exe",
      "args": ["-m", "co_op_translator.mcp.server"],
      "cwd": "C:\\Users\\you\\dev\\co-op-translator"
    }
  }
}
```

Διαμόρφωση από αντίγραφο πηγαίου κώδικα σε macOS ή Linux:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "/Users/you/dev/co-op-translator/.venv/bin/python",
      "args": ["-m", "co_op_translator.mcp.server"],
      "cwd": "/Users/you/dev/co-op-translator"
    }
  }
}
```

Αφού αλλάξετε τη διαμόρφωση του προγράμματος-πελάτη MCP, επανεκκινήστε ή επαναφορτώστε το πρόγραμμα-πελάτη ώστε να εντοπίσει τον νέο διακομιστή.

## Βήμα 3: Επαλήθευση του διακομιστή στο πρόγραμμα-πελάτη

Ζητήστε από το πρόγραμμα-πελάτη MCP να εμφανίσει τα διαθέσιμα εργαλεία ή καλέστε πρώτα έναν από τους βοηθητικούς πόρους μόνο για ανάγνωση:

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

Χρήσιμοι αρχικοί έλεγχοι:

| Εργαλείο | Τι να ελέγξετε |
| --- | --- |
| `get_api_overview` | Επιβεβαιώνει ότι ο διακομιστής είναι προσβάσιμος και εμφανίζει τις διαθέσιμες ροές εργασίας. |
| `list_supported_languages` | Επιβεβαιώνει ότι είναι δυνατή η φόρτωση των δεδομένων γλωσσών του πακέτου. |
| `get_configuration_status` | Επιβεβαιώνει τη διαθεσιμότητα παρόχων LLM και Vision χωρίς να αποκαλύπτει μυστικές τιμές. |

## Βήμα 4: Επιλογή ροής εργασίας

### Μετάφραση μεμονωμένων αρχείων ή εγγράφων

Χρησιμοποιήστε εργαλεία περιεχομένου που βασίζονται σε πάροχο όταν το πρόγραμμα-πελάτης MCP έχει ήδη το περιεχόμενο του εγγράφου ή μια διαδρομή εικόνας και θέλετε το Co-op Translator να καλεί τους ρυθμισμένους παρόχους μετάφρασης.

Για Markdown:

1. Καλέστε το `translate_markdown_content` με `document`, `language_code`και, προαιρετικά, το `source_path`.
2. Αν το μεταφρασμένο αποτέλεσμα θα εγγραφεί σε διάταξη εξόδου του Co-op Translator, καλέστε το `rewrite_markdown_paths`.
3. Αφήστε το πρόγραμμα-πελάτη να γράψει ή να επιστρέψει το τελικό `content`.

Για σημειωματάρια:

1. Καλέστε το `translate_notebook_content` με JSON σημειωματαρίου και `language_code`.
2. Καλέστε το `rewrite_notebook_paths` αν χρειάζεται να προσαρμοστούν οι σύνδεσμοι του μεταφρασμένου σημειωματαρίου για μια διαδρομή-στόχο.
3. Γράψτε ή επιστρέψτε το τελικό JSON σημειωματαρίου.

Για εικόνες:

1. Καλέστε το `translate_image_content` με `image_path`, `language_code`και προαιρετικά `root_dir` ή `fast_mode`.
2. Διαβάστε το επιστρεφόμενο `data_base64` και `mime_type`.
3. Αν παρέχεται το `output_path` η μεταφρασμένη εικόνα αποθηκεύεται επίσης σε αυτήν τη διαδρομή.

Τα εργαλεία περιεχομένου δεν εντοπίζουν έργα, δεν ενημερώνουν μεταδεδομένα, δεν προσθέτουν αποποιήσεις ευθύνης και δεν επανεγγράφουν αυτόματα διαδρομές. Αν θέλετε ο πράκτορας-οικοδεσπότης να μεταφράσει τμήματα Markdown ή σημειωματαρίου χωρίς διαπιστευτήρια παρόχου LLM του Co-op Translator, χρησιμοποιήστε παρακάτω τη ροή εργασίας με υποβοήθηση πράκτορα.

### Μετάφραση με το μοντέλο του πράκτορα-οικοδεσπότη

Χρησιμοποιήστε εργαλεία με υποβοήθηση πράκτορα όταν θέλετε ο πράκτορας-οικοδεσπότης MCP, όπως ένας βοηθός προγραμματισμού, να παράγει το μεταφρασμένο κείμενο αντί να ρυθμίσετε πάροχο LLM για το Co-op Translator.

Σε ένα πρόγραμμα-πελάτη MCP συνομιλίας, συνήθως δεν χρειάζεται να γράψετε μόνοι σας JSON εργαλείων. Ζητήστε από τον πράκτορα να χρησιμοποιήσει τη ροή εργασίας με υποβοήθηση πράκτορα:

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

Για σημειωματάρια, χρησιμοποιήστε το ίδιο μοτίβο:

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

Αν το πρόγραμμα-πελάτης MCP υποστηρίζει προτροπές διακομιστή, χρησιμοποιήστε το `agent_assisted_markdown_translation_prompt` ώστε το πρόγραμμα-πελάτης να φορτώσει τις ίδιες οδηγίες ροής εργασίας.

Για Markdown:

1. Καλέστε το `start_markdown_agent_translation` με `document`, `language_code`και, προαιρετικά, το `source_path`.
2. Μεταφράστε κάθε τμήμα που επιστρέφεται στον πράκτορα-οικοδεσπότη, ακολουθώντας το τμήμα `prompt`.
3. Καλέστε το `finish_markdown_agent_translation` με το αρχικό `job` και τα μεταφρασμένα τμήματα, χρησιμοποιώντας τα `chunk_id` και `translated_text`.
4. Αν το περιεχόμενο θα εγγραφεί σε διαδρομή μεταφρασμένου προορισμού, καλέστε το `rewrite_markdown_paths`.

Για σημειωματάρια:

1. Καλέστε το `start_notebook_agent_translation` με JSON σημειωματαρίου και `language_code`.
2. Μεταφράστε κάθε τμήμα που επιστρέφεται στον πράκτορα-οικοδεσπότη.
3. Καλέστε το `finish_notebook_agent_translation` με το αρχικό `job` και τα μεταφρασμένα τμήματα.
4. Καλέστε το `rewrite_notebook_paths` αν χρειάζεται προσαρμογή των συνδέσμων του μεταφρασμένου σημειωματαρίου στη διαδρομή-στόχο.

Τα εργαλεία με υποβοήθηση πράκτορα δεν καλούν τον ρυθμισμένο πάροχο LLM μέσω του Co-op Translator. Ο πράκτορας-οικοδεσπότης είναι υπεύθυνος για τη μετάφραση των τμημάτων που επιστρέφονται. Το Co-op Translator χειρίζεται την κατάτμηση Markdown, τη διατήρηση των υποκατάστατων, την ανασύνθεση των frontmatter, την αντικατάσταση κελιών σημειωματαρίου και την κανονικοποίηση μετά τη μετάφραση.

### Μετάφραση ολόκληρου αποθετηρίου

Χρησιμοποιήστε το `run_translation` όταν ο χρήστης θέλει το Co-op Translator να λειτουργεί όπως το `translate` CLI.

Η μετάφραση αποθετηρίου χρησιμοποιεί από προεπιλογή το `dry_run=true` ώστε ένας πράκτορας να μπορεί να επιθεωρήσει το πεδίο εφαρμογής πριν από τις αλλαγές αρχείων:

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

Το `run_translation` αποτέλεσμα περιλαμβάνει έναν πίνακα `events` με συμβάντα προόδου με έκδοση. Οι πελάτες MCP θα πρέπει να χρησιμοποιούν πεδία όπως
`co-op.translation.event.v1` τα
και `type`, `stage_key`, `completed`, `total`αντί να `current_path` αναλύουν το καταγεγραμμένο κείμενο της κονσόλας. Περάστε το
για να εγγραφούν επίσης αυτά τα συμβάντα `json_events_path` σε αρχείο NDJSON.
Για να επιτρέπονται οι εγγραφές, ο καλών πρέπει να ορίσει και τα δύο

και το `dry_run=false` Το `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` παρέχεται ως ψευδώνυμο συμβατότητας για το `run_translation`.

### Έλεγχος μεταφρασμένης εξόδου

Χρησιμοποιήστε το `run_review` για ντετερμινιστικούς ελέγχους που δεν απαιτούν διαπιστευτήρια LLM ή Vision:

!!! σημείωση «Beta»
    Το MCP εκθέτει το beta `run_review` API. Είναι ασφαλές για ροές εργασίας ελέγχου μόνο για ανάγνωση, αλλά οι έλεγχοι και τα σχήματα ζητημάτων ενδέχεται να αλλάξουν.

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

Το αποτέλεσμα περιλαμβάνει το καταγεγραμμένο κείμενο εξόδου και, όταν είναι διαθέσιμη, μια δομημένη σύνοψη ελέγχου.

## Μη αυτόματες εκκινήσεις διακομιστή

Οι μη αυτόματες εκκινήσεις προορίζονται κυρίως για εντοπισμό σφαλμάτων ή για μεταφορές που λειτουργούν ως διακομιστές μακράς διάρκειας.

Εντοπισμός σφαλμάτων στον προεπιλεγμένο διακομιστή stdio:

```bash
co-op-translator-mcp
```

Εκτέλεση από αντίγραφο πηγαίου κώδικα:

```bash
python -m co_op_translator.mcp.server
```

Εκτέλεση διακομιστή HTTP ή SSE μακράς διάρκειας:

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

Για τοπικές ενσωματώσεις με επεξεργαστές και πράκτορες, προτιμήστε τη διαμόρφωση `stdio` που διαχειρίζεται το πρόγραμμα-πελάτης στο Βήμα 2.

## Εργαλεία

| Εργαλείο | Σκοπός | Εγγράφει αρχεία |
| --- | --- | --- |
| `translate_markdown_content` | Μεταφράζει μια συμβολοσειρά Markdown. | Όχι |
| `translate_notebook_content` | Μεταφράζει κελιά Markdown σε JSON σημειωματαρίου. | Όχι |
| `translate_image_content` | Μεταφράζει κείμενο σε μία εικόνα και επιστρέφει δεδομένα εικόνας σε base64. | Προαιρετικά, μόνο αν παρέχεται το `output_path` παρέχεται |
| `start_markdown_agent_translation` | Προετοιμάζει τμήματα Markdown για μετάφραση από τον πράκτορα-οικοδεσπότη χωρίς διαπιστευτήρια LLM του Co-op Translator. | Όχι |
| `finish_markdown_agent_translation` | Ανασυνθέτει Markdown από τμήματα που μεταφράστηκαν από τον πράκτορα-οικοδεσπότη. | Όχι |
| `start_notebook_agent_translation` | Προετοιμάζει τμήματα κελιών Markdown σημειωματαρίου για μετάφραση από τον πράκτορα-οικοδεσπότη. | Όχι |
| `finish_notebook_agent_translation` | Ανασυνθέτει JSON σημειωματαρίου από τμήματα που μεταφράστηκαν από τον πράκτορα-οικοδεσπότη. | Όχι |
| `rewrite_markdown_paths` | Επανεγγράφει τις διαδρομές στο σώμα Markdown και στο frontmatter για μεταφρασμένο προορισμό. | Όχι |
| `rewrite_notebook_paths` | Επανεγγράφει διαδρομές μέσα στα κελιά Markdown σημειωματαρίου. | Όχι |
| `run_translation` | Εκτελεί μετάφραση σε επίπεδο έργου όπως το CLI. | Ναι όταν `dry_run=false` και `confirm_write=true` |
| `translate_project` | Ψευδώνυμο συμβατότητας για το `run_translation`. | Ναι όταν `dry_run=false` και `confirm_write=true` |
| `run_review` | Εκτελεί ντετερμινιστικούς ελέγχους. | Όχι |
| `get_configuration_status` | Αναφέρει τους ρυθμισμένους παρόχους LLM και Vision χωρίς να αποκαλύπτει μυστικά. | Όχι |
| `list_supported_languages` | Παραθέτει τους υποστηριζόμενους κωδικούς γλωσσών-στόχων. | Όχι |
| `get_api_overview` | Περιγράφει τις διαθέσιμες ροές εργασίας και τα εργαλεία MCP. | Όχι |

## Πόροι

| URI πόρου | Σκοπός |
| --- | --- |
| `co-op://api` | Επισκόπηση ροών εργασίας και εργαλείων σε JSON. |
| `co-op://supported-languages` | Λίστα υποστηριζόμενων κωδικών γλωσσών σε JSON. |
| `co-op://configuration` | Σύνοψη διαθεσιμότητας παρόχων σε JSON, χωρίς μυστικά. |

## Προτροπές

| Προτροπή | Σκοπός |
| --- | --- |
| `translate_markdown_document_prompt` | Καθοδηγεί ένα πρόγραμμα-πελάτη MCP στη μετάφραση περιεχομένου και στην προαιρετική επανεγγραφή διαδρομών. |
| `agent_assisted_markdown_translation_prompt` | Καθοδηγεί ένα πρόγραμμα-πελάτη MCP στη μετάφραση Markdown από πράκτορα-οικοδεσπότη χωρίς διαπιστευτήρια παρόχου LLM του Co-op Translator. |
| `translate_repository_prompt` | Καθοδηγεί ένα πρόγραμμα-πελάτη MCP στη μετάφραση αποθετηρίου με πρώτα μια δοκιμαστική εκτέλεση. |

## Παραδείγματα για αντιγραφή και επικόλληση

Μετάφραση περιεχομένου Markdown:

```json
{
  "tool": "translate_markdown_content",
  "arguments": {
    "document": "# Hello\n\nWelcome to the course.",
    "language_code": "ko",
    "source_path": "docs/guide.md"
  }
}
```

Επανεγγραφή συνδέσμων σε μεταφρασμένο Markdown:

```json
{
  "tool": "rewrite_markdown_paths",
  "arguments": {
    "content": "[Setup](../setup.md)\n\n![Hero](images/hero.png)",
    "source_path": "docs/guide.md",
    "target_path": "translations/ko/docs/guide.md",
    "policy": {
      "language_code": "ko",
      "root_dir": ".",
      "translations_dir": "translations",
      "translated_images_dir": "translated_images",
      "translation_types": ["markdown", "images"]
    }
  }
}
```

Μετάφραση Markdown με το μοντέλο του πράκτορα-οικοδεσπότη:

```json
{
  "tool": "start_markdown_agent_translation",
  "arguments": {
    "document": "# Hello\n\nUse `pip install` to get started.",
    "language_code": "ko",
    "source_path": "docs/guide.md"
  }
}
```

Αφού ο πράκτορας-οικοδεσπότης μεταφράσει κάθε τμήμα που επιστρέφεται, ολοκληρώστε την εργασία με το πλήρες αντικείμενο `job` που επιστρέφεται από το `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

Προεπισκόπηση μετάφρασης αποθετηρίου:

```json
{
  "tool": "run_translation",
  "arguments": {
    "language_codes": "ko",
    "root_dir": ".",
    "markdown": true,
    "dry_run": true
  }
}
```

## Αντιμετώπιση προβλημάτων

| Πρόβλημα | Τι να δοκιμάσετε |
| --- | --- |
| Το πρόγραμμα-πελάτης MCP δεν μπορεί να εντοπίσει το `co-op-translator-mcp`. | Χρησιμοποιήστε την απόλυτη διαδρομή του εκτελέσιμου Python και τη `["-m", "co_op_translator.mcp.server"]` διαμόρφωση για αντίγραφο πηγαίου κώδικα. |
| Ο διακομιστής εμφανίζεται στη λίστα, αλλά η μετάφραση αποτυγχάνει. | Καλέστε το `get_configuration_status` και επιβεβαιώστε ότι είναι διαθέσιμος ένας πάροχος LLM. |
| Θέλετε μετάφραση Markdown ή σημειωματαρίου χωρίς διαπιστευτήρια παρόχου. | Χρησιμοποιήστε το `start_markdown_agent_translation` / `finish_markdown_agent_translation` ή τα αντίστοιχα εργαλεία σημειωματαρίου, ώστε ο πράκτορας-οικοδεσπότης να μεταφράσει τα τμήματα. |
| Η μετάφραση εικόνας αποτυγχάνει. | Ελέγξτε τα διαπιστευτήρια του επιλεγμένου παρόχου εικόνων και καλέστε το `get_configuration_status`. |
| Η μετάφραση αποθετηρίου δεν εγγράφει αρχεία. | Ορίστε το `dry_run=false` και το `confirm_write=true` μόνο μετά από ρητή έγκριση του χρήστη. |
| Οι αλλαγές στη διαμόρφωση του προγράμματος-πελάτη δεν εμφανίζονται. | Επανεκκινήστε ή επαναφορτώστε το πρόγραμμα-πελάτη MCP. |

## Σημειώσεις ασφάλειας

- Οι κλήσεις εργαλείων MCP ελέγχονται από το μοντέλο της εφαρμογής-οικοδεσπότη, επομένως η μετάφραση αποθετηρίου εκτελείται από προεπιλογή σε δοκιμαστική λειτουργία.
- Η μετάφραση ολόκληρου του αποθετηρίου μπορεί να δημιουργήσει, να ενημερώσει ή να διαγράψει πολλά αρχεία. Απαιτήστε ρητή έγκριση από τον χρήστη πριν ορίσετε `confirm_write=true`.
- Το εργαλείο κατάστασης διαμόρφωσης δεν επιστρέφει ποτέ κλειδιά API, τελικά σημεία ή άλλες μυστικές τιμές.
- Η μετάφραση εικόνων επιστρέφει δεδομένα εικόνας σε base64. Οι μεγάλες εικόνες μπορεί να παράγουν μεγάλες απαντήσεις εργαλείου.
- Τα εργαλεία με υποβοήθηση από πράκτορα επιστρέφουν τμήματα πηγαίου κώδικα και προτροπές στον κεντρικό υπολογιστή MCP. Χρησιμοποιείτε τα μόνο με περιεχόμενο που ο χρήστης αισθάνεται άνετα να στείλει στο μοντέλο πράκτορα αυτού του κεντρικού υπολογιστή.