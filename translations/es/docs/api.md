# API de Python

La API pública estable de Python se exporta desde `co_op_translator.api`. La mayoría de las integraciones usan uno de estos flujos de trabajo:

| Escenario | Úsalo cuando | API principales |
| --- | --- | --- |
| Traducir archivos o documentos individuales | Tu aplicación lee el contenido de origen, llama a Co-op Translator para traducirlo y decide dónde guardar el resultado. | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Preparar contenido para la traducción con un agente anfitrión | Tu host MCP o el modelo de tu aplicación traducirá los fragmentos, mientras que Co-op Translator se encarga de dividirlos y reconstruirlos. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Traducir un repositorio completo | Quieres que la API de Python funcione como la CLI y se encargue de descubrir archivos, gestionar rutas de salida y metadatos, limpiar y escribir resultados. | `run_translation` |

La mayoría de los módulos de nivel inferior de `core`, `config`, `review`, y `utils` son detalles de implementación que usan estos puntos de entrada de la API.

Los clientes MCP usan la misma API pública a través del [Servidor MCP](mcp.md). Usa esta página para llamar a Python directamente y la guía de MCP para exponer Co-op Translator a un agente o editor. Si estás decidiendo entre CLI, API de Python y MCP, empieza por [Elige tu flujo de trabajo](workflows.md).

## Flujo inicial de la API

Empieza aquí si vas a llamar a Co-op Translator desde código Python:

1. Configura un proveedor de LLM como se describe en [Configuración](configuration.md), a menos que solo estés preparando fragmentos de Markdown o de cuadernos para que los traduzca un agente anfitrión.
2. Decide si tu aplicación se encarga de la E/S.
3. Usa las API de contenido cuando tu aplicación lea y escriba archivos individuales.
4. Usa `run_translation` cuando Co-op Translator deba procesar un repositorio como la CLI.
5. Usa `run_review` después de la traducción si necesitas comprobaciones deterministas en la automatización.

| Objetivo | API para empezar |
| --- | --- |
| Traducir una cadena o un archivo Markdown | `translate_markdown_content` |
| Traducir los datos de un cuaderno | `translate_notebook_content` |
| Traducir una imagen | `translate_image_content` |
| Permitir que un agente anfitrión traduzca fragmentos de Markdown o de cuadernos | `start_markdown_agent_translation` o `start_notebook_agent_translation` |
| Reescribir los enlaces traducidos después de elegir una ruta de salida | `rewrite_markdown_paths` o `rewrite_notebook_paths` |
| Traducir un repositorio completo | `run_translation` |
| Revisar el resultado traducido | `run_review` |

## Escenario 1: Traducir archivos o documentos individuales

Usa este flujo de trabajo cuando ya tengas un archivo, un búfer del editor, los datos de un cuaderno, una solicitud MCP o una entrada de una canalización personalizada. Tu código se encarga de la E/S:

1. Lee el contenido de origen.
2. Llama a una API de traducción de contenido.
3. Opcionalmente, llama a una API de reescritura de rutas si el contenido traducido se escribirá en una carpeta de traducciones del proyecto.
4. Guarda el resultado o devuélvelo desde tu aplicación.

Las API de traducción de contenido no buscan archivos en el proyecto, no escriben metadatos, no añaden avisos legales ni reescriben enlaces automáticamente.

### Archivo Markdown

```python
import asyncio
from pathlib import Path

from co_op_translator.api import (
    rewrite_markdown_paths,
    translate_markdown_content,
)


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
        policy={
            "language_code": "ko",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["markdown", "images"],
        },
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten, encoding="utf-8")


asyncio.run(main())
```

Si el Markdown traducido no va a estar dentro de la estructura de un proyecto de Co-op Translator, omite `rewrite_markdown_paths` y guarda directamente la cadena traducida.

### Archivo de cuaderno

```python
import asyncio
from pathlib import Path

from co_op_translator.api import (
    rewrite_notebook_paths,
    translate_notebook_content,
)


async def main() -> None:
    source_path = Path("docs/tutorial.ipynb")
    target_path = Path("translations/ja/docs/tutorial.ipynb")

    translated_json = await translate_notebook_content(
        source_path.read_text(encoding="utf-8"),
        "ja",
        {"source_path": source_path},
    )

    rewritten_json = rewrite_notebook_paths(
        translated_json,
        source_path=source_path,
        target_path=target_path,
        policy={
            "language_code": "ja",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["notebook", "images"],
        },
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten_json, encoding="utf-8")


asyncio.run(main())
```

`translate_notebook_content` traduce las celdas Markdown y conserva las celdas que no son Markdown. La reescritura de rutas solo se aplica a las celdas Markdown.

### Archivo de imagen

```python
from pathlib import Path

from co_op_translator.api import translate_image_content

source_path = Path("docs/images/hero.png")
target_path = Path("translated_images/fr/hero.png")

translated_image = translate_image_content(
    source_path,
    "fr",
    {
        "root_dir": ".",
        "fast_mode": False,
    },
)

target_path.parent.mkdir(parents=True, exist_ok=True)
translated_image.save(target_path)
```

`translate_image_content` lee la imagen de origen y devuelve un `PIL.Image.Image`. No escribe metadatos de imagen traducidos.

## Escenario 2: Traducir un repositorio completo

Usa este flujo de trabajo cuando quieras que la API de Python funcione como la `translate` CLI. `run_translation` descubre los archivos compatibles, traduce los tipos de contenido seleccionados, reescribe rutas, escribe los archivos de salida, actualiza metadatos y realiza tareas de mantenimiento de la traducción, como la limpieza.

`run_translation` es el punto de entrada recomendado para la orquestación de proyectos. `translate_project` se exporta como un alias de compatibilidad con el mismo comportamiento.

Traduce archivos Markdown del repositorio actual al coreano y al japonés:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

Traduce solo cuadernos desde una raíz de proyecto específica:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

Previsualiza el volumen de traducción sin escribir archivos:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

Usa configuraciones explícitas de origen, salida, descubrimiento y contexto para una ejecución con agente:

```python
run_translation(
    language_codes="ko ja",
    source="docs",
    output="docs/i18n",
    include=["guides/**/*.md"],
    exclude=["archive/**"],
    markdown=True,
    context_file="translation-context.md",
    dry_run=True,
    plan_json_path="artifacts/translation-plan.json",
)
```

`source` y `output` son alias de `root_dir` y `translations_dir`.
El resolvedor de rutas compartido excluye automáticamente los directorios de salida anidados
dentro del origen. Una cadena de contexto o un archivo de contexto UTF-8 se inserta después de
las reglas obligatorias para conservar la sintaxis y antes del contenido de origen.

Traduce archivos de texto de forma concurrente en cada etapa de traducción:

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` debe ser un entero positivo y su valor predeterminado es `1`. Limita las tareas activas de
archivo/y de idioma, incluidas las traducciones desactualizadas y los idiomas que solo tengan un README.
Las imágenes mantienen su concurrencia actual, y las raíces y los grupos siguen ejecutándose
secuencialmente. Elige un límite que se ajuste a las cuotas de tu proveedor; esto no es un
limitador de solicitudes por minuto. Los resultados siguen asociados a su par de
archivo/e idioma aunque las tareas terminen en distinto orden.

Registra eventos de progreso estructurados para una integración:

```python
from co_op_translator.api import TranslationEvent, run_translation


def on_event(event: TranslationEvent) -> None:
    payload = event.to_dict()
    # Store payload in your job-event table or stream it to your UI.


run_translation(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    progress_callback=on_event,
)
```

Los eventos usan el esquema versionado `co-op.translation.event.v1`. Las integraciones deben
depender de campos estables como `type` y `stage_key`, no del texto
de consola dirigido a las personas ni de `stage_label`. Cada evento incluye `schema`, `type`,
`run_id`y `timestamp`; los campos específicos del tipo incluyen el archivo y el idioma,
el bloque y el intento de reintento, el progreso de la etapa, las estimaciones y el recuento final de elementos traducidos y
fallidos. Los eventos no contienen credenciales del proveedor, instrucciones ni
contenido de documentos traducidos.

Cuando se establece `plan_json_path` , el plan usa
`co-op.translation.plan.v1`. Registra las rutas resueltas, los patrones de inclusión y exclusión, los idiomas, los pares nuevos,
desactualizados/y actuales de archivo e idioma, las estimaciones y/si se requiere acceso al proveedor. Un plan con varias raíces contiene una
matriz de registros por raíz. `plans`
Traduce varias raíces de contenido en una sola llamada:

Escribe las traducciones en grupos de salida explícitos:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

Usa un marcador de posición por idioma cuando cada idioma deba incluir un subdirectorio anidado:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ja",
    markdown=True,
    groups=[
        ("./course-a", "./localized/course-a"),
        ("./course-b", "./localized/course-b"),
    ],
)
```

Si no se establece ninguno de

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    groups=[
        ("./course", "./translations/<lang>/course"),
    ],
)
```

, ni `markdown`, `notebook`, la API traduce todos los tipos compatibles: Markdown, cuadernos e imágenes. `images` Configura los modelos de recuperación de Markdown

<a id="configure-markdown-recovery-models"></a>

**Pasa los nombres de implementación del primer recurso de Azure OpenAI configurado para elegir**

un modelo principal y uno de recuperación para una ejecución de traducción en Python.
Cuando la implementación principal no supera dos veces las comprobaciones del resultado de un fragmento, Co-op

```python
from co_op_translator.api import MarkdownModelOptions, run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    markdown_models=MarkdownModelOptions(
        primary_deployment="markdown-primary",
        recovery_deployment="markdown-recovery",
        max_recovery_calls=20,
    ),
)
```

Translator usa una vez la implementación de recuperación para ese fragmento. Si el traductor
ha verificado el comienzo del fragmento, envía solo la parte que falta. El presupuesto
se aplica a todos los archivos y grupos de esta ejecución. Cuando se solicitan varios idiomas,
el presupuesto se divide por igual y las llamadas adicionales, si las hay, se asignan según
el orden de las solicitudes. Si la cantidad de idiomas supera el presupuesto, cada idioma
puede usar una llamada mientras quede presupuesto para la ejecución.
Cuando falla la validación de la ubicación de los enlaces o del código, el reintento traduce los fragmentos de texto editables, los vuelve a ensamblar en el Markdown original y valida el

resultado. Con el enrutamiento explícito de modelos de Markdown, la validación conserva
el orden original de los marcadores protegidos de enlaces y código en cada línea y rechaza el nuevo
código Markdown que se introduzca fuera de esos marcadores.
Conservar las ediciones humanas aceptadas con un proveedor de estado de traducción
De forma predeterminada, Co-op Translator reanuda el trabajo por archivo. Se omiten los archivos completados cuyos hashes de origen coinciden y los archivos que hayan fallado se vuelven a intentar en la siguiente ejecución. Cuando una fuente Markdown está desactualizada, se vuelve a generar el archivo traducido completo.

### Actualmente no está disponible la reanudación persistente por bloques. Las integraciones alojadas pueden proporcionar opcionalmente un

para conservar las ediciones humanas en los bloques de origen que no hayan cambiado.
El proveedor proporciona el último par de origen y destino aceptado y registra cada nuevo candidato. La aceptación sigue siendo responsabilidad de la integración; por ejemplo, puede producirse después de que se fusione una solicitud de incorporación de cambios de traducción:
Para los archivos Markdown con una referencia aceptada válida, Co-op Translator alinea los bloques Markdown de nivel superior. Los bloques de origen sin cambios reutilizan los bloques traducidos actuales, incluidas las ediciones realizadas por personas; los bloques de origen nuevos o modificados se envían para su traducción; los bloques de origen eliminados se quitan. Si la alineación es ambigua, la estructura de destino ha cambiado, una traducción de bloque no es válida o no hay una referencia disponible, Co-op Translator recurre de forma segura a la ruta existente de traducción del archivo completo.
Esta API almacena el estado de traducción de documentos, no una memoria de traducción de frases o segmentos entre documentos. Actualmente se aplica a la traducción de proyectos Markdown. El comportamiento de cuadernos e imágenes no cambia. Pasar
sigue solicitando una regeneración completa. `TranslationStateProvider` Si no se puede traducir uno o más archivos,
genera un

cuando termina el flujo de trabajo del proyecto, en lugar de/informar que la ejecución terminó correctamente aunque falten resultados. Sus campos
y
describen el resultado parcial. Las integraciones deben conservar el estado de traducción aceptado previamente para los archivos que hayan fallado.

```python
from pathlib import Path

from co_op_translator.api import (
    TranslationBaseline,
    TranslationUpdate,
    run_translation,
)


class DatabaseTranslationState:
    def load_baseline(
        self,
        *,
        source_path: Path,
        translation_path: Path,
        language_code: str,
    ) -> TranslationBaseline | None:
        row = load_accepted_translation(
            source_path=source_path,
            translation_path=translation_path,
            language_code=language_code,
        )
        if row is None:
            return None
        return TranslationBaseline(
            source_text=row.source_text,
            target_text=row.target_text,
            revision=row.accepted_revision,
        )

    def record_candidate(
        self,
        *,
        source_path: Path,
        translation_path: Path,
        language_code: str,
        source_text: str,
        target_text: str,
        update: TranslationUpdate,
    ) -> None:
        save_translation_candidate(
            source_path=source_path,
            translation_path=translation_path,
            language_code=language_code,
            source_text=source_text,
            target_text=target_text,
            mode=update.mode,
            fallback_reason=update.fallback_reason,
        )


run_translation(
    language_codes="ko",
    root_dir="./course",
    markdown=True,
    translation_state_provider=DatabaseTranslationState(),
)
```

Revisar el resultado traducido
ejecuta comprobaciones deterministas de traducción sin credenciales de LLM ni de Vision.
note "Beta"
es una API de revisión determinista en fase beta. No llama a proveedores de modelos ni escribe archivos, pero los esquemas de comprobaciones e incidencias pueden evolucionar.
Después de una traducción solo del README, usa el mismo alcance para la revisión:
revisa solo
dentro de cada raíz de origen configurada,

incluidos los directorios personalizados
y los directorios de salida. Se excluyen los demás documentos y los
README anidados. Si falta el README de origen, se genera `update=True`
; las comprobaciones de traducción que fallen generan

Revisa solo los archivos que hayan cambiado respecto a una referencia base e imprime el resultado con el formato de GitHub: `run_translation` Ejemplos de la API para copiar y pegar
`PartialTranslationError` Traduce contenido Markdown sin escribir archivos:
La traducción Markdown protege los bloques de código delimitados, con sangría y en línea, las URL HTTP `translated`, `failed`,
S `errors` , los destinos de anclajes de GitHub, los destinos de enlaces e imágenes Markdown y los atributos HTML antes de enviar el texto al modelo. Las etiquetas visibles de los enlaces, el texto HTML y la prosa circundante siguen siendo traducibles. Incluye los nombres de variables de entorno, los comandos de shell, las rutas de archivos y los identificadores de programación en fragmentos de código, o proporciona instrucciones explícitas para conservarlos mediante
o

## Traduce y reescribe enlaces Markdown:

`run_review` Traduce un repositorio desde Python:

!!! Traduce varias raíces:
    `run_review` Conserva los términos del glosario:

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

Puntos de entrada públicos

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` .api. `README.md` .api.
.api. `groups` .api.
.api. `ValueError`.api.
.api. `RuntimeError`.

.api.

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    changed_from="origin/main",
    output_format="github",
)
```

## .api.

.api.MarkdownTranslationOptions

```python
import asyncio

from co_op_translator.api import translate_markdown_content


async def main() -> None:
    translated = await translate_markdown_content(
        "# Hello\n\nWelcome to the course.",
        "ko",
    )
    print(translated)


asyncio.run(main())
```

.api.NotebookTranslationOptions(.api.ImageTranslationOptions) .api.TranslationBaseline
.api.TranslationStateProvider
`href`/`src` .api.TranslationUpdate
.api.
.api.
.api. `context` API de traducción de contenido
`context_file`.

Las API de traducción de contenido están pensadas para integraciones que ya tienen el contenido en memoria, como una extensión de editor, una herramienta MCP, un procesador de cuadernos o una canalización personalizada.

```python
import asyncio

from co_op_translator.api import rewrite_markdown_paths, translate_markdown_content


async def main() -> None:
    translated = await translate_markdown_content(
        "[Setup](../setup.md)\n\n![Hero](images/hero.png)",
        "ko",
        {"source_path": "docs/guide.md"},
    )
    rewritten = rewrite_markdown_paths(
        translated,
        source_path="docs/guide.md",
        target_path="translations/ko/docs/guide.md",
        policy={
            "language_code": "ko",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["markdown", "images"],
        },
    )
    print(rewritten)


asyncio.run(main())
```

Función

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

Entrada

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=[
        "./docs",
        "./labs",
    ],
)
```

Salida

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    markdown=True,
    glossaries=[
        "Co-op Translator",
        "Azure AI Foundry",
        "GitHub Actions",
    ],
)
```

## Entrada/salida de archivos

```python
from co_op_translator.api import (
    ImageTranslationOptions,
    MarkdownTranslationOptions,
    NotebookTranslationOptions,
    TranslationBaseline,
    TranslationStateProvider,
    TranslationUpdate,
    finish_markdown_agent_translation,
    finish_notebook_agent_translation,
    run_review,
    run_translation,
    rewrite_markdown_paths,
    rewrite_notebook_paths,
    start_markdown_agent_translation,
    start_notebook_agent_translation,
    translate_image_content,
    translate_markdown_content,
    translate_notebook_content,
    translate_project,
)
```

::: co_op_translatorNotastranslate_markdown_content

::: co_op_translatorMarkdowntranslate_notebook_content

::: co_op_translatorMarkdowntranslate_image_content

::: co_op_translatorNostart_markdown_agent_translation

::: co_op_translatorAsíncrona. Traduce solo contenido Markdown. No reescribe enlaces, no escribe metadatos ni añade avisos legales.finish_markdown_agent_translation

::: co_op_translatorJSON de cuadernostart_notebook_agent_translation

::: co_op_translatorofinish_notebook_agent_translation

::: co_op_translatorJSON de cuadernorewrite_markdown_paths

::: co_op_translatorNorewrite_notebook_paths

::: co_op_translatorAsíncrona. Traduce las celdas Markdown y conserva las celdas que no son Markdown. No reescribe enlaces, no escribe metadatos ni añade avisos legales.

::: co_op_translatorx

::: co_op_translatorx

::: co_op_translatorx

::: co_op_translatorx

::: co_op_translatorx

::: co_op_translatorxrun_translation

::: co_op_translatorxtranslate_project

::: co_op_translatorxrun_review

## x

x

| x | x | x | x/x | x |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | x `str` | x `str` | x | x |
| `translate_notebook_content` | x `str` x `dict` | x `str` | x | x |
| `translate_image_content` | Ruta de imagen | `PIL.Image.Image` | Solo lee la imagen de origen | Síncrona. Extrae y traduce el texto de la imagen y, a continuación, devuelve una imagen renderizada. No guarda metadatos de imágenes traducidas. |

`translate_markdown_content` y `translate_notebook_content` aceptan un argumento opcional `source_path` mediante sus opciones. La ruta se pasa como contexto al traductor; los llamadores siguen siendo responsables de cualquier reescritura de rutas específica del proyecto después de la traducción.

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

Las mismas opciones se pueden pasar como diccionarios:

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## API de traducción asistida por agentes

Las API asistidas por agentes no llaman al proveedor LLM configurado desde Co-op Translator. Preparan fragmentos de Markdown o de cuadernos para que un agente anfitrión los traduzca y, luego, reconstruyen el contenido final a partir de los fragmentos traducidos.

| Función | Propósito |
| --- | --- |
| `start_markdown_agent_translation` | Devuelve un trabajo de Markdown autocontenido con fragmentos, indicaciones y estado de reconstrucción. |
| `finish_markdown_agent_translation` | Reconstruye Markdown a partir de un trabajo y de los fragmentos traducidos por el agente anfitrión. |
| `start_notebook_agent_translation` | Devuelve un trabajo de cuaderno con fragmentos de celdas Markdown para que los traduzca el agente anfitrión. |
| `finish_notebook_agent_translation` | Reconstruye el JSON del cuaderno y conserva las celdas de código, los resultados y los metadatos. |

Este flujo de trabajo está pensado principalmente para hosts MCP. Si necesitas traducir repositorios de producción y quieres que Co-op Translator gestione las llamadas al proveedor, usa `translate_markdown_content`, `translate_notebook_content`o `run_translation`.

## API de reescritura de rutas

Las API de reescritura de rutas no realizan traducciones. Actualizan los enlaces y las rutas de frontmatter una vez que los llamadores conocen la ruta de origen, la ruta de destino traducida y la estructura del proyecto.

| Función | Ámbito | Notas |
| --- | --- | --- |
| `rewrite_markdown_paths` | Cuerpo de Markdown y frontmatter | Reescribe los enlaces de Markdown y los campos de ruta admitidos en el frontmatter para un destino traducido. |
| `rewrite_notebook_paths` | Celdas Markdown en JSON de cuaderno | Aplica la reescritura de rutas de Markdown a cada celda Markdown y deja intactas las celdas que no son Markdown. |

El argumento `policy` puede ser un diccionario con estos campos:

| Campo | Obligatorio | Propósito |
| --- | --- | --- |
| `language_code` | Sí | Código del idioma de destino, como `"ko"` o `"pt-BR"`. |
| `root_dir` | No | Raíz del proyecto de origen. El valor predeterminado es `"."`. |
| `translations_dir` | No | Directorio de salida de la traducción de texto. El valor predeterminado es `translations` dentro de `root_dir`. |
| `translated_images_dir` | No | Directorio de salida de las imágenes traducidas. El valor predeterminado es `translated_images` dentro de `root_dir`. |
| `translation_types` | No | Tipos de traducción habilitados. De forma predeterminada, Markdown, cuadernos e imágenes. |
| `lang_subdir` | No | Subdirectorio opcional dentro de cada carpeta de idioma. |

## Parámetros de traducción del proyecto

| Parámetro | Tipo | Predeterminado | Propósito |
| --- | --- | --- | --- |
| `language_codes` | `str` | Obligatorio | Códigos de idioma de destino separados por espacios, como `"ko ja fr"`, o `"all"`. Los códigos alias se normalizan a valores BCP 47 canónicos. |
| `root_dir` | `str` | `"."` | Raíz del proyecto para un único destino de traducción. Se ignora si se proporcionan `root_dirs` o `groups` . |
| `source` | `str \| Path \| None` | `None` | Alias de `root_dir` para un único destino de traducción. |
| `update` | `bool` | `False` | Elimina y vuelve a crear las traducciones existentes para los idiomas seleccionados. |
| `images` | `bool` | `False` | Incluir la traducción de imágenes con el [proveedor configurado](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | Incluir la traducción de Markdown. |
| `notebook` | `bool` | `False` | Incluir la traducción de cuadernos Jupyter. |
| `debug` | `bool` | `False` | Habilitar el registro de depuración. |
| `save_logs` | `bool` | `False` | Guardar archivos de registro de nivel DEBUG en el directorio raíz `logs/` . |
| `yes` | `bool` | `True` | Confirmar automáticamente las solicitudes para uso programático y de CI. |
| `add_disclaimer` | `bool` | `False` | Añadir avisos de traducción automática a los archivos Markdown y cuadernos traducidos. |
| `translations_dir` | `str \| None` | `None` | Directorio de salida personalizado para traducciones de texto. Las rutas relativas se resuelven con respecto a cada raíz. |
| `output` | `str \| Path \| None` | `None` | Alias de `translations_dir`. |
| `image_dir` | `str \| None` | `None` | Directorio de salida personalizado para imágenes traducidas. Las rutas relativas se resuelven con respecto a cada raíz. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Varias raíces que comparten la misma configuración de salida. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Pares explícitos de `(root_dir, translations_dir)` . Tienen prioridad sobre `root_dirs`. |
| `repo_url` | `str \| None` | `None` | URL del repositorio que se usa al generar las indicaciones de la tabla de idiomas del README. |
| `glossaries` | `Iterable[str] \| None` | `None` | Términos del glosario que se deben conservar durante la traducción. Se normalizan los duplicados y los términos vacíos. |
| `dry_run` | `bool` | `False` | Calcula el volumen de traducción y muestra una vista previa del comportamiento de migración sin escribir archivos. |
| `concurrency` | `int` | `1` | Máximo de traducciones simultáneas de archivos de texto/por idioma dentro de cada etapa. Debe ser un entero positivo; no cambia la simultaneidad de las imágenes. |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | Nombres de implementación opcionales de Azure y un presupuesto global para la recuperación de fragmentos Markdown. |
| `include` | `Iterable[str] \| None` | `None` | Incluir las rutas de origen que coincidan con cualquiera de los patrones glob proporcionados. |
| `exclude` | `Iterable[str] \| None` | `None` | Excluir las rutas de origen que coincidan con cualquiera de los patrones glob proporcionados. El árbol de salida resuelto siempre se excluye si está anidado dentro del origen. |
| `context` | `str \| None` | `None` | Orientación sobre terminología y estilo que se aplica después de las reglas de sintaxis obligatorias. |
| `context_file` | `str \| Path \| None` | `None` | Archivo UTF-8 que contiene el contexto de traducción. Cuando también se establece `context` , el contenido del archivo se añade a continuación. |
| `progress_callback` | `Callable \| None` | `None` | Recibe objetos `co-op.translation.event.v1` . |
| `json_events_path` | `str \| Path \| None` | `None` | Escribe eventos de progreso en formato NDJSON. Se deshabilita durante una ejecución de prueba. |
| `plan_json_path` | `str \| Path \| None` | `None` | Escribe un plan `co-op.translation.plan.v1` , incluso durante una ejecución de prueba. |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | Adaptador opcional para la persistencia de líneas base aceptadas y candidatas para actualizaciones incrementales de Markdown. Si se omite, se mantiene el comportamiento existente de archivo completo. |

## Parámetros de revisión

`run_review` imita intencionadamente la firma de `run_translation` siempre que sea posible, para que la automatización pueda alternar entre los flujos de trabajo de traducción y revisión con una ramificación mínima.

| Parámetro | Tipo | Predeterminado | Propósito |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | Carpetas de idiomas de destino que se revisarán. Se aceptan cadenas separadas por espacios e iterables. `"all"` revisa todos los idiomas de traducción detectados. |
| `root_dir` | `str` | `"."` | Raíz del proyecto para un único destino de revisión. Se ignora si se proporcionan `root_dirs` o `groups` . |
| `markdown` | `bool` | `False` | Incluir archivos de origen Markdown y MDX. |
| `notebook` | `bool` | `False` | Incluir archivos de origen de cuadernos Jupyter. |
| `images` | `bool` | `False` | Reservado para mantener la paridad con las opciones de traducción. Las referencias a imágenes en enlaces se comprueban desde Markdown. |
| `translations_dir` | `str \| None` | `None` | Directorio de salida personalizado para traducciones de texto. Las rutas relativas se resuelven con respecto a cada raíz. |
| `include` | `Iterable[str] \| None` | `None` | Incluir las rutas de origen que coincidan con cualquiera de los patrones glob proporcionados. |
| `exclude` | `Iterable[str] \| None` | `None` | Excluir las rutas de origen que coincidan con cualquiera de los patrones glob proporcionados. El árbol de salida anidado se excluye automáticamente. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Varias raíces que comparten la misma configuración de salida. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Pares explícitos de `(root_dir, translations_dir)` . Tienen prioridad sobre `root_dirs`. |
| `changed_from` | `str \| None` | `None` | Referencia de Git que se usa para limitar la revisión a los archivos de origen modificados. |
| `readme_only` | `bool` | `False` | Revisar solo `README.md` en cada raíz de origen. Si no hay un README de origen, se genera `ValueError`. |
| `output_format` | `str` | `"text"` | Formato de salida de la revisión. Los valores admitidos son `"text"`, `"github"`, y `"json"`. |
| `fail_on_warnings` | `bool` | `False` | Tratar las advertencias como fallos, además de los errores. |
| `debug` | `bool` | `False` | Habilitar el registro de depuración. |
| `save_logs` | `bool` | `False` | Guardar archivos de registro de nivel DEBUG en el directorio raíz `logs/` . |

Si no se establece ninguno de `markdown`, `notebook`, o `images` , la API revisa Markdown, cuadernos y referencias a enlaces de imágenes, cuando corresponda. La revisión no llama a un proveedor LLM ni requiere claves de API.

La salida JSON de la revisión usa `co-op.translation.verification.v1`. Informa de
los archivos de origen y los idiomas resueltos, los recuentos de estados e incidencias, valores booleanos para la vigencia del origen, la estructura de Markdown, la integridad aparente, los
literales protegidos
y los enlaces, seguidos de registros de incidencias estructurados. La detección de bloques ausentes o duplicados y de prosa que parece no traducida se basa en heurísticas deterministas.
Estas comprobaciones señalan posibles daños u omisiones; no miden la corrección
lingüística ni la calidad del estilo.
La revisión no evalúa la corrección lingüística ni la calidad del estilo.

## Requisitos de configuración

Las API de traducción que utilizan proveedores requieren que se configure un proveedor antes de traducir:

- La traducción de Markdown y cuadernos requiere un proveedor LLM. Configura Azure OpenAI, OpenAI o Anthropic.
- La traducción de imágenes utiliza el [proveedor de imágenes configurado](configuration.md#azure-ai-vision).
- `run_translation` realiza comprobaciones ligeras de conectividad antes de que comience la traducción del proyecto.
- Las API asistidas por agentes `start_*_agent_translation` y las API de `finish_*_agent_translation` no llaman a los proveedores LLM de Co-op Translator. La aplicación anfitriona o el agente MCP traduce los fragmentos preparados.
- `rewrite_markdown_paths`, `rewrite_notebook_paths`y las API de `run_review` son deterministas y no requieren credenciales de proveedor.

Variables obligatorias de Azure OpenAI:

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Variables obligatorias de OpenAI:

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

Variables obligatorias de Anthropic:

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` y `ANTHROPIC_MAX_TOKENS` son opcionales. Microsoft Agent Framework es el cliente de modelo predeterminado para todos los proveedores desde Co-op Translator 0.22.0. Semantic Kernel aún se puede seleccionar temporalmente con `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`, pero hacerlo genera una advertencia de obsolescencia; consulta [la configuración](configuration.md#model-client-backend) para ver el plan de retirada gradual.

Las imágenes usan de forma predeterminada [GPT-6.1 Terra en Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Para usar OCR por separado, configura Document Intelligence Read de la siguiente manera.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` es determinista y no requiere configuración de LLM ni de Azure AI Vision.

## Notas sobre el comportamiento

- Las API de traducción de contenido mantienen la traducción separada de la reescritura de rutas del proyecto. Llama a `rewrite_markdown_paths` o `rewrite_notebook_paths` explícitamente cuando sea necesario ajustar los enlaces relativos al proyecto del contenido traducido para una ubicación de destino.
- Las API de orquestación de proyectos añaden funciones propias del proyecto a la traducción de contenido, como la detección de archivos, la escritura, la reescritura de rutas, los metadatos, la limpieza y los avisos opcionales.
- `run_translation` muestra el progreso y los resúmenes de estimaciones mediante el mismo generador de informes basado en Rich que usa la CLI. La salida no interactiva recurre al texto sin formato.
- `dry_run=True` calcula las estimaciones mediante actualizaciones virtuales del README, pero no escribe el README ni los archivos de traducción.
- `groups` se procesan secuencialmente. Se muestra una estimación agregada única antes de comenzar el trabajo.
- Si se selecciona la traducción de imágenes, la falta de configuración de Vision provoca un error antes de que comience la traducción.
- Se detectan las carpetas de idiomas existentes basadas en alias y pueden migrarse a nombres canónicos de carpetas de idioma durante la ejecución.
- `run_review` falla si faltan archivos traducidos, faltan metadatos de traducción o están desactualizados, o si el frontmatter de Markdown está mal formado,/los bloques de código cercados están mal formados o el JSON del cuaderno traducido no es válido.
- `run_review` informa de manera predeterminada como advertencias los destinos inexistentes de enlaces locales a Markdown e imágenes.

## Ruta interna de llamadas

La API delega en la misma implementación central que usa la CLI:

Traducción:

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`, o `translate_image_content` para la traducción en memoria.
2. `co_op_translator.api.translation.rewrite_markdown_paths` o `rewrite_notebook_paths` para el posprocesamiento explícito de rutas.
3. `co_op_translator.api.translation.run_translation` para la orquestación completa del proyecto.
4. `co_op_translator.config.Config`, `LLMConfig`, y `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. Mixins específicos de traducción de proyectos para Markdown, cuadernos e imágenes.
8. Traductores de Markdown, cuadernos, texto e imágenes en `co_op_translator.core`.

Revisión:

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. Comprobaciones deterministas en `co_op_translator.review.checks`

Las siguientes clases son útiles para quienes mantienen el proyecto, pero no se exportan como parte de la API estable del paquete.

| Clase | Módulo | Responsabilidad |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | Coordina la traducción a nivel de proyecto, la gestión de directorios, la normalización de metadatos por idioma y la delegación a los traductores de Markdown, cuadernos e imágenes. |
| `TranslationManager` | `co_op_translator.core.project.translation` | Realiza el procesamiento asíncrono de archivos para Markdown, cuadernos e imágenes, la detección de elementos desactualizados y las actualizaciones de metadatos de traducción. |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | Orquesta la lectura de archivos Markdown, la traducción de contenido, la reescritura de rutas, los metadatos, los avisos y la escritura. |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | Orquesta la lectura de archivos de cuaderno, la traducción de celdas Markdown, la reescritura de rutas, los metadatos, los avisos y la escritura. |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | Orquesta la detección de imágenes de origen, la traducción de imágenes, las rutas de salida, los metadatos y la escritura. |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | Encuentra pares de Markdown traducidos, evalúa la calidad de la traducción y lee los metadatos de confianza para los flujos de trabajo de reparación de baja confianza. |
| `ReviewRunner` | `co_op_translator.review.runner` | Coordina las comprobaciones de revisión deterministas en archivos de origen, idiomas de destino y raíces de traducción configuradas. |
| `ReviewTarget` | `co_op_translator.review.targets` | Describe una raíz de origen y el directorio de salida de traducciones revisado para esa raíz. |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | Detecta carpetas de idiomas heredadas basadas en alias y prepara planes de migración a carpetas canónicas BCP 47. |
| `Config` | `co_op_translator.config.base_config` | Carga `.env` archivos y comprueba si están configurados los proveedores LLM necesarios y los proveedores Vision opcionales. |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | Detecta automáticamente Azure OpenAI, OpenAI o Anthropic, valida las variables de entorno necesarias y comprueba la conectividad de los proveedores. |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | Detecta el proveedor de imágenes seleccionado y comprueba la conectividad para la traducción de imágenes. |