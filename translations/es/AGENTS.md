# AGENTS.md

## Descripción general del proyecto

Co‑op Translator es una herramienta de línea de comandos de Python y un flujo de trabajo de GitHub Actions que traduce archivos Markdown, cuadernos de Jupyter y texto de imágenes a varios idiomas. Organiza los resultados en carpetas específicas para cada idioma y mantiene las traducciones sincronizadas con el contenido de origen. El proyecto está estructurado como una biblioteca gestionada con Poetry y cuenta con puntos de entrada de CLI.

### Descripción general de la arquitectura

- Puntos de entrada de la CLI (`translate`, `migrate-links`, `evaluate`) invocar una CLI unificada que distribuye el trabajo entre los flujos de traducción, migración de enlaces y evaluación.
- El cargador de configuración lee `.env` y detecta automáticamente el proveedor de LLM (Azure OpenAI u OpenAI) y, si se solicita, el proveedor de traducción de imágenes configurado.
- El núcleo de traducción procesa Markdown y cuadernos; la canalización de visión extrae texto de las imágenes cuando se usa `-img` .
- Los resultados se organizan en `translations/<lang>/` para texto y `translated_images/` para imágenes, conservando la estructura original.

### Tecnologías y frameworks principales

- Python 3.11–3.14, Poetry para el empaquetado
- CLI: `click`
- LLM/SDK de IA: Azure OpenAI, OpenAI, Semantic Kernel, Microsoft Agent Framework
- Visión: Azure AI Vision, Document Intelligence Read o Azure OpenAI
- HTTP y datos: `httpx`, `pydantic`
- Imágenes: `pillow`, `opencv-python`, `matplotlib`
- Herramientas: `pytest`, `black`, `ruff`

## Comandos de configuración

### Requisitos previos

- Python 3.11–3.14
- Suscripción de Azure (opcional, para los servicios de IA de Azure)
- Acceso a Internet para LLM/API de visión (por ejemplo, Azure OpenAI/OpenAI, Azure AI Vision)

### Opción A: Poetry (recomendado)

```bash
# From repository root
pip install poetry
poetry install

# Run any command via Poetry
poetry run translate --help
```

### Opción B: pip/venv

```bash
# Create & activate virtual environment
python -m venv .venv
# Windows
.venv\\Scripts\\activate
# Linux/macOS
# source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# (Optional) Editable install for local development
pip install -e .
```

## Uso para usuarios finales

### Docker (imagen publicada)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

Notas:
- El punto de entrada predeterminado es `translate`. Anúlelo con `--entrypoint migrate-links` para la migración de enlaces.
- Asegúrese de que la visibilidad del paquete de GHCR sea Pública para permitir descargas anónimas.

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### Configuración del entorno

Cree un archivo `.env` en la raíz del repositorio y proporcione las credenciales/y los puntos de conexión del modelo de lenguaje elegido y, (opcionalmente,) del servicio de visión. Para obtener instrucciones de configuración específicas de cada proveedor, consulte `docs/azure-ai-setup.md`.

### Variables de entorno obligatorias

Debe configurarse al menos un proveedor de LLM. Para traducir imágenes, configure un proveedor de visión.

- Azure OpenAI (traducción de texto):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (alternativa para la traducción de texto):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (opcional)
  - `OPENAI_CHAT_MODEL_ID` (obligatorio al usar el proveedor de OpenAI)
  - `OPENAI_BASE_URL` (opcional; el valor predeterminado es `https://api.openai.com/v1`)

- Elija un proveedor de traducción de imágenes al usar `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (predeterminado) usa GPT-6.1 Terra en Azure OpenAI tanto para el reconocimiento como para la traducción. Requiere entrada de imagen, modo JSON y un nivel bajo de razonamiento. Omita las credenciales de OCR independientes en este modo.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` selecciona Document Intelligence Read (`2024-11-30`). Solo el uso explícito de `azure_computer_vision` usa Image Analysis, obsoleto.
  - `AZURE_AI_SERVICE_API_KEY` (preferido) o heredado `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

Ejemplo `.env` fragmento:

```bash
# Custom Terra deployment for image translation
AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME="<your-terra-deployment>"

# Azure OpenAI (primary option)
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<your-azure-openai>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"

# OpenAI (alternative option)
OPENAI_API_KEY="..."
OPENAI_ORG_ID="..."            # optional
OPENAI_CHAT_MODEL_ID="gpt-4o"   # required when using OpenAI
OPENAI_BASE_URL="https://api.openai.com/v1" # optional
```

Notas:

- La herramienta detecta automáticamente el proveedor de LLM disponible; configure Azure OpenAI u OpenAI.
- El OCR independiente requiere tanto `AZURE_AI_SERVICE_API_KEY` como `AZURE_AI_SERVICE_ENDPOINT`.
- La CLI mostrará un error claro si faltan variables obligatorias.

## Flujo de trabajo de desarrollo

- El código fuente se encuentra en `src/co_op_translator`; las pruebas, en `tests/`.
- CLIs principales (instaladas mediante puntos de entrada):

```bash
# Translate content to one or more languages (space‑separated codes)
translate -l "fr es de"

# Restrict by content type
translate -l "ja" -md            # only Markdown
translate -l "ko" -nb            # only notebooks
translate -l "zh" -md -img       # Markdown + images

# Update links in previously translated notebooks/Markdown
migrate-links -l "all" -y
```

Consulte documentación de uso adicional en `docs/`.

## Instrucciones para las pruebas

Ejecute las pruebas desde la raíz del repositorio. Algunas pueden requerir credenciales de API; omítalas cuando sea necesario.

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

Cobertura opcional (requiere `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## Pautas de estilo del código

- Formateador: Black (configurado en `pyproject.toml`, longitud de línea: 88)
- Linter: Ruff (configurado en `pyproject.toml`, longitud de línea: 120)
- Comprobación de tipos: mypy (hay configuración; actívela si está instalado)

Comandos:

```bash
# Via Poetry
poetry run black .
poetry run ruff check .
poetry run ruff check . --fix   # safe auto‑fixes

# Or with global tools
black .
ruff check .
```

Organice el código fuente de Python en `src/`y las pruebas en `tests/`; prefiera las importaciones explícitas dentro del espacio de nombres del paquete (`co_op_translator.*`).

## Compilación y despliegue

Los artefactos de compilación se publican en `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

Se admite la automatización mediante GitHub Actions; consulte:

- `docs/github-actions.md`

### Imagen de contenedor (GHCR)

- Imagen oficial: `ghcr.io/azure/co-op-translator:<tag>`
- Etiquetas: `latest` (en main), etiquetas semánticas como `vX.Y.Z`y una etiqueta `sha` de
- Varias arquitecturas: `linux/amd64, linux/arm64` compatibles mediante Buildx
- Patrón de Dockerfile: compilar las ruedas de dependencias en la etapa de compilación (con `build-essential` e `python3-dev`) instalarlas desde el directorio local de ruedas en el entorno de ejecución (`pip install --no-index --find-links=/wheels`)
- Flujo de trabajo: `.github/workflows/docker-publish.yml` compila y publica en GHCR

## Consideraciones de seguridad

- Guarde las claves de API y los puntos de conexión en `.env` o en el almacén de secretos de CI; nunca confirme secretos en el repositorio.
- Para traducir imágenes, use las credenciales del proveedor de visión seleccionado.
- Valide las cuotas del proveedor/y los límites de frecuencia al ejecutar lotes grandes de traducción.

## Pautas para solicitudes de incorporación de cambios

### Antes de enviar

1. **Pruebe los cambios:**
   - Ejecute por completo los cuadernos afectados
   - Verifique que todas las celdas se ejecuten sin errores
   - Compruebe que los resultados sean adecuados

2. **Actualizaciones de la documentación:**
   - Actualice `README.md` si añade conceptos nuevos
   - Añada comentarios en los cuadernos para explicar el código complejo
   - Asegúrese de que las celdas Markdown expliquen su propósito

3. **Cambios en los archivos:**
   - Evite confirmar archivos `.env` de (use `.env.example`)
   - No confirme `venv/` ni `__pycache__/` directorios
   - Conserve los resultados de los cuadernos cuando ilustren conceptos
   - Elimine los archivos temporales y las copias de seguridad de los cuadernos (`*-backup.ipynb`)

4. **Estilo y formato:**
   - Siga las pautas de estilo y formato
   - Ejecute `poetry run black .` y `poetry run ruff check .` para comprobar si hay problemas de estilo y formato

5. **Añada/actualice las pruebas y la ayuda de la CLI:**
   - Añada o actualice las pruebas al cambiar el comportamiento
   - Mantenga la ayuda de la CLI coherente con los cambios


### Mensaje de confirmación y estrategia de fusión

Usamos Squash and Merge de forma predeterminada. El mensaje final del commit de squash debe seguir este formato:

```bash
<type>: <description> (#<PR number>)
```

Tipos permitidos:
- `Docs` — actualizaciones de documentación
- `Build` — sistema de compilación, dependencias y configuración/CI
- `Core` — funcionalidad principal y características (p. ej., `src/co_op_translator/core`)

Ejemplos:
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

Notas:
- Los títulos de las solicitudes de incorporación de cambios suelen recibir automáticamente un prefijo según las etiquetas; compruebe que el prefijo generado sea correcto.

### Formato del título de la solicitud de incorporación de cambios

Use títulos claros y concisos. Prefiera la misma estructura que el commit final de squash:
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## Depuración y solución de problemas

- Problemas habituales y soluciones: `docs/troubleshooting.md`
- Idiomas compatibles y notas (incluidas las fuentes/problemas conocidos): `docs/supported-languages.md`
- Para resolver problemas con enlaces en cuadernos, vuelva a ejecutar: `migrate-links -l "all" -y`

## Notas para agentes

- Prefiera Poetry para entornos reproducibles; de lo contrario, use `requirements.txt`.
- Al invocar CLIs en CI, proporcione los secretos necesarios mediante variables de entorno o `.env` inyección.
- Para quienes consuman el monorepositorio, este repositorio funciona como un paquete independiente; no se requiere coordinación entre subpaquetes.

- Recomendaciones para varias arquitecturas: mantenga `linux/arm64` cuando los usuarios de ARM, (Apple Silicon/y los servidores ARM) sean un objetivo; de lo contrario, `linux/amd64` solo es suficiente por simplicidad.
- Dirija a los usuarios a Inicio rápido de Docker en `README.md` si prefieren usar contenedores; incluya variantes para Bash y PowerShell debido a las diferencias de comillas.