# Mek kontribyushon go Co-op Translator

## Fes kontribyushon bilong yu: yu no nid kod

Yu sabi wanfala languij and yu lukim translation problem? Yu fit help witout install Python, setem API, or raetem prompt.

Open wanfala [translation feedback report](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml) and shareim:

1. Yu de reviewem wanem languij?
2. Yu faendem problem wea? Putim link go long dokument and section.
3. Wetin original text and translation wea dey now tok?
4. Wetin yu go change, and why? If yu no sure, explain wetin confuse yu instead.

Yu fit reviewim suggestion bilong anoda person tu: explain if e keep the meaning, givim context, and mention regional or terminology differences. Small example dey enough to start. Use public excerpts and no include credentials or private documents.

If correction na for wording wey specific to wanfala course, use that course contribution process. If na recurring translation behavior, broken structure, or reusable language rule, report am here and link any related course issue instead of copying the whole discussion. If yu no sure, talk so; maintainers fit help determine the scope.

See [Contributing language improvements](docs/language-contributions.md) for community report for Japanese and the language-rule example wey don dey. Reporting and reviewing examples na valuable contributions, even if yu no submit code change. Maintainers suppose acknowledge reporters and reviewers when dem describe fixes wey come from am.

## Pull request agreement

This project welcome contributions and suggestions. Most contributions require make yu agree to wanfala
Contributor License Agreement (CLA) wey declare say yu get the right to grant us, and yu really grant us,
the rights to use your contribution. For details, visit https://cla.opensource.microsoft.com.

When yu submit pull request, CLA bot go automatically check whether yu need to provide
a CLA and decorate the PR appropriately (e.g., status check, comment). Just follow the instructions
wey the bot provide. Na once yu go need do am for all repos wey dey use our CLA.

## Set up development environment

To set up development environment for this project, we recommend make yu use Poetry to manage dependencies. We use `pyproject.toml` to manage project dependencies, so make yu use Poetry to install dependencies.

### Create virtual environment

#### Use pip

```bash
python -m venv .venv
```

#### Use Poetry

Poetry dey create and manage the project virtual environment when e install dependencies:

```bash
poetry install
```

### Activate virtual environment

#### For both pip and Poetry

- Windows:

    ```bash
    .venv\Scripts\activate.bat
    ```

- Mac/Linux:

    ```bash
    source .venv/bin/activate
    ```

#### Use Poetry

```bash
poetry shell
```

### Install the Package and required Packages

#### Use Poetry (from pyproject.toml)

```bash
poetry install
```

### Manual testing

Before yu submit PR, e important make yu test the translation functionality with real documentation:

1. Create test directory for the root directory:
    ```bash
    mkdir test_docs
    ```

2. Copy some markdown documentation and images wey yu wan translate go inside the test directory. For example:
    ```bash
    cp /path/to/your/docs/*.md test_docs/
    cp /path/to/your/images/*.png test_docs/
    ```

3. Install the package locally:
    ```bash
    pip install -e .
    ```

4. Run Co-op Translator on your test documents:
    ```bash
    python -m co_op_translator --language-codes ko --root-dir test_docs
    ```

5. Check the translated files inside `test_docs/translations` and `test_docs/translated_images` to verify:
   - The translation quality
   - The metadata comments dey correct
   - The original markdown structure dey preserved
   - Links and images dey work properly

This manual testing dey help make sure say your changes work well for real-world situations.

### Environment variables

1. Create an `.env` file for the root directory by copying the provided `.env.template` file.
1. Fill the environment variables as the instructions show.

> [!TIP]
>
> ### Other development environment options
>
> Apart from running the project locally, yu fit use GitHub Codespaces or VS Code Dev Containers as another way to set up development environment.
>
> #### GitHub Codespaces
>
> Yu fit run these samples virtually with GitHub Codespaces; yu no need any extra settings or setup.
>
> The button go open VS Code instance wey dey work for web inside your browser:
>
> 1. Open the template (this fit take several minutes):
>
>     [![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/azure/co-op-translator)
>
> #### Run Locally with VS Code Dev Containers
>
> ⚠️ This option go work only if your Docker Desktop get at least 16 GB of RAM. If e get less than 16 GB of RAM, yu fit try the [GitHub Codespaces option](#github-codespaces) or [set it up locally](#development-environment-setup).
>
> Another similar option na VS Code Dev Containers, wey go open the project for your local VS Code with the [Dev Containers extension](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers):
>
> 1. Start Docker Desktop (install am if yu never install am before)
> 2. Open the project:
>
>    [![Open in Dev Containers](https://img.shields.io/static/v1?style=for-the-badge&label=Dev%20Containers&message=Open&color=blue&logo=visualstudiocode)](https://vscode.dev/redirect?url=vscode://ms-vscode-remote.remote-containers/cloneInVolume?url=https://github.com/azure/co-op-translator)


### Code Style

We dey use [Black](https://github.com/psf/black) as our Python code formatter to keep code style consistent across the project. Black na strict code formatter wey dey automatically reformat Python code to follow Black code style.

For package re-export modules like `__init__.py`, make yu prefer explicit imports and explicit `__all__` list instead of wildcard imports.

#### Configuration

Our Black configuration dey inside `pyproject.toml`:

```toml
[tool.black]
line-length = 88
target-version = ['py311']
include = '\.pyi?$'
```

#### Install Black

Yu fit install Black with either Poetry (na the one we recommend) or pip:

##### Use Poetry

Black go install automatically when yu set up the development environment:
```bash
poetry install
```

##### Use pip

If yu dey use pip, yu fit install Black directly:
```bash
pip install black
```

#### Use Black

##### With Poetry

1. Format all Python files for the project:
    ```bash
    poetry run black .
    ```

2. Format one specific file or directory:
    ```bash
    poetry run black path/to/file_or_directory
    ```

##### With pip

1. Format all Python files for the project:
    ```bash
    black .
    ```

2. Format one specific file or directory:
    ```bash
    black path/to/file_or_directory
    ```

> [!TIP]
> We recommend make yu set up your editor to automatically format code with Black when yu save am. Most modern editors support this through extensions or plugins.

## Run Co-op Translator

To run Co-op Translator with Poetry for your environment, follow these steps:

1. Go to the directory wey yu wan do translation tests, or create temporary folder for testing.

2. Run this command. Replace `-l ko` with the language code wey yu wan translate go. The `-d` flag show say na debug mode.

    ```bash
    poetry run co-op-translator translate -l ko -d
    ```

> [!NOTE]
> Make sure say your Poetry environment dey active (poetry shell) before yu run the command.

## Contribute new language

We welcome contributions wey add support for new languages. Before yu open PR, complete the steps below to make review go smoothly.

1. Add the language to the font mapping
   - Edit `src/co_op_translator/fonts/font_language_mappings.yml`
   - Add one entry wey get:
     - `code`: ISO-like language code (e.g., `vi`)
     - `name`: Display name wey people fit understand
     - `font`: Font wey dey included inside `src/co_op_translator/fonts/` wey support the script
     - `rtl`: `true` if na right-to-left, otherwise `false`

2. Include the font files wey dem require (if e necessary)
   - If dem need new font, check say the license allow open source distribution
   - Add the font file to `src/co_op_translator/fonts/`

3. Check am locally
   - Run translations for small sample (Markdown, images, and notebooks as e fit apply)
   - Check say output render correctly, including fonts and any RTL layout if e apply

4. Update documentation
   - Make sure say the language dey inside `docs/supported-languages.md`
   - No need change `docs/readme-languages-template.md` ; dem generate am from the supported list

5. Open PR
   - Describe the language wey yu add and any font/licensing considerations
   - Attach screenshots of rendered outputs if possible

Example YAML entry:

```yaml
new_lang(code):
  name: "New Language"
  font: "NotoSans-Medium.ttf"
  rtl: false
```

### Test the new language

Yu fit test the new language by running this command:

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

## Maintainers

### Commit message and Merge strategy

To make sure say commit history for our project dey consistent and clear, we dey follow specific commit message format **for the final commit message** when yu use the **Squash and Merge** strategy.

When dem merge pull request (PR) , dem go squash the individual commits into one commit. The final commit message suppose follow the format below so the history go clean and consistent.

#### Commit message format (for squash and merge)

We dey use this format for commit messages:

```bash
<type>: <description> (#<PR number>)
```

- **type**: E show the category of the commit. We dey use these types:
  - `Docs`: For documentation updates.
  - `Build`: For changes wey relate to build system or dependencies, including updates to configuration files, CI workflows, or the Dockerfile.
  - `Core`: For changes to the main functionality or features of the project, especially ones wey involve files inside the `src/co_op_translator/core` directory.

- **description**: Short summary of the change.
- **PR number**: The number of the pull request wey the commit relate to.

**Examples**:

- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

> [!NOTE]
> For now, the **`Docs`**, **`Core`**, and **`Build`** prefixes dey add automatically to PR titles according to the labels wey dem apply to modified source code. If dem apply the correct label, most times yu no need update the PR title by hand. Yu just need check say everything dey correct and dem generate the prefix properly.

#### Merge strategy

We dey use **Squash and Merge** as the default strategy for pull requests. This strategy make commit messages follow our format, even if individual commits no follow am.

**Reasons**:

- Clean, straight project history.
- Commit messages dey consistent.
- Less noise from small commits (e.g., "fix typo").

When yu merge, make sure say the final commit message follow the commit message format we describe above.

**Example of Squash and Merge**
If PR get these commits:

- `fix typo`
- `update README`
- `adjust formatting`

Dem suppose squash dem into:
`Docs: Improve documentation clarity and formatting (#65)`

### Release process

This section explain the simplest way wey maintainers fit publish new release of Co-op Translator.

#### 1. Increase the version inside `pyproject.toml`

1. Decide the next version number (we dey follow semantic versioning: `MAJOR.MINOR.PATCH`).
2. Edit `pyproject.toml` and update the `version` field under `[tool.poetry]`.
3. Open separate pull request wey only change the version (and any lock/metadata files wey dem update automatically, if dem dey).
4. After review, use **Squash and Merge** and make sure say the final commit message follow the format we describe above.

#### 2. Create GitHub Release

Before the first trusted publish from this repository, set up PyPI Trusted Publishing for the project so the GitHub Actions workflow fit exchange GitHub OIDC identity for PyPI upload. This go replace repository-scoped API tokens inside the publish workflow.

1. Go to the GitHub repository page and open **Releases** → **Draft new release**.
2. Create new tag (for example, `v0.13.0`) from the `main` branch.
3. Set the release title to the same version (for example, `v0.13.0`).
4. Click **Generate release notes** to fill the changelog automatically.
5. If yu like, edit the text (for example, to highlight new languages wey dem support or important changes).
6. Publish the release.
7. Confirm say the PyPI publish workflow succeed and the new package show for the project page.