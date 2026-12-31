# Bijdragen aan Co-op Translator

## Je eerste bijdrage: geen programmeerwerk nodig

Ken je een taal en heb je een vertaalprobleem opgemerkt? Je kunt helpen zonder Python te installeren, een API te configureren of een prompt te schrijven.

Open een [rapport over vertaalfeedback](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml) en deel het volgende:

1. Welke taal beoordeel je?
2. Waar heb je het probleem gevonden? Voeg een link naar het document en de sectie toe.
3. Wat staat er in de oorspronkelijke tekst en de huidige vertaling?
4. Wat zou je veranderen en waarom? Beschrijf wat verwarrend is als je het niet zeker weet.

Je kunt ook de suggestie van iemand anders beoordelen: leg uit of de betekenis behouden blijft, geef context en vermeld regionale verschillen of verschillen in terminologie. Een klein voorbeeld is genoeg om te beginnen. Gebruik openbare fragmenten en voeg geen inloggegevens of privédocumenten toe.

Gebruik voor een correctie in de formulering die specifiek is voor een cursus het bijdrageproces van die cursus. Meld terugkerend vertaalgedrag, een kapotte structuur of een herbruikbare taalregel hier en link naar een eventueel gerelateerd cursusprobleem, in plaats van de hele discussie te kopiëren. Geef het aan als je het niet zeker weet; de beheerders kunnen helpen de reikwijdte te bepalen.

Bekijk [Bijdragen aan taalverbeteringen](docs/language-contributions.md) voor een Japans communityrapport en een bestaand voorbeeld van een taalregel. Voorbeelden melden en beoordelen zijn waardevolle bijdragen, ook als je geen codewijziging indient. Beheerders moeten melders en beoordelaars vermelden wanneer ze de daaruit voortvloeiende oplossingen beschrijven.

## Overeenkomst voor pull requests

Dit project verwelkomt bijdragen en suggesties. Voor de meeste bijdragen moet je akkoord gaan met een
Contributor License Agreement (CLA) waarin je verklaart dat je het recht hebt om ons
de rechten te verlenen om je bijdrage te gebruiken, en dat je dit ook daadwerkelijk doet. Ga voor meer informatie naar https://cla.opensource.microsoft.com.

Wanneer je een pull request indient, bepaalt een CLA-bot automatisch of je
een CLA moet aanleveren en voorziet de PR van de juiste markeringen (bijv. statuscontrole, opmerking). Volg gewoon de instructies
van de bot. Je hoeft dit maar één keer te doen voor alle repositories die onze CLA gebruiken.

## De ontwikkelomgeving instellen

Voor het instellen van de ontwikkelomgeving voor dit project raden we aan Poetry te gebruiken voor het beheer van afhankelijkheden. We gebruiken `pyproject.toml` om de afhankelijkheden van het project te beheren. Gebruik daarom Poetry om afhankelijkheden te installeren.

### Een virtuele omgeving maken

#### Pip gebruiken

```bash
python -m venv .venv
```

#### Poetry gebruiken

Poetry maakt en beheert de virtuele projectomgeving wanneer afhankelijkheden worden geïnstalleerd:

```bash
poetry install
```

### De virtuele omgeving activeren

#### Voor zowel pip als Poetry

- Windows:

    ```bash
    .venv\Scripts\activate.bat
    ```

- Mac/Linux:

    ```bash
    source .venv/bin/activate
    ```

#### Poetry gebruiken

```bash
poetry shell
```

### Het pakket en de vereiste pakketten installeren

#### Poetry gebruiken (uit pyproject.toml)

```bash
poetry install
```

### Handmatig testen

Voordat je een PR indient, is het belangrijk de vertaalfunctionaliteit te testen met echte documentatie:

1. Maak een testmap in de hoofdmap:
    ```bash
    mkdir test_docs
    ```

2. Kopieer Markdown-documentatie en afbeeldingen die je wilt vertalen naar de testmap. Bijvoorbeeld:
    ```bash
    cp /path/to/your/docs/*.md test_docs/
    cp /path/to/your/images/*.png test_docs/
    ```

3. Installeer het pakket lokaal:
    ```bash
    pip install -e .
    ```

4. Voer Co-op Translator uit op je testdocumenten:
    ```bash
    python -m co_op_translator --language-codes ko --root-dir test_docs
    ```

5. Controleer de vertaalde bestanden in `test_docs/translations` en `test_docs/translated_images` om het volgende te controleren:
   - De kwaliteit van de vertaling
   - De metagegevensopmerkingen kloppen
   - De oorspronkelijke Markdown-structuur is behouden
   - Links en afbeeldingen werken correct

Met dit handmatige testen kun je nagaan of je wijzigingen goed werken in praktijksituaties.

### Omgevingsvariabelen

1. Maak een `.env` bestand in de hoofdmap door het meegeleverde `.env.template` bestand te kopiëren.
1. Vul de omgevingsvariabelen in volgens de aanwijzingen.

> [!TIP]
>
> ### Aanvullende opties voor de ontwikkelomgeving
>
> Je kunt het project niet alleen lokaal uitvoeren, maar ook GitHub Codespaces of VS Code Dev Containers gebruiken als alternatieve ontwikkelomgeving.
>
> #### GitHub Codespaces
>
> Je kunt deze voorbeelden in een virtuele omgeving uitvoeren met GitHub Codespaces; er zijn geen extra instellingen of configuratie nodig.
>
> Met de knop wordt een VS Code-exemplaar in je browser geopend:
>
> 1. Open de template (dit kan enkele minuten duren):
>
>     [![Openen in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/azure/co-op-translator)
>
> #### Lokaal uitvoeren met VS Code Dev Containers
>
> ⚠️ Deze optie werkt alleen als er minstens 16 GB RAM aan Docker Desktop is toegewezen. Als je minder dan 16 GB RAM hebt, kun je de optie [GitHub Codespaces](#github-codespaces) of [lokaal instellen](#development-environment-setup).
>
> Een vergelijkbare optie is VS Code Dev Containers, waarmee het project in je lokale VS Code wordt geopend met de [Dev Containers-extensie](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers):
>
> 1. Start Docker Desktop (installeer het als dit nog niet is gebeurd)
> 2. Open het project:
>
>    [![Openen in Dev Containers](https://img.shields.io/static/v1?style=for-the-badge&label=Dev%20Containers&message=Open&color=blue&logo=visualstudiocode)](https://vscode.dev/redirect?url=vscode://ms-vscode-remote.remote-containers/cloneInVolume?url=https://github.com/azure/co-op-translator)


### Codeerstijl

We gebruiken [Black](https://github.com/psf/black) als formatter voor onze Python-code om een consistente codestijl in het hele project te behouden. Black is een compromisloze codeformatter die Python-code automatisch opnieuw opmaakt volgens de Black-codestijl.

Voor modules die pakketten opnieuw exporteren, zoals `__init__.py`, gebruik je bij voorkeur expliciete imports en een expliciete `__all__` lijst in plaats van jokertekenimports.

#### Configuratie

De Black-configuratie is vastgelegd in onze `pyproject.toml`:

```toml
[tool.black]
line-length = 88
target-version = ['py311']
include = '\.pyi?$'
```

#### Black installeren

Je kunt Black installeren met Poetry (aanbevolen) of pip:

##### Met Poetry

Black wordt automatisch geïnstalleerd wanneer je de ontwikkelomgeving instelt:
```bash
poetry install
```

##### Met pip

Als je pip gebruikt, kun je Black rechtstreeks installeren:
```bash
pip install black
```

#### Black gebruiken

##### Met Poetry

1. Formatteer alle Python-bestanden in het project:
    ```bash
    poetry run black .
    ```

2. Formatteer een specifiek bestand of een specifieke map:
    ```bash
    poetry run black path/to/file_or_directory
    ```

##### Met pip

1. Formatteer alle Python-bestanden in het project:
    ```bash
    black .
    ```

2. Formatteer een specifiek bestand of een specifieke map:
    ```bash
    black path/to/file_or_directory
    ```

> [!TIP]
> We raden aan je editor zo in te stellen dat code bij het opslaan automatisch met Black wordt opgemaakt. De meeste moderne editors ondersteunen dit met extensies of plug-ins.

## Co-op Translator uitvoeren

Volg deze stappen om Co-op Translator met Poetry in je omgeving uit te voeren:

1. Ga naar de map waarin je vertaaltests wilt uitvoeren of maak een tijdelijke map voor testdoeleinden.

2. Voer de volgende opdracht uit. Vervang `-l ko` door de taalcode waarin je wilt vertalen. De `-d` vlag geeft de foutopsporingsmodus aan.

    ```bash
    poetry run co-op-translator translate -l ko -d
    ```

> [!NOTE]
> Zorg dat je Poetry-omgeving is geactiveerd (poetry shell) voordat je de opdracht uitvoert.

## Een nieuwe taal toevoegen

We verwelkomen bijdragen waarmee ondersteuning voor nieuwe talen wordt toegevoegd. Voltooi de onderstaande stappen voordat je een PR opent, zodat de beoordeling soepel verloopt.

1. Voeg de taal toe aan de lettertypetoewijzing
   - Bewerk `src/co_op_translator/fonts/font_language_mappings.yml`
   - Voeg een item toe met:
     - `code`: ISO-achtige taalcode (bijv., `vi`)
     - `name`: Gebruiksvriendelijke weergavenaam
     - `font`: Een lettertype dat wordt meegeleverd in `src/co_op_translator/fonts/` en het schriftsysteem ondersteunt
     - `rtl`: `true` als de tekst van rechts naar links loopt, anders `false`

2. Voeg de vereiste lettertypebestanden toe (indien nodig)
   - Controleer bij een nieuw vereist lettertype of de licentie compatibel is met open source-distributie
   - Voeg het lettertypebestand toe aan `src/co_op_translator/fonts/`

3. Lokaal controleren
   - Voer vertalingen uit voor een klein voorbeeld (Markdown, afbeeldingen en notebooks, waar van toepassing)
   - Controleer of de uitvoer correct wordt weergegeven, inclusief lettertypen en eventuele RTL-indeling

4. Werk de documentatie bij
   - Zorg dat de taal voorkomt in `docs/supported-languages.md`
   - Wijzigingen aan `docs/readme-languages-template.md` zijn niet nodig; dit bestand wordt gegenereerd op basis van de lijst met ondersteunde talen

5. Open een PR
   - Beschrijf de toegevoegde taal en eventuele overwegingen rond/licenties voor lettertypen
   - Voeg indien mogelijk schermafbeeldingen van de weergegeven uitvoer toe

Voorbeeld van een YAML-item:

```yaml
new_lang(code):
  name: "New Language"
  font: "NotoSans-Medium.ttf"
  rtl: false
```

### Test de nieuwe taal

Je kunt de nieuwe taal testen door de volgende opdracht uit te voeren:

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

## Beheerders

### Commitbericht en samenvoegstrategie

Voor een consistente en duidelijke commitgeschiedenis van ons project gebruiken we een vaste indeling voor commitberichten **voor het uiteindelijke commitbericht** bij gebruik van de strategie **Squash and Merge** .

Wanneer een pull request (PR) wordt samengevoegd, worden de afzonderlijke commits samengevoegd tot één commit. Het uiteindelijke commitbericht moet de onderstaande indeling volgen voor een nette en consistente geschiedenis.

#### Indeling van het commitbericht (voor squash and merge)

We gebruiken de volgende indeling voor commitberichten:

```bash
<type>: <description> (#<PR number>)
```

- **type**: Geeft de categorie van de commit aan. We gebruiken de volgende typen:
  - `Docs`: Voor documentatie-updates.
  - `Build`: Voor wijzigingen aan het buildsystem of afhankelijkheden, waaronder updates van configuratiebestanden, CI-workflows of het Dockerfile.
  - `Core`: Voor wijzigingen aan de kernfunctionaliteit of functies van het project, met name wijzigingen aan bestanden in de `src/co_op_translator/core` map.

- **beschrijving**: Een beknopte samenvatting van de wijziging.
- **PR-nummer**: Het nummer van de pull request die bij de commit hoort.

**Voorbeelden**:

- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

> [!NOTE]
> Momenteel worden de voorvoegsels **`Docs`**, **`Core`**, en **`Build`** automatisch aan PR-titels toegevoegd op basis van de labels die zijn toegepast op de gewijzigde broncode. Zolang het juiste label is toegepast, hoef je de PR-titel doorgaans niet handmatig bij te werken. Je hoeft alleen te controleren of alles klopt en of het voorvoegsel correct is gegenereerd.

#### Samenvoegstrategie

We gebruiken **Squash and Merge** als standaardstrategie voor pull requests. Zo volgen commitberichten onze indeling, ook als afzonderlijke commits dat niet doen.

**Redenen**:

- Een nette, lineaire projectgeschiedenis.
- Consistente commitberichten.
- Minder ruis door kleine commits (bijv. "typfout corrigeren").

Zorg er bij het samenvoegen voor dat het uiteindelijke commitbericht de hierboven beschreven indeling volgt.

**Voorbeeld van Squash and Merge**
Als een PR de volgende commits bevat:

- `fix typo`
- `update README`
- `adjust formatting`

moeten deze worden samengevoegd tot:
`Docs: Improve documentation clarity and formatting (#65)`

### Releaseproces

In dit gedeelte wordt de eenvoudigste manier beschreven waarop beheerders een nieuwe release van Co-op Translator kunnen publiceren.

#### 1. Verhoog het versienummer in `pyproject.toml`

1. Bepaal het volgende versienummer (we volgen semantische versiebeheerregels: `MAJOR.MINOR.PATCH`).
2. Bewerk `pyproject.toml` en werk het veld `version` bij onder `[tool.poetry]`.
3. Open een aparte pull request die alleen het versienummer wijzigt (en eventuele automatisch bijgewerkte lock-/metagegevensbestanden, indien aanwezig).
4. Gebruik na de beoordeling **Squash and Merge** en zorg ervoor dat het uiteindelijke commitbericht de hierboven beschreven indeling volgt.

#### 2. Maak een GitHub-release

Stel PyPI Trusted Publishing voor het project in voordat je voor het eerst een vertrouwde publicatie vanuit deze repository uitvoert. Zo kan de GitHub Actions-workflow de GitHub OIDC-identiteit gebruiken om naar PyPI te uploaden. Dit vervangt API-tokens die aan de repository zijn gekoppeld in de publicatieworkflow.

1. Ga naar de GitHub-repositorypagina en open **Releases** → **Een nieuwe release opstellen**.
2. Maak een nieuwe tag aan (bijvoorbeeld `v0.13.0`) vanuit de branch `main` .
3. Stel de releasetitel in op hetzelfde versienummer (bijvoorbeeld `v0.13.0`).
4. Klik op **Releaseopmerkingen genereren** om het wijzigingslogboek automatisch in te vullen.
5. Bewerk de tekst eventueel (bijvoorbeeld om nieuw ondersteunde talen of belangrijke wijzigingen uit te lichten).
6. Publiceer de release.
7. Controleer of de PyPI-publicatieworkflow slaagt en of het nieuwe pakket op de projectpagina verschijnt.