# API Python

L’API Python publique stable est exportée depuis `co_op_translator.api`. La plupart des intégrations utilisent l’un de ces flux de travail :

| Scénario | À utiliser lorsque | API principales |
| --- | --- | --- |
| Traduire des fichiers ou des documents individuellement | Votre application lit le contenu source, appelle Co-op Translator pour la traduction et décide où enregistrer le résultat. | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Préparer du contenu pour une traduction par un agent hôte | Votre hôte MCP ou le modèle de votre application traduira les blocs, tandis que Co-op Translator se charge de leur découpage et de leur reconstitution. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Traduire un dépôt entier | Vous souhaitez que l’API Python se comporte comme l’interface en ligne de commande et gère la découverte, les chemins de sortie, les métadonnées, le nettoyage et l’écriture. | `run_translation` |

La plupart des modules de niveau inférieur sous `core`, `config`, `review`, ainsi que `utils` sont des détails d’implémentation utilisés par ces points d’entrée de l’API.

Les clients MCP utilisent la même API publique via le [serveur MCP](mcp.md). Utilisez cette page pour appeler Python directement, et le guide MCP pour exposer Co-op Translator à un agent ou à un éditeur. Si vous hésitez entre l’interface en ligne de commande, l’API Python et MCP, commencez par [Choisir votre flux de travail](workflows.md).

## Flux API initial

Commencez ici si vous appelez Co-op Translator depuis du code Python :

1. Configurez un fournisseur LLM comme décrit dans [Configuration](configuration.md), sauf si vous préparez uniquement des blocs Markdown ou de notebook pour une traduction par un agent hôte.
2. Déterminez si votre application gère les E//S des fichiers.
3. Utilisez les API de contenu lorsque votre application lit et écrit des fichiers individuellement.
4. Utilisez `run_translation` lorsque Co-op Translator doit traiter un dépôt comme le ferait l’interface en ligne de commande.
5. Utilisez `run_review` après la traduction si vous avez besoin de contrôles déterministes dans l’automatisation.

| Objectif | API pour commencer |
| --- | --- |
| Traduire une chaîne ou un fichier Markdown | `translate_markdown_content` |
| Traduire le contenu d’un notebook | `translate_notebook_content` |
| Traduire une image | `translate_image_content` |
| Laisser un agent hôte traduire des blocs Markdown ou de notebook | `start_markdown_agent_translation` ou `start_notebook_agent_translation` |
| Réécrire les liens traduits après avoir choisi un chemin de sortie | `rewrite_markdown_paths` ou `rewrite_notebook_paths` |
| Traduire un dépôt entier | `run_translation` |
| Vérifier le résultat traduit | `run_review` |

## Scénario 1 : traduire des fichiers ou des documents individuellement

Utilisez ce flux de travail lorsque vous disposez déjà d’un fichier, d’un tampon d’éditeur, du contenu d’un notebook, d’une requête MCP ou d’une entrée de pipeline personnalisé. Votre code gère les E//S :

1. Lisez le contenu source.
2. Appelez une API de traduction de contenu.
3. Appelez éventuellement une API de réécriture des chemins si le contenu traduit doit être placé dans un dossier de traduction du projet.
4. Enregistrez ou renvoyez le résultat depuis votre application.

Les API de traduction de contenu ne recherchent pas les fichiers du projet, n’écrivent pas de métadonnées, n’ajoutent pas d’avertissements et ne réécrivent pas automatiquement les liens.

### Fichier Markdown

```python
import asyncio
from pathlib import Path

from co_op_translator.api import (
    rewrite_markdown_paths,
    translate_markdown_content,
)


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
        policy={
            "language_code": "ko",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["markdown", "images"],
        },
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten, encoding="utf-8")


asyncio.run(main())
```

Si le Markdown traduit ne se trouve pas dans la structure d’un projet Co-op Translator, ignorez `rewrite_markdown_paths` et enregistrez directement la chaîne traduite.

### Fichier notebook

```python
import asyncio
from pathlib import Path

from co_op_translator.api import (
    rewrite_notebook_paths,
    translate_notebook_content,
)


async def main() -> None:
    source_path = Path("docs/tutorial.ipynb")
    target_path = Path("translations/ja/docs/tutorial.ipynb")

    translated_json = await translate_notebook_content(
        source_path.read_text(encoding="utf-8"),
        "ja",
        {"source_path": source_path},
    )

    rewritten_json = rewrite_notebook_paths(
        translated_json,
        source_path=source_path,
        target_path=target_path,
        policy={
            "language_code": "ja",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["notebook", "images"],
        },
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten_json, encoding="utf-8")


asyncio.run(main())
```

`translate_notebook_content` traduit les cellules Markdown et préserve les cellules qui ne sont pas en Markdown. La réécriture des chemins ne s’applique qu’aux cellules Markdown.

### Fichier image

```python
from pathlib import Path

from co_op_translator.api import translate_image_content

source_path = Path("docs/images/hero.png")
target_path = Path("translated_images/fr/hero.png")

translated_image = translate_image_content(
    source_path,
    "fr",
    {
        "root_dir": ".",
        "fast_mode": False,
    },
)

target_path.parent.mkdir(parents=True, exist_ok=True)
translated_image.save(target_path)
```

`translate_image_content` lit l’image source et renvoie une image rendue `PIL.Image.Image`. Il n’écrit pas de métadonnées d’image traduite.

## Scénario 2 : traduire un dépôt entier

Utilisez ce flux de travail lorsque vous souhaitez que l’API Python se comporte comme `translate` l’interface en ligne de commande. `run_translation` découvre les fichiers pris en charge, traduit les types de contenu sélectionnés, réécrit les chemins, écrit les fichiers de sortie, met à jour les métadonnées et effectue des tâches de maintenance de la traduction, comme le nettoyage.

`run_translation` est le point d’entrée privilégié pour l’orchestration des projets. `translate_project` est exporté comme alias de compatibilité avec le même comportement.

Traduire les fichiers Markdown du dépôt actuel en coréen et en japonais :

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

Traduire uniquement les notebooks à partir d’une racine de projet spécifique :

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

Prévisualiser le volume de traduction sans écrire de fichiers :

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

Définir explicitement la source, la sortie, la découverte et le contexte pour une exécution par un agent :

```python
run_translation(
    language_codes="ko ja",
    source="docs",
    output="docs/i18n",
    include=["guides/**/*.md"],
    exclude=["archive/**"],
    markdown=True,
    context_file="translation-context.md",
    dry_run=True,
    plan_json_path="artifacts/translation-plan.json",
)
```

`source` et `output` sont des alias de `root_dir` et `translations_dir`.
Le résolveur de chemins partagé exclut automatiquement un répertoire de sortie imbriqué
dans la source. Une chaîne de contexte ou un fichier de contexte UTF-8 est inséré après
les règles obligatoires de préservation de la syntaxe et avant le contenu source.

Traduire les fichiers texte simultanément au cours de chaque étape de traduction :

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` doit être un entier positif et vaut par défaut `1`. Il limite le nombre de tâches actives
fichier/langue, y compris les traductions obsolètes et les langues pour lesquelles seul le README est concerné.
Les images conservent leur niveau de concurrence existant, et les racines et groupes sont toujours traités
séquentiellement. Choisissez une limite adaptée aux quotas de votre fournisseur ; il ne s’agit pas d’un limiteur du nombre de
requêtes par minute. Les résultats restent associés à leur paire d’entrée
fichier/langue lorsque les tâches se terminent dans le désordre.

Enregistrer des événements de progression structurés pour une intégration :

```python
from co_op_translator.api import TranslationEvent, run_translation


def on_event(event: TranslationEvent) -> None:
    payload = event.to_dict()
    # Store payload in your job-event table or stream it to your UI.


run_translation(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    progress_callback=on_event,
)
```

Les événements utilisent le schéma versionné `co-op.translation.event.v1`. Les intégrations doivent
s’appuyer sur des champs stables tels que `type` et `stage_key`, et non sur le texte affiché à l’utilisateur
dans la console ni sur `stage_label`. Chaque événement comprend `schema`, `type`,
`run_id`, ainsi que `timestamp`; les champs propres au type incluent le fichier et la langue,
le bloc de nouvelle tentative et son numéro, la progression de l’étape, les estimations, ainsi que les nombres finaux de traductions réussies et
échouées. Les événements ne contiennent pas d’identifiants de fournisseur, d’invites ni de
contenu de documents traduits.

Lorsque `plan_json_path` est défini, le plan utilise
`co-op.translation.plan.v1`. Il consigne les chemins résolus, les motifs d’inclusion et d’exclusion,
les langues, les paires fichier-langue nouvelles,/obsolètes,/actuelles, les estimations et
si l’accès au fournisseur est nécessaire. Un plan multi-racines contient un `plans`
tableau d’enregistrements, un par racine.

Traduire plusieurs racines de contenu en un seul appel :

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

Écrire les traductions dans des groupes de sortie explicites :

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ja",
    markdown=True,
    groups=[
        ("./course-a", "./localized/course-a"),
        ("./course-b", "./localized/course-b"),
    ],
)
```

Utiliser un espace réservé par langue lorsque chaque langue doit contenir un sous-répertoire imbriqué :

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    groups=[
        ("./course", "./translations/<lang>/course"),
    ],
)
```

Si aucun de `markdown`, `notebook`, ou `images` n’est défini, l’API traduit tous les types pris en charge : Markdown, notebooks et images.

<a id="configure-markdown-recovery-models"></a>

**Configurer les modèles de récupération Markdown**

Transmettez les noms de déploiement de la première ressource Azure OpenAI configurée pour choisir
un modèle principal et un modèle de récupération pour une exécution de traduction Python.

```python
from co_op_translator.api import MarkdownModelOptions, run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    markdown_models=MarkdownModelOptions(
        primary_deployment="markdown-primary",
        recovery_deployment="markdown-recovery",
        max_recovery_calls=20,
    ),
)
```

Si le déploiement principal échoue deux fois aux contrôles de sortie du bloc, Co-op
Translator utilise une fois le déploiement de récupération pour ce bloc. Si le traducteur
a vérifié le début du bloc, il n’envoie que la partie manquante. Le budget
s’applique à l’ensemble des fichiers et groupes de cette exécution. Lorsque plusieurs langues sont
demandées, le budget est réparti équitablement, les appels supplémentaires éventuels étant attribués dans l’ordre des
requêtes. Si le nombre de langues dépasse le budget, chaque langue peut
utiliser un appel tant qu’il reste du budget pour l’exécution.

Lorsque la validation du placement des liens ou du code échoue, la nouvelle tentative traduit les
fragments de texte modifiables, les réassemble dans le Markdown d’origine et valide le
résultat. Avec un routage explicite des modèles Markdown, la validation conserve
l’ordre d’origine des marqueurs de lien et de code protégés sur chaque ligne et rejette tout nouveau code Markdown
ajouté en dehors de ces marqueurs.

### Préserver les modifications humaines acceptées avec un fournisseur d’état de traduction

Par défaut, Co-op Translator reprend au niveau du fichier. Les fichiers terminés dont les
hachages source correspondent sont ignorés, et les fichiers en échec sont retentés lors de la prochaine
exécution. Lorsque la source Markdown est obsolète, le fichier traduit entier est régénéré.
La reprise persistante au niveau des blocs n’est pas encore disponible. Les intégrations hébergées
peuvent transmettre facultativement un `TranslationStateProvider` afin de préserver les modifications humaines
apportées aux blocs source qui n’ont pas changé.

Le fournisseur fournit la dernière paire source/cible acceptée et enregistre chaque nouvelle
candidature. L’acceptation reste sous la responsabilité de l’intégration, par exemple
après la fusion d’une demande de tirage de traduction :

```python
from pathlib import Path

from co_op_translator.api import (
    TranslationBaseline,
    TranslationUpdate,
    run_translation,
)


class DatabaseTranslationState:
    def load_baseline(
        self,
        *,
        source_path: Path,
        translation_path: Path,
        language_code: str,
    ) -> TranslationBaseline | None:
        row = load_accepted_translation(
            source_path=source_path,
            translation_path=translation_path,
            language_code=language_code,
        )
        if row is None:
            return None
        return TranslationBaseline(
            source_text=row.source_text,
            target_text=row.target_text,
            revision=row.accepted_revision,
        )

    def record_candidate(
        self,
        *,
        source_path: Path,
        translation_path: Path,
        language_code: str,
        source_text: str,
        target_text: str,
        update: TranslationUpdate,
    ) -> None:
        save_translation_candidate(
            source_path=source_path,
            translation_path=translation_path,
            language_code=language_code,
            source_text=source_text,
            target_text=target_text,
            mode=update.mode,
            fallback_reason=update.fallback_reason,
        )


run_translation(
    language_codes="ko",
    root_dir="./course",
    markdown=True,
    translation_state_provider=DatabaseTranslationState(),
)
```

Pour les fichiers Markdown ayant une référence de base acceptée valide, Co-op Translator aligne
les blocs Markdown de premier niveau. Les blocs source inchangés réutilisent les blocs
traduits actuels, y compris les modifications apportées par des personnes ; les blocs source modifiés ou ajoutés sont envoyés
en traduction ; les blocs source supprimés sont retirés. Si l’alignement est ambigu,
si la structure cible a changé, si une traduction de bloc est invalide ou si aucune référence de base n’est
disponible, Co-op Translator revient sans risque à la méthode existante de traduction
du fichier entier.

Cette API stocke l’état de traduction des documents, et non une mémoire de traduction de phrases ou de
segments entre documents. Elle s’applique actuellement à la traduction de projets
Markdown. Le comportement pour les notebooks et les images ne change pas. Transmettre `update=True`
demande toujours une régénération complète.

Si la traduction d’un ou plusieurs fichiers échoue, `run_translation` lève une
`PartialTranslationError` une fois le flux de travail du projet terminé, au lieu de
signaler une exécution réussie avec des sorties manquantes. Ses champs `translated`, `failed`,
et `errors` décrivent le résultat partiel. Les intégrations doivent conserver l’état de traduction
accepté précédemment pour les fichiers en échec.

## Vérifier le résultat traduit

`run_review` exécute des contrôles de traduction déterministes sans identifiants LLM ni Vision.

!!! note « Bêta »
    `run_review` est une API bêta de vérification déterministe. Elle n’appelle pas de fournisseurs de modèles et n’écrit pas de fichiers, mais les contrôles et les schémas d’incident peuvent évoluer.

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

Après une traduction limitée au README, utilisez le même périmètre pour la vérification :

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` vérifie uniquement `README.md` dans chaque racine source configurée,
y compris les répertoires `groups` personnalisés et les répertoires de sortie. Les autres documents et les
README imbriqués sont exclus. Si le README source est manquant, une exception `ValueError`est levée ; les contrôles de traduction qui échouent lèvent
. `RuntimeError`.

Vérifier uniquement les fichiers modifiés par rapport à une référence de base et afficher le résultat au format GitHub :

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    changed_from="origin/main",
    output_format="github",
)
```

## Exemples d’API à copier-coller

Traduire du contenu Markdown sans écrire de fichiers :

```python
import asyncio

from co_op_translator.api import translate_markdown_content


async def main() -> None:
    translated = await translate_markdown_content(
        "# Hello\n\nWelcome to the course.",
        "ko",
    )
    print(translated)


asyncio.run(main())
```

La traduction Markdown protège les blocs de code délimités, indentés et intégrés, les URL HTTP(S,) les URL,
les destinations d’ancre GitHub, les destinations de liens et d’images Markdown, ainsi que
`href`/`src` les attributs HTML avant d’envoyer le texte au modèle. Les libellés visibles des liens,
le texte HTML et la prose environnante restent traduisibles. Placez les noms de variables d’environnement,
les commandes shell, les chemins de fichiers et les identifiants de programmation dans des blocs de code,
ou fournissez des consignes explicites de préservation via `context` ou
`context_file`.

Traduire et réécrire les liens Markdown :

```python
import asyncio

from co_op_translator.api import rewrite_markdown_paths, translate_markdown_content


async def main() -> None:
    translated = await translate_markdown_content(
        "[Setup](../setup.md)\n\n![Hero](images/hero.png)",
        "ko",
        {"source_path": "docs/guide.md"},
    )
    rewritten = rewrite_markdown_paths(
        translated,
        source_path="docs/guide.md",
        target_path="translations/ko/docs/guide.md",
        policy={
            "language_code": "ko",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["markdown", "images"],
        },
    )
    print(rewritten)


asyncio.run(main())
```

Traduire un dépôt depuis Python :

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

Traduire plusieurs racines :

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=[
        "./docs",
        "./labs",
    ],
)
```

Préserver les termes du glossaire :

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    markdown=True,
    glossaries=[
        "Co-op Translator",
        "Azure AI Foundry",
        "GitHub Actions",
    ],
)
```

## Points d’entrée publics

```python
from co_op_translator.api import (
    ImageTranslationOptions,
    MarkdownTranslationOptions,
    NotebookTranslationOptions,
    TranslationBaseline,
    TranslationStateProvider,
    TranslationUpdate,
    finish_markdown_agent_translation,
    finish_notebook_agent_translation,
    run_review,
    run_translation,
    rewrite_markdown_paths,
    rewrite_notebook_paths,
    start_markdown_agent_translation,
    start_notebook_agent_translation,
    translate_image_content,
    translate_markdown_content,
    translate_notebook_content,
    translate_project,
)
```

::: co_op_translator.api.translate_markdown_contenttranslate_markdown_content

::: co_op_translator.api.translate_notebook_contenttranslate_notebook_content

::: co_op_translator.api.translate_image_contenttranslate_image_content

::: co_op_translator.api.start_markdown_agent_translationstart_markdown_agent_translation

::: co_op_translator.api.finish_markdown_agent_translationfinish_markdown_agent_translation

::: co_op_translator.api.start_notebook_agent_translationstart_notebook_agent_translation

::: co_op_translator.api.finish_notebook_agent_translationfinish_notebook_agent_translation

::: co_op_translator.api.rewrite_markdown_pathsrewrite_markdown_paths

::: co_op_translator.api.rewrite_notebook_pathsrewrite_notebook_paths

::: co_op_translator.api.MarkdownTranslationOptions

::: co_op_translator.api.NotebookTranslationOptions

::: co_op_translator.api.ImageTranslationOptions

::: co_op_translator.api.TranslationBaseline

::: co_op_translator.api.TranslationStateProvider

::: co_op_translator.api.TranslationUpdate

::: co_op_translator.api.run_translationrun_translation

::: co_op_translator.api.translate_projecttranslate_project

::: co_op_translator.api.run_reviewrun_review

## API de traduction de contenu

Les API de traduction de contenu sont destinées aux intégrations qui disposent déjà de contenu en mémoire, par exemple une extension d’éditeur, un outil MCP, un processeur de notebook ou un pipeline personnalisé.

| Fonction | Entrée | Sortie | E/S des/fichiers | Remarques |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | Non | Asynchrone. Traduit uniquement le contenu Markdown. Ne réécrit pas les liens, n’écrit pas de métadonnées et n’ajoute pas d’avertissements. |
| `translate_notebook_content` | JSON de notebook `str` ou `dict` | JSON de notebook `str` | Non | Asynchrone. Traduit les cellules Markdown et préserve les cellules qui ne sont pas en Markdown. Ne réécrit pas les liens, n’écrit pas de métadonnées et n’ajoute pas d’avertissements. |
| `translate_image_content` | Chemin de l’image | `PIL.Image.Image` | Lit uniquement l’image source | Synchrone. Extrait et traduit le texte de l’image, puis renvoie une image rendue. N’enregistre pas les métadonnées de l’image traduite. |

`translate_markdown_content` et `translate_notebook_content` acceptent un paramètre facultatif `source_path` via leurs options. Le chemin est transmis au traducteur comme contexte ; les appelants restent responsables de toute réécriture de chemin propre au projet après la traduction.

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

Les mêmes options peuvent également être transmises sous forme de dictionnaires :

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## API de traduction assistée par agent

Les API assistées par agent n’appellent pas le fournisseur LLM configuré depuis Co-op Translator. Elles préparent des blocs Markdown ou de notebook qu’un agent hôte pourra traduire, puis reconstruisent le contenu final à partir des blocs traduits.

| Fonction | Objectif |
| --- | --- |
| `start_markdown_agent_translation` | Renvoie une tâche Markdown autonome contenant les blocs, les invites et l’état de reconstruction. |
| `finish_markdown_agent_translation` | Reconstruit le Markdown à partir d’une tâche et des blocs traduits par l’agent hôte. |
| `start_notebook_agent_translation` | Renvoie une tâche de notebook contenant des blocs de cellules Markdown à traduire par l’agent hôte. |
| `finish_notebook_agent_translation` | Reconstruit le JSON du notebook tout en préservant les cellules de code, les sorties et les métadonnées. |

Ce flux de travail est principalement destiné aux hôtes MCP. Pour traduire un dépôt de production en laissant Co-op Translator gérer les appels au fournisseur, utilisez `translate_markdown_content`, `translate_notebook_content`, ou `run_translation`.

## API de réécriture de chemins

Les API de réécriture de chemins n’effectuent aucune traduction. Elles mettent à jour les liens et les chemins du frontmatter une fois que les appelants connaissent le chemin source, le chemin cible traduit et la structure du projet.

| Fonction | Portée | Remarques |
| --- | --- | --- |
| `rewrite_markdown_paths` | Corps Markdown et frontmatter | Réécrit les liens Markdown et les champs de chemin pris en charge dans le frontmatter pour une cible traduite. |
| `rewrite_notebook_paths` | Cellules Markdown dans le JSON du notebook | Applique la réécriture des chemins Markdown à chaque cellule Markdown et laisse les cellules non Markdown inchangées. |

L’argument `policy` peut être un dictionnaire contenant les champs suivants :

| Champ | Obligatoire | Objectif |
| --- | --- | --- |
| `language_code` | Oui | Code de langue cible, par exemple `"ko"` ou `"pt-BR"`. |
| `root_dir` | Non | Racine du projet source. Par défaut : `"."`. |
| `translations_dir` | Non | Répertoire de sortie des traductions de texte. Par défaut : `translations` sous `root_dir`. |
| `translated_images_dir` | Non | Répertoire de sortie des images traduites. Par défaut : `translated_images` sous `root_dir`. |
| `translation_types` | Non | Types de traduction activés. Par défaut : Markdown, notebooks et images. |
| `lang_subdir` | Non | Sous-répertoire facultatif dans chaque dossier de langue. |

## Paramètres de traduction du projet

| Paramètre | Type | Par défaut | Objectif |
| --- | --- | --- | --- |
| `language_codes` | `str` | Obligatoire | Codes des langues cibles, séparés par des espaces, par exemple `"ko ja fr"`, ou `"all"`. Les codes alias sont normalisés en valeurs BCP 47 canoniques. |
| `root_dir` | `str` | `"."` | Racine du projet pour une seule cible de traduction. Ignorée si `root_dirs` ou `groups` sont fournis. |
| `source` | `str \| Path \| None` | `None` | Alias de `root_dir` pour une seule cible de traduction. |
| `update` | `bool` | `False` | Supprime et recrée les traductions existantes pour les langues sélectionnées. |
| `images` | `bool` | `False` | Inclure la traduction des images avec le [fournisseur configuré](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | Inclure la traduction Markdown. |
| `notebook` | `bool` | `False` | Inclure la traduction des notebooks Jupyter. |
| `debug` | `bool` | `False` | Activer la journalisation de débogage. |
| `save_logs` | `bool` | `False` | Enregistrer les fichiers journaux de niveau DEBUG dans le répertoire racine `logs/` . |
| `yes` | `bool` | `True` | Confirmer automatiquement les invites pour une utilisation programmatique et en CI. |
| `add_disclaimer` | `bool` | `False` | Ajouter des avertissements concernant la traduction automatique dans les fichiers Markdown et notebooks traduits. |
| `translations_dir` | `str \| None` | `None` | Répertoire personnalisé de sortie des traductions de texte. Les chemins relatifs sont résolus par rapport à chaque racine. |
| `output` | `str \| Path \| None` | `None` | Alias de `translations_dir`. |
| `image_dir` | `str \| None` | `None` | Répertoire personnalisé de sortie des images traduites. Les chemins relatifs sont résolus par rapport à chaque racine. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Plusieurs racines partageant les mêmes paramètres de sortie. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Paires explicites `(root_dir, translations_dir)` . Prioritaires sur `root_dirs`. |
| `repo_url` | `str \| None` | `None` | URL du dépôt utilisée lors du rendu des indications du tableau des langues du README. |
| `glossaries` | `Iterable[str] \| None` | `None` | Termes du glossaire à préserver pendant la traduction. Les doublons et les termes vides sont normalisés. |
| `dry_run` | `bool` | `False` | Estimer le volume de traduction et prévisualiser le comportement de migration sans écrire de fichiers. |
| `concurrency` | `int` | `1` | Nombre maximal de traductions simultanées de fichiers texte par/langue au sein de chaque étape. Doit être un entier positif ; ne modifie pas la concurrence des images. |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | Noms de déploiement Azure facultatifs et budget global d’exécution pour la récupération des blocs Markdown. |
| `include` | `Iterable[str] \| None` | `None` | Inclure les chemins source correspondant à l’un des motifs glob fournis. |
| `exclude` | `Iterable[str] \| None` | `None` | Exclure les chemins source correspondant à l’un des motifs glob fournis. L’arborescence de sortie résolue est toujours exclue lorsqu’elle se trouve dans la source. |
| `context` | `str \| None` | `None` | Consignes terminologiques et stylistiques appliquées après les règles de syntaxe obligatoires. |
| `context_file` | `str \| Path \| None` | `None` | Fichier UTF-8 contenant le contexte de traduction. Lorsque `context` est également défini, le contenu du fichier est ajouté à la suite. |
| `progress_callback` | `Callable \| None` | `None` | Reçoit des objets `co-op.translation.event.v1` . |
| `json_events_path` | `str \| Path \| None` | `None` | Écrit les événements de progression au format NDJSON. Désactivé lors d’une simulation. |
| `plan_json_path` | `str \| Path \| None` | `None` | Écrit un plan `co-op.translation.plan.v1` , y compris lors d’une simulation. |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | Adaptateur facultatif de persistance de référence acceptée et de candidat pour les mises à jour Markdown incrémentielles. En son absence, le comportement existant de traitement du fichier complet est conservé. |

## Paramètres de révision

`run_review` reproduit volontairement autant que possible la signature de `run_translation` afin que l’automatisation puisse passer des flux de traduction aux flux de révision avec un minimum de branchements.

| Paramètre | Type | Par défaut | Objectif |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | Dossiers de langues cibles à réviser. Les chaînes séparées par des espaces et les itérables sont acceptés. `"all"` révise toutes les langues de traduction détectées. |
| `root_dir` | `str` | `"."` | Racine du projet pour une seule cible de révision. Ignorée si `root_dirs` ou `groups` sont fournis. |
| `markdown` | `bool` | `False` | Inclure les fichiers source Markdown et MDX. |
| `notebook` | `bool` | `False` | Inclure les fichiers source de notebooks Jupyter. |
| `images` | `bool` | `False` | Réservé à la parité avec les options de traduction. Les références aux images dans les liens sont vérifiées à partir du Markdown. |
| `translations_dir` | `str \| None` | `None` | Répertoire personnalisé de sortie des traductions de texte. Les chemins relatifs sont résolus par rapport à chaque racine. |
| `include` | `Iterable[str] \| None` | `None` | Inclure les chemins source correspondant à l’un des motifs glob fournis. |
| `exclude` | `Iterable[str] \| None` | `None` | Exclure les chemins source correspondant à l’un des motifs glob fournis. L’arborescence de sortie imbriquée est automatiquement exclue. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Plusieurs racines partageant les mêmes paramètres de sortie. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Paires explicites `(root_dir, translations_dir)` . Prioritaires sur `root_dirs`. |
| `changed_from` | `str \| None` | `None` | Référence Git permettant de limiter la révision aux fichiers source modifiés. |
| `readme_only` | `bool` | `False` | Réviser uniquement `README.md` dans chaque racine source. L’absence d’un README source déclenche une erreur `ValueError`. |
| `output_format` | `str` | `"text"` | Format de sortie de la révision. Valeurs prises en charge : `"text"`, `"github"`, et `"json"`. |
| `fail_on_warnings` | `bool` | `False` | Traiter les avertissements comme des échecs en plus des erreurs. |
| `debug` | `bool` | `False` | Activer la journalisation de débogage. |
| `save_logs` | `bool` | `False` | Enregistrer les fichiers journaux de niveau DEBUG dans le répertoire racine `logs/` . |

Si aucun des paramètres `markdown`, `notebook`, ou `images` n’est défini, l’API révise le Markdown, les notebooks et les références aux liens d’images, le cas échéant. La révision ne fait pas appel à un fournisseur LLM et ne nécessite pas de clés API.

La sortie de révision JSON utilise `co-op.translation.verification.v1`. Elle indique
les fichiers source et les langues résolus, les nombres d’états et de problèmes, ainsi que des valeurs booléennes indiquant l’actualité de la source,
la structure Markdown, l’exhaustivité apparente, les littéraux protégés
et les liens, puis des enregistrements de problèmes structurés. La détection des blocs manquants ou en double, ainsi que des passages suspects non traduits, repose sur des heuristiques déterministes.
Ces vérifications signalent les dommages ou omissions probables ; elles ne mesurent
ni l’exactitude linguistique
ni la qualité stylistique.

## Exigences de configuration

Les API de traduction reposant sur un fournisseur nécessitent la configuration de celui-ci avant toute traduction :

- La traduction Markdown et des notebooks nécessite un fournisseur LLM. Configurez Azure OpenAI, OpenAI ou Anthropic.
- La traduction des images utilise le fournisseur d’images [configuré](configuration.md#azure-ai-vision).
- `run_translation` effectue des vérifications de connectivité légères avant le début de la traduction du projet.
- Les API assistées par agent `start_*_agent_translation` et `finish_*_agent_translation` ne font pas appel aux fournisseurs LLM de Co-op Translator. L’application hôte ou l’agent MCP traduit les blocs préparés.
- `rewrite_markdown_paths`, `rewrite_notebook_paths`, et `run_review` sont déterministes et ne nécessitent pas d’identifiants de fournisseur.

Variables Azure OpenAI obligatoires :

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Variables OpenAI obligatoires :

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

Variables Anthropic obligatoires :

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` et `ANTHROPIC_MAX_TOKENS` sont facultatifs. Microsoft Agent Framework est le client de modèle par défaut pour tous les fournisseurs à partir de Co-op Translator 0.22.0. Semantic Kernel peut encore être sélectionné temporairement avec `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`, mais cela génère un avertissement de dépréciation ; consultez la [configuration](configuration.md#model-client-backend) pour connaître le plan de suppression progressive.

Par défaut, les images utilisent [GPT-6.1 Terra sur Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Pour utiliser à la place un OCR distinct, configurez Document Intelligence Read comme suit.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` est déterministe et ne nécessite aucune configuration de LLM ou d’Azure AI Vision.

## Notes sur le comportement

- Les API de traduction de contenu séparent la traduction de la réécriture des chemins du projet. Appelez `rewrite_markdown_paths` ou `rewrite_notebook_paths` explicitement lorsque le contenu traduit nécessite l’ajustement des liens relatifs au projet pour un emplacement cible.
- Les API d’orchestration de projet ajoutent des fonctionnalités de gestion de projet à la traduction de contenu, notamment la découverte de fichiers, l’écriture, la réécriture des chemins, les métadonnées, le nettoyage et les avis facultatifs.
- `run_translation` affiche les résumés de progression et d’estimation à l’aide du même rapporteur basé sur Rich que celui utilisé par la CLI. En sortie non interactive, le texte brut est utilisé.
- `dry_run=True` calcule les estimations à partir de mises à jour virtuelles du README, mais n’écrit ni le README ni les fichiers de traduction.
- `groups` sont traitées séquentiellement. Une estimation globale unique est affichée avant le début du travail.
- Lorsque la traduction d’images est sélectionnée, l’absence de configuration Vision déclenche une erreur avant le début de la traduction.
- Les dossiers de langue existants fondés sur des alias sont détectés et peuvent être migrés vers les noms de dossiers de langue canoniques pendant l’exécution.
- `run_review` échoue si des fichiers traduits sont manquants, si les métadonnées de traduction sont absentes ou obsolètes, ou si le frontmatter Markdown est mal formé/blocs de code, et JSON de notebook traduit invalide.
- `run_review` signale par défaut comme avertissements les cibles de liens Markdown et d’images locales manquantes.

## Chemin d’appel interne

L’API délègue à la même implémentation principale que celle utilisée par la CLI :

Traduction :

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`, ou `translate_image_content` pour la traduction en mémoire.
2. `co_op_translator.api.translation.rewrite_markdown_paths` ou `rewrite_notebook_paths` pour le post-traitement explicite des chemins.
3. `co_op_translator.api.translation.run_translation` pour l’orchestration complète du projet.
4. `co_op_translator.config.Config`, `LLMConfig`, et `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. Mixins ciblés de traduction de projet pour Markdown, les notebooks et les images.
8. Traducteurs Markdown, de notebooks, de texte et d’images dans `co_op_translator.core`.

Vérification :

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. Contrôles déterministes dans `co_op_translator.review.checks`

Les classes suivantes sont utiles aux mainteneurs, mais ne sont pas exportées en tant qu’API stable au niveau du package.

| Classe | Module | Responsabilité |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | Coordonne la traduction au niveau du projet, la gestion des répertoires, la normalisation des métadonnées par langue et la délégation aux traducteurs Markdown, de notebooks et d’images. |
| `TranslationManager` | `co_op_translator.core.project.translation` | Effectue le traitement asynchrone des fichiers Markdown, des notebooks et des images, la détection des éléments obsolètes et la mise à jour des métadonnées de traduction. |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | Orchestre la lecture des fichiers Markdown, la traduction du contenu, la réécriture des chemins, les métadonnées, les avis et l’écriture des fichiers. |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | Orchestre la lecture des fichiers de notebook, la traduction des cellules Markdown, la réécriture des chemins, les métadonnées, les avis et l’écriture des fichiers. |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | Orchestre la découverte des images sources, leur traduction, la détermination des chemins de sortie, la gestion des métadonnées et l’écriture des fichiers. |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | Repère les paires de fichiers Markdown traduits, évalue la qualité de la traduction et lit les métadonnées de confiance pour les processus de correction des traductions à faible confiance. |
| `ReviewRunner` | `co_op_translator.review.runner` | Coordonne les contrôles déterministes entre les fichiers sources, les langues cibles et les racines de traduction configurées. |
| `ReviewTarget` | `co_op_translator.review.targets` | Décrit une racine source et le répertoire de sortie de traduction examiné pour cette racine. |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | Détecte les anciens dossiers de langue utilisant des alias et prépare les plans de migration vers les noms de dossiers canoniques BCP 47. |
| `Config` | `co_op_translator.config.base_config` | Charge `.env` les fichiers et vérifie si les fournisseurs LLM requis et les fournisseurs Vision facultatifs sont configurés. |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | Détecte automatiquement Azure OpenAI, OpenAI ou Anthropic, valide les variables d’environnement requises et vérifie la connectivité des fournisseurs. |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | Détecte le fournisseur d’images sélectionné et vérifie la connectivité pour la traduction d’images. |