# Elige tu flujo de trabajo

Co-op Translator se puede usar de tres maneras: la CLI, la API de Python y el servidor MCP. Comparten las mismas capacidades de traducción, pero cada una se adapta a un flujo de trabajo distinto.

Usa esta página para decidir por dónde empezar.

**Si editas traducciones manualmente:** los flujos de trabajo predeterminados de la CLI y Actions vuelven a traducir por completo los archivos de origen modificados, por lo que tu redacción en esos archivos puede sobrescribirse. Revisa las diferencias antes de aceptar una actualización. Para conservar a nivel de bloques de Markdown las ediciones aceptadas, usa el proveedor opcional de estado de traducción de la [API de Python](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Decisión rápida

| Si quieres... | Usa | Empieza aquí |
| --- | --- | --- |
| Traducir o revisar un repositorio desde una terminal | CLI | [Referencia de la CLI](cli.md) |
| Añadir traducción a un script de Python, servicio, cuaderno o tarea de CI | API de Python | [API de Python](api.md) |
| Dejar que un agente de IA traduzca o sincronice la documentación de un repositorio | Habilidad para agentes | [Flujo de trabajo con agentes de IA](agents.md) |
| Permitir que un editor o cliente compatible con MCP invoque herramientas de traducción | Servidor MCP | [Servidor MCP](mcp.md) |
| Traducir un documento Markdown, cuaderno o imagen que tu aplicación ya haya cargado | API de Python o servidor MCP | [API de Python](api.md) o [Servidor MCP](mcp.md) |
| Traducir un repositorio entero con carpetas de salida y metadatos estándar | CLI o `run_translation` | [Referencia de la CLI](cli.md) o [API de Python](api.md) |

## Usa la CLI cuando

Elige la CLI cuando una persona o tarea de CI gestione la traducción del repositorio desde una terminal.

La CLI es la opción más directa cuando quieres que Co-op Translator detecte los archivos del proyecto, cree las traducciones, conserve la estructura del proyecto, actualice los metadatos y ejecute comandos de revisión.

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -md -nb
co-op-review -l "ko"
migrate-links -l "ko" --dry-run
```

Este ejemplo traduce Markdown y cuadernos. Añade `-img` solo después de configurar [un proveedor de imágenes](configuration.md#azure-ai-vision). Para una primera ejecución solo con Markdown, sigue [Tu primera traducción](first-translation.md).

Ideal si:

- Vas a traducir un repositorio desde la terminal.
- Quieres un comando repetible para CI o flujos de trabajo de lanzamiento.
- Quieres detección integrada del proyecto, rutas de salida, metadatos, limpieza y revisión.
- Prefieres una interfaz de comandos a escribir código Python.

## Usa la API de Python cuando

Elige la API de Python cuando quieras que tu propio código controle el flujo de trabajo.

La API es útil para aplicaciones, scripts de automatización, cuadernos, servicios y canalizaciones personalizadas. Te permite llamar a las API de bajo nivel para traducir contenido de archivos individuales o ejecutar la misma orquestación a nivel de repositorio que usa la CLI.

Traduce un documento Markdown y decide dónde guardarlo:

```python
import asyncio
from pathlib import Path

from co_op_translator.api import rewrite_markdown_paths, translate_markdown_content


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
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten, encoding="utf-8")


asyncio.run(main())
```

Ejecuta una traducción de un repositorio desde Python:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    notebook=True,
    images=False,
    dry_run=True,
)
```

Ideal si:

- Tu aplicación ya lee archivos, búferes, cuadernos o bytes de imágenes.
- Necesitas validación, almacenamiento, registro, reintentos o flujos de aprobación personalizados.
- Quieres traducir un solo documento, cuaderno o imagen sin procesar un repositorio entero.
- Quieres traducir un repositorio, pero desde una automatización de Python en lugar de un comando de terminal.

## Usa el servidor MCP cuando

Elige el servidor MCP cuando un agente, editor o cliente compatible con MCP deba invocar las herramientas de Co-op Translator.

En la configuración local habitual, el usuario no tiene que mantener un servidor en ejecución manualmente. El cliente MCP inicia `co-op-translator-mcp` a través de `stdio` cuando necesita las herramientas.

Ejemplos de solicitudes de usuarios que podría atender un agente:

- «Traduce este archivo Markdown al coreano y conserva los enlaces correctamente».
- «Traduce este archivo Markdown al coreano con el flujo de trabajo MCP asistido por un agente, usando tu propio modelo para los fragmentos traducidos».
- «Traduce este cuaderno al coreano, conserva las celdas de código y usa Co-op Translator MCP para reconstruir el cuaderno».
- «Traduce al japonés el texto de esta imagen y guarda el resultado».
- «Haz una simulación de la traducción de un repositorio al español e indícame qué cambiaría».
- «Revisa si la traducción al coreano está actualizada».

Para Markdown y cuadernos, MCP puede funcionar en dos modos:

| Modo | Úsalo cuando | Herramientas principales |
| --- | --- | --- |
| Asistido por un agente | El agente del host MCP debe traducir los fragmentos con su propio modelo, sin credenciales de proveedor de LLM de Co-op Translator. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Con proveedor | Co-op Translator debe llamar directamente a Azure OpenAI, OpenAI o Anthropic. | `translate_markdown_content`, `translate_notebook_content` |

Estructura de llamada a la herramienta Markdown de MCP con proveedor:

```json
{
  "tool": "translate_markdown_content",
  "arguments": {
    "document": "# Setup\n\nInstall Co-op Translator first.",
    "language_code": "ko",
    "options": {
      "source_path": "docs/setup.md"
    }
  }
}
```

Estructura de llamada a la herramienta de imágenes de MCP:

```json
{
  "tool": "translate_image_content",
  "arguments": {
    "image_path": "assets/architecture.png",
    "language_code": "ko",
    "output_path": "translated_images/ko/assets/architecture.png"
  }
}
```

De forma predeterminada, la traducción de repositorios a través de MCP se ejecuta en modo de simulación:

```json
{
  "tool": "run_translation",
  "arguments": {
    "language_codes": ["ko"],
    "translate_markdown": true,
    "translate_notebooks": true,
    "translate_images": false,
    "dry_run": true
  }
}
```

Ideal si:

- Quieres flujos de trabajo de traducción en lenguaje natural dentro de un agente o editor.
- Quieres traducir Markdown o cuadernos y que el modelo del agente host traduzca los fragmentos preparados.
- Quieres que el agente traduzca contenido seleccionado en lugar de un repositorio entero.
- Quieres un paso de aprobación antes de aplicar cambios en todo el repositorio.
- Quieres una interfaz que exponga herramientas de Markdown, cuadernos, imágenes, revisión y reescritura de rutas.

## Cómo encajan entre sí

La CLI es la opción predeterminada más adecuada para las personas que traducen repositorios. La API de Python es la mejor opción cuando tu código controla el flujo de trabajo. El servidor MCP es la mejor opción cuando un agente o editor controla el flujo de trabajo.

Las tres opciones usan la misma API pública de Co-op Translator, así que puedes empezar con la CLI, automatizar más adelante con Python y ofrecer las mismas capacidades a clientes MCP cuando necesites flujos de trabajo controlados por agentes.