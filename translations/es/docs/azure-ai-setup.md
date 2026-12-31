# Configuración de Azure AI

Usa esta guía para configurar Azure OpenAI para traducir texto e imágenes o añadir un servicio OCR independiente.

## Migrar desde Azure Vision Image Analysis

!!! warning "Azure Vision Image Analysis 4.0 dejará de estar disponible el 25 de septiembre de 2028"
    Microsoft ha [dejado obsoleto Image Analysis 4.0](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview-image-analysis). Las solicitudes dejarán de funcionar después de su retirada. Para conservar temporalmente este proveedor, establece explícitamente `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision` y conserva las credenciales de Azure AI Service.

A partir de la versión 0.25.0, si no se establece ningún proveedor o está vacío, se selecciona **GPT-6.1 Terra en Azure OpenAI**. Esto envía la imagen completa al recurso de Azure OpenAI configurado, incluso si hay claves OCR independientes. Comprueba tus requisitos de gestión de datos y la implementación antes de actualizar. Esto afecta a `translate -img`, las ejecuciones sin indicadores de tipo de contenido y los flujos de trabajo de API que traducen imágenes. Las ejecuciones que solo contienen texto no se ven afectadas.

Elige una de estas opciones en el archivo de tu proyecto `.env` o en la configuración del paso de traducción `env` en GitHub Actions.

| Proveedor | Establecer `CO_OP_TRANSLATOR_VISION_PROVIDER` en | Qué comprobar |
| --- | --- | --- |
| [GPT-6.1 Terra en Azure OpenAI](#translate-images-with-azure-openai) | `azure_openai` (predeterminado) | Configura tu implementación de Terra. No se necesita una clave ni un punto de conexión OCR independiente. |
| [Document Intelligence Read](#configure-separate-image-ocr) | `azure_document_intelligence` | Conserva tu modelo de texto. Comprueba que el recurso detrás de `AZURE_AI_SERVICE_ENDPOINT` admita Read y que la clave pertenezca a ese recurso. |


La [guía de migración de OCR](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options) de Microsoft enumera Document Intelligence como alternativa. Prueba el nuevo proveedor con una imagen nueva antes de cambiar todo el flujo de trabajo. Las traducciones existentes se pueden reutilizar desde la caché.

## Requisitos previos

- Una suscripción de Azure.
- Permiso para crear o usar recursos de Azure AI e implementaciones de modelos.
- Acceso a los recursos de Azure que necesita el proveedor que elijas.

## Crear un proyecto de Azure AI

1. Abre [Azure AI Foundry](https://ai.azure.com).
2. Crea o selecciona un proyecto.
3. Crea o selecciona un centro de IA para el proyecto.
4. Abre la vista general del proyecto después de crearlo.

## Implementar un modelo de Azure OpenAI

1. En el proyecto, abre **Modelos y puntos de conexión**.
2. Selecciona **Implementar modelo**.
3. Elige `gpt-6.1-terra` para el flujo de trabajo de imágenes predeterminado, o el modelo de texto que prefieras.
4. Implementa el modelo.
5. Anota el punto de conexión, el nombre de la implementación, el nombre del modelo, la clave de API y la versión de API.

!!! note
    La versión de API de Azure OpenAI es independiente de la versión del modelo que se muestra en Azure AI Foundry. Elige una versión de API compatible con tu implementación.

## Traducir imágenes con Azure OpenAI

Cuando `AZURE_OPENAI_MODEL_NAME=gpt-6.1-terra`, las imágenes usan tu implementación de chat. Si usas otro modelo de texto, las imágenes usan de forma predeterminada la implementación llamada `gpt-6.1-terra` en el mismo recurso de Azure. Establece `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` para reemplazar cualquiera de los dos nombres. Para conjuntos de credenciales numerados, usa el sufijo correspondiente, como `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME_1`. Esta configuración nunca cambia la traducción de texto. Co-op Translator no aprovisiona implementaciones ni cambia de proveedor automáticamente.

Usa una implementación compatible con entrada de imágenes, respuestas de objetos JSON y bajo esfuerzo de razonamiento en el punto de conexión Azure OpenAI v1 Chat Completions. En el siguiente ejemplo se usa GPT-6.1 Terra. Reemplaza el nombre de la implementación por el que elegiste en Foundry.

```bash
# Default image provider, no selector required
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Ejecuta `translate -l ko -img --root-dir ./sample-images --concurrency 1` en una carpeta pequeña con imágenes nuevas. Las traducciones existentes se almacenan en caché según el origen, por lo que cambiar de proveedor por sí solo no las actualiza.

- Este modo envía el primer fotograma completo a la implementación de Azure OpenAI configurada. Puedes omitir la configuración de OCR independiente y excluir `AZURE_AI_SERVICE_*`. Conserva la versión de API para la configuración estándar de Azure OpenAI y la comprobación del estado.
- Después de las comprobaciones de inicio, incluida una pequeña prueba con una imagen, una solicitud por imagen y por idioma de destino devuelve el texto de origen, la traducción y los rectángulos. La alternativa a un conjunto de credenciales numerado puede añadir solicitudes. Cada implementación debe admitir las mismas capacidades.
- El renderizador deja intacto el texto que no se modifica. Si los rectángulos faltan, no son válidos o están combinados, o las respuestas están incompletas, la imagen falla antes de guardarse. Una lista vacía explícita conserva el original.
- Revisa los resultados antes de publicarlos. Las etiquetas pequeñas, el texto girado, las frases con saltos de línea y los iconos cercanos pueden quedar mal ubicados aunque las palabras sean correctas.

## Configurar OCR de imágenes independiente

La traducción de imágenes extrae texto y polígonos en píxeles, traduce el texto y luego vuelve a renderizar las líneas traducidas en la imagen de origen. No regenera la imagen completa.

Para usar OCR independiente de forma opcional, usa **Document Intelligence Read** con la versión de API `2024-11-30`. Usa un recurso de Document Intelligence o un recurso de Azure AI Services de Foundry/que admita esta API. Selecciónalo con `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`. Las credenciales de OCR usan las mismas `AZURE_AI_SERVICE_*` variables que se indican a continuación, incluidos los conjuntos alternativos numerados.

Las imágenes PNG, JPEG y WebP de origen se normalizan a PNG para el OCR sin cambiar la cuadrícula de píxeles del renderizador. Al igual que con el renderizador existente, solo se traduce el primer fotograma de una imagen animada.

Al seleccionar Document Intelligence, se comprueba directamente la conectividad con Read.

En tu proyecto de Azure AI, busca la clave y el punto de conexión de Azure AI Services.

![Buscar información del servicio Azure AI](../../../docs/assets/find-azure-ai-info.png)

Anota:

- Punto de conexión de Azure AI Service
- Clave de API de Azure AI Service

## Variables de entorno

Añade las credenciales a tu archivo `.env` o a los secretos de CI.

```bash
# Separate OCR with Document Intelligence Read
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"

# Example text provider for translating extracted lines
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

El modelo de texto sigue siendo configurable: Terra es un ejemplo, no un requisito fijo. Para usar Luna, establece las variables del modelo y de la implementación en una implementación de Luna disponible. La implementación seleccionada debe admitir resultados de traducción estructurados y conservar una salida por cada línea de OCR.

También puedes mantener `azure_openai` seleccionado y configurar las mismas credenciales `AZURE_AI_SERVICE_*` como alternativa. Si Azure OpenAI devuelve una respuesta de imagen no válida o truncada, Co-op Translator vuelve a intentarlo solo para esa imagen e idioma con Document Intelligence Read y traduce las líneas extraídas en pequeños lotes. Si no hay credenciales de OCR, se informa del error de respuesta original.

Primero ejecuta una traducción pequeña que solo incluya imágenes:

```bash
translate -l ko -img --root-dir ./sample-images --concurrency 1
```

Las imágenes fallidas se notifican como errores con un código de salida de CLI distinto de cero para indicar un fallo parcial. No se sustituyen por copias del original que aparenten ser correctas y se vuelven a intentar en la siguiente ejecución. Las imágenes procesadas correctamente sin texto reconocido pueden conservar el original. Los metadatos de imágenes creados antes de registrar explícitamente el estado de éxito se vuelven a procesar una vez, ya que los metadatos antiguos podrían describir una alternativa fallida que usó la imagen original.

Co-op Translator también admite conjuntos alternativos opcionales de credenciales. Duplica un conjunto completo de proveedor con sufijos como `_1` o `_2`; todas las variables de un conjunto alternativo deben tener el mismo sufijo.

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"
```

## Siguientes pasos

- Vuelve a [Configuración](configuration.md) para configurar las variables de entorno locales o de CI.
- Consulta la [Referencia de CLI](cli.md) para ver los comandos de traducción.
- Usa [GitHub Actions](github-actions.md) para automatizar las solicitudes de cambios de traducción.