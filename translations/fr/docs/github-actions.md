# GitHub Actions

Utilisez GitHub Actions lorsque vous souhaitez qu’un dépôt traduise automatiquement les documents modifiés et ouvre une pull request contenant les fichiers générés.

Commencez par la configuration standard `GITHUB_TOKEN` y compris pour les dépôts d’organisation lorsque la politique l’autorise. Consultez [Configuration de l’application GitHub](#github-app-setup) lorsque votre organisation exige une identité d’application ou que vous avez besoin de déclencher automatiquement des workflows en aval.

**Modifications humaines:** ces workflows retraduisent intégralement les fichiers source modifiés et peuvent écraser les formulations modifiées dans leurs traductions. Examinez chaque PR avant de la fusionner. La préservation des modifications acceptées au niveau des blocs Markdown nécessite une intégration personnalisée avec le [fournisseur d’état de traduction de l’API Python](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Votre première PR de traduction du README

Commencez par un fichier `README.md` à la racine et une langue cible. Ce workflow traduit uniquement le Markdown ; Azure AI Vision n’est donc pas nécessaire.

1. Copiez [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([afficher le modèle sur GitHub](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) dans `.github/workflows/translate-readme.yml` le dépôt que vous souhaitez traduire, puis validez-le dans la branche par défaut de ce dépôt. Le modèle utilise l’Action racine dans `Azure/co-op-translator@main`, qui installe l’interface de ligne de commande depuis la même référence source. Épinglez une révision validée pour garantir la reproductibilité des exécutions.
2. Ouvrez **Actions > Translate README > Run workflow**, choisissez une langue et laissez **Preview only** coché. Examinez l’estimation des jetons à l’étape d’aperçu. L’aperçu n’appelle pas les fournisseurs de modèles, n’écrit aucune traduction et ne crée aucune PR.
3. Ajoutez les secrets d’un [fournisseur de texte](#prerequisites)et activez **Allow GitHub Actions to create and approve pull requests** dans **Settings > Actions > General**. Le modèle demande `contents: write` et `pull-requests: write` pour son job ; vous n’avez pas besoin de modifier les autorisations par défaut de chaque workflow. Si la politique de l’organisation bloque ces autorisations ou ce paramètre, demandez à un administrateur si une [GitHub App](#github-app-setup).
4. Relancez le workflow avec **Preview only** décoché. Il effectue un aperçu, traduit, exécute `co-op-review --readme-only`puis crée ou met à jour une PR de traduction uniquement si la traduction et la révision réussissent. Le résumé du workflow contient un lien vers la PR.
5. Vérifiez la formulation et les modifications de fichiers dans la PR, puis fusionnez-la lorsque vous êtes prêt. Le workflow ne fusionne rien automatiquement.

La PR contient uniquement `translations/<language>/README.md` et son fichier de métadonnées linguistiques. Le README source reste inchangé, et les liens vers les autres documents continuent de pointer vers les documents source. Le corps de la PR répertorie les fichiers modifiés et les résultats de la révision structurelle. En cas d’échec de la traduction ou de la révision, consultez le résumé du workflow et les journaux de l’étape en échec ; aucune PR n’est créée. S’il n’y a aucune modification, aucune nouvelle PR n’est nécessaire.

**Remarque concernant les organisations et la CI:** Une GitHub App est facultative et n’est pas obligatoire parce que le dépôt appartient à une organisation. Avec `GITHUB_TOKEN`, les workflows de pull request qui ouvrent, mettent à jour ou rouvrent une PR nécessitent qu’un utilisateur disposant d’un accès en écriture sélectionne **Approve workflows to run**. Les workflows Push ne sont pas déclenchés par ce jeton. Pour une CI en aval sans intervention, consultez [Configuration de l’application GitHub](#github-app-setup) et les [règles de déclenchement des workflows de GitHub](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## Prérequis

Avant de créer le workflow, configurez les secrets des services d’IA nécessaires à votre exécution de traduction.

La traduction de texte nécessite un fournisseur de modèle linguistique :

- Azure OpenAI : `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI : `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`, ainsi que les secrets facultatifs `OPENAI_ORG_ID` et `OPENAI_BASE_URL`
- Anthropic : `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`, ainsi que les secrets facultatifs `ANTHROPIC_BASE_URL`

La traduction d’images utilise GPT-6.1 Terra par défaut. [Consultez les étapes de migration](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) avant de mettre à niveau les workflows qui omettent `CO_OP_TRANSLATOR_VISION_PROVIDER`. Définissez le fournisseur dans le `env` de l’étape de traduction pour le remplacer.

- `azure_document_intelligence` uses `AZURE_AI_SERVICE_API_KEY` et les `AZURE_AI_SERVICE_ENDPOINT` secrets en plus de votre fournisseur de texte.
- `azure_openai` (default) utilise les secrets Azure OpenAI ci-dessus. Définissez `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` pour un déploiement Terra personnalisé, distinct du modèle de chat.
- `azure_computer_vision` est obsolète. Image Analysis 4.0 sera retiré le 25 septembre 2028.

Consultez [Configuration](configuration.md) et [Configuration Azure AI](azure-ai-setup.md) pour les détails de la configuration locale.

## Configuration standard

Après avoir essayé le workflow README, utilisez cette configuration pour traduire les fichiers Markdown d’un dépôt dans plusieurs langues. Elle exécute une révision Markdown avant d’ouvrir une PR et ne nécessite pas Azure AI Vision.

### Étape 1 : Ajouter les secrets du dépôt

Dans votre dépôt cible, ouvrez **Settings** > **Secrets and variables** > **Actions**, puis ajoutez les secrets du fournisseur que votre workflow utilisera.

![Sélectionnez Actions secrets](../../../docs/assets/github-actions/select-setting-action.png)

### Étape 2 : Activer les autorisations du workflow

Ouvrez **Settings** > **Actions** > **General**.

Sous **Workflow permissions**:

1. Activez **Allow GitHub Actions to create and approve pull requests**.
2. Enregistrez le paramètre.

Le job ci-dessous demande explicitement `contents: write` et `pull-requests: write` . Conservez inchangées les autorisations de workflow par défaut du dépôt. Si la politique de l’organisation bloque la création de PR, demandez à un administrateur si une [GitHub App](#github-app-setup).

### Étape 3 : Ajouter le workflow

Créez `.github/workflows/co-op-translator.yml`:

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

Remplacez `TARGET_LANGUAGES` par les langues dont votre projet a besoin. La révision utilise l’API Python pour vérifier uniquement le Markdown, comme l’étape de traduction. Une erreur de traduction ou de révision arrête le job avant la création de la PR. Le workflow ne fusionne pas automatiquement la PR. Pour les grands dépôts, ajoutez un `paths:` filtre sous `on.push` afin que le workflow ne s’exécute qu’en cas de modification de la documentation.

### Facultatif : notebooks et images

Pour les notebooks, ajoutez `-nb` à la commande de traduction et définissez `notebook=True` à l’étape de révision. Pour le texte des images, transmettez le [sélecteur du fournisseur et les secrets requis](#prerequisites) dans le `env`de l’étape de traduction, ajoutez `-img` à la commande et ajoutez `translated_images/` à l’étape de PR de `add-paths`. Examinez visuellement les images traduites ; la révision déterministe ne certifie ni le texte des images ni l’exactitude linguistique.

## Configuration de l’application GitHub

Utilisez une GitHub App approuvée lorsque votre organisation exige une identité d’application, ou lorsque la PR générée doit déclencher la CI en aval sans l’étape d’ `GITHUB_TOKEN` approbation. Une application ne contourne pas la politique de l’organisation ; les administrateurs contrôlent toujours son installation et ses autorisations.

### Étape 1 : Créer ou installer une GitHub App

Utilisez une application existante fournie par l’organisation si elle est disponible, ou créez-en une avec un accès en lecture et en/écriture à **Contents** et **Pull requests**. Installez-la sur le dépôt cible avec toute approbation organisationnelle requise.

Notez :

- App ID
- le contenu de la clé privée

Enregistrez-les dans des secrets du dépôt :

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### Étape 2 : Générer un jeton d’application

Ajoutez cette étape immédiatement avant l’étape de pull request existante. Pour le modèle README, utilisez la même condition de réussite afin que les aperçus et les traductions en échec ne demandent pas de jeton d’application :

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

Modifiez ensuite uniquement l’entrée existante de l’étape de pull request `token` pour utiliser `${{ steps.generate_token.outputs.token }}`. Conservez inchangés sa condition de réussite, sa branche, le corps de la PR et `add-paths` . Par défaut, le jeton est limité au dépôt courant. Si vous adaptez la configuration standard plutôt que le modèle README, omettez le `if` ci-dessus : ce workflow utilise la condition de réussite par défaut, de sorte que la création du jeton et de la PR n’a lieu qu’après la réussite de la traduction et de la révision.

Consultez l’ [Action create-github-app-token](https://github.com/actions/create-github-app-token/tree/v2) officielle pour l’installation et les autorisations du jeton.

## Limites des runners

Les runners hébergés par GitHub ont une durée maximale d’exécution par job. Les grands dépôts ou un grand nombre de langues cibles peuvent dépasser cette limite.

Pour les charges de travail de traduction importantes :

- Traduisez moins de langues par exécution.
- Utilisez des indicateurs de contenu tels que `-md`, `-nb`, ou `-img`.
- Utilisez un runner auto-hébergé lorsque la taille du dépôt ou la latence du modèle rendent les runners hébergés peu fiables.

## Révision en CI

Utilisez `co-op-review` lorsqu’une pull request doit valider les traductions générées sans appeler les fournisseurs LLM ou Vision.

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` est une commande de révision déterministe en version bêta. Ses vérifications et son schéma de sortie peuvent évoluer, mais elle est conçue pour être sûre en CI, car elle n’écrit aucun fichier et n’appelle aucun fournisseur de modèle.