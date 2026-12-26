# Choisir votre flux de travail

Co-op Translator peut être utilisé de trois façons : l’interface en ligne de commande (CLI), l’API Python et le serveur MCP. Ils offrent les mêmes capacités de traduction, mais répondent chacun à un flux de travail différent.

Consultez cette page pour choisir par où commencer.

**Si vous modifiez les traductions à la main:** les flux de travail CLI et Actions par défaut retraduisent intégralement les fichiers source modifiés. Vos formulations dans ces fichiers peuvent donc être écrasées. Examinez le diff avant d’accepter une mise à jour. Pour préserver au niveau des blocs Markdown les modifications acceptées, utilisez le fournisseur facultatif [d’état de traduction de l’API Python](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Choix rapide

| Si vous souhaitez… | Utilisez | Commencez ici |
| --- | --- | --- |
| Traduire ou réviser un dépôt depuis un terminal | CLI | [Référence de la CLI](cli.md) |
| Ajouter la traduction à un script Python, un service, un notebook ou une tâche CI | API Python | [API Python](api.md) |
| Confier à un agent d’IA la traduction ou la synchronisation de la documentation d’un dépôt | Compétence d’agent | [Flux de travail avec un agent d’IA](agents.md) |
| Permettre à un éditeur ou à un client compatible MCP d’appeler des outils de traduction | Serveur MCP | [Serveur MCP](mcp.md) |
| Traduire un document Markdown, un notebook ou une image déjà chargé par votre application | API Python ou serveur MCP | [API Python](api.md) ou [serveur MCP](mcp.md) |
| Traduire un dépôt entier avec des dossiers de sortie standard et des métadonnées | CLI ou `run_translation` | [Référence de la CLI](cli.md) ou [API Python](api.md) |

## Utilisez la CLI lorsque

Choisissez la CLI lorsqu’une personne ou une tâche CI pilote la traduction du dépôt depuis un shell.

La CLI est la méthode la plus directe lorsque vous souhaitez que Co-op Translator détecte les fichiers du projet, crée les traductions, préserve la structure du projet, mette à jour les métadonnées et exécute des commandes de révision.

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -md -nb
co-op-review -l "ko"
migrate-links -l "ko" --dry-run
```

Cet exemple traduit des fichiers Markdown et des notebooks. Ajoutez `-img` uniquement après avoir configuré [un fournisseur d’images](configuration.md#azure-ai-vision). Pour une première exécution limitée au Markdown, suivez [Votre première traduction](first-translation.md).

Idéal si :

- Vous traduisez un dépôt depuis votre terminal.
- Vous souhaitez disposer d’une commande reproductible pour les flux de travail CI ou de publication.
- Vous souhaitez bénéficier de la détection des projets, des chemins de sortie, des métadonnées, du nettoyage et de la révision intégrés.
- Vous préférez une interface en ligne de commande à l’écriture de code Python.

## Utilisez l’API Python lorsque

Choisissez l’API Python lorsque vous souhaitez que votre propre code pilote le flux de travail.

L’API est utile pour les applications, les scripts d’automatisation, les notebooks, les services et les pipelines personnalisés. Elle vous permet d’appeler les API de traduction de contenu de bas niveau pour des fichiers individuels ou d’exécuter la même orchestration au niveau du dépôt que celle utilisée par la CLI.

Traduire un document Markdown et choisir où l’enregistrer :

```python
import asyncio
from pathlib import Path

from co_op_translator.api import rewrite_markdown_paths, translate_markdown_content


async def main() -> None:
    source_path = Path("docs/guide.md")
    target_path = Path("translations/ko/docs/guide.md")

    translated = await translate_markdown_content(
        source_path.read_text(encoding="utf-8"),
        "ko",
        {"source_path": source_path},
    )

    rewritten = rewrite_markdown_paths(
        translated,
        source_path=source_path,
        target_path=target_path,
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten, encoding="utf-8")


asyncio.run(main())
```

Lancer la traduction d’un dépôt depuis Python :

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    notebook=True,
    images=False,
    dry_run=True,
)
```

Idéal si :

- Votre application lit déjà des fichiers, des tampons, des notebooks ou des octets d’image.
- Vous avez besoin de flux personnalisés de validation, de stockage, de journalisation, de nouvelle tentative ou d’approbation.
- Vous souhaitez traduire un seul document, notebook ou une seule image sans traiter tout un dépôt.
- Vous souhaitez traduire un dépôt, mais depuis une automatisation Python plutôt qu’une commande shell.

## Utilisez le serveur MCP lorsque

Choisissez le serveur MCP lorsqu’un agent, un éditeur ou un client compatible MCP doit appeler les outils de Co-op Translator.

Dans une configuration locale classique, l’utilisateur n’a pas à laisser manuellement un serveur en cours d’exécution. Le client MCP démarre `co-op-translator-mcp` via `stdio` lorsqu’il a besoin des outils.

Exemples de demandes qu’un agent pourrait traiter :

- « Traduisez ce fichier Markdown en coréen et préservez les liens. »
- « Traduisez ce fichier Markdown en coréen avec le flux MCP assisté par agent, en utilisant votre propre modèle pour les segments traduits. »
- « Traduisez ce notebook en coréen, préservez les cellules de code et utilisez le MCP de Co-op Translator pour reconstruire le notebook. »
- « Traduisez le texte de cette image en japonais et enregistrez le résultat. »
- « Effectuez une simulation de traduction d’un dépôt en espagnol et indiquez-moi les modifications qui seraient apportées. »
- « Vérifiez si la traduction coréenne est à jour. »

Pour les fichiers Markdown et les notebooks, MCP propose deux modes :

| Mode | À utiliser lorsque | Outils principaux |
| --- | --- | --- |
| Assisté par agent | L’agent hôte MCP doit traduire les segments avec son propre modèle, sans identifiants de fournisseur LLM de Co-op Translator. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Avec fournisseur | Co-op Translator doit appeler directement Azure OpenAI, OpenAI ou Anthropic. | `translate_markdown_content`, `translate_notebook_content` |

Structure d’appel de l’outil Markdown MCP avec fournisseur :

```json
{
  "tool": "translate_markdown_content",
  "arguments": {
    "document": "# Setup\n\nInstall Co-op Translator first.",
    "language_code": "ko",
    "options": {
      "source_path": "docs/setup.md"
    }
  }
}
```

Structure d’appel de l’outil d’image MCP :

```json
{
  "tool": "translate_image_content",
  "arguments": {
    "image_path": "assets/architecture.png",
    "language_code": "ko",
    "output_path": "translated_images/ko/assets/architecture.png"
  }
}
```

Par défaut, la traduction d’un dépôt via MCP s’effectue en mode simulation :

```json
{
  "tool": "run_translation",
  "arguments": {
    "language_codes": ["ko"],
    "translate_markdown": true,
    "translate_notebooks": true,
    "translate_images": false,
    "dry_run": true
  }
}
```

Idéal si :

- Vous souhaitez des flux de traduction en langage naturel dans un agent ou un éditeur.
- Vous souhaitez traduire des fichiers Markdown ou des notebooks en laissant le modèle de l’agent hôte traduire les segments préparés.
- Vous souhaitez que l’agent traduise un contenu sélectionné plutôt qu’un dépôt entier.
- Vous souhaitez une étape d’approbation avant les écritures à l’échelle du dépôt.
- Vous souhaitez une interface unique qui expose des outils pour les fichiers Markdown, les notebooks, les images, la révision et la réécriture des chemins.

## Comment les options s’articulent

La CLI est le meilleur choix par défaut pour les personnes qui traduisent des dépôts. L’API Python convient mieux lorsque votre code pilote le flux de travail. Le serveur MCP est préférable lorsqu’un agent ou un éditeur pilote le flux de travail.

Les trois méthodes utilisent la même API publique de Co-op Translator. Vous pouvez donc commencer avec la CLI, automatiser ensuite avec Python et exposer les mêmes fonctionnalités aux clients MCP lorsque vous avez besoin de flux de travail pilotés par un agent.