# Configuración

Co-op Translator requiere un proveedor de modelos de lenguaje. La traducción de imágenes también requiere un [proveedor de imágenes](#azure-ai-vision).

La configuración se lee de variables de entorno. Para proyectos locales, colóquelas en un `.env` archivo en la raíz del proyecto.

Para configurar recursos de Azure, consulte [Configuración de Azure AI](azure-ai-setup.md).

## Configuración del entorno de ejecución local

Use un entorno virtual antes de ejecutar la CLI localmente. Co-op Translator admite Python 3.11 a 3.14.

Para el uso normal de la CLI, instale el paquete publicado dentro de un entorno virtual:

### Windows (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install co-op-translator
translate --help
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install co-op-translator
translate --help
```

### Desarrollo del repositorio

Para desarrollar en el repositorio, instale las dependencias desde la raíz del proyecto:

```bash
poetry install
poetry run translate --help
```

Cuando la CLI esté disponible, configure un proveedor de modelos de lenguaje en `.env`.

## Selección del proveedor

La herramienta detecta automáticamente los proveedores en este orden:

1. Azure OpenAI
2. OpenAI
3. Anthropic

La traducción requiere credenciales del proveedor, excepto para vistas previas como `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`, y `run_review` son operaciones de mantenimiento deterministas que no requieren credenciales del proveedor.

## Backend del cliente de modelo

Desde Co-op Translator 0.22.0, Azure OpenAI, OpenAI y Anthropic usan Microsoft Agent Framework de forma predeterminada. No se requiere configurar un backend para el uso normal.

Semantic Kernel sigue estando disponible temporalmente por compatibilidad. Para seleccionarlo explícitamente, establezca:

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

El uso de Semantic Kernel genera una advertencia de obsolescencia. Está previsto que el paquete convierta Semantic Kernel en una dependencia opcional en 0.23.0 y elimine la integración en 0.24.0, sujeto a los resultados de compatibilidad y los comentarios de los usuarios. Anthropic requiere `agent-framework`; seleccionar explícitamente `semantic-kernel` con Anthropic produce un error de configuración. Los valores no válidos producen un error durante la inicialización del traductor con proveedor, en lugar de recurrir silenciosamente a otro. Siga el despliegue e informe de los impedimentos en [la incidencia de GitHub #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

Use Azure OpenAI cuando su modelo esté implementado en Azure AI Foundry o Azure OpenAI Service.

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

La comprobación de conectividad usa el endpoint, la clave de API, la versión de API y el nombre de implementación antes de que comience la traducción.

## OpenAI

Use OpenAI cuando llame directamente a la API de OpenAI.

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` es obligatorio porque el traductor necesita un modelo de chat explícito para las llamadas a la API.

Deje `OPENAI_ORG_ID` y `OPENAI_BASE_URL` sin establecer para la configuración predeterminada. Añada un ID de organización solo si su cuenta lo necesita, o una URL base únicamente si usa un endpoint personalizado. No copie valores de marcador de posición para ajustes opcionales.

## Anthropic Claude

Use Anthropic cuando llame directamente a la API de Claude. Cree una [clave de API de Anthropic](https://platform.claude.com/docs/en/get-started) y elija un [ID de modelo de Claude compatible](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` y `ANTHROPIC_MODEL` son obligatorios. No necesita establecer `CO_OP_TRANSLATOR_MODEL_CLIENT`; Agent Framework es el backend predeterminado.

Deje `ANTHROPIC_BASE_URL` sin establecer para la API de Anthropic. Establézcalo solo cuando use un endpoint personalizado.

`ANTHROPIC_MAX_TOKENS` tiene como valor predeterminado `8192`, lo que deja espacio para scripts con alta densidad de tokens, como Meitei Mayek. Redúzcalo si su modelo o endpoint compatible con Anthropic limita la salida a un valor inferior.

## Azure AI Vision

La traducción de imágenes usa de forma predeterminada [GPT-6.1 Terra en Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Usa la implementación de chat de Terra o, para otro modelo de texto, la implementación denominada `gpt-6.1-terra`. Establezca `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` para una implementación personalizada. Las claves de OCR independientes no cambian el valor predeterminado.

Para OCR independiente, configure Document Intelligence Read junto con su proveedor de texto existente (Azure OpenAI, OpenAI o Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

El proveedor heredado requiere `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`. Microsoft retirará Image Analysis 4.0 el **25 de septiembre de 2028**. [Revise los pasos de migración](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Si se selecciona la traducción de imágenes con `-img`, `images=True`, o sin filtro de tipo de contenido, la herramienta valida la configuración de Vision antes de que comience la traducción.

## Varios conjuntos de credenciales

La capa de configuración admite varios conjuntos de credenciales añadiendo a las variables un sufijo con el mismo índice:

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"

AZURE_OPENAI_API_KEY_2="..."
AZURE_OPENAI_ENDPOINT_2="https://<resource-2>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_2="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_2="<deployment-2>"
AZURE_OPENAI_API_VERSION_2="2024-12-01-preview"
```

Cada conjunto debe estar completo. La comprobación de estado selecciona un conjunto funcional antes de continuar con la traducción.

OpenAI y Anthropic admiten la misma convención de sufijos. Mantenga todas las variables de un conjunto de credenciales con el mismo sufijo, incluidos los valores opcionales como `OPENAI_BASE_URL_1` o `ANTHROPIC_BASE_URL_1`.

## Requisitos de los comandos

| Comando o API | LLM obligatorio | Vision obligatorio | Notas |
| --- | --- | --- | --- |
| `translate -md` | Sí | No | Traduce solo Markdown. |
| `translate -nb` | Sí | No | Traduce solo cuadernos. |
| `translate -img` | Sí | Sí | Traduce solo imágenes. |
| `translate` sin indicadores de tipo | Sí | Sí | El modo predeterminado incluye Markdown, cuadernos e imágenes. |
| `evaluate` | Sí | No | Usa evaluación de LLM a menos que se seleccione `--fast` . |
| `migrate-links` | No | No | Realiza la migración local de enlaces sin llamadas al proveedor. |
| `co-op-review` | No | No | Ejecuta comprobaciones deterministas de estructura de traducción, actualidad, Markdown, cuadernos y enlaces locales. |
| `run_translation(markdown=True)` | Sí | No | Traducción programática de Markdown. |
| `run_translation(images=True)` | Sí | Sí | Traducción programática de imágenes. |
| `run_review(...)` | No | No | Revisión determinista programática. |

## Directorios de salida

Salida predeterminada de la traducción de texto:

```text
translations/<language-code>/<source-relative-path>
```

Salida predeterminada de imágenes traducidas:

```text
translated_images/<language-code>/<source-relative-path>
```

La API de Python puede reemplazar estos directorios con `translations_dir` y `image_dir`.