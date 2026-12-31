# Commandes de workflow

Exécutez les commandes avec l’environnement Python du projet et depuis la racine des sources,
sauf si une racine explicite est fournie. Remplacez les langues de l’exemple par celles
choisies par l’utilisateur.

## Traduction et synchronisation du dépôt

Pour Markdown et les notebooks dans le `translations/<lang>/` par défaut :

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

Utilisez uniquement `-md` pour exclure les notebooks du périmètre. Sans indicateur de type de contenu,
la traduction inclut les images et nécessite une configuration de Vision.
La CLI de révision vérifie ensemble Markdown et notebooks ; utilisez `run_review` avec
des types explicites lorsqu’une révision plus ciblée est nécessaire. La révision signale un code de sortie non nul
, ou lève `RuntimeError` via Python, lorsqu’elle détecte des erreurs. Examinez
les problèmes signalés avant de considérer cela comme un échec d’exécution.

La deuxième commande effectue des appels au fournisseur et écrit des fichiers. L’orchestration normale
peut également mettre à jour les tableaux de langues du README, migrer les anciens dossiers de langue et
nettoyer les traductions orphelines. Examinez le diff final. `-y` supprime les invites interactives
; cela n’étend pas l’autorisation de l’utilisateur.

La progression structurée utilise `co-op.translation.event.v1`. Consultez `type`, `stage_key`,
`language`, `current_path`, `completed`, ainsi que `total` lorsqu’ils sont présents. Les décomptes sont
propres à chaque étape. Examinez les erreurs et la révision finale, pas seulement le dernier événement.
`--dry-run` n’écrit pas de fichier d’événement.

Pour les dispositions personnalisées, utilisez l’API publique. Cela fonctionne sans dépendre des indicateurs CLI plus récents de répertoire de sortie :
Examinez attentivement les dispositions personnalisées : si un diagnostic traite les traductions générées

```python
from co_op_translator.api import run_review, run_translation

settings = dict(
    language_codes="ko ja",
    root_dir="./docs",
    translations_dir="i18n",
    markdown=True,
)
run_translation(**settings, dry_run=True)
# After checking the preview, run these in the same environment:
run_translation(**settings, json_events_path="translation-events.ndjson")
run_translation(**settings, dry_run=True)
run_review(**settings)
```

comme des fichiers source, examinez la découverte et les exclusions avant d’interpréter le décompte.
Ne supprimez pas de traductions et ne masquez pas toute une catégorie d’avertissements pour faire réussir la révision.
Pour un MCP existant, appelez

avec les mêmes paramètres et `run_translation` . Pour exécuter un travail déjà autorisé, définissez
`dry_run=true`et `dry_run=false` . Examinez
`confirm_write=true`, ainsi que `ok`, `error`. Utilisez `events`ensuite. Les noms des outils peuvent comporter un espace de noms propre à l’hôte. `run_review`
Markdown assisté par agent

## L’API Python publique et MCP utilisent le même contrat prepare

finish. Avec Python,/enregistrez le travail et les blocs traduits en JSON UTF-8 en dehors de l’analyse des sources si
des commandes distinctes doivent partager l’état. Ne conservez pas l’état du travail uniquement en mémoire
entre les processus du shell.
et

```python
from co_op_translator.api import (
    start_markdown_agent_translation,
    finish_markdown_agent_translation,
)

job = start_markdown_agent_translation(
    document=source_text,
    language_code="ko",
    source_path="docs/guide.md",
)
# Read job["chunks"]. Translate each chunk["source"] using chunk["prompt"].
# Keep every placeholder exactly as returned. Use chunk["id"] as chunk_id.
translated_chunks = [
    {"chunk_id": chunk_id, "translated_text": translated_text}
    for chunk_id, translated_text in completed_translations
]
result = finish_markdown_agent_translation(job, translated_chunks)
# Inspect result["warnings"], then use result["content"].
```

`source_text` ci-dessus sont les sources et les `completed_translations` traductions réelles fournies par l’agent hôte. Elles ne constituent pas une boucle automatique avec fournisseur. Si la destination modifie les chemins relatifs, appelez
avant l’enregistrement et examinez les exemples de code réécrits :
Avec MCP, envoyez le complet d’origine et les blocs traduits à `rewrite_markdown_paths`
, puis écrivez le

```python
from co_op_translator.api import rewrite_markdown_paths

content = rewrite_markdown_paths(
    result["content"],
    source_path="docs/guide.md",
    target_path="translations/ko/docs/guide.md",
    policy={
        "language_code": "ko",
        "root_dir": ".",
        "translations_dir": "translations",
        "translation_types": ["markdown"],
    },
)
```

Notebooks assistés par agent `job` Utilisez
`finish_markdown_agent_translation`et `content`.

## à la place. Traduisez

les blocs de cellules Markdown renvoyés. Préservez les ID de cellule, le code, les sorties, le nombre `start_notebook_agent_translation(notebook, language_code, source_path)` d’exécutions et les métadonnées du notebook. Utilisez
`finish_notebook_agent_translation(job, translated_chunks)` pour les chemins modifiés.
Le résultat de finish stocke la chaîne JSON dans
; Markdown `rewrite_notebook_paths` utilise
. Examinez `result["notebook"]`, analysez le JSON du notebook
et comparez les cellules non Markdown avec la source. `result["content"]`Configuration et références actuelles `result["warnings"]`Utilisez la configuration existante. Les lots de dépôt nécessitent des identifiants Azure OpenAI, OpenAI ou
Anthropic ; le texte des images nécessite également Azure AI Vision. Le mode agent hôte ci-dessus n’utilise pas ces identifiants de fournisseur.

## Configuration du fournisseur

API Python
Configuration et outils MCP
Référence CLI

- [Consultez l’aide de la version installée et ces références si le comportement diffère.](https://azure.github.io/co-op-translator/configuration/)
- [Notebooks assistés par agent](https://azure.github.io/co-op-translator/api/)
- [Utilisez](https://azure.github.io/co-op-translator/mcp/)
- [et](https://azure.github.io/co-op-translator/cli/)

à la place.