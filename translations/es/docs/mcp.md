# Servidor MCP

Co-op Translator incluye un servidor del Model Context Protocol para agentes, editores y clientes compatibles con MCP.

En la configuración local predeterminada, los usuarios no mantienen un servidor independiente en ejecución manualmente. Configuran su cliente MCP, y el cliente lo inicia `co-op-translator-mcp` automáticamente mediante `stdio` cuando necesita las herramientas de Co-op Translator.

Si estás decidiendo entre CLI, API de Python y MCP, empieza por [Elige tu flujo de trabajo](workflows.md).

Usa MCP cuando un agente o editor deba llamar directamente a Co-op Translator:

| Objetivo del usuario | Herramientas MCP |
| --- | --- |
| Traducir un documento Markdown, cuaderno o imagen | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| Traducir contenido Markdown o de cuaderno con el modelo del agente anfitrión | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Reescribir enlaces de Markdown o de cuaderno traducidos después de elegir la ruta de salida | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Traducir un repositorio completo como con la CLI | `run_translation`, `translate_project` |
| Revisar la salida traducida sin credenciales de LLM | `run_review` |
| Inspeccionar las capacidades y el estado del entorno | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

El servidor MCP envuelve la misma API pública de Python documentada en [API de Python](api.md). Las herramientas que usan proveedores utilizan los mismos proveedores configurados que la CLI y la API de Python. Las herramientas asistidas por agentes preparan fragmentos para que los traduzca el agente anfitrión de MCP y, luego, usan Co-op Translator para reconstruir el Markdown o cuaderno final.

## Paso 1: Instalar y configurar Co-op Translator

Instala Co-op Translator en el entorno de Python que usará tu cliente MCP:

```bash
pip install co-op-translator
```

Para el desarrollo local desde este repositorio, instala el paquete en modo editable:

```bash
pip install -e .
```

Elige el modo de traducción que usará tu cliente MCP:

| Modo | Úsalo para | Credenciales |
| --- | --- | --- |
| Con proveedores | Co-op Translator llama a `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`o `run_translation`. | La traducción requiere Azure OpenAI, OpenAI o Anthropic. La traducción de imágenes también requiere un proveedor de imágenes. |
| Asistido por agente | El agente anfitrión de MCP traduce los fragmentos devueltos por `start_markdown_agent_translation` o `start_notebook_agent_translation`. | No se requieren credenciales de proveedores de LLM de Co-op Translator para fragmentos de Markdown o cuadernos. La traducción de imágenes aún no está contemplada en el modo asistido por agente. |

Si empiezas a traducir contenido Markdown o de cuadernos dentro de un agente como Codex o Claude Code, empieza con el modo asistido por agente. Usa el modo con proveedores cuando quieras que Co-op Translator llame a los proveedores que configuraste, cuando traduzcas imágenes o cuando ejecutes una traducción a nivel de repositorio como con la CLI.

Configura un proveedor para los flujos de trabajo con proveedores:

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

De forma predeterminada, las imágenes usan [GPT-6.1 Terra en Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Para usar Document Intelligence Read como OCR independiente, configúralo de la siguiente manera.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! nota
    El modo asistido por agente actualmente contempla Markdown y las celdas Markdown de los cuadernos. La traducción de imágenes sigue usando el flujo de traducción de imágenes con proveedores y el proveedor de imágenes seleccionado.

## Paso 2: Configurar tu cliente MCP

Para la configuración local habitual de `stdio` , añade Co-op Translator a la configuración de tu cliente MCP. El cliente iniciará y detendrá el proceso automáticamente.

Configuración del paquete instalado:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "co-op-translator-mcp",
      "args": []
    }
  }
}
```

Configuración de una copia del código fuente en Windows:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "C:\\Users\\you\\dev\\co-op-translator\\.venv\\Scripts\\python.exe",
      "args": ["-m", "co_op_translator.mcp.server"],
      "cwd": "C:\\Users\\you\\dev\\co-op-translator"
    }
  }
}
```

Configuración de una copia del código fuente en macOS o Linux:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "/Users/you/dev/co-op-translator/.venv/bin/python",
      "args": ["-m", "co_op_translator.mcp.server"],
      "cwd": "/Users/you/dev/co-op-translator"
    }
  }
}
```

Después de modificar la configuración del cliente MCP, reinícialo o vuelve a cargarlo para que detecte el nuevo servidor.

## Paso 3: Verificar el servidor en el cliente

Pide al cliente MCP que enumere las herramientas disponibles o, primero, llama a una de las funciones auxiliares de solo lectura:

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

Primeras comprobaciones útiles:

| Herramienta | Qué comprobar |
| --- | --- |
| `get_api_overview` | Confirma que se puede acceder al servidor y muestra los flujos de trabajo disponibles. |
| `list_supported_languages` | Confirma que se pueden cargar los datos de idioma incluidos en el paquete. |
| `get_configuration_status` | Confirma la disponibilidad de los proveedores de LLM y Vision sin exponer valores secretos. |

## Paso 4: Elegir un flujo de trabajo

### Traducir archivos o documentos individuales

Usa las herramientas de contenido con proveedores cuando el cliente MCP ya tenga el contenido del documento o la ruta de una imagen y Co-op Translator deba llamar a los proveedores de traducción configurados.

Para Markdown:

1. Llama a `translate_markdown_content` con `document`, `language_code`y, opcionalmente, a `source_path`.
2. Si el resultado traducido se escribirá en una estructura de salida de Co-op Translator, llama a `rewrite_markdown_paths`.
3. Deja que el cliente escriba o devuelva el archivo final `content`.

Para cuadernos:

1. Llama a `translate_notebook_content` con el JSON del cuaderno y `language_code`.
2. Llama a `rewrite_notebook_paths` si es necesario ajustar los enlaces del cuaderno traducido a una ruta de destino.
3. Escribe o devuelve el JSON final del cuaderno.

Para imágenes:

1. Llama a `translate_image_content` con `image_path`, `language_code`y, opcionalmente, `root_dir` o `fast_mode`.
2. Lee el valor devuelto `data_base64` y `mime_type`.
3. Si se proporciona `output_path` , la imagen traducida también se guarda en esa ruta.

Las herramientas de contenido no detectan proyectos, actualizan metadatos, añaden avisos ni reescriben rutas automáticamente. Si quieres que el agente anfitrión traduzca fragmentos de Markdown o cuadernos sin credenciales de proveedores de LLM de Co-op Translator, usa el flujo de trabajo asistido por agente que se describe a continuación.

### Traducir con el modelo del agente anfitrión

Usa las herramientas asistidas por agente cuando quieras que el agente anfitrión de MCP, como un asistente de programación, genere el texto traducido en lugar de configurar un proveedor de LLM para Co-op Translator.

En un cliente MCP basado en chat, normalmente no hace falta escribir el JSON de la herramienta. Pide al agente que use el flujo de trabajo asistido por agente:

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

Para cuadernos, usa el mismo patrón:

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

Si tu cliente MCP admite indicaciones del servidor, usa `agent_assisted_markdown_translation_prompt` para que el cliente cargue las mismas instrucciones del flujo de trabajo.

Para Markdown:

1. Llama a `start_markdown_agent_translation` con `document`, `language_code`y, opcionalmente, a `source_path`.
2. Traduce cada fragmento devuelto en el agente anfitrión siguiendo el fragmento `prompt`.
3. Llama a `finish_markdown_agent_translation` con el valor original `job` y los fragmentos traducidos usando `chunk_id` y `translated_text`.
4. Si el contenido se escribirá en una ruta de destino traducida, llama a `rewrite_markdown_paths`.

Para cuadernos:

1. Llama a `start_notebook_agent_translation` con el JSON del cuaderno y `language_code`.
2. Traduce cada fragmento devuelto en el agente anfitrión.
3. Llama a `finish_notebook_agent_translation` con el valor original `job` y los fragmentos traducidos.
4. Llama a `rewrite_notebook_paths` si es necesario ajustar los enlaces del cuaderno traducido a la ruta de destino.

Las herramientas asistidas por agente no llaman al proveedor de LLM configurado desde Co-op Translator. El agente anfitrión es responsable de traducir los fragmentos devueltos. Co-op Translator se encarga de dividir el Markdown en fragmentos, conservar los marcadores de posición, reconstruir el frontmatter, reemplazar las celdas del cuaderno y normalizar el resultado después de la traducción.

### Traducir un repositorio completo

Usa `run_translation` cuando el usuario quiera que Co-op Translator funcione como la `translate` CLI.

La traducción de repositorios usa de forma predeterminada `dry_run=true` para que un agente pueda inspeccionar el alcance antes de modificar archivos:

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

El resultado de `run_translation` incluye una matriz `events` con eventos de progreso versionados. Los clientes MCP deberían usar campos como
`co-op.translation.event.v1` y
en lugar de `type`, `stage_key`, `completed`, `total`y `current_path` analizar el texto de consola capturado. Pasa
para escribir también esos eventos `json_events_path` en un archivo NDJSON.
Para permitir escrituras, quien realiza la llamada debe establecer ambos valores:

y `dry_run=false` se expone como alias de compatibilidad para `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` Revisar la salida traducida `run_translation`.

### Usa

para realizar comprobaciones deterministas que no requieren credenciales de LLM ni de Vision: `run_review` nota «Beta»

!!! MCP expone la API beta
    . Es segura para flujos de revisión de solo lectura, pero las comprobaciones de revisión y los esquemas de incidencias pueden cambiar. `run_review` El resultado incluye el texto capturado y, cuando está disponible, un resumen estructurado de la revisión.

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

Ejecuciones manuales del servidor

## Las ejecuciones manuales se usan principalmente para depurar o para transportes que funcionan como servidores de ejecución prolongada.

Depurar el servidor stdio predeterminado:

Ejecutar desde una copia del código fuente:

```bash
co-op-translator-mcp
```

Ejecutar un servidor HTTP o SSE de larga duración:

```bash
python -m co_op_translator.mcp.server
```

Para las integraciones locales con editores y agentes, es preferible usar la configuración

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

administrada por el cliente del paso 2. `stdio` Herramientas

## Herramienta

| Propósito | Escribe archivos | Traduce una cadena de Markdown. |
| --- | --- | --- |
| `translate_markdown_content` | No | Traduce las celdas Markdown de un JSON de cuaderno. |
| `translate_notebook_content` | No | Traduce el texto de una imagen y devuelve los datos de la imagen en base64. |
| `translate_image_content` | Opcional; solo si se proporciona | No se requieren credenciales de LLM de Co-op Translator para preparar fragmentos de Markdown que traduzca el agente anfitrión. `output_path` No |
| `start_markdown_agent_translation` | Reconstruye Markdown a partir de fragmentos traducidos por el agente anfitrión. | No |
| `finish_markdown_agent_translation` | Prepara fragmentos de celdas Markdown de un cuaderno para que los traduzca el agente anfitrión. | No |
| `start_notebook_agent_translation` | Reconstruye el JSON del cuaderno a partir de fragmentos traducidos por el agente anfitrión. | No |
| `finish_notebook_agent_translation` | Reescribe las rutas del cuerpo Markdown y del frontmatter para un destino traducido. | No |
| `rewrite_markdown_paths` | Reescribe las rutas en las celdas Markdown de un cuaderno. | No |
| `rewrite_notebook_paths` | Ejecuta una traducción a nivel de proyecto como la CLI. | Sí, cuando |
| `run_translation` | y | Alias de compatibilidad para `dry_run=false` Sí, cuando `confirm_write=true` |
| `translate_project` | y `run_translation`. | Ejecuta comprobaciones deterministas de revisión. `dry_run=false` No `confirm_write=true` |
| `run_review` | Informa sobre los proveedores de LLM y Vision configurados sin exponer secretos. | No |
| `get_configuration_status` | Enumera los códigos de idiomas de destino admitidos. | No |
| `list_supported_languages` | Describe los flujos de trabajo y las herramientas MCP disponibles. | Recursos |
| `get_api_overview` | URI del recurso | Propósito |

## Resumen JSON de los flujos de trabajo y las herramientas.

| Lista JSON de los códigos de idiomas admitidos. | Resumen JSON de la disponibilidad de proveedores, sin secretos. |
| --- | --- |
| `co-op://api` | Indicaciones |
| `co-op://supported-languages` | Indicación |
| `co-op://configuration` | Propósito |

## Guía al cliente MCP para traducir contenido y, opcionalmente, reescribir rutas.

| Guía al cliente MCP para traducir Markdown con el agente anfitrión, sin credenciales de proveedores de LLM de Co-op Translator. | Guía al cliente MCP para traducir un repositorio empezando con una ejecución de prueba. |
| --- | --- |
| `translate_markdown_document_prompt` | Ejemplos para copiar y pegar |
| `agent_assisted_markdown_translation_prompt` | Traducir contenido Markdown: |
| `translate_repository_prompt` | Reescribir enlaces de Markdown traducidos: |

## Traducir Markdown con el modelo del agente anfitrión:

Después de que el agente anfitrión traduzca cada fragmento devuelto, completa la tarea con el objeto

```json
{
  "tool": "translate_markdown_content",
  "arguments": {
    "document": "# Hello\n\nWelcome to the course.",
    "language_code": "ko",
    "source_path": "docs/guide.md"
  }
}
```

completo devuelto por

```json
{
  "tool": "rewrite_markdown_paths",
  "arguments": {
    "content": "[Setup](../setup.md)\n\n![Hero](images/hero.png)",
    "source_path": "docs/guide.md",
    "target_path": "translations/ko/docs/guide.md",
    "policy": {
      "language_code": "ko",
      "root_dir": ".",
      "translations_dir": "translations",
      "translated_images_dir": "translated_images",
      "translation_types": ["markdown", "images"]
    }
  }
}
```

Vista previa de la traducción del repositorio:

```json
{
  "tool": "start_markdown_agent_translation",
  "arguments": {
    "document": "# Hello\n\nUse `pip install` to get started.",
    "language_code": "ko",
    "source_path": "docs/guide.md"
  }
}
```

Solución de problemas `job` Problema `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

Qué probar

```json
{
  "tool": "run_translation",
  "arguments": {
    "language_codes": "ko",
    "root_dir": ".",
    "markdown": true,
    "dry_run": true
  }
}
```

## El cliente MCP no encuentra

| Usa la ruta absoluta del ejecutable de Python y la configuración | de una copia del código fuente. |
| --- | --- |
| El servidor aparece en la lista, pero la traducción falla. `co-op-translator-mcp`. | Llama a `["-m", "co_op_translator.mcp.server"]` y confirma que haya un proveedor de LLM disponible. |
| Quieres traducir Markdown o cuadernos sin credenciales de proveedor. | Usa `get_configuration_status` o sus equivalentes para cuadernos, para que el agente anfitrión traduzca los fragmentos. |
| Falla la traducción de imágenes. | Comprueba las credenciales del proveedor de imágenes seleccionado y llama a `start_markdown_agent_translation` / `finish_markdown_agent_translation` La traducción del repositorio no escribe archivos. |
| Establece | y `get_configuration_status`. |
| solo después de la aprobación explícita del usuario. | Los cambios en la configuración del cliente no aparecen. `dry_run=false` Reinicia o vuelve a cargar el cliente MCP. `confirm_write=true` Notas de seguridad |
| Las llamadas a herramientas MCP están controladas por el modelo de la aplicación anfitriona, por lo que la traducción de repositorios se ejecuta en modo de prueba de forma predeterminada. | El resultado incluye |

## una matriz

- con eventos de progreso versionados.
- La traducción de todo el repositorio puede crear, actualizar o eliminar muchos archivos. Exige la aprobación explícita del usuario antes de configurar `confirm_write=true`.
- La herramienta de estado de configuración nunca devuelve claves de API, endpoints ni otros valores secretos.
- La traducción de imágenes devuelve datos de imagen en base64. Las imágenes grandes pueden generar respuestas voluminosas de la herramienta.
- Las herramientas asistidas por agentes devuelven fragmentos de código fuente y prompts al host MCP. Úsalas solo con contenido que el usuario esté dispuesto a enviar al modelo de agente de ese host.