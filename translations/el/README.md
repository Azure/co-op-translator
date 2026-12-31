# Co-op Translator

Διατηρήστε την πολυγλωσσική τεκμηρίωση του GitHub ενημερωμένη καθώς εξελίσσεται το αρχικό σας περιεχόμενο.

Το Co-op Translator εντοπίζει αλλαγές στο αρχικό περιεχόμενο, ενημερώνει τις παρωχημένες μεταφράσεις και διατηρεί τους συνδέσμους και τη δομή των Markdown, των σημειωματάριων Jupyter και των εικόνων.

**Χρήση πράκτορα τεχνητής νοημοσύνης?** Εγκαταστήστε το [Co-op Translator skill](./docs/agents.md) για να μεταφράσετε την τεκμηρίωση αποθετηρίων, να συγχρονίσετε τα αρχεία που άλλαξαν και να ελέγξετε τα αποτελέσματα. Χρησιμοποιήστε το όταν απαιτείται επαναλαμβανόμενη ροή εργασιών για πολλές γλώσσες, συνδεδεμένα έγγραφα ή τακτικές ενημερώσεις.

Μεταφράστε Markdown και σημειωματάρια με **Azure OpenAI, OpenAI ή Anthropic**. Η προεπιλεγμένη μετάφραση εικόνων χρησιμοποιεί **GPT-6.1 Terra στο Azure OpenAI**. Διαβάζει και μεταφράζει το κείμενο σε ένα αίτημα και, στη συνέχεια, η υπάρχουσα μηχανή απόδοσης το τοποθετεί στην αρχική εικόνα. [Ρυθμίστε το Terra ή επιλέξτε Document Intelligence Read](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Με διαπιστευτήρια Document Intelligence ρυθμισμένα, μια μη έγκυρη απόκριση εικόνας του Azure OpenAI υποβάλλεται ξανά σε επεξεργασία για τη συγκεκριμένη εικόνα και γλώσσα, με ξεχωριστά βήματα OCR και μετάφρασης κειμένου.

> [!WARNING]
> **Αναβάθμιση από την έκδοση 0.24.x** — Αν δεν έχει επιλεγεί πάροχος εικόνων, οι εργασίες εικόνων αποστέλλουν πλέον ολόκληρη την εικόνα στο Azure OpenAI. Ρυθμίστε την ανάπτυξη Terra πριν από την αναβάθμιση ή ορίστε το `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` για ξεχωριστό OCR. Για να διατηρήσετε προσωρινά τον προηγούμενο πάροχο, ορίστε ρητά το `azure_computer_vision` Η Microsoft θα [αποσύρει το Image Analysis 4.0 στις 25 Σεπτεμβρίου 2028](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options). Οι εργασίες μόνο κειμένου δεν επηρεάζονται.

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![Πακέτο Python](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![Κοντέινερ: GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![Άδεια χρήσης: MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![Μηνιαίες λήψεις](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[Ξεκινήστε](#get-started)** · **[Δείτε πραγματικά αποθετήρια](#see-co-op-translator-in-real-repositories)** · **[Διαβάστε την τεκμηρίωση](https://azure.github.io/co-op-translator/)**

## Δείτε το αποτέλεσμα και δοκιμάστε το

Δείτε το Co-op Translator σε χρήση στο **AI Agents for Beginners**: την ίδια ενότητα README στα Αγγλικά και στα Κορεατικά.

| Αγγλικά | Κορεατικά |
| --- | --- |
| [![Αγγλικό README: Ξεκινώντας](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![Κορεατικό README: Ξεκινώντας](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[Αγγλικό αρχικό κείμενο](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [Κορεατική μετάφραση](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[Δοκιμάστε το μικρό παράδειγμα μετάφρασης](./docs/first-translation.md)**: κάντε προεπισκόπηση δύο αρχείων Markdown χωρίς διαπιστευτήρια, μεταφράστε τα, επεξεργαστείτε το αρχικό κείμενο και εξετάστε τη διαφορά της μετάφρασης και τα αποτελέσματα ελέγχου.

Το CLI ενημερώνει τα αρχεία που άλλαξαν και παραλείπει τις μεταφράσεις που δεν άλλαξαν.

**Χειροκίνητη επεξεργασία μεταφράσεων?** Όταν αλλάζει το αρχικό κείμενο, οι προεπιλεγμένες ροές εργασιών CLI και Actions μεταφράζουν ξανά ολόκληρο το επηρεαζόμενο αρχείο και μπορεί να αντικαταστήσουν τη διατύπωσή σας. Ελέγχετε κάθε ενημέρωση πριν από τη συγχώνευση. Για τη διατήρηση εγκεκριμένων ανθρώπινων επεξεργασιών σε επίπεδο μπλοκ Markdown απαιτείται προαιρετικός [πάροχος κατάστασης μετάφρασης του Python API](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

Οι ενσωματώσεις Python μπορούν να επιλέξουν ξεχωριστή [ανάπτυξη Azure για ανάκτηση Markdown](./docs/api.md#configure-markdown-recovery-models).

## Γιατί να επιλέξετε το Co-op Translator;

Η μετάφραση δεν ολοκληρώνεται όταν ένα μοντέλο επιστρέφει κείμενο. Η τεκμηρίωση σε κλίμακα αποθετηρίου πρέπει να παραμένει πλήρης, εύκολη στην πλοήγηση και συγχρονισμένη μετά από κάθε αλλαγή στο αρχικό περιεχόμενο.

| Πρόβλημα | Πώς βοηθά το Co-op Translator |
| --- | --- |
| Το αρχικό περιεχόμενο αλλάζει συνεχώς | Τα κατακερματισμένα αποτυπώματα του αρχικού περιεχομένου και τα μεταδεδομένα ανά γλώσσα εντοπίζουν τα παρωχημένα αρχεία και παραλείπουν τις μεταφράσεις που δεν έχουν αλλάξει. |
| Τα μεγάλα έγγραφα δεν χωρούν σε μία αξιόπιστη απόκριση μοντέλου | Το Markdown χωρίζεται σε διαχειρίσιμα τμήματα, με επανάληψη και αναδιαίρεση σε μικρότερα τμήματα για τις ενότητες που απέτυχαν. |
| Τα μοντέλα μπορεί να αλλοιώσουν τη δομή ή τους προορισμούς του Markdown | Οι έλεγχοι δομής και η προστασία βάσει αναλυτή διατηρούν ανέπαφα τα URL, τον κώδικα και τη δομή του Markdown. |
| Οι σύνδεσμοι πρέπει να ακολουθούν το μεταφρασμένο δέντρο του αποθετηρίου | Οι σχετικοί σύνδεσμοι για Markdown, σημειωματάρια, εικόνες και αρχεία README ξαναγράφονται για `translations/<lang>/...`. |
| Ένα αποθετήριο περιέχει περισσότερα από απλό κείμενο | Μία ροή εργασιών μπορεί να χειριστεί Markdown, σημειωματάρια Jupyter, κείμενο εικόνων και ελέγχους σε επίπεδο αποθετηρίου. |

## Δείτε το Co-op Translator σε πραγματικά αποθετήρια

Το Co-op Translator έχει χρησιμοποιηθεί σε αποθετήρια εκμάθησης ανοιχτού κώδικα της Microsoft που συνδυάζουν μαθήματα, δείγματα κώδικα, συνδέσμους, σημειωματάρια και υποστηρικτικά στοιχεία.

| Αποθετήριο | Μεταφράσεις |
| --- | --- |
| [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) | [Περιήγηση στις μεταφράσεις](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) | [Περιήγηση στις μεταφράσεις](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [MCP for Beginners](https://github.com/microsoft/mcp-for-beginners) | [Περιήγηση στις μεταφράσεις](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>Εξερευνήστε περισσότερα πολύγλωσσα αποθετήρια εκμάθησης της Microsoft</summary>

- [LangChain4j for Beginners](https://github.com/microsoft/LangChain4j-for-Beginners)
- [AZD for Beginners](https://github.com/microsoft/AZD-for-beginners)
- [Edge AI for Beginners](https://github.com/microsoft/edgeai-for-beginners)
- [Building AI Agents from Zero to Production](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)
- [MCP Server and PostgreSQL Sample - Retail Sales Analysis](https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail)
- [Generative AI for Beginners using .NET](https://github.com/microsoft/Generative-AI-for-beginners-dotnet)
- [Generative AI for Beginners using Java](https://github.com/microsoft/generative-ai-for-beginners-java)
- [ML for Beginners](https://aka.ms/ml-beginners)
- [Data Science for Beginners](https://aka.ms/datascience-beginners)
- [AI for Beginners](https://aka.ms/ai-beginners)
- [Cybersecurity for Beginners](https://github.com/microsoft/Security-101)
- [Web Dev for Beginners](https://aka.ms/webdev-beginners)
- [IoT for Beginners](https://aka.ms/iot-beginners)
- [PhiCookBook](https://github.com/microsoft/PhiCookBook)

</details>

## Ξεκινήστε

Εγκαταστήστε το Co-op Translator και κάντε προεπισκόπηση της εργασίας χωρίς να ρυθμίσετε διαπιστευτήρια παρόχου:

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

Ρυθμίστε [διαπιστευτήρια Azure OpenAI, OpenAI ή Anthropic](./docs/configuration.md), έπειτα εκτελέστε τη μετάφραση και τον ντετερμινιστικό έλεγχο:

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Για την πρώτη εκτέλεση, ξεκινήστε με [Επιλέξτε τη ροή εργασιών σας](./docs/workflows.md). Συγκρίνει την τοπική μετάφραση, τον αυτοματισμό Python, το GitHub Actions, τα κοντέινερ και την ενσωμάτωση με πράκτορες ή επεξεργαστές.

Για ιστότοπους τεκμηρίωσης με προσαρμοσμένο φάκελο μεταφράσεων, χρησιμοποιήστε το
`translate -r docs --translations-dir i18n -l "ko" -md` για εγγραφή στο
`docs/i18n/ko/`. Δείτε την [αναφορά CLI](./docs/cli.md#common-examples) για τους κανόνες διαδρομών.

Για μεγαλύτερες δέσμες κειμένου, χρησιμοποιήστε το `translate -l "ko ja" -md --concurrency 4` για να επεξεργαστείτε ταυτόχρονα έως τέσσερις μεταφράσεις αρχείων/. Η προεπιλογή είναι μία. Δείτε την [παράλληλη επεξεργασία κειμένου](./docs/cli.md#text-concurrency) για το εύρος και τη χρήση.

Θέλετε πρώτα ένα αίτημα έλξης μετάφρασης; Ακολουθήστε τον οδηγό [Το πρώτο σας αίτημα έλξης μετάφρασης README](./docs/github-actions.md#your-first-readme-translation-pr): επιλέξτε μία γλώσσα, κάντε προεπισκόπηση της εργασίας και, στη συνέχεια, δημιουργήστε και ελέγξτε μια μετάφραση README πριν από τη συγχώνευση. Δεν απαιτείται ρύθμιση υπηρεσίας εικόνων.

## Πώς λειτουργεί

1. **Σχεδιασμός:** σαρώστε το αποθετήριο, κανονικοποιήστε τους κωδικούς γλωσσών και εντοπίστε το νέο ή παρωχημένο αρχικό περιεχόμενο.
2. **Μετάφραση:** επεξεργαστείτε Markdown, κελιά σημειωματάριων και κείμενο εικόνων με ρυθμισμένους παρόχους. Οι πράκτορες υποδοχής MCP μπορούν να μεταφράσουν τμήματα Markdown και σημειωματάριων.
3. **Διατήρηση δομής:** προστατεύστε τον κώδικα και τους προορισμούς URL και, στη συνέχεια, ξαναγράψτε τις σχετικές διαδρομές για το μεταφρασμένο δέντρο του αποθετηρίου.
4. **Παρακολούθηση και έλεγχος:** αποθηκεύστε μεταδεδομένα ανά γλώσσα, ώστε οι επόμενες εκτελέσεις να μπορούν να παραλείπουν αρχεία που δεν έχουν αλλάξει και να αναφέρουν μεταφράσεις που λείπουν, είναι παρωχημένες ή έχουν ελλιπή δομή.

Το μεταφρασμένο περιεχόμενο παραμένει στο αποθετήριο, όπου μπορεί να ελεγχθεί, να αποκτήσει έκδοση και να ενημερωθεί μαζί με το αρχικό περιεχόμενο.

Τα αρχεία πηγαίου κώδικα και τα κελιά σημειωματάριων χρησιμοποιούν πλέον SHA-256. Κατά την αναβάθμιση, τα παλαιότερα μεταδεδομένα MD5 επισημαίνουν τις μεταφράσεις ως παρωχημένες μία φορά. Κάντε προεπισκόπηση των επηρεαζόμενων αρχείων με το `translate -l "ko" -md --dry-run` πριν εκτελέσετε μια επί πληρωμή δέσμη μετάφρασης.

Τα μεταδεδομένα ανά γλώσσα παρακολουθούν την επικαιρότητα των μεταφράσεων· μάθετε περισσότερα σχετικά με τη [διαχείριση μεταφράσεων ως εκδόσιμων στοιχείων λογισμικού](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## Επιλέξτε το περιβάλλον εργασίας σας

| Περιβάλλον εργασίας | Κατάλληλο για | Οδηγός |
| --- | --- | --- |
| CLI | Τοπική εργασία σε αποθετήρια και δέσμες ενεργειών | [Αναφορά CLI](./docs/cli.md) |
| Python API | Εφαρμογές και προσαρμοσμένος αυτοματισμός | [Python API](./docs/api.md) |
| Διακομιστής MCP | Ροές εργασιών με πράκτορες και επεξεργαστές, συμπεριλαμβανομένης της μετάφρασης τμημάτων Markdown και σημειωματάριων από πράκτορες υποδοχής | [Διακομιστής MCP](./docs/mcp.md) |
| GitHub Actions | Μετάφραση αποθετηρίου στο CI | [GitHub Actions](./docs/github-actions.md) |
| Κοντέινερ | Απομονωμένες ή επαναλήψιμες εκτελέσεις CLI | [Γρήγορη εκτέλεση](#container) |

### Κοντέινερ

Γρήγορη εκτέλεση κοντέινερ με Bash ή Zsh:

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

Γρήγορη εκτέλεση κοντέινερ με PowerShell:

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## Παρουσιάστηκε από τη Microsoft

- **Η σειρά The Future of AI της Microsoft:** [Ξεκλειδώστε την παγκόσμια συνεργασία με το Co-op Translator: Αυτοματοποιήστε μεταφράσεις Markdown και εικόνων χρησιμοποιώντας το Azure AI Foundry](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **Ανοίξτε το στη Microsoft:** [Καθολική προσβασιμότητα σε πολλές γλώσσες με το Co-op Translator: Μελέτη περίπτωσης για το Phi-3 Cookbook](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [Κατακτήστε τις πολυγλωσσικές δυνατότητες: Εξερευνήστε το Co-op Translator με το Azure](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![Ανοίξτε στη Microsoft: Co-op Translator και Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## Μελέτες περίπτωσης και αναλύσεις μηχανικής σε βάθος

### Μελέτες περίπτωσης

- [Αυτοματοποιήστε μεταφράσεις Markdown και εικόνων με το Co-op Translator: Μελέτη περίπτωσης του Phi-3 Cookbook](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [Μετάφραση προγραμμάτων σπουδών AI και ML for Beginners σε λιγότερο από μία ημέρα](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### Αναλύσεις μηχανικής σε βάθος

- [Επανεξέταση της μετάφρασης τεκμηρίωσης: Αντιμετώπιση των μεταφράσεων ως εκδόσιμων στοιχείων λογισμικού](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [Επιδιόρθωση κατεστραμμένου Markdown σε μεταφράσεις τεχνητής νοημοσύνης: Ενίσχυση μιας γραμμής παραγωγής για χρήση σε παραγωγή](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## Τεκμηρίωση

- [Ιστότοπος τεκμηρίωσης](https://azure.github.io/co-op-translator/)
- [Επιλέξτε τη ροή εργασιών σας](./docs/workflows.md)
- [Ρύθμιση παραμέτρων](./docs/configuration.md)
- [Ρύθμιση του Azure AI](./docs/azure-ai-setup.md)
- [Αναφορά CLI](./docs/cli.md)
- [Python API](./docs/api.md)
- [Διακομιστής MCP](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [Πρότυπο γλωσσών README](./docs/readme-languages-template.md)
- [Υποστηριζόμενες γλώσσες](./docs/supported-languages.md)
- [Αντιμετώπιση προβλημάτων](./docs/troubleshooting.md)

### Οδηγός ειδικά για τη Microsoft

> [!NOTE]
> Μόνο για τους συντηρητές των αποθετηρίων «For Beginners» της Microsoft.

- [Ενημέρωση της λίστας «άλλων μαθημάτων»](./docs/microsoft-beginners.md)

## Υποστηριζόμενες γλώσσες και κλωνοποίηση

Το Co-op Translator υποστηρίζει περισσότερους από 50 κωδικούς γλωσσών και τοπικών ρυθμίσεων. Αναπτύξτε αυτήν την ενότητα για να περιηγηθείτε στα μεταφρασμένα αρχεία README και να δείτε πώς να κλωνοποιήσετε το αποθετήριο χωρίς τα στοιχεία μετάφρασης.

<details>
<summary>Προβολή υποστηριζόμενων γλωσσών και οδηγιών sparse-checkout</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Αραβικά](../ar/README.md) | [Βεγγαλικά](../bn/README.md) | [Βουλγαρικά](../bg/README.md) | [Βιρμανικά (Μιανμάρ)](../my/README.md) | [Κινεζικά (Απλοποιημένα)](../zh-CN/README.md) | [Κινεζικά (Παραδοσιακά, Χονγκ Κονγκ)](../zh-HK/README.md) | [Κινεζικά (Παραδοσιακά, Μακάο)](../zh-MO/README.md) | [Κινεζικά (Παραδοσιακά, Ταϊβάν)](../zh-TW/README.md) | [Κροατικά](../hr/README.md) | [Τσεχικά](../cs/README.md) | [Δανικά](../da/README.md) | [Ολλανδικά](../nl/README.md) | [Εσθονικά](../et/README.md) | [Φινλανδικά](../fi/README.md) | [Γαλλικά](../fr/README.md) | [Γερμανικά](../de/README.md) | [Ελληνικά](./README.md) | [Εβραϊκά](../he/README.md) | [Χίντι](../hi/README.md) | [Ουγγρικά](../hu/README.md) | [Ινδονησιακά](../id/README.md) | [Ιταλικά](../it/README.md) | [Ιαπωνικά](../ja/README.md) | [Κανάντα](../kn/README.md) | [Χμερ](../km/README.md) | [Κορεατικά](../ko/README.md) | [Λιθουανικά](../lt/README.md) | [Μαλαισιανά](../ms/README.md) | [Μαλαγιαλάμ](../ml/README.md) | [Μαράθι](../mr/README.md) | [Νεπαλικά](../ne/README.md) | [Νιγηριανά Πίντζιν](../pcm/README.md) | [Νορβηγικά](../no/README.md) | [Περσικά (Φαρσί)](../fa/README.md) | [Πολωνικά](../pl/README.md) | [Πορτογαλικά (Βραζιλία)](../pt-BR/README.md) | [Πορτογαλικά (Πορτογαλία)](../pt-PT/README.md) | [Παντζαμπικά (Γκουρμούχι)](../pa/README.md) | [Ρουμανικά](../ro/README.md) | [Ρωσικά](../ru/README.md) | [Σερβικά (Κυριλλικά)](../sr/README.md) | [Σλοβακικά](../sk/README.md) | [Σλοβενικά](../sl/README.md) | [Ισπανικά](../es/README.md) | [Σουαχίλι](../sw/README.md) | [Σουηδικά](../sv/README.md) | [Ταγκαλόγκ (Φιλιππινέζικα)](../tl/README.md) | [Ταμίλ](../ta/README.md) | [Τελούγκου](../te/README.md) | [Ταϊλανδικά](../th/README.md) | [Τουρκικά](../tr/README.md) | [Ουκρανικά](../uk/README.md) | [Ουρντού](../ur/README.md) | [Βιετναμέζικα](../vi/README.md)

> **Προτιμάτε να κάνετε κλωνοποίηση τοπικά;?**
>
> Αυτό το αποθετήριο περιλαμβάνει μεταφράσεις σε περισσότερες από 50 γλώσσες, γεγονός που αυξάνει σημαντικά το μέγεθος της λήψης. Για κλωνοποίηση χωρίς μεταφράσεις, χρησιμοποιήστε sparse checkout:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/Azure/co-op-translator.git
> cd co-op-translator
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/Azure/co-op-translator.git
> cd co-op-translator
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Έτσι θα λάβετε όλα όσα χρειάζεστε για να ολοκληρώσετε το μάθημα με πολύ ταχύτερη λήψη.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## Συνεισφορά

Γνωρίζετε κάποια γλώσσα και εντοπίσατε πρόβλημα σε μετάφραση; [Κάντε την πρώτη σας συνεισφορά χωρίς να γράψετε κώδικα](./CONTRIBUTING.md#your-first-contribution-no-coding-required) μοιράζοντας ένα παράδειγμα ή εξετάζοντας μια προτεινόμενη διόρθωση.

Δείτε το [CONTRIBUTING.md](./CONTRIBUTING.md) για ρυθμίσεις ανάπτυξης, συμβάσεις κώδικα και οδηγίες για αιτήματα έλξης.

[![Συνεισφέροντες του co-op-translator](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## Κώδικας δεοντολογίας

Αυτό το έργο έχει υιοθετήσει τον [Κώδικα δεοντολογίας για το λογισμικό ανοικτού κώδικα της Microsoft](https://opensource.microsoft.com/codeofconduct/).
Για περισσότερες πληροφορίες, δείτε τις [Συχνές ερωτήσεις για τον Κώδικα δεοντολογίας](https://opensource.microsoft.com/codeofconduct/faq/) ή επικοινωνήστε με τη διεύθυνση [opencode@microsoft.com](mailto:opencode@microsoft.com) για πρόσθετες ερωτήσεις ή σχόλια.

## Υπεύθυνη τεχνητή νοημοσύνη

Η Microsoft δεσμεύεται να βοηθά τους πελάτες της να χρησιμοποιούν υπεύθυνα τα προϊόντα τεχνητής νοημοσύνης της, να μοιράζεται όσα έχει μάθει και να οικοδομεί σχέσεις εμπιστοσύνης μέσω εργαλείων όπως οι Σημειώσεις διαφάνειας και οι Εκτιμήσεις επιπτώσεων. Πολλοί από αυτούς τους πόρους είναι διαθέσιμοι στη διεύθυνση [https://aka.ms/RAI](https://aka.ms/RAI).
Η προσέγγιση της Microsoft για την υπεύθυνη τεχνητή νοημοσύνη βασίζεται στις αρχές της για την τεχνητή νοημοσύνη: δικαιοσύνη, αξιοπιστία και ασφάλεια, προστασία προσωπικών δεδομένων και ασφάλεια, συμπερίληψη, διαφάνεια και λογοδοσία.

Τα μοντέλα φυσικής γλώσσας, εικόνας και ομιλίας μεγάλης κλίμακας —όπως αυτά που χρησιμοποιούνται σε αυτό το δείγμα— ενδέχεται να συμπεριφερθούν με άδικο, αναξιόπιστο ή προσβλητικό τρόπο, προκαλώντας έτσι βλάβη. Συμβουλευτείτε τη [Σημείωση διαφάνειας της υπηρεσίας Azure OpenAI](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) για να ενημερωθείτε σχετικά με τους κινδύνους και τους περιορισμούς.

Η συνιστώμενη προσέγγιση για τον μετριασμό αυτών των κινδύνων είναι να συμπεριλάβετε στην αρχιτεκτονική σας ένα σύστημα ασφαλείας που μπορεί να εντοπίζει και να αποτρέπει επιβλαβή συμπεριφορά. [Το Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) παρέχει ένα ανεξάρτητο επίπεδο προστασίας, ικανό να εντοπίζει επιβλαβές περιεχόμενο που δημιουργείται από χρήστες και από τεχνητή νοημοσύνη σε εφαρμογές και υπηρεσίες. Το Azure AI Content Safety περιλαμβάνει API κειμένου και εικόνων που σας επιτρέπουν να εντοπίζετε επιβλαβές υλικό. Διαθέτουμε επίσης ένα διαδραστικό Content Safety Studio, το οποίο σας επιτρέπει να προβάλλετε, να εξερευνάτε και να δοκιμάζετε δείγματα κώδικα για τον εντοπισμό επιβλαβούς περιεχομένου σε διάφορες μορφές. Η ακόλουθη [τεκμηρίωση γρήγορης εκκίνησης](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) σάς καθοδηγεί στην υποβολή αιτημάτων στην υπηρεσία.

Μια άλλη πτυχή που πρέπει να λάβετε υπόψη είναι η συνολική απόδοση της εφαρμογής. Σε εφαρμογές πολλαπλών μορφών και πολλαπλών μοντέλων, θεωρούμε ότι απόδοση σημαίνει πως το σύστημα λειτουργεί όπως αναμένετε εσείς και οι χρήστες σας, συμπεριλαμβανομένης της μη δημιουργίας επιβλαβών αποτελεσμάτων. Είναι σημαντικό να αξιολογείτε την απόδοση της συνολικής εφαρμογής σας χρησιμοποιώντας [μετρικές ποιότητας δημιουργίας, κινδύνου και ασφάλειας](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

Μπορείτε να αξιολογήσετε την εφαρμογή τεχνητής νοημοσύνης σας στο περιβάλλον ανάπτυξής σας χρησιμοποιώντας το [SDK του prompt flow](https://microsoft.github.io/promptflow/index.html). Είτε με ένα σύνολο δεδομένων δοκιμής είτε με έναν στόχο, οι έξοδοι της εφαρμογής παραγωγικής τεχνητής νοημοσύνης σας μετρώνται ποσοτικά με ενσωματωμένους αξιολογητές ή με προσαρμοσμένους αξιολογητές της επιλογής σας. Για να ξεκινήσετε να χρησιμοποιείτε το SDK του prompt flow για την αξιολόγηση του συστήματός σας, ακολουθήστε τον [οδηγό γρήγορης εκκίνησης](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk). Αφού εκτελέσετε μια αξιολόγηση, μπορείτε να [οπτικοποιήσετε τα αποτελέσματα στο Azure AI Studio](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## Εμπορικά σήματα

Αυτό το έργο ενδέχεται να περιέχει εμπορικά σήματα ή λογότυπα έργων, προϊόντων ή υπηρεσιών. Η εξουσιοδοτημένη χρήση των
εμπορικών σημάτων ή λογοτύπων της Microsoft υπόκειται και πρέπει να συμμορφώνεται με τις
[Οδηγίες εμπορικών σημάτων και επωνυμίας της Microsoft](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
Η χρήση εμπορικών σημάτων ή λογοτύπων της Microsoft σε τροποποιημένες εκδόσεις αυτού του έργου δεν πρέπει να προκαλεί σύγχυση ή να υπονοεί χορηγία από τη Microsoft.
Κάθε χρήση εμπορικών σημάτων ή λογοτύπων τρίτων υπόκειται στις πολιτικές των αντίστοιχων τρίτων.

## Λήψη βοήθειας

Για προβλήματα με το έργο, ανοίξτε ένα [ζήτημα στο GitHub](https://github.com/Azure/co-op-translator/issues). Για ερωτήσεις σχετικά με τη δημιουργία εφαρμογών τεχνητής νοημοσύνης, χρησιμοποιήστε τα κανάλια της κοινότητας Microsoft Foundry:

[![Discord του Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Φόρουμ προγραμματιστών του Microsoft Foundry](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)