# Referencia de CLI

Co-op Translator instala estos puntos de entrada de línea de comandos:

- `translate`
- `evaluate`
- `migrate-links`
- `co-op-review`
- `co-op-translator-mcp`

Los comandos `translate`, `evaluate`, `migrate-links`y `co-op-review` se enrutan mediante `co_op_translator.__main__`que selecciona la implementación del comando según el nombre del script invocado. El servidor MCP usa `co_op_translator.mcp.server` directamente.

Si estás decidiendo entre CLI, API de Python y MCP, empieza por [Elige tu flujo de trabajo](workflows.md).

## Salida de consola

Los terminales interactivos usan el formato de Rich para el encabezado del comando, el progreso y los resúmenes. CI y las salidas no interactivas recurren automáticamente al texto sin formato.

Establece `CO_OP_TRANSLATOR_OUTPUT_STYLE=plain` para forzar una salida de texto sin formato, o `CO_OP_TRANSLATOR_OUTPUT_STYLE=rich` para forzar una salida de Rich. Establece `CO_OP_TRANSLATOR_NO_PROGRESS=1` para conservar los resúmenes y ocultar las barras de progreso en tiempo real.

Usa `translate --json-events progress.ndjson` cuando otro sistema necesite
el progreso en un formato legible por máquinas. La CLI sigue mostrando una salida dirigida a las personas, mientras que
el archivo NDJSON recibe `co-op.translation.event.v1` versionados con
campos estables como `type`, `stage_key`, `completed`, `total`y
`current_path`.

## Flujo inicial de la CLI

Empieza aquí si vas a usar Co-op Translator desde un terminal:

1. Configura un proveedor de LLM como se describe en [Configuración](configuration.md).
2. Elige el tipo de contenido que quieres traducir.
3. Primero ejecuta un comando específico, como la traducción exclusiva de Markdown.
4. Usa `--dry-run` antes de hacer cambios grandes en el repositorio.
5. Usa `co-op-review` después de la traducción para comprobar la estructura y que todo esté actualizado.

| Objetivo | Comando recomendado para empezar |
| --- | --- |
| Traducir documentos Markdown | `translate -l "ko" -md` |
| Traducir cuadernos | `translate -l "ko" -nb` |
| Traducir texto de imágenes | `translate -l "ko" -img` |
| Previsualizar los cambios sin escribir archivos | `translate -l "ko" -md --dry-run` |
| Revisar traducciones existentes | `co-op-review -l "ko"` |
| Actualizar enlaces en cuadernos y Markdown | `migrate-links -l "ko" --dry-run` |
| Exponer herramientas a un cliente MCP | Configura el [Servidor MCP](mcp.md) en lugar de ejecutar comandos de CLI directamente. |

## translate

Traduce archivos Markdown, cuadernos y texto de imágenes a uno o varios idiomas de destino.

```bash
translate -l "ko ja fr"
```

### Ejemplos habituales

Traducir solo Markdown:

```bash
translate -l "de" -md
```

Traducir solo cuadernos:

```bash
translate -l "zh-CN" -nb
```

Escribir las traducciones de la documentación en `docs/i18n/<lang>/`:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md
```

`--source` es un alias de `--root-dir`y `--output` es un alias de
`--translations-dir`. Una ruta de salida que ya se encuentre dentro del origen, como
`--source docs --output docs/i18n`se resuelve correctamente y se
excluye automáticamente de la detección del origen. El mismo modelo de rutas se usa para la traducción,
la revisión y la migración de enlaces. La salida de imágenes se mantiene en
`<source>/translated_images/`. Sin `--output`, la salida de texto se guarda de forma predeterminada en
`<source>/translations/`.

Limita la detección y proporciona terminología del proyecto desde un archivo de contexto UTF-8:

```bash
translate --source docs --output docs/i18n -l "ko" -md \
  --include "guides/**/*.md" --exclude "archive/**" \
  --context-file translation-context.md --non-interactive
```

El contexto se inserta después de las reglas obligatorias de protección de Markdown de Co-op Translator,
por lo que no puede desactivar la conservación del código ni de los destinos de los enlaces.

Traducir Markdown e imágenes:

```bash
translate -l "pt-BR" -md -img
```

Actualizar las traducciones existentes eliminándolas y creándolas de nuevo:

```bash
translate -l "ko" -u
```

Ejecutar sin solicitudes interactivas:

```bash
translate -l "ko ja" -md -y
```

Guardar registros:

```bash
translate -l "ko" -s
```

Escribir eventos de progreso estructurados:

```bash
translate -l "ko ja" -md --json-events progress.ndjson
```

Crear un plan antes de una ejecución grande:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md \
  --include "**/*.md" --dry-run --plan-json plan.json
```

Durante `--dry-run`, `--plan-json` el único archivo de salida solicitado es el que se
escribe. No se requieren credenciales del proveedor.

### Concurrencia de texto

Usa `--concurrency` para procesar varios pares de archivos de texto e/idiomas a la vez:

```bash
translate -l "ko ja fr" -md -nb --concurrency 4
```

El valor predeterminado es `1`, lo que conserva la ejecución secuencial. El valor debe ser un entero
positivo. El límite se aplica, en cada etapa de texto, a las traducciones nuevas y desactualizadas de Markdown
y cuadernos, a los reintentos de formato, `--fix`y a los idiomas procesados solo en el README.
Los fragmentos y las celdas de cuaderno de un archivo conservan el orden de procesamiento existente.
La concurrencia de la traducción de imágenes no cambia.

Elige un valor que se ajuste a las cuotas de solicitudes y tokens de tu proveedor; redúcelo si
el proveedor limita las solicitudes. Este ajuste limita los trabajos activos de archivos e/idiomas,
no las solicitudes por minuto. `--dry-run` sigue siendo una estimación local y no inicia ningún
trabajador de traducción.

### Opciones

| Opción | Obligatorio | Descripción |
| --- | --- | --- |
| `-l`, `--language-codes` | Sí | Códigos de idioma separados por espacios, como `"es fr de"`o `"all"`. |
| `-r`, `--root-dir`, `--source` | No | Raíz del origen. De forma predeterminada, es el directorio actual. |
| `--translations-dir`, `--output` | No | Directorio de salida de Markdown y cuadernos. Las rutas relativas se resuelven dentro del origen, salvo que ya incluyan el prefijo del origen; de forma predeterminada, es `translations`. |
| `--include` | No | Incluir rutas de origen que coincidan con este patrón glob. Repetir para varios patrones. |
| `--exclude` | No | Excluir rutas de origen que coincidan con este patrón glob. Repetir para varios patrones. |
| `--context-file` | No | Instrucciones de terminología y estilo en UTF-8, aplicadas después de las reglas obligatorias de conservación de sintaxis. |
| `--concurrency` | No | Número máximo de traducciones simultáneas de archivos de texto e/idiomas. Debe ser un entero positivo; el valor predeterminado es `1`. |
| `-u`, `--update` | No | Eliminar las traducciones existentes de los idiomas seleccionados y volver a crearlas. |
| `-img`, `--images` | No | Traducir solo archivos de imagen. |
| `-md`, `--markdown` | No | Traducir solo archivos Markdown. |
| `-nb`, `--notebook` | No | Traducir solo archivos de cuaderno Jupyter. |
| `-d`, `--debug` | No | Activar el registro de depuración en la consola. |
| `-s`, `--save-logs` | No | Guardar los registros de nivel DEBUG en `<root-dir>/logs/`. |
| `--json-events` | No | Escribir eventos de progreso de la traducción legibles por máquinas en formato NDJSON. |
| `--plan-json` | No | Escribir un plan de traducción JSON versionado. Esta opción sigue activada durante `--dry-run`. |
| `-x`, `--fix` | No | Volver a traducir archivos Markdown con baja confianza según los resultados de evaluaciones anteriores. |
| `-c`, `--min-confidence` | No | Umbral de confianza para `--fix`. El valor predeterminado es `0.7`. |
| `--add-disclaimer`, `--no-disclaimer` | No | Añadir u ocultar avisos de traducción automática. De forma predeterminada, están activados en la CLI. |
| `-f`, `--fast` | No | Modo rápido obsoleto para imágenes. |
| `-y`, `--yes`, `--non-interactive` | No | Confirmar automáticamente las solicitudes; útil en CI y en ejecuciones de agentes. |
| `--repo-url` | No | URL del repositorio que se usa en el aviso de sparse-checkout de la tabla de idiomas del README. |
| `--migrate-language-folders` | No | Cambiar el nombre de carpetas de alias heredadas, como `cn` o `tw`, a carpetas BCP 47 canónicas. |
| `--dry-run` | No | Previsualizar la migración de carpetas de idiomas y las estimaciones de traducción sin escribir archivos. |

Si no se proporciona ninguna marca de tipo, `translate` procesa Markdown, cuadernos e imágenes. De forma predeterminada, las imágenes se traducen con GPT-6.1 Terra en Azure OpenAI. [Configura Terra o selecciona un OCR independiente](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

## evaluate

Evalúa la calidad de Markdown traducido para un idioma.

!!! advertencia "Experimental"
    `evaluate` es experimental. Puede usar comprobaciones de calidad basadas en reglas y en LLM, escribe los resultados de la evaluación en los metadatos de traducción, y su modelo de puntuación y el comportamiento de los metadatos pueden cambiar.

```bash
evaluate -l "ko"
```

### Ejemplos habituales

Usar un umbral más estricto para la baja confianza:

```bash
evaluate -l "es" -c 0.8
```

Ejecutar solo comprobaciones basadas en reglas:

```bash
evaluate -l "fr" -f
```

Ejecutar solo comprobaciones basadas en LLM:

```bash
evaluate -l "ja" -D
```

### Opciones

| Opción | Obligatorio | Descripción |
| --- | --- | --- |
| `-l`, `--language-code` | Sí | Código de un solo idioma que se evaluará. Los códigos de alias se normalizan. |
| `-r`, `--root-dir` | No | Raíz del proyecto. De forma predeterminada, es el directorio actual. |
| `-c`, `--min-confidence` | No | Umbral usado al enumerar traducciones con baja confianza. El valor predeterminado es `0.7`. |
| `-d`, `--debug` | No | Activar el registro de depuración. |
| `-s`, `--save-logs` | No | Guardar los registros de nivel DEBUG en `<root-dir>/logs/`. |
| `-f`, `--fast` | No | Solo evaluación basada en reglas. |
| `-D`, `--deep` | No | Solo evaluación basada en LLM. |

De forma predeterminada, `evaluate` usa tanto la evaluación basada en reglas como la basada en LLM. Los resultados se escriben en los metadatos de traducción y se resumen en la consola.

## co-op-review

Ejecuta comprobaciones deterministas de mantenimiento de traducciones sin credenciales de API.

!!! nota "Beta"
    `co-op-review` es un comando de revisión determinista en fase beta. No llama a proveedores de modelos ni escribe archivos, pero sus comprobaciones y el esquema de salida de incidencias pueden evolucionar.

```bash
co-op-review -l "ko"
```

### Ejemplos habituales

Revisar las traducciones al coreano y al japonés desde el directorio actual:

```bash
co-op-review -l "ko ja"
```

Revisar una raíz de proyecto específica:

```bash
co-op-review -l "fr" -r ./my-course
```

Revisar solo el README después de una traducción exclusiva del README:

```bash
translate -l "ko" --readme-only -y
co-op-review -l "ko" --readme-only --format github
```

`--readme-only` ignora otros documentos y los README anidados. Falla si falta la raíz
`README.md` . Si se combina con `--changed-from`, revisa solo el README
cuando ese archivo de origen haya cambiado. La traducción exclusiva del README deja intacto el README de origen,
incluidos los marcadores de sección compartida.

Revisar solo los archivos de origen modificados con respecto a una referencia base:

```bash
co-op-review -l "ko" --changed-from origin/main
```

Imprimir la salida en formato Markdown compatible con GitHub para los resúmenes de CI:

```bash
co-op-review -l "ko ja" --changed-from origin/main --format github
```

Emitir un informe de verificación versionado en formato JSON:

```bash
co-op-review --source docs --output docs/i18n -l "ko" --format json
```

### Opciones

| Opción | Obligatorio | Descripción |
| --- | --- | --- |
| `-l`, `--language-code` | No | Código de idioma que se revisará. Se puede proporcionar varias veces o como valor separado por espacios. De forma predeterminada, se revisan todos los idiomas de traducción detectados. |
| `-r`, `--root-dir`, `--source` | No | Raíz del origen. De forma predeterminada, es el directorio actual. |
| `--translations-dir`, `--output` | No | Directorio de salida de las traducciones. De forma predeterminada, es `translations` dentro del origen. |
| `--include` | No | Incluir rutas de origen que coincidan con este patrón glob. Repetir para varios patrones. |
| `--exclude` | No | Excluir rutas de origen que coincidan con este patrón glob. Repetir para varios patrones. |
| `--changed-from` | No | Referencia de Git que se usa para limitar la revisión a los archivos de origen modificados. |
| `--readme-only` | No | Revisar solo la traducción del `README.md` README raíz. |
| `--format` | No | Formato de salida: `text`, `github`, o `json`. El valor predeterminado es `text`. |

`co-op-review` comprueba si faltan traducciones o están desactualizadas, la estructura de Markdown y cuadernos,
los literales de código protegidos, los enlaces locales, los bloques de prosa ausentes o duplicados
y la prosa en inglés sospechosamente inalterada. Las comprobaciones de integridad y de prosa sin traducir
son heurísticas deterministas; identifican resultados sospechosos, pero
no demuestran la calidad lingüística. Los enlaces ausentes y la prosa sospechosa generan advertencias
de forma predeterminada; los problemas estructurales, de actualización, de bloques ausentes y de literales protegidos
hacen que el comando falle.

## co-op-translator-mcp

Ejecuta el servidor MCP de Co-op Translator para agentes, editores y clientes compatibles con MCP.

```bash
co-op-translator-mcp
```

El transporte predeterminado es `stdio`. Consulta la guía del [Servidor MCP](mcp.md) para obtener información sobre la configuración de clientes, herramientas, recursos y seguridad.

### Opciones

| Opción | Obligatorio | Descripción |
| --- | --- | --- |
| `--transport` | No | Transporte de MCP: `stdio`, `streamable-http`, o `sse`. El valor predeterminado es `stdio`. |

## migrate-links

Vuelve a procesar los archivos Markdown traducidos y actualiza los enlaces de los cuadernos para que apunten a los cuadernos traducidos cuando estén disponibles.

```bash
migrate-links -l "ko ja"
```

### Ejemplos habituales

Vista previa de las actualizaciones de enlaces:

```bash
migrate-links -l "ko" --dry-run
```

Procesar todos los idiomas admitidos sin confirmación:

```bash
migrate-links -l "all" -y
```

Reescribir los enlaces solo cuando existan cuadernos traducidos:

```bash
migrate-links -l "ko" --no-fallback-to-original
```

### Opciones

| Opción | Obligatorio | Descripción |
| --- | --- | --- |
| `-l`, `--language-codes` | Sí | Códigos de idioma separados por espacios, o `"all"`. |
| `-r`, `--root-dir`, `--source` | No | Raíz de origen. De forma predeterminada, es el directorio actual. |
| `--translations-dir`, `--output` | No | Directorio de salida de las traducciones. De forma predeterminada, es `translations` dentro del origen. |
| `--include` | No | Incluir las rutas de origen que coincidan con este patrón glob. Repítalo para varios patrones. |
| `--exclude` | No | Excluir las rutas de origen que coincidan con este patrón glob. Repítalo para varios patrones. |
| `--image-dir` | No | Directorio de imágenes traducidas relativo a la raíz. De forma predeterminada, es `translated_images`. |
| `--dry-run` | No | Mostrar los archivos que cambiarían sin escribir las actualizaciones. |
| `--fallback-to-original`, `--no-fallback-to-original` | No | Usar los enlaces originales de los cuadernos cuando no haya cuadernos traducidos. Está habilitado de forma predeterminada. |
| `-d`, `--debug` | No | Habilitar el registro de depuración. |
| `-s`, `--save-logs` | No | Guardar los registros de nivel DEBUG en `<root-dir>/logs/`. |
| `-y`, `--yes`, `--non-interactive` | No | Confirmar automáticamente las solicitudes al procesar todos los idiomas. |

## Esquemas legibles por máquina

Todos los nombres de esquema tienen versiones. Se pueden añadir campos dentro de una
versión; los consumidores deben ignorar los campos que no reconozcan.

- `co-op.translation.plan.v1` contiene `source`, `output`, `include`,
  `exclude`, `languages`, `new_files`, `outdated_files`, `current_files`,
  `estimated_words`, `estimated_tokens`, y `api_required`. Cada elemento de archivo
  tiene `file` y `language`. Los planes de API con varias raíces incluyen los planes individuales en
  `plans`.
- `co-op.translation.event.v1` es un objeto JSON por línea NDJSON. Cada evento
  tiene `schema`, `type`, `run_id`, y `timestamp`. Según `type`, puede
  incluir `file`, `language`, `block`, `attempt`, progreso por etapa, estimaciones de tokens
  y palabras, o recuentos finales de `translated` y `failed` . Los eventos nunca
  incluyen credenciales, secretos del proveedor, indicaciones ni el contenido de los documentos
  traducidos.
- `co-op.translation.verification.v1` contiene la raíz resuelta, los archivos de origen,
  los idiomas, el estado, el recuento de incidencias, los valores booleanos de verificación y los registros de incidencias.
  Los valores booleanos de verificación cubren la vigencia del origen, la estructura Markdown,
  las heurísticas de integridad, los literales protegidos y los enlaces.

## Códigos de salida

Los comandos orientados a la automatización usan estos códigos de salida del proceso:

| Código | Significado |
| ---: | --- |
| `0` | Correcto. |
| `1` | Hallazgos de validación, incluido un informe de verificación fallido. |
| `2` | Fallo parcial de traducción después de que se hayan completado otros archivos. |
| `3` | Configuración o rutas no válidas, o falta la configuración obligatoria del proveedor. |
| `4` | Fallo de ejecución fatal. |

Los archivos sin cambios que se procesaron correctamente se omiten usando sus hashes de origen, por lo que una
ejecución interrumpida se reanuda archivo por archivo. Los archivos fallidos se vuelven a intentar en la
siguiente ejecución. Actualmente no está disponible el estado persistido para reanudar por bloques.

La traducción Markdown protege el código cercado, indentado y en línea antes de las llamadas al modelo
También protege HTTP(S) URL, destinos de fragmentos de GitHub, destinos de Markdown
de enlaces e imágenes, y `href`/`src` atributos HTML. Las etiquetas legibles para las personas
y el texto siguen estando disponibles para la traducción. Mantenga los nombres de variables de entorno
los comandos, las rutas, los nombres de productos y los identificadores de programación dentro de segmentos de código
o añada reglas explícitas de conservación con `--context-file`.

## Entorno

Cuando un comando requiere credenciales del proveedor, configure uno de estos conjuntos de proveedores. `translate --dry-run` y `co-op-review` no requieren credenciales del proveedor:

```bash
# Azure OpenAI
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"

# Or OpenAI
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"

# Or Anthropic
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

De forma predeterminada, las imágenes usan [GPT-6.1 Terra en Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Para usar OCR independiente, configure Document Intelligence Read como se indica a continuación.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

## Diseño de salida

Las traducciones de texto se escriben en:

```text
translations/<language-code>/<original-path>
```

La salida de imágenes traducidas se escribe en:

```text
translated_images/<language-code>/<original-path>
```

Por ejemplo, al traducir `README.md` y `docs/setup.md` al coreano se obtiene:

```text
translations/ko/README.md
translations/ko/docs/setup.md
```

## Ejemplos de CLI para copiar y pegar

Traducir Markdown a tres idiomas:

```bash
translate -l "ko ja fr" -md
```

Traducir solo cuadernos:

```bash
translate -l "zh-CN" -nb
```

Traducir solo imágenes:

```bash
translate -l "pt-BR" -img
```

Previsualizar la traducción de Markdown sin escribir archivos:

```bash
translate -l "de es" -md --dry-run
```

Reparar las traducciones Markdown de baja confianza:

```bash
evaluate -l "ko" -c 0.8
translate -l "ko" --fix -c 0.8 -md
```

Ejecutar la traducción Markdown en un entorno de CI:

```bash
translate -l "ko ja" -md -y -s
```

Revisar el resultado traducido:

```bash
co-op-review -l "ko ja"
```

Previsualizar la migración de enlaces:

```bash
migrate-links -l "ko" --dry-run
```