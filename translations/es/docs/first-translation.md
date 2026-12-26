# Traduce, edita y revisa un proyecto pequeño

Empieza con dos archivos Markdown breves y un idioma de destino. Verás dónde se escriben las traducciones, qué ocurre cuando cambia el texto de origen y cómo comprobar el resultado.

## Resultados registrados

El ejemplo se ejecutó el 19 de septiembre de 2026 con Co-op Translator 0.21.0 y Azure OpenAI (`gpt-5-mini`). Los comandos de CLI sin modificar se ejecutaron mediante Click `CliRunner` usando el wheel compilado y las dependencias de Python existentes.

| Paso | Resultado |
| --- | --- |
| Vista previa | Código de salida 0; no se solicitó traducción al modelo |
| Traducción inicial | Código de salida 0; 27,36 segundos |
| Revisión inicial | Código de salida 0 |
| Editar README y revisar | Código de salida 1; se detectó una traducción obsoleta |
| Actualizar traducción | Código de salida 0; 22,17 segundos |
| Revisión después de la actualización | Código de salida 0; sin errores ni advertencias |
| Guía sin cambios | Bytes idénticos antes y después de actualizar README |
| Volver a ejecutar | Códigos hash idénticos para todos los archivos de traducción; código de salida 0 |

Estas son mediciones de ejecuciones individuales, no garantías de rendimiento. Se excluye el tiempo de configuración; no se midió la facturación del proveedor. Una ejecución sin cambios aún puede realizar una comprobación del estado del proveedor.

Examina la [traducción inicial](../../../docs/assets/demo/before.txt), [traducción actualizada](../../../docs/assets/demo/after.txt), [diferencia completa entre traducciones](../../../docs/assets/demo/update.diff), [revisión obsoleta](../../../docs/assets/demo/review-stale.txt), [revisión final](../../../docs/assets/demo/review-after.txt)y los [detalles de la ejecución](../../../docs/assets/demo/results.json). La traducción del archivo completo puede modificar otros textos, como muestra la diferencia registrada. Ambos artefactos de texto conservan el aviso generado.

La revisión humana sigue siendo importante: la actualización registrada usa `[사용 가이드](guide.md)을`; la partícula coreana debería ser `[사용 가이드](guide.md)를`. Los artefactos de texto conservan este resultado tal cual, en lugar de presentar una traducción editada como si fuera la salida del modelo. La revisión estructural se aprueba a pesar de este problema de redacción.

## 1. Prepara una carpeta pequeña

Usa Python 3.11–3.14 y la [configuración del entorno virtual](configuration.md#local-runtime-setup). La versión fijada a continuación reproduce el ejemplo registrado con la versión 0.21.0; no es la versión recomendada para un proyecto nuevo. Para una configuración nueva, sigue la guía de configuración. [Los flujos de trabajo con agentes](agents.md) requieren la versión 0.22.0 o posterior.

Para reproducir este ejemplo, instala la versión registrada:

```bash
python -m pip install co-op-translator==0.21.0
mkdir translation-demo
cd translation-demo
git init
```

Descarga [README.txt](../../../docs/assets/demo/README.txt) y [guide.txt](../../../docs/assets/demo/guide.txt) en esta carpeta y guárdalos como `README.md` y `guide.md`. Son documentos ficticios pequeños; no hace falta instalar ninguna aplicación.

El README incluye un bloque de código y un enlace a `guide.md`. Su oración final es:

```text
Notes are saved locally.
```

Conserva solo estos dos documentos de origen en esta carpeta. Todos los comandos siguientes se ejecutan dentro de `translation-demo` y funcionan en Bash y PowerShell.

## 2. Vista previa sin credenciales

```bash
translate -l "ko" -md --dry-run
```

La vista previa calcula el trabajo de traducción sin llamar a un modelo ni escribir traducciones. Las estimaciones de tokens no son un presupuesto de facturación. La primera ejecución debería identificar ambos archivos Markdown como trabajo nuevo.

## 3. Elige un proveedor y traduce

Configura un proveedor siguiendo la [guía de configuración](configuration.md): Azure OpenAI, OpenAI o Anthropic. La traducción de texto con OpenAI y Anthropic no requiere una cuenta de Azure. Para este ejemplo no se necesitan servicios de imágenes.

Si usas un archivo local `.env` añade `.env` a esta carpeta. Las llamadas de traducción utilizan tu cuenta del proveedor y pueden generar cargos. `.gitignore`。

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Abre `translations/ko/README.md` y `translations/ko/guide.md`. Comprueba la redacción en coreano, el bloque de código y el enlace del README traducido a la guía traducida. La redacción de la salida varía según el modelo.

`co-op-review` comprueba la vigencia, la estructura y los enlaces locales. Un resultado satisfactorio no certifica la precisión lingüística. Resuelve los errores notificados antes de continuar.

Registra en Git la línea base correcta ((configura primero tu identidad de Git si es necesario)):

```bash
git add README.md guide.md translations
git commit -m "Record initial Korean translation"
```

## 4. Cambia el texto de origen

En `README.md`, sustituye `Notes are saved locally.` por:

```text
Notes are saved locally as Markdown files.
```

Deja `guide.md` sin cambios. Luego ejecuta:

```bash
co-op-review -l "ko"
translate -l "ko" -md --dry-run
```

La revisión debería indicar que la traducción de README está obsoleta y finalizar con error. Este es el estado intermedio previsto. La vista previa debería identificar trabajo para el README modificado.

## 5. Actualiza y examina la diferencia

```bash
translate -l "ko" -md
git diff -- README.md translations/ko/README.md
git diff -- translations/ko/guide.md
co-op-review -l "ko"
```

Examina la diferencia real: la CLI predeterminada vuelve a traducir el archivo modificado, por lo que el modelo también puede revisar otros textos de ese archivo. La guía sin cambios no debería presentar diferencias. La revisión ya no debería indicar que README está obsoleto; investiga cualquier otro hallazgo en lugar de ignorarlo.

La conservación de las ediciones humanas de Markdown a nivel de bloque requiere un proveedor opcional de estado de traducción en la [API de Python](api.md). Estos comandos de CLI no lo habilitan.

## 6. Vuelve a ejecutar sin cambios

Confirma los cambios actualizados en el origen y la traducción:

```bash
git add README.md translations
git commit -m "Update Korean translation after source edit"
translate -l "ko" -md
git diff --exit-code -- translations
```

Si las traducciones están actualizadas y la configuración no ha cambiado, el traductor omite los archivos. El comando final de Git no debería mostrar diferencias y debería finalizar correctamente.

## Pasos siguientes

- [Traduce solo un README y abre una solicitud de incorporación de cambios](github-actions.md#your-first-readme-translation-pr).
- [Elige CLI, API de Python o MCP](workflows.md).
- [Informa de un problema de traducción sin programar](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml).