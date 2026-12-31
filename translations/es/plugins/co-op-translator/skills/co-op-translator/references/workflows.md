# Comandos de flujo de trabajo

Ejecuta los comandos con el entorno de Python del proyecto y desde la raíz del código fuente,
a menos que se indique una raíz explícitamente. Sustituye los idiomas del ejemplo por los
seleccionados por el usuario.

## Traducción y sincronización del repositorio

Para Markdown y notebooks en el diseño `translations/<lang>/` predeterminado:

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

Utiliza solo `-md` cuando los notebooks estén fuera del alcance. Sin una marca de tipo de contenido,
la traducción incluye imágenes y requiere configurar Vision.
La CLI de revisión comprueba Markdown y notebooks conjuntamente; usa `run_review` con
tipos explícitos cuando se necesite una revisión más acotada. La revisión devuelve un código de salida distinto de cero
o genera `RuntimeError` mediante Python cuando encuentra errores. Inspecciona
los problemas notificados antes de considerar que se trata de un fallo de ejecución.

El segundo comando realiza llamadas al proveedor y escribe archivos. La orquestación normal
también puede actualizar las tablas de idiomas del README, migrar carpetas de idiomas heredadas y
limpiar traducciones huérfanas. Inspecciona el diff final. `-y` elimina las indicaciones interactivas;
no amplía la autorización del usuario.

El progreso estructurado usa `co-op.translation.event.v1`. Lee `type`, `stage_key`,
`language`, `current_path`, `completed`, y `total` cuando estén disponibles. Los recuentos son
específicos de cada etapa. Inspecciona los errores y la revisión final, no solo el último evento.
`--dry-run` no escribe un archivo de eventos.

Para diseños personalizados, usa la API pública. Esto funciona sin depender de opciones más recientes de la CLI para el directorio de salida:
Revisa cuidadosamente los diseños personalizados: si un diagnóstico trata las traducciones generadas

```python
from co_op_translator.api import run_review, run_translation

settings = dict(
    language_codes="ko ja",
    root_dir="./docs",
    translations_dir="i18n",
    markdown=True,
)
run_translation(**settings, dry_run=True)
# After checking the preview, run these in the same environment:
run_translation(**settings, json_events_path="translation-events.ndjson")
run_translation(**settings, dry_run=True)
run_review(**settings)
```

como archivos de origen, inspecciona el descubrimiento y las exclusiones antes de interpretar el recuento.
No elimines traducciones ni suprimas toda una clase de advertencias para que la revisión pase.
Para MCP existente, llama a

con la misma configuración y `run_translation` . Para ejecutar el trabajo ya autorizado, establece
`dry_run=true`y `dry_run=false` . Inspecciona
`confirm_write=true`, y `ok`, `error`. Usa `events`después. Los nombres de las herramientas pueden tener un espacio de nombres específico del host. `run_review`
Markdown con asistencia de agente

## La API pública de Python y MCP usan el mismo contrato de preparación

y finalización. Con Python,/guarda el trabajo y los fragmentos traducidos como JSON UTF-8 fuera del escaneo del código fuente si
varios comandos necesitan compartir el estado. No mantengas el estado del trabajo solo en memoria
entre procesos del shell.
y

```python
from co_op_translator.api import (
    start_markdown_agent_translation,
    finish_markdown_agent_translation,
)

job = start_markdown_agent_translation(
    document=source_text,
    language_code="ko",
    source_path="docs/guide.md",
)
# Read job["chunks"]. Translate each chunk["source"] using chunk["prompt"].
# Keep every placeholder exactly as returned. Use chunk["id"] as chunk_id.
translated_chunks = [
    {"chunk_id": chunk_id, "translated_text": translated_text}
    for chunk_id, translated_text in completed_translations
]
result = finish_markdown_agent_translation(job, translated_chunks)
# Inspect result["warnings"], then use result["content"].
```

`source_text` anteriores son el código fuente y las `completed_translations` traducciones reales proporcionadas por el agente anfitrión. No constituyen un bucle automático
del proveedor. Si el destino cambia las rutas relativas, llama a
antes de guardar e inspecciona los ejemplos de código reescritos: `rewrite_markdown_paths`
Con MCP, envía el original completo

```python
from co_op_translator.api import rewrite_markdown_paths

content = rewrite_markdown_paths(
    result["content"],
    source_path="docs/guide.md",
    target_path="translations/ko/docs/guide.md",
    policy={
        "language_code": "ko",
        "root_dir": ".",
        "translations_dir": "translations",
        "translation_types": ["markdown"],
    },
)
```

y los fragmentos traducidos a `job` , y luego escribe el resultado devuelto
`finish_markdown_agent_translation`Notebooks con asistencia de agente `content`.

## Usa

y `start_notebook_agent_translation(notebook, language_code, source_path)` en su lugar. Traduce
`finish_notebook_agent_translation(job, translated_chunks)` los fragmentos de celdas Markdown devueltos. Conserva los ID de las celdas, el código, las salidas, los recuentos de ejecución y los metadatos del notebook. Usa
para las rutas modificadas.
El resultado de finalización almacena la cadena JSON en `rewrite_notebook_paths` ; Markdown
usa `result["notebook"]`. Inspecciona
, analiza el JSON del notebook `result["content"]`y compara las celdas que no son Markdown con el código fuente. `result["warnings"]`Configuración y referencia actual
Usa la configuración existente. Los lotes del repositorio requieren credenciales de Azure OpenAI, OpenAI o

## Anthropic; el texto de las imágenes también requiere Azure AI Vision. El modo de agente anfitrión

descrito arriba no utiliza esas credenciales de proveedor.
Configuración del proveedor
API de Python

- [Configuración y herramientas de MCP](https://azure.github.io/co-op-translator/configuration/)
- [Referencia de la CLI](https://azure.github.io/co-op-translator/api/)
- [Consulta la ayuda de la versión instalada y estas referencias cuando el comportamiento sea distinto.](https://azure.github.io/co-op-translator/mcp/)
- [Consulta la ayuda de la versión instalada y estas referencias cuando el comportamiento sea distinto.](https://azure.github.io/co-op-translator/cli/)

Consulta la ayuda de la versión instalada y estas referencias cuando el comportamiento sea distinto.