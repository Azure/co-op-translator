# Serveur MCP

Co-op Translator inclut un serveur Model Context Protocol destiné aux agents, aux éditeurs et aux clients compatibles avec MCP.

Pour la configuration locale par défaut, les utilisateurs n’ont pas besoin de laisser tourner un serveur séparé manuellement. Ils configurent leur client MCP, qui démarre `co-op-translator-mcp` automatiquement via `stdio` lorsqu’il a besoin des outils de Co-op Translator.

Si vous hésitez entre CLI, Python API et MCP, commencez par [Choisir votre flux de travail](workflows.md).

Utilisez MCP lorsqu’un agent ou un éditeur doit appeler directement Co-op Translator :

| Objectif de l’utilisateur | Outils MCP |
| --- | --- |
| Traduire un document Markdown, un notebook ou une image | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| Traduire du contenu Markdown ou de notebook avec le modèle de l’agent hôte | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Réécrire les liens Markdown ou de notebook traduits après avoir choisi le chemin de sortie | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Traduire un dépôt entier comme avec la CLI | `run_translation`, `translate_project` |
| Examiner le résultat traduit sans identifiants LLM | `run_review` |
| Inspecter les fonctionnalités et l’état de l’environnement | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

Le serveur MCP encapsule la même API Python publique documentée dans [Python API](api.md). Les outils reposant sur un fournisseur utilisent les mêmes fournisseurs configurés que la CLI et Python API. Les outils assistés par agent préparent des segments que l’agent hôte MCP traduit, puis Co-op Translator reconstitue le Markdown ou le notebook final.

## Étape 1 : installer et configurer Co-op Translator

Installez Co-op Translator dans l’environnement Python utilisé par votre client MCP :

```bash
pip install co-op-translator
```

Pour le développement local à partir de ce dépôt, installez le paquet en mode éditable :

```bash
pip install -e .
```

Choisissez le mode de traduction utilisé par votre client MCP :

| Mode | À utiliser pour | Identifiants |
| --- | --- | --- |
| Reposant sur un fournisseur | Appels de Co-op Translator `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, ou `run_translation`. | La traduction nécessite Azure OpenAI, OpenAI ou Anthropic. La traduction d’images nécessite également un fournisseur d’images. |
| Assisté par agent | L’agent hôte MCP traduit les segments renvoyés par `start_markdown_agent_translation` ou `start_notebook_agent_translation`. | Aucun identifiant de fournisseur LLM Co-op Translator n’est requis pour les segments Markdown ou de notebook. La traduction d’images n’est pas encore prise en charge par le mode assisté par agent. |

Si vous commencez par traduire du Markdown ou des notebooks dans un agent tel que Codex ou Claude Code, commencez par le mode assisté par agent. Utilisez le mode reposant sur un fournisseur si vous voulez que Co-op Translator appelle lui-même les fournisseurs configurés, si vous traduisez des images ou si vous effectuez une traduction au niveau du dépôt comme avec la CLI.

Configurez un fournisseur pour les flux de travail reposant sur un fournisseur :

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

Par défaut, les images utilisent [GPT-6.1 Terra sur Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Pour utiliser séparément la reconnaissance optique de caractères (OCR), configurez Document Intelligence Read comme suit.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! remarque
    Le mode assisté par agent prend actuellement en charge le Markdown et les cellules Markdown des notebooks. La traduction d’images utilise toujours le pipeline d’image reposant sur un fournisseur avec le fournisseur d’images sélectionné.

## Étape 2 : configurer votre client MCP

Pour la configuration locale `stdio` habituelle, ajoutez Co-op Translator à la configuration de votre client MCP. Le client démarrera et arrêtera automatiquement le processus.

Configuration du paquet installé :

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

Configuration d’une copie du code source sous Windows :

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

Configuration d’une copie du code source sous macOS ou Linux :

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

Après avoir modifié la configuration du client MCP, redémarrez ou rechargez le client pour qu’il détecte le nouveau serveur.

## Étape 3 : vérifier le serveur dans le client

Demandez au client MCP de répertorier les outils disponibles, ou appelez d’abord l’une des fonctions auxiliaires en lecture seule :

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

Premières vérifications utiles :

| Outil | Élément à vérifier |
| --- | --- |
| `get_api_overview` | Confirme que le serveur est accessible et affiche les flux de travail disponibles. |
| `list_supported_languages` | Confirme que les données linguistiques du paquet peuvent être chargées. |
| `get_configuration_status` | Confirme la disponibilité des fournisseurs LLM et Vision sans révéler les valeurs secrètes. |

## Étape 4 : choisir un flux de travail

### Traduire des fichiers ou des documents individuels

Utilisez les outils de contenu reposant sur un fournisseur lorsque le client MCP dispose déjà du contenu du document ou du chemin d’une image et que Co-op Translator doit appeler les fournisseurs de traduction configurés.

Pour le Markdown :

1. Appelez `translate_markdown_content` avec `document`, `language_code`, et éventuellement `source_path`.
2. Si le résultat traduit doit être écrit dans une structure de sortie Co-op Translator, appelez `rewrite_markdown_paths`.
3. Laissez le client écrire ou renvoyer le résultat final `content`.

Pour les notebooks :

1. Appelez `translate_notebook_content` avec le JSON du notebook et `language_code`.
2. Appelez `rewrite_notebook_paths` si les liens du notebook traduit doivent être adaptés à un chemin cible.
3. Écrivez ou renvoyez le JSON final du notebook.

Pour les images :

1. Appelez `translate_image_content` avec `image_path`, `language_code`, et facultativement `root_dir` ou `fast_mode`.
2. Lisez le résultat renvoyé `data_base64` et `mime_type`.
3. Si `output_path` est fourni, l’image traduite est également enregistrée à ce chemin.

Les outils de contenu ne découvrent pas les projets, ne mettent pas à jour les métadonnées, n’ajoutent pas d’avertissements et ne réécrivent pas automatiquement les chemins. Si vous souhaitez que l’agent hôte traduise des segments Markdown ou de notebook sans identifiants de fournisseur LLM Co-op Translator, utilisez le flux de travail assisté par agent ci-dessous.

### Traduire avec le modèle de l’agent hôte

Utilisez les outils assistés par agent lorsque vous souhaitez que l’agent hôte MCP, par exemple un assistant de programmation, produise le texte traduit au lieu de configurer un fournisseur LLM pour Co-op Translator.

Dans un client MCP conversationnel, vous n’avez généralement pas besoin d’écrire vous-même le JSON des outils. Demandez à l’agent d’utiliser le flux de travail assisté par agent :

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

Pour les notebooks, utilisez le même modèle :

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

Si votre client MCP prend en charge les invites du serveur, utilisez `agent_assisted_markdown_translation_prompt` pour que le client charge les mêmes instructions de flux de travail.

Pour le Markdown :

1. Appelez `start_markdown_agent_translation` avec `document`, `language_code`, et éventuellement `source_path`.
2. Traduisez chaque segment renvoyé avec l’agent hôte en suivant le `prompt`.
3. segment. Appelez `finish_markdown_agent_translation` avec le `job` d’origine `chunk_id` et les segments traduits avec `translated_text`.
4. Si le contenu doit être écrit dans un chemin cible de traduction, appelez `rewrite_markdown_paths`.

Pour les notebooks :

1. Appelez `start_notebook_agent_translation` avec le JSON du notebook et `language_code`.
2. Traduisez chaque segment renvoyé avec l’agent hôte.
3. Appelez `finish_notebook_agent_translation` avec le `job` d’origine et les segments traduits.
4. Appelez `rewrite_notebook_paths` si les liens du notebook traduit doivent être adaptés au chemin cible.

Les outils assistés par agent n’appellent pas le fournisseur LLM configuré depuis Co-op Translator. L’agent hôte est chargé de traduire les segments renvoyés. Co-op Translator s’occupe du découpage du Markdown, de la préservation des espaces réservés, de la reconstitution du frontmatter, du remplacement des cellules de notebook et de la normalisation après traduction.

### Traduire un dépôt entier

Utilisez `run_translation` lorsque l’utilisateur souhaite que Co-op Translator se comporte comme la `translate` CLI.

Par défaut, la traduction d’un dépôt utilise `dry_run=true` afin qu’un agent puisse examiner le périmètre avant toute modification de fichier :

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

Le résultat `run_translation` comprend un tableau `events` avec des événements de progression versionnés. Les clients MCP doivent utiliser des champs tels que
`co-op.translation.event.v1` et
plutôt que d’ `type`, `stage_key`, `completed`, `total`analyser le texte de console capturé. Passez `current_path` pour écrire également ces événements
dans un fichier NDJSON. `json_events_path` Pour autoriser les écritures, l’appelant doit définir à la fois
et

est exposé comme alias de compatibilité pour `dry_run=false` Examiner le résultat traduit `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` Utilisez `run_translation`.

### pour des vérifications déterministes qui ne nécessitent pas d’identifiants LLM ou Vision :

remarque « bêta » `run_review` MCP expose l’API bêta

!!! . Elle peut être utilisée sans risque pour les flux de travail de vérification en lecture seule, mais les vérifications et les schémas de problèmes peuvent évoluer.
    Le résultat comprend le texte capturé et, lorsqu’elle est disponible, une synthèse structurée de la vérification. `run_review` Exécution manuelle du serveur

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

Les exécutions manuelles servent principalement au débogage ou aux transports qui fonctionnent comme des serveurs de longue durée.

## Déboguer le serveur stdio par défaut :

Exécuter à partir d’une copie du code source :

Exécuter un serveur HTTP ou SSE de longue durée :

```bash
co-op-translator-mcp
```

Pour les intégrations locales avec des éditeurs et des agents, privilégiez la configuration

```bash
python -m co_op_translator.mcp.server
```

gérée par le client à l’étape 2.

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

Outils `stdio` Outil

## Objectif

| Écrit des fichiers | Traduire une chaîne Markdown. | Non |
| --- | --- | --- |
| `translate_markdown_content` | Traduire les cellules Markdown d’un JSON de notebook. | Non |
| `translate_notebook_content` | Traduire le texte d’une image et renvoyer les données de l’image en base64. | Facultatif, uniquement si |
| `translate_image_content` | est fourni | Préparer des segments Markdown à faire traduire par l’agent hôte sans identifiants LLM Co-op Translator. `output_path` Non |
| `start_markdown_agent_translation` | Reconstituer le Markdown à partir des segments traduits par l’agent hôte. | Non |
| `finish_markdown_agent_translation` | Préparer des segments des cellules Markdown d’un notebook à faire traduire par l’agent hôte. | Non |
| `start_notebook_agent_translation` | Reconstituer le JSON du notebook à partir des segments traduits par l’agent hôte. | Non |
| `finish_notebook_agent_translation` | Réécrire les chemins du corps Markdown et du frontmatter pour une cible traduite. | Non |
| `rewrite_markdown_paths` | Réécrire les chemins dans les cellules Markdown d’un notebook. | Non |
| `rewrite_notebook_paths` | Exécuter la traduction au niveau du projet comme avec la CLI. | Oui si |
| `run_translation` | et | Alias de compatibilité pour `dry_run=false` Oui si `confirm_write=true` |
| `translate_project` | et `run_translation`. | Exécuter des vérifications déterministes. `dry_run=false` Non `confirm_write=true` |
| `run_review` | Indiquer les fournisseurs LLM et Vision configurés sans révéler de secrets. | Non |
| `get_configuration_status` | Répertorier les codes de langue cible pris en charge. | Non |
| `list_supported_languages` | Décrire les flux de travail et les outils MCP disponibles. | Non |
| `get_api_overview` | Ressources | URI de ressource |

## Objectif

| Présentation JSON des flux de travail et des outils. | Liste JSON des codes de langue pris en charge. |
| --- | --- |
| `co-op://api` | Résumé JSON de la disponibilité des fournisseurs, sans secrets. |
| `co-op://supported-languages` | Invites |
| `co-op://configuration` | Invite |

## Objectif

| Guider un client MCP dans la traduction de contenu et la réécriture facultative des chemins. | Guider un client MCP dans la traduction Markdown par l’agent hôte, sans identifiants de fournisseur LLM Co-op Translator. |
| --- | --- |
| `translate_markdown_document_prompt` | Guider un client MCP dans la traduction d’un dépôt en commençant par une exécution à blanc. |
| `agent_assisted_markdown_translation_prompt` | Exemples à copier-coller |
| `translate_repository_prompt` | Traduire du contenu Markdown : |

## Réécrire les liens Markdown traduits :

Traduire du Markdown avec le modèle de l’agent hôte :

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

Une fois que l’agent hôte a traduit chaque segment renvoyé, terminez la tâche avec l’objet complet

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

renvoyé par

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

Prévisualiser la traduction du dépôt : `job` Dépannage `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

Problème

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

## Action à essayer

| Le client MCP ne trouve pas | Utilisez le chemin absolu de l’exécutable Python et la configuration |
| --- | --- |
| de la copie du code source. `co-op-translator-mcp`. | Le serveur apparaît dans la liste, mais la traduction échoue. `["-m", "co_op_translator.mcp.server"]` Appelez |
| et confirmez qu’un fournisseur LLM est disponible. | Vous souhaitez traduire du Markdown ou des notebooks sans identifiants de fournisseur. `get_configuration_status` Utilisez |
| ou les équivalents pour les notebooks afin que l’agent hôte traduise les segments. | La traduction d’images échoue. `start_markdown_agent_translation` / `finish_markdown_agent_translation` Vérifiez les identifiants du fournisseur d’images sélectionné et appelez |
| La traduction du dépôt n’écrit pas de fichiers. | Définissez `get_configuration_status`. |
| et | uniquement après approbation explicite de l’utilisateur. `dry_run=false` Les modifications de la configuration du client ne sont pas prises en compte. `confirm_write=true` Redémarrez ou rechargez le client MCP. |
| Consignes de sécurité | Les appels d’outils MCP sont contrôlés par le modèle de l’application hôte ; la traduction d’un dépôt est donc en mode simulation par défaut. |

## La traduction d’un dépôt est en mode simulation par défaut.

- Les appels d’outils MCP sont contrôlés par le modèle de l’application hôte.
- La traduction de l’ensemble du dépôt peut créer, mettre à jour ou supprimer de nombreux fichiers. Exigez l’approbation explicite de l’utilisateur avant de définir `confirm_write=true`.
- L’outil d’état de configuration ne renvoie jamais de clés API, de points de terminaison ni d’autres valeurs secrètes.
- La traduction d’images renvoie des données d’image encodées en base64. Les images volumineuses peuvent générer des réponses d’outil très longues.
- Les outils assistés par agent renvoient des segments de texte source et des invites à l’hôte MCP. Utilisez-les uniquement avec du contenu que l’utilisateur accepte d’envoyer au modèle de l’agent hébergé sur cet hôte.