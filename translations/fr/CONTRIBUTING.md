# Contribuer à Co-op Translator

## Votre première contribution : aucun code requis

Vous connaissez une langue et avez repéré un problème de traduction ? Vous pouvez aider sans installer Python, configurer une API ni rédiger de prompt.

Ouvrez un [rapport de retour sur la traduction](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml) et indiquez :

1. Quelle langue révisez-vous ?
2. Où avez-vous trouvé le problème ? Ajoutez un lien vers le document et indiquez la section.
3. Que disent le texte original et la traduction actuelle ?
4. Que modifieriez-vous, et pourquoi ? Si vous avez un doute, décrivez plutôt ce qui vous semble confus.

Vous pouvez aussi examiner la suggestion de quelqu’un d’autre : expliquez si elle préserve le sens, fournissez du contexte et mentionnez les différences régionales ou terminologiques. Un petit exemple suffit pour commencer. Utilisez des extraits publics et n’incluez ni identifiants ni documents privés.

Pour une correction de formulation propre à un cours, suivez le processus de contribution de ce cours. Pour un comportement de traduction récurrent, une structure incorrecte ou une règle linguistique réutilisable, signalez-le ici et ajoutez un lien vers toute issue liée au cours au lieu de copier toute la discussion. En cas de doute, dites-le ; les responsables de la maintenance peuvent vous aider à déterminer la portée du problème.

Consultez [Contribuer à l’amélioration linguistique](docs/language-contributions.md) pour voir un signalement de la communauté japonaise et l’exemple de règle linguistique existante. Signaler et examiner des exemples sont des contributions précieuses, même si vous ne soumettez pas de modification de code. Les responsables de la maintenance devraient remercier les personnes qui signalent et examinent les problèmes lorsqu’ils décrivent les correctifs apportés.

## Accord relatif aux pull requests

Ce projet accueille les contributions et les suggestions. La plupart des contributions nécessitent que vous acceptiez un
accord de licence du contributeur (CLA) déclarant que vous avez le droit de nous accorder, et que vous nous accordez effectivement,
les droits d’utiliser votre contribution. Pour en savoir plus, consultez https://cla.opensource.microsoft.com.

Lorsque vous soumettez une pull request, un bot CLA déterminera automatiquement si vous devez fournir
un CLA et indiquera le statut de la PR en conséquence (par exemple, vérification de statut, commentaire). Suivez simplement les instructions
fournies par le bot. Vous n’aurez à le faire qu’une seule fois pour tous les dépôts qui utilisent notre CLA.

## Configuration de l’environnement de développement

Pour configurer l’environnement de développement de ce projet, nous recommandons d’utiliser Poetry pour gérer les dépendances. Nous utilisons `pyproject.toml` pour gérer les dépendances du projet ; vous devez donc utiliser Poetry pour les installer.

### Créer un environnement virtuel

#### Avec pip

```bash
python -m venv .venv
```

#### Avec Poetry

Poetry crée et gère l’environnement virtuel du projet lors de l’installation des dépendances :

```bash
poetry install
```

### Activer l’environnement virtuel

#### Avec pip et Poetry

- Windows :

    ```bash
    .venv\Scripts\activate.bat
    ```

- Mac/Linux :

    ```bash
    source .venv/bin/activate
    ```

#### Avec Poetry

```bash
poetry shell
```

### Installer le package et les packages requis

#### Avec Poetry (depuis pyproject.toml)

```bash
poetry install
```

### Tests manuels

Avant de soumettre une PR, il est important de tester la fonctionnalité de traduction avec de la documentation réelle :

1. Créez un répertoire de test à la racine du projet :
    ```bash
    mkdir test_docs
    ```

2. Copiez dans le répertoire de test des documents Markdown et des images à traduire. Par exemple :
    ```bash
    cp /path/to/your/docs/*.md test_docs/
    cp /path/to/your/images/*.png test_docs/
    ```

3. Installez le package localement :
    ```bash
    pip install -e .
    ```

4. Exécutez Co-op Translator sur vos documents de test :
    ```bash
    python -m co_op_translator --language-codes ko --root-dir test_docs
    ```

5. Vérifiez les fichiers traduits dans `test_docs/translations` et `test_docs/translated_images` pour vérifier :
   - La qualité de la traduction
   - L’exactitude des commentaires de métadonnées
   - La préservation de la structure Markdown d’origine
   - Le bon fonctionnement des liens et des images

Ces tests manuels permettent de vérifier que vos modifications fonctionnent bien dans des situations réelles.

### Variables d’environnement

1. Créez un fichier `.env` à la racine du projet en copiant le fichier `.env.template` fourni.
1. Renseignez les variables d’environnement en suivant les indications.

> [!TIP]
>
> ### Autres options pour l’environnement de développement
>
> En plus d’exécuter le projet localement, vous pouvez également utiliser GitHub Codespaces ou VS Code Dev Containers pour configurer un autre environnement de développement.
>
> #### GitHub Codespaces
>
> Vous pouvez exécuter ces exemples dans un environnement virtuel avec GitHub Codespaces ; aucune configuration ni installation supplémentaire n’est nécessaire.
>
> Le bouton ouvrira une instance de VS Code dans votre navigateur :
>
> 1. Ouvrez le modèle (cela peut prendre plusieurs minutes):
>
>     [![Ouvrir dans GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/azure/co-op-translator)
>
> #### Exécution locale avec VS Code Dev Containers
>
> ⚠️ Cette option ne fonctionnera que si Docker Desktop dispose d’au moins 16 Go de RAM. Si vous avez moins de 16 Go de RAM, vous pouvez essayer l’option [GitHub Codespaces](#github-codespaces) ou [le configurer localement](#development-environment-setup).
>
> Une autre option consiste à utiliser VS Code Dev Containers, qui ouvrira le projet dans votre instance locale de VS Code à l’aide de l’extension [Dev Containers](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers):
>
> 1. Démarrez Docker Desktop (installez-le si ce n’est pas déjà fait)
> 2. Ouvrez le projet :
>
>    [![Ouvrir dans Dev Containers](https://img.shields.io/static/v1?style=for-the-badge&label=Dev%20Containers&message=Open&color=blue&logo=visualstudiocode)](https://vscode.dev/redirect?url=vscode://ms-vscode-remote.remote-containers/cloneInVolume?url=https://github.com/azure/co-op-translator)


### Style de code

Nous utilisons [Black](https://github.com/psf/black) comme formateur de code Python afin de garantir un style cohérent dans tout le projet. Black est un formateur de code strict qui reformate automatiquement le code Python pour respecter le style Black.

Pour les modules de réexportation de packages tels que `__init__.py`, privilégiez les imports explicites et une `__all__` liste explicite plutôt que les imports génériques.

#### Configuration

La configuration de Black est définie dans notre `pyproject.toml`:

```toml
[tool.black]
line-length = 88
target-version = ['py311']
include = '\.pyi?$'
```

#### Installer Black

Vous pouvez installer Black avec Poetry ((recommandé)) ou pip :

##### Avec Poetry

Black est automatiquement installé lors de la configuration de l’environnement de développement :
```bash
poetry install
```

##### Avec pip

Si vous utilisez pip, vous pouvez installer Black directement :
```bash
pip install black
```

#### Utiliser Black

##### Avec Poetry

1. Formatez tous les fichiers Python du projet :
    ```bash
    poetry run black .
    ```

2. Formatez un fichier ou un répertoire spécifique :
    ```bash
    poetry run black path/to/file_or_directory
    ```

##### Avec pip

1. Formatez tous les fichiers Python du projet :
    ```bash
    black .
    ```

2. Formatez un fichier ou un répertoire spécifique :
    ```bash
    black path/to/file_or_directory
    ```

> [!TIP]
> Nous recommandons de configurer votre éditeur pour qu’il formate automatiquement le code avec Black lors de l’enregistrement. La plupart des éditeurs modernes le permettent à l’aide d’extensions ou de plug-ins.

## Exécuter Co-op Translator

Pour exécuter Co-op Translator avec Poetry dans votre environnement, suivez ces étapes :

1. Accédez au répertoire dans lequel vous souhaitez effectuer des tests de traduction, ou créez un dossier temporaire à cette fin.

2. Exécutez la commande suivante. Remplacez `-l ko` par le code de la langue dans laquelle vous souhaitez traduire. L’option `-d` indique le mode débogage.

    ```bash
    poetry run co-op-translator translate -l ko -d
    ```

> [!NOTE]
> Assurez-vous que votre environnement Poetry est activé (poetry shell) avant d’exécuter la commande.

## Ajouter une nouvelle langue

Nous accueillons les contributions qui ajoutent la prise en charge de nouvelles langues. Avant d’ouvrir une PR, suivez les étapes ci-dessous pour faciliter son examen.

1. Ajouter la langue à la correspondance des polices
   - Modifiez `src/co_op_translator/fonts/font_language_mappings.yml`
   - Ajoutez une entrée contenant :
     - `code`: code de langue de type ISO (par ex., `vi`)
     - `name`: nom d’affichage convivial
     - `font`: une police fournie dans `src/co_op_translator/fonts/` qui prend en charge l’écriture
     - `rtl`: `true` si l’écriture se fait de droite à gauche, sinon `false`

2. Inclure les fichiers de police requis (si nécessaire)
   - Si une nouvelle police est nécessaire, vérifiez que sa licence est compatible avec une distribution open source
   - Ajoutez le fichier de police à `src/co_op_translator/fonts/`

3. Vérification locale
   - Exécutez des traductions sur un petit échantillon (de fichiers Markdown, d’images et de notebooks, selon le cas)
   - Vérifiez que le résultat s’affiche correctement, notamment les polices et, le cas échéant, la mise en page de droite à gauche

4. Mettre à jour la documentation
   - Vérifiez que la langue apparaît dans `docs/supported-languages.md`
   - Aucune modification de `docs/readme-languages-template.md` n’est nécessaire ; il est généré à partir de la liste des langues prises en charge

5. Ouvrir une PR
   - Décrivez la langue ajoutée ainsi que toute considération relative à la/licence de la police
   - Joignez si possible des captures d’écran du rendu

Exemple d’entrée YAML :

```yaml
new_lang(code):
  name: "New Language"
  font: "NotoSans-Medium.ttf"
  rtl: false
```

### Tester la nouvelle langue

Vous pouvez tester la nouvelle langue en exécutant la commande suivante :

```bash
# Create and activate a virtual environment
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
# Install the development package
pip install -e .
# Run the translation
translate -l "new_lang"
```

## Responsables de la maintenance

### Message de commit et stratégie de fusion

Pour garantir la cohérence et la clarté de l’historique des commits du projet, nous suivons un format précis de message de commit **pour le message de commit final** lorsque vous utilisez la stratégie **Squash and Merge** .

Lorsqu’une pull request ((PR)) est fusionnée, les commits individuels sont regroupés en un seul commit. Le message de commit final doit respecter le format ci-dessous afin de conserver un historique propre et cohérent.

#### Format du message de commit (pour Squash and Merge)

Nous utilisons le format suivant pour les messages de commit :

```bash
<type>: <description> (#<PR number>)
```

- **type**: Indique la catégorie du commit. Nous utilisons les types suivants :
  - `Docs`: pour les mises à jour de la documentation.
  - `Build`: pour les modifications liées au système de compilation ou aux dépendances, y compris les mises à jour des fichiers de configuration, des workflows CI ou du Dockerfile.
  - `Core`: pour les modifications des fonctionnalités principales du projet, en particulier celles concernant les fichiers du `src/co_op_translator/core` répertoire.

- **description**: Résumé concis de la modification.
- **numéro de PR**: Numéro de la pull request associée au commit.

**Exemples**:

- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

> [!NOTE]
> Actuellement, les préfixes **`Docs`**, **`Core`**, et **`Build`** sont automatiquement ajoutés aux titres des PR en fonction des étiquettes appliquées au code source modifié. Tant que l’étiquette appropriée est appliquée, vous n’avez généralement pas besoin de modifier manuellement le titre de la PR. Il vous suffit de vérifier que tout est correct et que le préfixe a été généré comme il convient.

#### Stratégie de fusion

Nous utilisons la stratégie **Squash and Merge** par défaut pour les pull requests. Cette stratégie garantit que les messages de commit respectent notre format, même si les commits individuels ne le font pas.

**Avantages**:

- Un historique de projet linéaire et propre.
- Des messages de commit cohérents.
- Moins de bruit dû aux commits mineurs (par ex. « correction d’une faute de frappe »).

Lors de la fusion, veillez à ce que le message de commit final respecte le format décrit ci-dessus.

**Exemple de Squash and Merge**
Si une PR contient les commits suivants :

- `fix typo`
- `update README`
- `adjust formatting`

Ils doivent être regroupés en un seul commit :
`Docs: Improve documentation clarity and formatting (#65)`

### Processus de publication

Cette section décrit la méthode la plus simple permettant aux responsables de la maintenance de publier une nouvelle version de Co-op Translator.

#### 1. Incrémenter la version dans `pyproject.toml`

1. Choisissez le numéro de la prochaine version (nous suivons le versionnage sémantique : `MAJOR.MINOR.PATCH`).
2. Modifiez `pyproject.toml` et mettez à jour le champ `version` dans `[tool.poetry]`.
3. Ouvrez une pull request dédiée qui ne modifie que la version (et les éventuels fichiers de métadonnées de verrouillage mis à jour automatiquement/, le cas échéant).
4. Après examen, utilisez **Squash and Merge** et veillez à ce que le message de commit final respecte le format décrit ci-dessus.

#### 2. Créer une GitHub Release

Avant la première publication de confiance depuis ce dépôt, configurez la publication de confiance PyPI pour le projet afin que le workflow GitHub Actions puisse échanger l’identité OIDC GitHub contre l’autorisation de publier sur PyPI. Cela remplace les jetons d’API associés au dépôt dans le workflow de publication.

1. Accédez à la page du dépôt GitHub et ouvrez **Releases** → **Créer une nouvelle release**.
2. Créez une nouvelle étiquette (par exemple, `v0.13.0`) à partir de la branche `main` .
3. Définissez le titre de la release sur le même numéro de version (par exemple, `v0.13.0`).
4. Cliquez sur **Generate release notes** pour générer automatiquement le journal des modifications.
5. Modifiez éventuellement le texte (par exemple, pour mettre en avant les nouvelles langues prises en charge ou les changements importants).
6. Publiez la release.
7. Vérifiez que le workflow de publication PyPI réussit et que le nouveau package apparaît sur la page du projet.