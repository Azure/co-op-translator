# Guide du responsable de maintenance

Cette page résume la façon dont l’API, l’interface CLI et le site de documentation sont reliés.

## Périmètre de l’API publique

L’API Python stable est exportée depuis :

```python
co_op_translator.api
```

L’API publique est organisée en fonctions d’aide à la traduction de contenu, en fonctions de réécriture des chemins, en orchestration de projets et en révision :

```python
from co_op_translator.api import (
    ImageTranslationOptions,
    MarkdownTranslationOptions,
    NotebookTranslationOptions,
    TranslationBaseline,
    TranslationStateProvider,
    TranslationUpdate,
    run_review,
    run_translation,
    rewrite_markdown_paths,
    rewrite_notebook_paths,
    translate_image_content,
    translate_markdown_content,
    translate_notebook_content,
    translate_project,
)
```

`TranslationStateProvider` délimite la persistance pour les intégrations hébergées.
Elle doit séparer les traductions candidates générées des références acceptées, afin qu’une
traduction non fusionnée ne puisse pas devenir la source de vérité.

Lorsque vous ajoutez de nouvelles API publiques, mettez à jour :

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- les tests API concernés dans `tests/co_op_translator/`, par exemple `test_api.py` ou `test_review_api.py`

Évitez de documenter les modules de plus bas niveau `core` comme API stable, sauf si le projet entend les prendre directement en charge.

## Points d’entrée de l’interface CLI

Le package définit les scripts Poetry suivants :

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` distribue les appels en fonction du nom du script :

- `translate` appelle `co_op_translator.cli.translate.translate_command`
- `evaluate` appelle `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` appelle `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` appelle `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` contourne `__main__.py` et appelle `co_op_translator.mcp.server:main` directement.

Lorsque vous ajoutez ou modifiez des options CLI, mettez à jour :

- la commande `src/co_op_translator/cli/*.py` concernée
- `docs/cli.md`
- les tests liés à l’interface CLI, si le comportement change

## Serveur MCP

Le serveur MCP est implémenté dans :

```python
co_op_translator.mcp.server
```

Le serveur enveloppe volontairement l’API Python publique plutôt que d’appeler directement les `core` modules. Préservez cette séparation afin que les clients MCP, les appels Python et l’interface CLI partagent le même comportement.

Lorsque vous ajoutez ou modifiez des outils MCP, mettez à jour :

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` si la surface de l’API publique change

Les outils de traduction du dépôt peuvent être appelés par un modèle via MCP et peuvent écrire dans de nombreux fichiers. Gardez `dry_run=True` comme valeur par défaut et exigez `confirm_write=True` avant toute traduction de projet sans simulation.

## Flux de traduction

Le flux général de traduction d’un projet est le suivant :

1. Analyser les arguments CLI ou les paramètres de l’API.
2. Valider la configuration du LLM avec `LLMConfig`.
3. Valider le fournisseur d’images configuré si la traduction d’images est sélectionnée.
4. Normaliser les codes de langue.
5. Détecter les alias de dossiers de langue hérités.
6. Estimer le volume de traduction.
7. Mettre à jour les sections de langue du README/et des cours, le cas échéant.
8. Déléguer la traduction du projet à `ProjectTranslator`.
9. `ProjectTranslator` délègue le traitement des fichiers à `TranslationManager`.

`TranslationManager` est composé de mixins spécialisés par type de fichier :

- `ProjectMarkdownTranslationMixin` gère la lecture des fichiers Markdown, la traduction du contenu, la réécriture des chemins, les métadonnées, les avertissements et l’écriture.
- `ProjectNotebookTranslationMixin` gère la lecture des fichiers notebook, la traduction des cellules Markdown, la réécriture des chemins, les métadonnées, les avertissements et l’écriture.
- `ProjectImageTranslationMixin` gère la découverte d’images, l’extraction de texte,/la traduction, l’écriture des images rendues et les métadonnées.

Les API de contenu de plus bas niveau ignorent le flux de travail du projet :

1. `translate_markdown_content` et `translate_notebook_content` traduisent uniquement le contenu en mémoire.
2. `translate_image_content` traduit le texte d’une seule image et renvoie un objet image rendu.
3. `rewrite_markdown_paths` et `rewrite_notebook_paths` sont des fonctions d’aide explicites de post-traitement. Elles n’effectuent aucune traduction et n’écrivent rien dans le projet.

## Flux de révision

Le flux de révision déterministe est le suivant :

1. Analyser les arguments CLI ou les paramètres de l’API.
2. Normaliser les codes de langue demandés.
3. Créer une ou plusieurs cibles de révision à partir de `root_dir`, `root_dirs`, ou `groups`.
4. Limiter éventuellement les fichiers sources avec `--changed-from`.
5. Exécuter des vérifications déterministes de la structure, de l’actualité des traductions, de l’intégrité Markdown et des chemins locaux vers les liens/et les images.
6. Afficher une sortie textuelle ou du Markdown compatible avec GitHub.
7. Terminer avec un échec si des erreurs sont détectées lors de la révision.

Le flux de révision ne nécessite pas de clés API et reste disponible pour les vérifications locales ou pour une intégration continue facultative côté utilisateur. Ce dépôt n’exécute pas `co-op-review` automatiquement à chaque pull request.

## Mise à jour des dépendances épinglées

Après avoir modifié une dépendance dans `pyproject.toml`, exécutez `poetry lock` et régénérez les deux exports avec `poetry-plugin-export`. Conservez les empreintes SHA-256.

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

Conservez `az-ai-healthcheck[vision]` et `pyjwt[crypto]` dans `requirements.txt` si l’outil d’export omet les noms supplémentaires. Exécutez `python -m pytest tests/test_dependency_manifests.py` pour vérifier les versions, les empreintes et les dépendances supplémentaires par rapport au fichier de verrouillage.

Les environnements de compilation, de documentation et d’amorçage Poetry ont des fichiers `requirements-*.in` distincts. Pour actualiser l’un d’eux, exécutez la commande indiquée dans l’en-tête `.txt` correspondant avec `--upgrade`. Le job fuzz utilise la wheel Linux x86-64 pour Python 3.12 dans `requirements-fuzz.txt`.

## Site de documentation

Le site de documentation est configuré par :

```text
mkdocs.yml
requirements-docs.txt
docs/
```

Le répertoire `docs/` est la source canonique de la documentation. N’ajoutez pas de nouveaux guides destinés aux utilisateurs en dehors de ce répertoire, sauf si le projet crée délibérément une autre surface de documentation publiée.

Compilation locale :

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

Aperçu local :

```bash
python -m mkdocs serve
```

Le site généré est écrit dans `site/`, qui est ignoré par git.

## Workflow GitHub Pages

`.github/workflows/docs.yml` construit le site sur les pull requests et le déploie lors des pushes vers `main`.

Le workflow installe :

```bash
pip install --require-hashes -r requirements-docs.txt
```

Le workflow de documentation installe uniquement la chaîne d’outils de documentation. `mkdocs.yml` pointe `mkdocstrings` vers `src/` afin que les pages de l’API publique puissent être générées à partir de l’arborescence source sans installer l’ensemble des dépendances d’exécution. Si la documentation de l’API nécessite à l’avenir d’importer des fournisseurs d’exécution facultatifs lors de la compilation, mettez à jour à la fois `.github/workflows/docs.yml` et ce guide.

## Niveau de qualité de la documentation

Avant de fusionner des modifications de documentation, exécutez :

```bash
python -m mkdocs build --strict
git diff --check
```

Utilisez des compilations strictes afin que les liens rompus, les entrées de navigation invalides et les problèmes de génération de l’API soient détectés rapidement.