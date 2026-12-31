# Contribuiți la Co-op Translator

## Prima contribuție: nu este nevoie să scrieți cod

Cunoașteți o limbă și ați observat o problemă de traducere? Puteți ajuta fără să instalați Python, să configurați un API sau să scrieți un prompt.

Deschideți un [raport de feedback privind traducerea](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml) și menționați:

1. Ce limbă revizuiți?
2. Unde ați găsit problema? Includeți un link către document și secțiunea relevantă.
3. Ce spun textul original și traducerea actuală?
4. Ce ați schimba și de ce? Dacă nu sunteți sigur, descrieți ce vi se pare neclar.

Puteți și să revizuiți sugestia altcuiva: explicați dacă păstrează sensul, oferiți context și menționați diferențele regionale sau terminologice. Pentru început, este suficient un exemplu simplu. Folosiți fragmente publice și nu includeți date de autentificare sau documente private.

Pentru o corectare a formulării specifice unui curs, folosiți procesul de contribuție al cursului respectiv. Pentru comportamente recurente ale traducerii, probleme de structură sau reguli lingvistice reutilizabile, raportați-le aici și includeți linkul către orice problemă asociată cursului, în loc să copiați întreaga discuție. Dacă nu sunteți sigur, spuneți acest lucru; administratorii vă pot ajuta să stabiliți aria de aplicare.

Consultați [Contribuirea cu îmbunătățiri lingvistice](docs/language-contributions.md) pentru un raport al comunității japoneze și un exemplu de regulă lingvistică existentă. Raportarea și revizuirea exemplelor sunt contribuții valoroase, chiar dacă nu trimiteți o modificare de cod. Administratorii ar trebui să le mulțumească celor care au raportat și celor care au revizuit, atunci când descriu remedierile rezultate.

## Acordul pentru cererile de integrare

Acest proiect primește cu plăcere contribuții și sugestii. Pentru majoritatea contribuțiilor, trebuie să acceptați un
Acord de licență pentru contribuitori (CLA) prin care declarați că aveți dreptul să ne acordați și că ne acordați efectiv
drepturile de a vă folosi contribuția. Pentru detalii, accesați https://cla.opensource.microsoft.com.

Când trimiteți o cerere de integrare, un bot CLA va stabili automat dacă trebuie să furnizați
un CLA și va marca cererea de integrare în mod corespunzător (de exemplu, verificare de stare, comentariu). Urmați pur și simplu instrucțiunile
furnizate de bot. Va trebui să faceți acest lucru o singură dată pentru toate depozitele noastre care folosesc CLA.

## Configurarea mediului de dezvoltare

Pentru a configura mediul de dezvoltare al acestui proiect, recomandăm folosirea Poetry pentru gestionarea dependențelor. Folosim `pyproject.toml` pentru a gestiona dependențele proiectului și, prin urmare, pentru a le instala, ar trebui să folosiți Poetry.

### Crearea unui mediu virtual

#### Folosind pip

```bash
python -m venv .venv
```

#### Folosind Poetry

Poetry creează și gestionează mediul virtual al proiectului la instalarea dependențelor:

```bash
poetry install
```

### Activarea mediului virtual

#### Atât pentru pip, cât și pentru Poetry

- Windows:

    ```bash
    .venv\Scripts\activate.bat
    ```

- Mac/Linux:

    ```bash
    source .venv/bin/activate
    ```

#### Folosind Poetry

```bash
poetry shell
```

### Instalarea pachetului și a pachetelor necesare

#### Folosind Poetry (din pyproject.toml)

```bash
poetry install
```

### Testare manuală

Înainte de a trimite o cerere de integrare, este important să testați funcționalitatea de traducere cu documentație reală:

1. Creați un director de testare în directorul rădăcină:
    ```bash
    mkdir test_docs
    ```

2. Copiați în directorul de testare câteva documente Markdown și imagini pe care doriți să le traduceți. De exemplu:
    ```bash
    cp /path/to/your/docs/*.md test_docs/
    cp /path/to/your/images/*.png test_docs/
    ```

3. Instalați pachetul local:
    ```bash
    pip install -e .
    ```

4. Rulați Co-op Translator pentru documentele de testare:
    ```bash
    python -m co_op_translator --language-codes ko --root-dir test_docs
    ```

5. Verificați fișierele traduse în `test_docs/translations` și `test_docs/translated_images` pentru a verifica:
   - Calitatea traducerii
   - Comentariile cu metadate sunt corecte
   - Structura Markdown originală este păstrată
   - Linkurile și imaginile funcționează corect

Această testare manuală ajută la verificarea funcționării modificărilor în situații reale.

### Variabile de mediu

1. Creați un fișier `.env` în directorul rădăcină copiind fișierul furnizat `.env.template` .
1. Completați variabilele de mediu conform instrucțiunilor.

> [!TIP]
>
> ### Opțiuni suplimentare pentru mediul de dezvoltare
>
> Pe lângă rularea proiectului local, puteți folosi și GitHub Codespaces sau VS Code Dev Containers ca mediu alternativ de dezvoltare.
>
> #### GitHub Codespaces
>
> Puteți rula virtual aceste exemple folosind GitHub Codespaces, fără a fi necesare setări sau configurări suplimentare.
>
> Butonul va deschide în browser o instanță VS Code bazată pe web:
>
> 1. Deschideți șablonul (acest lucru poate dura câteva minute):
>
>     [![Deschideți în GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/azure/co-op-translator)
>
> #### Rularea locală folosind VS Code Dev Containers
>
> ⚠️ Această opțiune funcționează numai dacă alocați cel puțin 16 GB de RAM pentru Docker Desktop. Dacă aveți mai puțin de 16 GB de RAM, puteți încerca opțiunea [GitHub Codespaces](#github-codespaces) sau [să o configurați local](#development-environment-setup).
>
> O opțiune similară este VS Code Dev Containers, care va deschide proiectul în VS Code local folosind extensia [Dev Containers](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers):
>
> 1. Porniți Docker Desktop (instalați-l dacă nu este deja instalat)
> 2. Deschideți proiectul:
>
>    [![Deschideți în Dev Containers](https://img.shields.io/static/v1?style=for-the-badge&label=Dev%20Containers&message=Open&color=blue&logo=visualstudiocode)](https://vscode.dev/redirect?url=vscode://ms-vscode-remote.remote-containers/cloneInVolume?url=https://github.com/azure/co-op-translator)


### Stilul codului

Folosim [Black](https://github.com/psf/black) ca instrument de formatare a codului Python, pentru a menține un stil consecvent în întregul proiect. Black este un instrument de formatare fără compromisuri, care reformatează automat codul Python pentru a respecta stilul de cod Black.

Pentru modulele de reexportare a pachetelor, cum ar fi `__init__.py`, preferați importurile explicite și o listă `__all__` explicită în locul importurilor wildcard.

#### Configurare

Configurația Black este specificată în `pyproject.toml`:

```toml
[tool.black]
line-length = 88
target-version = ['py311']
include = '\.pyi?$'
```

#### Instalarea Black

Puteți instala Black folosind Poetry (recomandat) sau pip:

##### Folosind Poetry

Black se instalează automat la configurarea mediului de dezvoltare:
```bash
poetry install
```

##### Folosind pip

Dacă folosiți pip, puteți instala Black direct:
```bash
pip install black
```

#### Folosirea Black

##### Cu Poetry

1. Formatați toate fișierele Python din proiect:
    ```bash
    poetry run black .
    ```

2. Formatați un anumit fișier sau director:
    ```bash
    poetry run black path/to/file_or_directory
    ```

##### Cu pip

1. Formatați toate fișierele Python din proiect:
    ```bash
    black .
    ```

2. Formatați un anumit fișier sau director:
    ```bash
    black path/to/file_or_directory
    ```

> [!TIP]
> Vă recomandăm să configurați editorul pentru a formata automat codul cu Black la salvare. Majoritatea editorilor moderni permit acest lucru prin extensii sau pluginuri.

## Rularea Co-op Translator

Pentru a rula Co-op Translator folosind Poetry în mediul dvs., urmați acești pași:

1. Accesați directorul în care doriți să efectuați teste de traducere sau creați un dosar temporar pentru testare.

2. Executați următoarea comandă. Înlocuiți `-l ko` cu codul limbii în care doriți să traduceți. Indicatorul `-d` activează modul de depanare.

    ```bash
    poetry run co-op-translator translate -l ko -d
    ```

> [!NOTE]
> Asigurați-vă că mediul Poetry este activat (poetry shell) înainte de a rula comanda.

## Contribuiți cu o limbă nouă

Încurajăm contribuțiile care adaugă suport pentru limbi noi. Înainte de a deschide o cerere de integrare, parcurgeți pașii de mai jos pentru a facilita procesul de revizuire.

1. Adăugați limba în maparea fonturilor
   - Editați `src/co_op_translator/fonts/font_language_mappings.yml`
   - Adăugați o intrare cu:
     - `code`: cod de limbă de tip ISO (de exemplu, `vi`)
     - `name`: denumire ușor de înțeles pentru afișare
     - `font`: un font inclus în `src/co_op_translator/fonts/` care acceptă sistemul de scriere respectiv
     - `rtl`: `true` dacă textul se scrie de la dreapta la stânga, în caz contrar `false`

2. Includeți fișierele de font necesare (dacă este cazul)
   - Dacă este necesar un font nou, verificați compatibilitatea licenței cu distribuirea open source
   - Adăugați fișierul fontului în `src/co_op_translator/fonts/`

3. Verificare locală
   - Rulați traduceri pentru un eșantion mic (Markdown, imagini și notebookuri, după caz)
   - Verificați dacă rezultatul se afișează corect, inclusiv fonturile și aspectul de la dreapta la stânga, dacă este cazul

4. Actualizați documentația
   - Asigurați-vă că limba apare în `docs/supported-languages.md`
   - Nu sunt necesare modificări în `docs/readme-languages-template.md` ; acesta este generat din lista limbilor acceptate

5. Deschideți o cerere de integrare
   - Descrieți limba adăugată și eventualele aspecte legate de licențierea/fontului
   - Dacă este posibil, atașați capturi de ecran ale rezultatelor randate

Exemplu de intrare YAML:

```yaml
new_lang(code):
  name: "New Language"
  font: "NotoSans-Medium.ttf"
  rtl: false
```

### Testați limba nouă

Puteți testa limba nouă rulând următoarea comandă:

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

## Administratori

### Mesajul de commit și strategia de îmbinare

Pentru a asigura consecvența și claritatea istoricului de commit al proiectului, folosim un format specific pentru mesajele de commit **pentru mesajul final de commit** când folosiți strategia **Squash and Merge** .

Când o cerere de integrare ((PR)) este îmbinată, commiturile individuale sunt comasate într-un singur commit. Mesajul final de commit trebuie să respecte formatul de mai jos, pentru a menține un istoric curat și consecvent.

#### Formatul mesajului de commit (pentru squash și merge)

Folosim următorul format pentru mesajele de commit:

```bash
<type>: <description> (#<PR number>)
```

- **tip**: Specifică categoria commitului. Folosim următoarele tipuri:
  - `Docs`: pentru actualizări ale documentației.
  - `Build`: pentru modificări legate de sistemul de compilare sau de dependențe, inclusiv actualizări ale fișierelor de configurare, fluxurilor de lucru CI sau Dockerfile.
  - `Core`: pentru modificări ale funcționalității de bază sau ale caracteristicilor proiectului, în special cele care implică fișiere din directorul `src/co_op_translator/core` .

- **descriere**: Un rezumat concis al modificării.
- **numărul PR-ului**: Numărul cererii de integrare asociate commitului.

**Exemple**:

- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

> [!NOTE]
> În prezent, prefixele **`Docs`**, **`Core`**, și **`Build`** sunt adăugate automat la titlurile cererilor de integrare pe baza etichetelor aplicate codului sursă modificat. Dacă este aplicată eticheta corectă, de obicei nu trebuie să actualizați manual titlul cererii de integrare. Trebuie doar să verificați dacă totul este corect și dacă prefixul a fost generat corespunzător.

#### Strategia de îmbinare

Folosim **Squash and Merge** ca strategie implicită pentru cererile de integrare. Această strategie asigură respectarea formatului mesajelor de commit, chiar dacă commiturile individuale nu îl respectă.

**Motive**:

- Un istoric de proiect curat și liniar.
- Consecvența mesajelor de commit.
- Mai puțin zgomot cauzat de commiturile minore (de exemplu, „corectare greșeală de tastare”).

La îmbinare, asigurați-vă că mesajul final de commit respectă formatul descris mai sus.

**Exemplu de Squash and Merge**
Dacă o cerere de integrare conține următoarele commituri:

- `fix typo`
- `update README`
- `adjust formatting`

Acestea ar trebui comasate în:
`Docs: Improve documentation clarity and formatting (#65)`

### Procesul de lansare

Această secțiune descrie cea mai simplă metodă prin care administratorii pot publica o versiune nouă de Co-op Translator.

#### 1. Actualizați versiunea în `pyproject.toml`

1. Stabiliți numărul următoarei versiuni (folosim versionarea semantică: `MAJOR.MINOR.PATCH`).
2. Editați `pyproject.toml` și actualizați câmpul `version` din secțiunea `[tool.poetry]`.
3. Deschideți o cerere de integrare dedicată, care să modifice doar versiunea (și eventualele fișiere de metadate pentru blocarea versiunilor actualizate automat/dacă există).
4. După revizuire, folosiți **Squash and Merge** și asigurați-vă că mesajul final de commit respectă formatul descris mai sus.

#### 2. Creați o versiune GitHub

Înainte de prima publicare de încredere din acest depozit, configurați PyPI Trusted Publishing pentru proiect, astfel încât fluxul de lucru GitHub Actions să poată folosi identitatea OIDC GitHub pentru încărcarea pe PyPI. Astfel, tokenurile API cu acces limitat la depozit nu mai sunt necesare în fluxul de lucru de publicare.

1. Accesați pagina depozitului GitHub și deschideți secțiunea **Releases** → **Creați o versiune nouă**.
2. Creați o etichetă nouă (de exemplu, `v0.13.0`) din ramura `main` .
3. Setați titlul versiunii la același număr de versiune (de exemplu, `v0.13.0`).
4. Faceți clic pe **Generate release notes** pentru a completa automat jurnalul modificărilor.
5. Opțional, editați textul (de exemplu, pentru a evidenția limbile nou acceptate sau modificările importante).
6. Publicați versiunea.
7. Confirmați că fluxul de lucru de publicare PyPI se încheie cu succes și că noul pachet apare pe pagina proiectului.