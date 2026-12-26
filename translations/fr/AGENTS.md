# AGENTS.md

## Vue d’ensemble du projet

Co-op Translator est un outil en ligne de commande Python et un workflow GitHub Actions qui traduit des fichiers Markdown, des notebooks Jupyter et le texte des images dans plusieurs langues. Il organise les résultats dans des dossiers propres à chaque langue et synchronise les traductions avec le contenu source. Le projet est structuré comme une bibliothèque gérée par Poetry, avec des points d’entrée CLI.

### Vue d’ensemble de l’architecture

- Points d’entrée de la CLI (`translate`, `migrate-links`, `evaluate`) appeler une CLI unifiée qui distribue les tâches entre les flux de traduction, de migration des liens et d’évaluation.
- Le chargeur de configuration lit `.env` et détecte automatiquement le fournisseur LLM (Azure OpenAI ou OpenAI) et, si demandé, le fournisseur de traduction d’images configuré.
- Le cœur de traduction gère Markdown et les notebooks ; le pipeline de vision extrait le texte des images lorsque `-img` est utilisé.
- Les résultats sont organisés dans `translations/<lang>/` pour le texte et `translated_images/` pour les images, tout en préservant la structure d’origine.

### Technologies et frameworks clés

- Python 3.11–3.14, Poetry pour la gestion des paquets
- CLI : `click`
- LLM/SDK d’IA : Azure OpenAI, OpenAI, Semantic Kernel, Microsoft Agent Framework
- Vision : Azure AI Vision, Document Intelligence Read ou Azure OpenAI
- HTTP et données : `httpx`, `pydantic`
- Imagerie : `pillow`, `opencv-python`, `matplotlib`
- Outils : `pytest`, `black`, `ruff`

## Commandes d’installation

### Prérequis

- Python 3.11–3.14
- Abonnement Azure (facultatif, pour les services Azure AI)
- Accès à Internet pour les API LLM/API de vision (par exemple, Azure OpenAI/OpenAI, Azure AI Vision)

### Option A : Poetry (recommandée)

```bash
# From repository root
pip install poetry
poetry install

# Run any command via Poetry
poetry run translate --help
```

### Option B : pip/venv

```bash
# Create & activate virtual environment
python -m venv .venv
# Windows
.venv\\Scripts\\activate
# Linux/macOS
# source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# (Optional) Editable install for local development
pip install -e .
```

## Utilisation par les utilisateurs finaux

### Docker (image publiée)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

Remarques :
- Le point d’entrée par défaut est `translate`. Remplacez-le par `--entrypoint migrate-links` pour la migration des liens.
- Vérifiez que la visibilité du paquet GHCR est définie sur Public pour autoriser les téléchargements anonymes.

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### Configuration de l’environnement

Créez un fichier `.env` à la racine du dépôt et fournissez les identifiants/et les points de terminaison de votre modèle de langage, ainsi que, (si vous le souhaitez,) du service de vision. Pour configurer un fournisseur spécifique, consultez `docs/azure-ai-setup.md`.

### Variables d’environnement requises

Au moins un fournisseur LLM doit être configuré. Pour traduire des images, configurez un fournisseur de vision.

- Azure OpenAI (traduction de texte):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (autre option pour la traduction de texte):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (facultatif)
  - `OPENAI_CHAT_MODEL_ID` (requis avec le fournisseur OpenAI)
  - `OPENAI_BASE_URL` (facultatif ; la valeur par défaut est `https://api.openai.com/v1`)

- Choisissez un fournisseur de traduction d’images si vous utilisez `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (par défaut) utilise GPT-6.1 Terra sur Azure OpenAI pour la reconnaissance et la traduction. Il nécessite une entrée image, le mode JSON et un faible niveau de raisonnement. Dans ce mode, omettez les identifiants OCR distincts.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` sélectionne Document Intelligence Read (`2024-11-30`). Seul un `azure_computer_vision` utilise Image Analysis, désormais obsolète.
  - `AZURE_AI_SERVICE_API_KEY` (recommandé) ou l’ancien `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

Exemple `.env` extrait :

```bash
# Custom Terra deployment for image translation
AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME="<your-terra-deployment>"

# Azure OpenAI (primary option)
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<your-azure-openai>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"

# OpenAI (alternative option)
OPENAI_API_KEY="..."
OPENAI_ORG_ID="..."            # optional
OPENAI_CHAT_MODEL_ID="gpt-4o"   # required when using OpenAI
OPENAI_BASE_URL="https://api.openai.com/v1" # optional
```

Remarques :

- L’outil détecte automatiquement le fournisseur LLM disponible ; configurez Azure OpenAI ou OpenAI.
- L’OCR distinct nécessite à la fois `AZURE_AI_SERVICE_API_KEY` et `AZURE_AI_SERVICE_ENDPOINT`.
- La CLI affiche une erreur explicite si des variables requises sont manquantes.

## Workflow de développement

- Le code source se trouve dans `src/co_op_translator`; les tests, dans `tests/`.
- CLIs principales (installées via des points d’entrée):

```bash
# Translate content to one or more languages (space‑separated codes)
translate -l "fr es de"

# Restrict by content type
translate -l "ja" -md            # only Markdown
translate -l "ko" -nb            # only notebooks
translate -l "zh" -md -img       # Markdown + images

# Update links in previously translated notebooks/Markdown
migrate-links -l "all" -y
```

Consultez les autres documents d’utilisation dans `docs/`.

## Instructions pour les tests

Lancez les tests depuis la racine du dépôt. Certains tests peuvent nécessiter des identifiants d’API ; ignorez-les si nécessaire.

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

Couverture facultative (nécessite `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## Conventions de style du code

- Formateur : Black (configuré dans `pyproject.toml`, longueur de ligne : 88)
- Linter : Ruff (configuré dans `pyproject.toml`, longueur de ligne : 120)
- Vérification des types : mypy (configuration présente ; activez-la si l’outil est installé)

Commandes :

```bash
# Via Poetry
poetry run black .
poetry run ruff check .
poetry run ruff check . --fix   # safe auto‑fixes

# Or with global tools
black .
ruff check .
```

Organisez les sources Python dans `src/`, les tests dans `tests/`et privilégiez les imports explicites au sein de l’espace de noms du paquet (`co_op_translator.*`).

## Compilation et déploiement

Les artefacts de compilation sont publiés sur `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

L’automatisation avec GitHub Actions est prise en charge ; consultez :

- `docs/github-actions.md`

### Image de conteneur (GHCR)

- Image officielle : `ghcr.io/azure/co-op-translator:<tag>`
- Étiquettes : `latest` (sur main), des étiquettes sémantiques telles que `vX.Y.Z`et une étiquette `sha` tag
- Multi-architecture : `linux/amd64, linux/arm64` prise en charge via Buildx
- Modèle de Dockerfile : compiler les roues de dépendances dans l’étape builder (avec `build-essential` et `python3-dev`) et les installer depuis le répertoire local de roues dans l’étape runtime (`pip install --no-index --find-links=/wheels`)
- Workflow : `.github/workflows/docker-publish.yml` compile l’image et la publie sur GHCR

## Considérations de sécurité

- Conservez les clés d’API et les points de terminaison dans `.env` ou dans votre espace de stockage des secrets CI ; ne validez jamais de secrets dans le dépôt.
- Pour la traduction d’images, utilisez les identifiants du fournisseur de vision sélectionné.
- Vérifiez les quotas du fournisseur/et les limites de débit lors de l’exécution de grands lots de traduction.

## Consignes pour les demandes de tirage

### Avant de soumettre

1. **Testez vos modifications:**
   - Exécutez entièrement les notebooks concernés
   - Vérifiez que toutes les cellules s’exécutent sans erreur
   - Vérifiez que les résultats sont appropriés

2. **Mises à jour de la documentation:**
   - Mettez à jour `README.md` si vous ajoutez de nouveaux concepts
   - Ajoutez des commentaires aux notebooks pour expliquer le code complexe
   - Veillez à ce que les cellules Markdown expliquent leur objectif

3. **Modifications de fichiers:**
   - Évitez de valider les fichiers `.env` fichiers (utilisez `.env.example`)
   - Ne validez pas `venv/` ni les répertoires `__pycache__/` répertoires
   - Conservez les sorties des notebooks lorsqu’elles illustrent des concepts
   - Supprimez les fichiers temporaires et les notebooks de sauvegarde (`*-backup.ipynb`)

4. **Style et mise en forme:**
   - Respectez les consignes de style et de mise en forme
   - Exécutez `poetry run black .` et `poetry run ruff check .` pour vérifier les problèmes de style et de mise en forme

5. **Ajoutez/mettez à jour les tests et l’aide de la CLI:**
   - Ajoutez ou mettez à jour les tests lorsque le comportement change
   - Veillez à ce que l’aide de la CLI reste cohérente avec les modifications


### Message de commit et stratégie de fusion

Nous utilisons Squash and Merge par défaut. Le message final du commit squash doit respecter le format suivant :

```bash
<type>: <description> (#<PR number>)
```

Types autorisés :
- `Docs` — mises à jour de la documentation
- `Build` — système de compilation, dépendances, configuration/CI
- `Core` — fonctionnalités et fonctions principales (par exemple, `src/co_op_translator/core`)

Exemples :
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

Remarques :
- Les titres des PR reçoivent souvent automatiquement un préfixe en fonction des étiquettes ; vérifiez que le préfixe généré est correct.

### Format du titre de PR

Choisissez des titres clairs et concis. Privilégiez la même structure que celle du commit squash final :
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## Débogage et dépannage

- Problèmes courants et solutions : `docs/troubleshooting.md`
- Langues prises en charge et remarques (y compris les polices/problèmes connus): `docs/supported-languages.md`
- En cas de problème de liens dans les notebooks, relancez : `migrate-links -l "all" -y`

## Remarques à l’intention des agents

- Privilégiez Poetry pour des environnements reproductibles ; sinon, utilisez `requirements.txt`.
- Lors de l’exécution des CLI en CI, fournissez les secrets requis via des variables d’environnement ou par `.env` injection.
- Pour les utilisateurs de monorepo, ce dépôt fonctionne comme un paquet autonome ; aucune coordination entre sous-paquets n’est nécessaire.

- Conseils pour les architectures multiples : conservez `linux/arm64` lorsque les utilisateurs ARM (Apple Silicon/et les serveurs ARM) sont visés ; sinon, `linux/amd64` seulement suffit pour simplifier.
- Orientez les utilisateurs vers Docker Quick Start dans `README.md` s’ils préfèrent utiliser un conteneur ; incluez des variantes Bash et PowerShell en raison des différences de citation.