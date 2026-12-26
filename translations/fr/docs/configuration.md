# Configuration

Co-op Translator nécessite un fournisseur de modèles de langue. La traduction d’images nécessite également un [fournisseur d’images](#azure-ai-vision).

La configuration est lue à partir des variables d’environnement. Pour les projets locaux, placez-les dans un `.env` fichier à la racine du projet.

Pour configurer une ressource Azure, consultez [Configuration d’Azure AI](azure-ai-setup.md).

## Configuration de l’environnement d’exécution local

Utilisez un environnement virtuel avant d’exécuter la CLI localement. Co-op Translator prend en charge Python 3.11 à 3.14.

Pour une utilisation normale de la CLI, installez le package publié dans un environnement virtuel :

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

### Développement du dépôt

Pour développer le dépôt, installez plutôt les dépendances depuis la racine du projet :

```bash
poetry install
poetry run translate --help
```

Une fois la CLI disponible, configurez un fournisseur de modèles de langue dans `.env`.

## Sélection du fournisseur

L’outil détecte automatiquement les fournisseurs dans l’ordre suivant :

1. Azure OpenAI
2. OpenAI
3. Anthropic

La traduction nécessite des identifiants du fournisseur, à l’exception des aperçus tels que `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`, et `run_review` sont des opérations de maintenance déterministes qui ne nécessitent pas d’identifiants du fournisseur.

## Backend du client de modèle

À partir de Co-op Translator 0.22.0, Azure OpenAI, OpenAI et Anthropic utilisent Microsoft Agent Framework par défaut. Aucun paramètre de backend n’est nécessaire pour une utilisation normale.

Semantic Kernel reste temporairement disponible pour assurer la compatibilité. Pour le sélectionner explicitement, définissez :

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

L’utilisation de Semantic Kernel émet un avertissement de dépréciation. Il est prévu de faire de Semantic Kernel une dépendance facultative dans la version 0.23.0 et de supprimer l’intégration dans la version 0.24.0, sous réserve des résultats de compatibilité et des retours des utilisateurs. Anthropic nécessite `agent-framework`; sélectionner explicitement `semantic-kernel` avec Anthropic entraîne une erreur de configuration. Les valeurs non valides provoquent une erreur lors de l’initialisation du traducteur utilisant un fournisseur, au lieu d’un retour silencieux à une autre option. Suivez le déploiement et signalez les problèmes dans [le ticket GitHub #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

Utilisez Azure OpenAI lorsque votre modèle est déployé dans Azure AI Foundry ou Azure OpenAI Service.

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Le contrôle de connectivité utilise le point de terminaison, la clé API, la version de l’API et le nom du déploiement avant le début de la traduction.

## OpenAI

Utilisez OpenAI lorsque vous appelez directement l’API OpenAI.

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` est obligatoire, car le traducteur a besoin d’un modèle de chat explicite pour les appels API.

Laissez `OPENAI_ORG_ID` et `OPENAI_BASE_URL` non définis pour la configuration par défaut. Ajoutez un identifiant d’organisation uniquement si votre compte en a besoin, ou une URL de base uniquement si vous utilisez un point de terminaison personnalisé. Ne copiez pas de valeurs fictives pour les paramètres facultatifs.

## Anthropic Claude

Utilisez Anthropic lorsque vous appelez directement l’API Claude. Créez une [clé API Anthropic](https://platform.claude.com/docs/en/get-started) et choisissez un [ID de modèle Claude](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` et `ANTHROPIC_MODEL` sont obligatoires. Vous n’avez pas besoin de définir `CO_OP_TRANSLATOR_MODEL_CLIENT`; Agent Framework est le backend par défaut.

Laissez `ANTHROPIC_BASE_URL` non défini pour l’API Anthropic. Définissez-le uniquement si vous utilisez un point de terminaison personnalisé.

`ANTHROPIC_MAX_TOKENS` est défini par défaut sur `8192`, ce qui laisse de la place aux scripts à forte densité de jetons, comme ceux en meitei mayek. Réduisez cette valeur si votre modèle ou votre point de terminaison compatible avec Anthropic limite la sortie à une valeur inférieure.

## Azure AI Vision

La traduction d’images utilise par défaut [GPT-6.1 Terra sur Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Elle utilise le déploiement de chat Terra ou, pour un autre modèle de texte, le déploiement nommé `gpt-6.1-terra`. Définissez `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` pour utiliser un déploiement personnalisé. Des clés OCR distinctes ne modifient pas la valeur par défaut.

Pour utiliser un OCR distinct, configurez Document Intelligence Read en complément de votre fournisseur de texte existant (Azure OpenAI, OpenAI ou Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

Le fournisseur historique nécessite `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`. Microsoft mettra fin à Image Analysis 4.0 le **25 septembre 2028**. [Consultez les étapes de migration](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Si la traduction d’images est sélectionnée avec `-img`, `images=True`, ou sans filtre de type de contenu, l’outil vérifie la configuration de Vision avant le début de la traduction.

## Plusieurs ensembles d’identifiants

La couche de configuration prend en charge plusieurs ensembles d’identifiants en ajoutant le même indice en suffixe aux variables :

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

Chaque ensemble doit être complet. Le contrôle d’intégrité sélectionne un ensemble fonctionnel avant la poursuite de la traduction.

OpenAI et Anthropic prennent en charge la même convention de suffixe. Conservez le même suffixe pour toutes les variables d’un ensemble d’identifiants, y compris les valeurs facultatives telles que `OPENAI_BASE_URL_1` ou `ANTHROPIC_BASE_URL_1`.

## Exigences des commandes

| Commande ou API | LLM requis | Vision requise | Remarques |
| --- | --- | --- | --- |
| `translate -md` | Oui | Non | Traduit uniquement le Markdown. |
| `translate -nb` | Oui | Non | Traduit uniquement les notebooks. |
| `translate -img` | Oui | Oui | Traduit uniquement les images. |
| `translate` sans indicateur de type | Oui | Oui | Le mode par défaut inclut le Markdown, les notebooks et les images. |
| `evaluate` | Oui | Non | Utilise l’évaluation par LLM, sauf si `--fast` est sélectionné. |
| `migrate-links` | Non | Non | Effectue une migration locale des liens sans appel à un fournisseur. |
| `co-op-review` | Non | Non | Exécute des vérifications déterministes de la structure de traduction, de l’actualité, du Markdown, des notebooks et des liens locaux. |
| `run_translation(markdown=True)` | Oui | Non | Traduction programmatique du Markdown. |
| `run_translation(images=True)` | Oui | Oui | Traduction programmatique des images. |
| `run_review(...)` | Non | Non | Révision déterministe programmatique. |

## Répertoires de sortie

Répertoire de sortie par défaut pour la traduction de texte :

```text
translations/<language-code>/<source-relative-path>
```

Répertoire de sortie par défaut pour les images traduites :

```text
translated_images/<language-code>/<source-relative-path>
```

L’API Python peut remplacer ces répertoires avec `translations_dir` et `image_dir`.