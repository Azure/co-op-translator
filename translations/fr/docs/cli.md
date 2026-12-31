# Référence de la CLI

Co-op Translator installe les points d’entrée de ligne de commande suivants :

- `translate`
- `evaluate`
- `migrate-links`
- `co-op-review`
- `co-op-translator-mcp`

Les commandes `translate`, `evaluate`, `migrate-links`, et `co-op-review` sont acheminées par `co_op_translator.__main__`, qui sélectionne l’implémentation de la commande en fonction du nom du script invoqué. Le serveur MCP utilise `co_op_translator.mcp.server` directement.

Si vous hésitez entre la CLI, l’API Python et MCP, commencez par [Choisir votre flux de travail](workflows.md).

## Sortie console

Les terminaux interactifs utilisent le formatage Rich pour l’en-tête de commande, la progression et les récapitulatifs. En CI et pour les sorties non interactives, le format bascule automatiquement en texte brut.

Définissez `CO_OP_TRANSLATOR_OUTPUT_STYLE=plain` pour forcer une sortie en texte brut, ou `CO_OP_TRANSLATOR_OUTPUT_STYLE=rich` pour forcer une sortie Rich. Définissez `CO_OP_TRANSLATOR_NO_PROGRESS=1` pour conserver les récapitulatifs tout en supprimant les barres de progression en direct.

Utilisez `translate --json-events progress.ndjson` lorsqu’un autre système a besoin d’une progression lisible par machine. La CLI continue d’afficher une sortie destinée aux utilisateurs, tandis que
Le fichier NDJSON reçoit des
événements versionnés dotés de `co-op.translation.event.v1` champs stables tels que
et `type`, `stage_key`, `completed`, `total`.
`current_path`.

## Première utilisation de la CLI

Commencez ici si vous utilisez Co-op Translator depuis un terminal :

1. Configurez un fournisseur LLM comme indiqué dans [Configuration](configuration.md).
2. Choisissez le type de contenu à traduire.
3. Commencez par exécuter une commande ciblée, par exemple pour traduire uniquement des fichiers Markdown.
4. Utilisez `--dry-run` avant d’apporter des modifications importantes au dépôt.
5. Utilisez `co-op-review` après la traduction pour vérifier la structure et l’actualité des traductions.

| Objectif | Commande à utiliser en premier |
| --- | --- |
| Traduire des documents Markdown | `translate -l "ko" -md` |
| Traduire des notebooks | `translate -l "ko" -nb` |
| Traduire le texte des images | `translate -l "ko" -img` |
| Prévisualiser les modifications sans écrire de fichiers | `translate -l "ko" -md --dry-run` |
| Vérifier les traductions existantes | `co-op-review -l "ko"` |
| Mettre à jour les liens dans les notebooks et les fichiers Markdown | `migrate-links -l "ko" --dry-run` |
| Exposer des outils à un client MCP | Configurez le [serveur MCP](mcp.md) au lieu d’exécuter directement les commandes de la CLI. |

## translate

Traduisez des fichiers Markdown, des notebooks et le texte des images vers une ou plusieurs langues cibles.

```bash
translate -l "ko ja fr"
```

### Exemples courants

Traduire uniquement les fichiers Markdown :

```bash
translate -l "de" -md
```

Traduire uniquement les notebooks :

```bash
translate -l "zh-CN" -nb
```

Écrire les traductions de la documentation dans `docs/i18n/<lang>/`:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md
```

`--source` est un alias de `--root-dir`et `--output` est un alias de
`--translations-dir`. Un chemin de sortie situé sous la source, tel que
`--source docs --output docs/i18n`, est résolu correctement et automatiquement
exclu de la découverte des sources. Le même modèle de chemin est utilisé pour la traduction, la vérification et la migration des liens. La sortie des images reste dans
. Sans
`<source>/translated_images/`, la sortie du texte est par défaut `--output`.
`<source>/translations/`.

Limitez la découverte et fournissez la terminologie du projet à partir d’un fichier de contexte UTF-8 :

```bash
translate --source docs --output docs/i18n -l "ko" -md \
  --include "guides/**/*.md" --exclude "archive/**" \
  --context-file translation-context.md --non-interactive
```

Le contexte est inséré après les règles obligatoires de protection Markdown de Co-op Translator,
et ne peut donc pas désactiver la préservation du code ou des destinations de liens.

Traduire les fichiers Markdown et les images :

```bash
translate -l "pt-BR" -md -img
```

Mettre à jour les traductions existantes en les supprimant puis en les recréant :

```bash
translate -l "ko" -u
```

Exécuter sans invites interactives :

```bash
translate -l "ko ja" -md -y
```

Enregistrer les journaux :

```bash
translate -l "ko" -s
```

Écrire des événements de progression structurés :

```bash
translate -l "ko ja" -md --json-events progress.ndjson
```

Créer un plan avant une exécution importante :

```bash
translate --source docs --output docs/i18n -l "ko ja" -md \
  --include "**/*.md" --dry-run --plan-json plan.json
```

Pendant `--dry-run`, `--plan-json` est le seul fichier de sortie demandé qui soit
écrit. Les identifiants du fournisseur ne sont pas nécessaires.

### Concurrence du texte

Utilisez `--concurrency` pour traiter simultanément plusieurs paires de fichiers texte et/de langues :

```bash
translate -l "ko ja fr" -md -nb --concurrency 4
```

La valeur par défaut est `1`, ce qui préserve l’exécution séquentielle. La valeur doit être un entier positif. La limite s’applique, à chaque étape de traitement du texte, aux nouvelles traductions Markdown et de notebooks, à celles qui sont obsolètes, aux nouvelles tentatives de formatage,
et aux langues limitées au README.
Les blocs et les cellules de notebook d’un même fichier conservent leur ordre de traitement existant. `--fix`La concurrence de traduction des images reste inchangée.
Choisissez une valeur adaptée aux quotas de requêtes et de jetons de votre fournisseur ; diminuez-la si celui-ci limite le débit des requêtes. Ce paramètre limite le nombre de tâches actives par fichier et
langue,

et non le nombre de requêtes par minute.
reste une estimation locale et ne démarre aucun/agent de traduction.
Options `--dry-run` Option
Obligatoire

### Description

| Oui | Codes de langue séparés par des espaces, par exemple | , ou |
| --- | --- | --- |
| `-l`, `--language-codes` | Non | Répertoire source. Par défaut, le répertoire courant. `"es fr de"`Non `"all"`. |
| `-r`, `--root-dir`, `--source` | Répertoire de sortie pour les fichiers Markdown et les notebooks. Les chemins relatifs sont résolus sous la source, sauf s’ils comportent déjà le préfixe de la source ; par défaut, | Non |
| `--translations-dir`, `--output` | Inclure les chemins source correspondant à ce glob. Répéter pour plusieurs motifs. | Non `translations`. |
| `--include` | Exclure les chemins source correspondant à ce glob. Répéter pour plusieurs motifs. | Non |
| `--exclude` | Consignes de terminologie et de style en UTF-8, appliquées après les règles obligatoires de préservation de la syntaxe. | Non |
| `--context-file` | Nombre maximal de traductions simultanées de fichiers texte et | de langues. Entier positif ; valeur par défaut : |
| `--concurrency` | Non | Supprimer les traductions existantes pour les langues sélectionnées et les recréer./Non `1`. |
| `-u`, `--update` | Traduire uniquement les fichiers image. | Non |
| `-img`, `--images` | Traduire uniquement les fichiers Markdown. | Non |
| `-md`, `--markdown` | Traduire uniquement les fichiers de notebook Jupyter. | Non |
| `-nb`, `--notebook` | Activer la journalisation de débogage dans la console. | Non |
| `-d`, `--debug` | Enregistrer les journaux de niveau DEBUG dans | Non |
| `-s`, `--save-logs` | Écrire les événements de progression de la traduction lisibles par machine au format NDJSON. | Non `<root-dir>/logs/`. |
| `--json-events` | Écrire un plan de traduction JSON versionné. Cette option reste activée pendant | Non |
| `--plan-json` | Retraduire les fichiers Markdown à faible niveau de confiance en fonction des résultats d’évaluation précédents. | Non `--dry-run`. |
| `-x`, `--fix` | Seuil de confiance pour | . Valeur par défaut : |
| `-c`, `--min-confidence` | Non | Ajouter ou supprimer les avertissements de traduction automatique. Activés par défaut dans la CLI. `--fix`Non `0.7`. |
| `--add-disclaimer`, `--no-disclaimer` | Mode rapide d’image obsolète. | Non |
| `-f`, `--fast` | Confirmer automatiquement les invites, pratique en CI et lors de l’exécution par des agents. | Non |
| `-y`, `--yes`, `--non-interactive` | URL du dépôt utilisée dans l’avis de récupération partielle du tableau des langues du README. | Non |
| `--repo-url` | Renommer les anciens dossiers alias, tels que | ou |
| `--migrate-language-folders` | , en dossiers BCP 47 canoniques. | Non `cn` Prévisualiser la migration des dossiers de langue et les estimations de traduction sans écrire de fichiers. `tw`Si aucun indicateur de type n’est fourni, |
| `--dry-run` | traite les fichiers Markdown, les notebooks et les images. Pour les images, le modèle par défaut est GPT-6.1 Terra sur Azure OpenAI. | Configurez Terra ou sélectionnez un OCR distinct |

evaluate `translate` Évaluer la qualité du Markdown traduit pour une langue. [avertissement « Expérimental »](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

## est expérimental. Il peut utiliser des contrôles de qualité fondés sur des règles et des LLM, écrit les résultats d’évaluation dans les métadonnées de traduction, et son modèle de notation ainsi que le comportement des métadonnées peuvent changer.

Exemples courants

!!! Utiliser un seuil plus strict pour les faibles niveaux de confiance :
    `evaluate` Exécuter uniquement les vérifications fondées sur des règles :

```bash
evaluate -l "ko"
```

### Exécuter uniquement les vérifications fondées sur un LLM :

Options

```bash
evaluate -l "es" -c 0.8
```

Option

```bash
evaluate -l "fr" -f
```

Obligatoire

```bash
evaluate -l "ja" -D
```

### Description

| Oui | Code de langue à évaluer. Les codes alias sont normalisés. | Non |
| --- | --- | --- |
| `-l`, `--language-code` | Racine du projet. Par défaut, le répertoire courant. | Non |
| `-r`, `--root-dir` | Seuil utilisé pour répertorier les traductions à faible niveau de confiance. Valeur par défaut : | Non |
| `-c`, `--min-confidence` | Activer la journalisation de débogage. | Non `0.7`. |
| `-d`, `--debug` | Enregistrer les journaux de niveau DEBUG dans | Non |
| `-s`, `--save-logs` | Évaluation fondée uniquement sur des règles. | Non `<root-dir>/logs/`. |
| `-f`, `--fast` | Évaluation fondée uniquement sur un LLM. | Par défaut, |
| `-D`, `--deep` | utilise à la fois une évaluation fondée sur des règles et une évaluation fondée sur un LLM. Les résultats sont écrits dans les métadonnées de traduction et résumés dans la console. | co-op-review |

Exécuter des vérifications déterministes de maintenance des traductions sans identifiants API. `evaluate` note « Bêta »

## est une commande de vérification déterministe en version bêta. Elle ne fait pas appel aux fournisseurs de modèles et n’écrit aucun fichier, mais ses contrôles et le schéma de sortie des problèmes peuvent évoluer.

Exemples courants

!!! Vérifier les traductions en coréen et en japonais depuis le répertoire courant :
    `co-op-review` Vérifier une racine de projet spécifique :

```bash
co-op-review -l "ko"
```

### Vérifier uniquement le README après une traduction limitée au README :

ignore les autres documents et les README imbriqués. La commande échoue si la racine

```bash
co-op-review -l "ko ja"
```

est absente. Associée à

```bash
co-op-review -l "fr" -r ./my-course
```

, elle vérifie uniquement le README

```bash
translate -l "ko" --readme-only -y
co-op-review -l "ko" --readme-only --format github
```

`--readme-only` si ce fichier source a été modifié. Une traduction limitée au README laisse le README source
`README.md` inchangé, y compris les marqueurs de sections partagées. `--changed-from`Vérifier uniquement les fichiers source modifiés par rapport à une référence de base :
Afficher une sortie Markdown compatible avec GitHub pour les récapitulatifs CI :
Générer un rapport de vérification JSON versionné :

Options

```bash
co-op-review -l "ko" --changed-from origin/main
```

Option

```bash
co-op-review -l "ko ja" --changed-from origin/main --format github
```

Obligatoire

```bash
co-op-review --source docs --output docs/i18n -l "ko" --format json
```

### Description

| Non | Code de langue à vérifier. Peut être transmis plusieurs fois ou sous forme de valeur séparée par des espaces. Par défaut, toutes les langues de traduction détectées. | Non |
| --- | --- | --- |
| `-l`, `--language-code` | Répertoire source. Par défaut, le répertoire courant. | Non |
| `-r`, `--root-dir`, `--source` | Répertoire de sortie des traductions. Par défaut, | sous la source. |
| `--translations-dir`, `--output` | Non | Inclure les chemins source correspondant à ce glob. Répéter pour plusieurs motifs. `translations` Non |
| `--include` | Exclure les chemins source correspondant à ce glob. Répéter pour plusieurs motifs. | Non |
| `--exclude` | Référence Git utilisée pour limiter la vérification aux fichiers source modifiés. | Non |
| `--changed-from` | Vérifier uniquement la traduction du | à la racine. |
| `--readme-only` | Non | Format de sortie : `README.md` , ou |
| `--format` | . Valeur par défaut : | vérifie si des traductions sont absentes ou obsolètes, la structure Markdown et celle des notebooks, les littéraux de code protégés, les liens locaux, les blocs de prose absents ou dupliqués, ainsi que les passages suspects en anglais inchangés. Les contrôles d’exhaustivité et de prose non traduite sont des heuristiques déterministes ; ils repèrent les sorties suspectes, mais ne prouvent pas la qualité linguistique. Les liens manquants et les passages suspects sont des avertissements par défaut ; les problèmes de structure, d’actualité, de blocs manquants et de littéraux protégés font échouer la commande. `text`, `github`co-op-translator-mcp `json`Exécuter le serveur MCP de Co-op Translator pour les agents, les éditeurs et les clients compatibles avec MCP. `text`. |

`co-op-review` Le transport par défaut est
. Consultez le guide du
serveur MCP
pour la configuration des clients, les outils, les ressources et les consignes de sécurité.
Options
Option
Obligatoire

## Description

Options

```bash
co-op-translator-mcp
```

Option `stdio`Obligatoire [Description](mcp.md) Non

### Code de langue à vérifier. Peut être transmis plusieurs fois ou sous forme de valeur séparée par des espaces. Par défaut, toutes les langues de traduction détectées.

| Non | Répertoire source. Par défaut, le répertoire courant. | Répertoire de sortie des traductions. Par défaut, |
| --- | --- | --- |
| `--transport` | Non | Transport MCP : `stdio`, `streamable-http`, ou `sse`. La valeur par défaut est `stdio`. |

## migrate-links

Traiter à nouveau les fichiers Markdown traduits et mettre à jour les liens des notebooks afin qu’ils pointent vers les notebooks traduits lorsqu’ils sont disponibles.

```bash
migrate-links -l "ko ja"
```

### Exemples courants

Prévisualiser les mises à jour des liens :

```bash
migrate-links -l "ko" --dry-run
```

Traiter toutes les langues prises en charge sans confirmation :

```bash
migrate-links -l "all" -y
```

Réécrire les liens uniquement lorsque des notebooks traduits existent :

```bash
migrate-links -l "ko" --no-fallback-to-original
```

### Options

| Option | Obligatoire | Description |
| --- | --- | --- |
| `-l`, `--language-codes` | Oui | Codes de langue séparés par des espaces, ou `"all"`. |
| `-r`, `--root-dir`, `--source` | Non | Racine source. Par défaut, le répertoire actuel. |
| `--translations-dir`, `--output` | Non | Répertoire de sortie des traductions. Par défaut, `translations` dans la source. |
| `--include` | Non | Inclure les chemins source correspondant à ce motif glob. Répéter pour plusieurs motifs. |
| `--exclude` | Non | Exclure les chemins source correspondant à ce motif glob. Répéter pour plusieurs motifs. |
| `--image-dir` | Non | Répertoire des images traduites, relatif à la racine. Par défaut, `translated_images`. |
| `--dry-run` | Non | Afficher les fichiers qui seraient modifiés sans écrire les mises à jour. |
| `--fallback-to-original`, `--no-fallback-to-original` | Non | Utiliser les liens des notebooks d’origine lorsque les notebooks traduits sont manquants. Activé par défaut. |
| `-d`, `--debug` | Non | Activer la journalisation de débogage. |
| `-s`, `--save-logs` | Non | Enregistrer les journaux de niveau DEBUG dans `<root-dir>/logs/`. |
| `-y`, `--yes`, `--non-interactive` | Non | Confirmer automatiquement les invites lors du traitement de toutes les langues. |

## Schémas lisibles par machine

Tous les noms de schémas sont versionnés. Des champs supplémentaires peuvent être introduits au sein d’une
version ; les consommateurs doivent ignorer les champs qu’ils ne reconnaissent pas.

- `co-op.translation.plan.v1` contient `source`, `output`, `include`,
  `exclude`, `languages`, `new_files`, `outdated_files`, `current_files`,
  `estimated_words`, `estimated_tokens`, et `api_required`. Chaque élément de fichier
  comprend `file` et `language`. Les plans d’API multi-racines regroupent les plans individuels dans
  `plans`.
- `co-op.translation.event.v1` correspond à un objet JSON par ligne NDJSON. Chaque événement
  comprend `schema`, `type`, `run_id`, et `timestamp`. Selon `type`, il
  peut inclure `file`, `language`, `block`, `attempt`, la progression des étapes, le nombre de jetons
  et les estimations du nombre de mots, ou les décomptes finaux `translated` et `failed` . Les événements n’incluent jamais
  d’identifiants, de secrets de fournisseur, d’invites ni le contenu des documents
  traduits.
- `co-op.translation.verification.v1` contient la racine résolue, les fichiers source,
  les langues, l’état, le nombre de problèmes, les indicateurs booléens de vérification et les enregistrements de problèmes.
  Les indicateurs booléens de vérification couvrent l’actualité de la source, la structure Markdown,
  les heuristiques d’exhaustivité, les littéraux protégés et les liens.

## Codes de sortie

Les commandes destinées à l’automatisation utilisent les codes de sortie de processus suivants :

| Code | Signification |
| ---: | --- |
| `0` | Réussite. |
| `1` | Problèmes détectés lors de la validation, y compris un rapport de vérification en échec. |
| `2` | Échec partiel de la traduction après la réussite du traitement d’autres fichiers. |
| `3` | Configuration ou chemins non valides, ou configuration requise du fournisseur manquante. |
| `4` | Échec fatal de l’exécution. |

Les fichiers inchangés traités avec succès sont ignorés à l’aide de leurs hachages source ; une
exécution interrompue reprend donc au niveau du fichier. Les fichiers en échec sont réessayés lors de la
prochaine exécution. La reprise persistante au niveau des blocs n’est pas disponible actuellement.

La traduction Markdown protège le code délimité, indenté et en ligne avant les appels au modèle. Elle protège également les
HTTP(S) URL, les destinations des fragments GitHub, les destinations des liens et des images Markdown, ainsi que les
attributs HTML. Les `href`/`src` libellés et le texte destinés à être lus par des personnes restent disponibles pour la traduction. Conservez les noms de variables d’environnement
, les commandes, les chemins, les noms de produits et les identifiants de programmation dans des segments de code
ou ajoutez des règles explicites de préservation avec
Environnement `--context-file`.

## Environnement

Lorsqu’une commande nécessite des identifiants de fournisseur, configurez l’un de ces ensembles de fournisseurs. `translate --dry-run` et `co-op-review` ne nécessitent pas d’identifiants de fournisseur :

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

Par défaut, les images utilisent [GPT-6.1 Terra sur Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Pour utiliser à la place un OCR distinct, configurez Document Intelligence Read comme suit.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

## Disposition de la sortie

Les traductions de texte sont écrites dans :

```text
translations/<language-code>/<original-path>
```

Les images traduites sont écrites dans :

```text
translated_images/<language-code>/<original-path>
```

Par exemple, traduire `README.md` et `docs/setup.md` en coréen produit :

```text
translations/ko/README.md
translations/ko/docs/setup.md
```

## Exemples de commandes à copier-coller

Traduire des fichiers Markdown en trois langues :

```bash
translate -l "ko ja fr" -md
```

Traduire uniquement les notebooks :

```bash
translate -l "zh-CN" -nb
```

Traduire uniquement les images :

```bash
translate -l "pt-BR" -img
```

Prévisualiser la traduction Markdown sans écrire de fichiers :

```bash
translate -l "de es" -md --dry-run
```

Corriger les traductions Markdown peu fiables :

```bash
evaluate -l "ko" -c 0.8
translate -l "ko" --fix -c 0.8 -md
```

Exécuter la traduction Markdown dans un contexte compatible avec l’intégration continue :

```bash
translate -l "ko ja" -md -y -s
```

Examiner le résultat traduit :

```bash
co-op-review -l "ko ja"
```

Prévisualiser la migration des liens :

```bash
migrate-links -l "ko" --dry-run
```