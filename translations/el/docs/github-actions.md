# GitHub Actions

Χρησιμοποιήστε το GitHub Actions όταν θέλετε ένα αποθετήριο να μεταφράζει αυτόματα την τεκμηρίωση που έχει αλλάξει και να ανοίγει ένα αίτημα έλξης με τα παραγόμενα αποτελέσματα.

Ξεκινήστε με την τυπική `GITHUB_TOKEN` ρύθμιση, ακόμη και για αποθετήρια οργανισμών όπου το επιτρέπει η πολιτική. Δείτε τη [Ρύθμιση GitHub App](#github-app-setup) αν ο οργανισμός σας απαιτεί ταυτότητα App ή χρειάζεστε αυτόματες εκτελέσεις επόμενων ροών εργασίας.

**Ανθρώπινες επεξεργασίες:** αυτές οι ροές εργασίας μεταφράζουν ξανά ολόκληρα τα τροποποιημένα αρχεία προέλευσης και μπορεί να αντικαταστήσουν διατυπώσεις που έχουν τροποποιηθεί στις μεταφράσεις τους. Ελέγχετε κάθε αίτημα έλξης πριν από τη συγχώνευση. Η διατήρηση αποδεκτών επεξεργασιών σε επίπεδο μπλοκ Markdown απαιτεί προσαρμοσμένη ενσωμάτωση με τον [πάροχο κατάστασης μετάφρασης του Python API](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Το πρώτο σας αίτημα έλξης για μετάφραση README

Ξεκινήστε με ένα ριζικό `README.md` και μία γλώσσα-στόχο. Αυτή η ροή εργασίας μεταφράζει μόνο Markdown, επομένως δεν απαιτείται το Azure AI Vision.

1. Αντιγράψτε [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([δείτε το πρότυπο στο GitHub](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) στο `.github/workflows/translate-readme.yml` αποθετήριο που θέλετε να μεταφράσετε και υποβάλετέ το στον προεπιλεγμένο κλάδο του αποθετηρίου. Το πρότυπο χρησιμοποιεί τη ριζική ενέργεια στο `Azure/co-op-translator@main`, η οποία εγκαθιστά το CLI από την ίδια αναφορά πηγής. Καρφιτσώστε μια ελεγμένη υποβολή για επαναλήψιμες εκτελέσεις.
2. Ανοίξτε το **Actions > Translate README > Run workflow**, επιλέξτε μια γλώσσα και αφήστε την επιλογή **Μόνο προεπισκόπηση** επιλεγμένη. Ελέγξτε την εκτίμηση διακριτικών στο βήμα προεπισκόπησης. Η προεπισκόπηση δεν καλεί παρόχους μοντέλων, δεν γράφει μεταφράσεις και δεν δημιουργεί αίτημα έλξης.
3. Προσθέστε τα μυστικά για έναν [πάροχο κειμένου](#prerequisites)και ενεργοποιήστε την επιλογή **Να επιτρέπεται στο GitHub Actions η δημιουργία και έγκριση αιτημάτων έλξης** στην ενότητα **Settings > Actions > General**. Το πρότυπο ζητά τα `contents: write` και `pull-requests: write` για την εργασία του· δεν χρειάζεται να αλλάξετε τα προεπιλεγμένα δικαιώματα για κάθε ροή εργασίας. Αν η πολιτική του οργανισμού αποκλείει αυτά τα δικαιώματα ή αυτήν τη ρύθμιση, ζητήστε από έναν διαχειριστή να σας ενημερώσει για μια εγκεκριμένη [GitHub App](#github-app-setup).
4. Εκτελέστε ξανά τη ροή εργασίας με την επιλογή **Μόνο προεπισκόπηση** απενεργοποιημένη. Εκτελεί προεπισκόπηση, μετάφραση και `co-op-review --readme-only`, και δημιουργεί ή ενημερώνει ένα αίτημα έλξης μετάφρασης μόνο αφού ολοκληρωθούν επιτυχώς η μετάφραση και ο έλεγχος. Η σύνοψη της ροής εργασίας περιέχει σύνδεσμο προς το αίτημα έλξης.
5. Ελέγξτε τη διατύπωση και τις αλλαγές αρχείων στο αίτημα έλξης και, όταν είστε έτοιμοι, συγχωνεύστε το. Η ροή εργασίας δεν το συγχωνεύει αυτόματα.

Το αίτημα έλξης περιλαμβάνει μόνο το `translations/<language>/README.md` και το αρχείο μεταδεδομένων γλώσσας του. Το README πηγής παραμένει αμετάβλητο και οι σύνδεσμοι προς άλλα έγγραφα εξακολουθούν να παραπέμπουν στα έγγραφα πηγής. Το σώμα του αιτήματος έλξης παραθέτει τα αρχεία που άλλαξαν και τα αποτελέσματα του δομικού ελέγχου. Αν αποτύχει η μετάφραση ή ο έλεγχος, εξετάστε τη σύνοψη της ροής εργασίας και τα αρχεία καταγραφής του βήματος που απέτυχε· δεν δημιουργείται αίτημα έλξης. Αν δεν υπάρχουν αλλαγές, δεν χρειάζεται νέο αίτημα έλξης.

**Σημείωση για οργανισμούς και CI:** Το GitHub App είναι προαιρετικό, όχι απαίτηση επειδή ανήκετε σε οργανισμό. Με `GITHUB_TOKEN`, οι ροές εργασίας αιτημάτων έλξης για το άνοιγμα, την ενημέρωση ή το εκ νέου άνοιγμα ενός αιτήματος απαιτούν από έναν χρήστη με δικαίωμα εγγραφής να επιλέξει **Έγκριση εκτέλεσης ροών εργασίας**. Οι ροές εργασίας Push δεν ενεργοποιούνται από αυτό το διακριτικό. Για μη επιτηρούμενο downstream CI, δείτε τη [Ρύθμιση GitHub App](#github-app-setup) και τους [κανόνες ενεργοποίησης ροών εργασίας του GitHub](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## Προαπαιτούμενα

Πριν δημιουργήσετε τη ροή εργασίας, διαμορφώστε τα μυστικά υπηρεσιών AI που χρειάζεται η εκτέλεση μετάφρασης.

Για τη μετάφραση κειμένου απαιτείται ένας πάροχος γλωσσικού μοντέλου:

- Azure OpenAI: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI: `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`, συν προαιρετικά `OPENAI_ORG_ID` και `OPENAI_BASE_URL`
- Anthropic: `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`, συν προαιρετικά `ANTHROPIC_BASE_URL`

Η μετάφραση εικόνων χρησιμοποιεί από προεπιλογή το GPT-6.1 Terra. [Ελέγξτε τα βήματα μετάβασης](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) πριν αναβαθμίσετε ροές εργασίας που παραλείπουν το `CO_OP_TRANSLATOR_VISION_PROVIDER`. Ορίστε τον πάροχο στο βήμα μετάφρασης, στην παράμετρο `env` για να τον παρακάμψετε.

- `azure_document_intelligence` uses `AZURE_AI_SERVICE_API_KEY` και `AZURE_AI_SERVICE_ENDPOINT` τα μυστικά μαζί με τον πάροχο κειμένου.
- `azure_openai` (προεπιλογή) χρησιμοποιεί τα μυστικά Azure OpenAI παραπάνω. Ορίστε το `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` για μια προσαρμοσμένη ανάπτυξη Terra, ξεχωριστή από το μοντέλο συνομιλίας.
- `azure_computer_vision` είναι παρωχημένο. Το Image Analysis 4.0 αποσύρεται στις 25 Σεπτεμβρίου 2028.

Δείτε τις ενότητες [Διαμόρφωση](configuration.md) και [Ρύθμιση Azure AI](azure-ai-setup.md) για λεπτομέρειες τοπικής διαμόρφωσης.

## Τυπική ρύθμιση

Αφού δοκιμάσετε τη ροή εργασίας README, χρησιμοποιήστε αυτήν τη ρύθμιση για να μεταφράσετε τα αρχεία Markdown ενός αποθετηρίου σε πολλές γλώσσες. Εκτελεί έλεγχο Markdown πριν ανοίξει αίτημα έλξης και δεν απαιτεί το Azure AI Vision.

### Βήμα 1: Προσθήκη μυστικών αποθετηρίου

Στο αποθετήριο-στόχο, ανοίξτε τις **Settings** > **Secrets and variables** > **Actions**, και, στη συνέχεια, προσθέστε τα μυστικά παρόχων που θα χρησιμοποιήσει η ροή εργασίας.

![Επιλέξτε Actions secrets](../../../docs/assets/github-actions/select-setting-action.png)

### Βήμα 2: Ενεργοποίηση δικαιωμάτων ροής εργασίας

Ανοίξτε τις **Settings** > **Actions** > **General**.

Στην ενότητα **Workflow permissions**:

1. ενεργοποιήστε την επιλογή **Να επιτρέπεται στο GitHub Actions η δημιουργία και έγκριση αιτημάτων έλξης**.
2. Αποθηκεύστε τη ρύθμιση.

Η παρακάτω εργασία ζητά ρητά τα `contents: write` και `pull-requests: write` . Διατηρήστε αμετάβλητα τα προεπιλεγμένα δικαιώματα ροής εργασίας του αποθετηρίου. Αν η πολιτική του οργανισμού αποκλείει τη δημιουργία αιτημάτων έλξης, ζητήστε από έναν διαχειριστή να σας ενημερώσει για μια εγκεκριμένη [GitHub App](#github-app-setup).

### Βήμα 3: Προσθήκη της ροής εργασίας

Δημιουργήστε το `.github/workflows/co-op-translator.yml`:

```yaml
name: Co-op Translator

on:
  push:
    branches:
      - main

jobs:
  co-op-translator:
    runs-on: ubuntu-latest
    env:
      TARGET_LANGUAGES: "es fr de"

    permissions:
      contents: write
      pull-requests: write

    steps:
      - name: Checkout repository
        uses: actions/checkout@v4
        with:
          fetch-depth: 0

      - name: Set up Python
        uses: actions/setup-python@v7
        with:
          python-version: "3.11"

      - name: Install Co-op Translator
        run: |
          python -m pip install --upgrade pip
          pip install co-op-translator

      - name: Run Co-op Translator
        env:
          PYTHONIOENCODING: utf-8
          AZURE_OPENAI_API_KEY: ${{ secrets.AZURE_OPENAI_API_KEY }}
          AZURE_OPENAI_ENDPOINT: ${{ secrets.AZURE_OPENAI_ENDPOINT }}
          AZURE_OPENAI_MODEL_NAME: ${{ secrets.AZURE_OPENAI_MODEL_NAME }}
          AZURE_OPENAI_CHAT_DEPLOYMENT_NAME: ${{ secrets.AZURE_OPENAI_CHAT_DEPLOYMENT_NAME }}
          AZURE_OPENAI_API_VERSION: ${{ secrets.AZURE_OPENAI_API_VERSION }}
          OPENAI_API_KEY: ${{ secrets.OPENAI_API_KEY }}
          OPENAI_ORG_ID: ${{ secrets.OPENAI_ORG_ID }}
          OPENAI_CHAT_MODEL_ID: ${{ secrets.OPENAI_CHAT_MODEL_ID }}
          OPENAI_BASE_URL: ${{ secrets.OPENAI_BASE_URL }}
          ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
          ANTHROPIC_MODEL: ${{ secrets.ANTHROPIC_MODEL }}
          ANTHROPIC_BASE_URL: ${{ secrets.ANTHROPIC_BASE_URL }}
        run: |
          translate -l "$TARGET_LANGUAGES" -md -y

      - name: Review Markdown translations
        run: |
          python - <<'PY'
          import os
          from co_op_translator.api import run_review

          run_review(
              language_codes=os.environ["TARGET_LANGUAGES"].split(),
              markdown=True,
              notebook=False,
              output_format="github",
          )
          PY

      - name: Create Pull Request with translations
        uses: peter-evans/create-pull-request@v5
        with:
          token: ${{ secrets.GITHUB_TOKEN }}
          commit-message: "Update translations via Co-op Translator"
          title: "Update translations via Co-op Translator"
          body: |
            This PR updates translations for recent changes to the main branch.
            Markdown structure, freshness, and local links were reviewed.
            Review translation wording before merging.

            Generated by Co-op Translator.
          branch: update-translations
          base: main
          labels: translation, automated-pr
          delete-branch: true
          add-paths: |
            translations/
```

Αλλάξτε το `TARGET_LANGUAGES` στις γλώσσες που χρειάζεται το έργο σας. Ο έλεγχος χρησιμοποιεί το Python API για να ελέγχει μόνο Markdown, όπως και το βήμα μετάφρασης. Ένα σφάλμα μετάφρασης ή ελέγχου διακόπτει την εργασία πριν από τη δημιουργία αιτήματος έλξης. Η ροή εργασίας δεν συγχωνεύει αυτόματα το αίτημα έλξης. Για μεγάλα αποθετήρια, προσθέστε ένα `paths:` φίλτρο στην ενότητα `on.push` ώστε η ροή εργασίας να εκτελείται μόνο όταν αλλάζει η τεκμηρίωση.

### Προαιρετικά: σημειωματάρια και εικόνες

Για σημειωματάρια, προσθέστε το `-nb` στην εντολή μετάφρασης και ορίστε το `notebook=True` στο βήμα ελέγχου. Για κείμενο εικόνων, περάστε τον [επιλογέα παρόχου και τα απαιτούμενα μυστικά](#prerequisites) στην ενότητα `env`του βήματος μετάφρασης, προσθέστε το `-img` στην εντολή και προσθέστε το `translated_images/` στο βήμα `add-paths`του αιτήματος έλξης. Ελέγχετε οπτικά τις μεταφρασμένες εικόνες· ο ντετερμινιστικός έλεγχος δεν πιστοποιεί το κείμενο των εικόνων ή τη γλωσσική ακρίβεια.

## Ρύθμιση GitHub App

Χρησιμοποιήστε ένα εγκεκριμένο GitHub App όταν ο οργανισμός σας απαιτεί ταυτότητα App ή όταν το παραγόμενο αίτημα έλξης πρέπει να ενεργοποιεί downstream CI χωρίς το βήμα `GITHUB_TOKEN` έγκρισης. Ένα App δεν παρακάμπτει την πολιτική του οργανισμού· οι διαχειριστές εξακολουθούν να ελέγχουν την εγκατάσταση και τα δικαιώματά του.

### Βήμα 1: Δημιουργία ή εγκατάσταση GitHub App

Χρησιμοποιήστε ένα υπάρχον App που παρέχεται από τον οργανισμό, αν είναι διαθέσιμο, ή δημιουργήστε ένα με δικαιώματα ανάγνωσης/εγγραφής για τα **Contents** και **Pull requests**. Εγκαταστήστε το στο αποθετήριο-στόχο με όποια έγκριση οργανισμού απαιτείται.

Καταγράψτε τα εξής:

- Αναγνωριστικό App
- Περιεχόμενα ιδιωτικού κλειδιού

Αποθηκεύστε τα ως μυστικά αποθετηρίου:

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### Βήμα 2: Δημιουργία διακριτικού App

Προσθέστε αυτό το βήμα αμέσως πριν από το υπάρχον βήμα αιτήματος έλξης. Για το πρότυπο README, χρησιμοποιήστε την ίδια συνθήκη επιτυχίας, ώστε να μη ζητείται διακριτικό App για προεπισκοπήσεις και αποτυχημένες μεταφράσεις:

```yaml
      - name: Authenticate GitHub App
        id: generate_token
        if: ${{ !inputs.preview && steps.translate.outcome == 'success' && steps.review.outcome == 'success' }}
        uses: actions/create-github-app-token@v2
        with:
          app-id: ${{ secrets.GH_APP_ID }}
          private-key: ${{ secrets.GH_APP_PRIVATE_KEY }}
          permission-contents: write
          permission-pull-requests: write
```

Στη συνέχεια, αλλάξτε μόνο την είσοδο `token` του υπάρχοντος βήματος αιτήματος έλξης σε `${{ steps.generate_token.outputs.token }}`. Διατηρήστε αμετάβλητα τη συνθήκη επιτυχίας, τον κλάδο, το σώμα του αιτήματος έλξης και το `add-paths` . Από προεπιλογή, το διακριτικό περιορίζεται στο τρέχον αποθετήριο. Όταν προσαρμόζετε την τυπική ρύθμιση αντί για το πρότυπο README, παραλείψτε το παραπάνω `if` : αυτή η ροή εργασίας χρησιμοποιεί την προεπιλεγμένη συνθήκη επιτυχίας, επομένως η δημιουργία διακριτικού και αιτήματος έλξης εκτελούνται μόνο αφού ολοκληρωθούν επιτυχώς η μετάφραση και ο έλεγχος.

Δείτε την επίσημη [ενέργεια create-github-app-token](https://github.com/actions/create-github-app-token/tree/v2) για πληροφορίες σχετικά με την εγκατάσταση και τα δικαιώματα του διακριτικού.

## Όρια εκτελεστών

Οι εκτελεστές που φιλοξενούνται στο GitHub έχουν μέγιστη διάρκεια εργασίας. Μεγάλα αποθετήρια ή πολλές γλώσσες-στόχοι ενδέχεται να υπερβούν αυτό το όριο.

Για μεγάλους φόρτους εργασίας μετάφρασης:

- Μεταφράστε λιγότερες γλώσσες ανά εκτέλεση.
- Χρησιμοποιήστε σημαίες περιεχομένου όπως το `-md`, `-nb`, ή το `-img`.
- Χρησιμοποιήστε έναν αυτοφιλοξενούμενο εκτελεστή όταν το μέγεθος του αποθετηρίου ή η καθυστέρηση του μοντέλου καθιστούν αναξιόπιστους τους φιλοξενούμενους εκτελεστές.

## Έλεγχος στο CI

Χρησιμοποιήστε το `co-op-review` όταν ένα αίτημα έλξης πρέπει να επικυρώνει τις παραγόμενες μεταφράσεις χωρίς να καλεί παρόχους LLM ή Vision.

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` είναι μια beta ντετερμινιστική εντολή ελέγχου. Οι έλεγχοι και το σχήμα εξόδου της ενδέχεται να εξελιχθούν, αλλά έχει σχεδιαστεί ώστε να είναι ασφαλής για CI, επειδή δεν γράφει αρχεία ούτε καλεί παρόχους μοντέλων.