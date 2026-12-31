# GitHub Actions

Usa GitHub Actions cuando quieras que un repositorio traduzca automáticamente la documentación modificada y abra una solicitud de incorporación de cambios con los resultados generados.

Empieza con la configuración estándar `GITHUB_TOKEN` incluida para repositorios de organizaciones cuando la política lo permita. Consulta [Configuración de GitHub App](#github-app-setup) si tu organización requiere una identidad de App o necesitas ejecuciones automáticas de flujos de trabajo posteriores.

**Ediciones humanas:** estos flujos de trabajo vuelven a traducir por completo los archivos de origen modificados y pueden sobrescribir el texto editado en sus traducciones. Revisa cada solicitud de incorporación de cambios antes de fusionarla. Para conservar a nivel de bloques de Markdown las ediciones aceptadas, se requiere una integración personalizada con el proveedor del estado de traducción de la API de [Python](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Tu primera solicitud de incorporación de cambios de traducción del README

Empieza con un archivo `README.md` raíz y un idioma de destino. Este flujo de trabajo solo traduce Markdown, por lo que no se requiere Azure AI Vision.

1. Copia [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([consulta la plantilla en GitHub](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) en `.github/workflows/translate-readme.yml` el repositorio que quieras traducir y confírmalo en la rama predeterminada de ese repositorio. La plantilla usa la acción raíz de `Azure/co-op-translator@main`, que instala la CLI desde la misma referencia de origen. Fija una confirmación revisada para obtener ejecuciones reproducibles.
2. Abre **Acciones > Traducir README > Ejecutar flujo de trabajo**, elige un idioma y deja marcada la opción **Solo vista previa** . Revisa la estimación de tokens en el paso de vista previa. La vista previa no llama a proveedores de modelos, no escribe traducciones ni crea una solicitud de incorporación de cambios.
3. Añade los secretos de un [proveedor de texto](#prerequisites)y habilita la opción **Permitir que GitHub Actions cree y apruebe solicitudes de incorporación de cambios** en **Configuración > Acciones > General**. La plantilla solicita `contents: write` y `pull-requests: write` para su trabajo; no tienes que cambiar los permisos predeterminados de todos los flujos de trabajo. Si la política de la organización bloquea estos permisos o esta opción, consulta con un administrador acerca de una [GitHub App](#github-app-setup).
4. Vuelve a ejecutar el flujo de trabajo con la opción **Solo vista previa** desmarcada. Se realiza una vista previa, se traduce, se ejecuta `co-op-review --readme-only`y se crea o actualiza una solicitud de incorporación de cambios de traducción solo si la traducción y la revisión se completan correctamente. El resumen del flujo de trabajo incluye un enlace a la solicitud.
5. Revisa el texto y los cambios en los archivos de la solicitud de incorporación de cambios y fusiónala cuando esté lista. El flujo de trabajo no la fusiona automáticamente.

La solicitud de incorporación de cambios contiene solo `translations/<language>/README.md` y su archivo de metadatos de idioma. El README de origen permanece sin cambios y los enlaces a otros documentos siguen apuntando a los documentos de origen. El cuerpo de la solicitud enumera los archivos modificados y los resultados de la revisión estructural. Si la traducción o la revisión falla, inspecciona el resumen del flujo de trabajo y los registros del paso fallido; no se crea ninguna solicitud de incorporación de cambios. Si no hay cambios, no hace falta crear otra solicitud.

**Nota sobre organizaciones y CI:** Una GitHub App es opcional, no un requisito por pertenecer a una organización. Con `GITHUB_TOKEN`, los flujos de trabajo de solicitudes de incorporación de cambios para abrir, actualizar o reabrir una solicitud requieren que un usuario con acceso de escritura seleccione **Aprobar la ejecución de los flujos de trabajo**. Los flujos de trabajo de inserción no se activan con este token. Para CI posterior desatendida, consulta [Configuración de GitHub App](#github-app-setup) y las [reglas de activación de flujos de trabajo de GitHub](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## Requisitos previos

Antes de crear el flujo de trabajo, configura los secretos del servicio de IA que necesite tu ejecución de traducción.

La traducción de texto requiere un proveedor de modelos de lenguaje:

- Azure OpenAI: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI: `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`, además de `OPENAI_ORG_ID` opcionales y `OPENAI_BASE_URL`
- Anthropic: `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`, además de `ANTHROPIC_BASE_URL`

opcionales. La traducción de imágenes usa GPT-6.1 Terra de forma predeterminada. [Consulta los pasos de migración](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) antes de actualizar flujos de trabajo que no incluyan `CO_OP_TRANSLATOR_VISION_PROVIDER`. Configura el proveedor en el paso de traducción `env` para sustituirlo.

- `azure_document_intelligence` usa `AZURE_AI_SERVICE_API_KEY` y `AZURE_AI_SERVICE_ENDPOINT` los secretos junto con tu proveedor de texto.
- `azure_openai` (predeterminado) usa los secretos de Azure OpenAI anteriores. Configura `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` para una implementación personalizada de Terra, independiente del modelo de chat.
- `azure_computer_vision` está obsoleto. Image Analysis 4.0 dejará de estar disponible el 25 de septiembre de 2028.

Consulta [Configuración](configuration.md) y [Configuración de Azure AI](azure-ai-setup.md) para ver los detalles de la configuración local.

## Configuración estándar

Después de probar el flujo de trabajo del README, usa esta configuración para traducir los archivos Markdown de un repositorio a varios idiomas. Ejecuta una revisión de Markdown antes de abrir una solicitud de incorporación de cambios y no requiere Azure AI Vision.

### Paso 1: Añadir secretos al repositorio

En el repositorio de destino, abre **Configuración** > **Secretos y variables** > **Acciones**, y añade los secretos del proveedor que usará tu flujo de trabajo.

![Selecciona Secretos de Actions](../../../docs/assets/github-actions/select-setting-action.png)

### Paso 2: Habilitar los permisos del flujo de trabajo

Abre **Configuración** > **Acciones** > **General**.

En **Permisos del flujo de trabajo**:

1. habilita **Permitir que GitHub Actions cree y apruebe solicitudes de incorporación de cambios**.
2. Guarda la configuración.

El trabajo siguiente solicita explícitamente `contents: write` y `pull-requests: write` . Mantén sin cambios los permisos predeterminados del flujo de trabajo del repositorio. Si la política de la organización bloquea la creación de solicitudes de incorporación de cambios, consulta con un administrador acerca de una [GitHub App](#github-app-setup).

### Paso 3: Añadir el flujo de trabajo

Crea `.github/workflows/co-op-translator.yml`:

```yaml
name: Co-op Translator

on:
  push:
    branches:
      - main

jobs:
  co-op-translator:
    runs-on: ubuntu-latest
    env:
      TARGET_LANGUAGES: "es fr de"

    permissions:
      contents: write
      pull-requests: write

    steps:
      - name: Checkout repository
        uses: actions/checkout@v4
        with:
          fetch-depth: 0

      - name: Set up Python
        uses: actions/setup-python@v7
        with:
          python-version: "3.11"

      - name: Install Co-op Translator
        run: |
          python -m pip install --upgrade pip
          pip install co-op-translator

      - name: Run Co-op Translator
        env:
          PYTHONIOENCODING: utf-8
          AZURE_OPENAI_API_KEY: ${{ secrets.AZURE_OPENAI_API_KEY }}
          AZURE_OPENAI_ENDPOINT: ${{ secrets.AZURE_OPENAI_ENDPOINT }}
          AZURE_OPENAI_MODEL_NAME: ${{ secrets.AZURE_OPENAI_MODEL_NAME }}
          AZURE_OPENAI_CHAT_DEPLOYMENT_NAME: ${{ secrets.AZURE_OPENAI_CHAT_DEPLOYMENT_NAME }}
          AZURE_OPENAI_API_VERSION: ${{ secrets.AZURE_OPENAI_API_VERSION }}
          OPENAI_API_KEY: ${{ secrets.OPENAI_API_KEY }}
          OPENAI_ORG_ID: ${{ secrets.OPENAI_ORG_ID }}
          OPENAI_CHAT_MODEL_ID: ${{ secrets.OPENAI_CHAT_MODEL_ID }}
          OPENAI_BASE_URL: ${{ secrets.OPENAI_BASE_URL }}
          ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
          ANTHROPIC_MODEL: ${{ secrets.ANTHROPIC_MODEL }}
          ANTHROPIC_BASE_URL: ${{ secrets.ANTHROPIC_BASE_URL }}
        run: |
          translate -l "$TARGET_LANGUAGES" -md -y

      - name: Review Markdown translations
        run: |
          python - <<'PY'
          import os
          from co_op_translator.api import run_review

          run_review(
              language_codes=os.environ["TARGET_LANGUAGES"].split(),
              markdown=True,
              notebook=False,
              output_format="github",
          )
          PY

      - name: Create Pull Request with translations
        uses: peter-evans/create-pull-request@v5
        with:
          token: ${{ secrets.GITHUB_TOKEN }}
          commit-message: "Update translations via Co-op Translator"
          title: "Update translations via Co-op Translator"
          body: |
            This PR updates translations for recent changes to the main branch.
            Markdown structure, freshness, and local links were reviewed.
            Review translation wording before merging.

            Generated by Co-op Translator.
          branch: update-translations
          base: main
          labels: translation, automated-pr
          delete-branch: true
          add-paths: |
            translations/
```

Cambia `TARGET_LANGUAGES` a los idiomas que necesite tu proyecto. La revisión usa la API de Python para comprobar solo Markdown, igual que el paso de traducción. Un error de traducción o revisión detiene el trabajo antes de crear la solicitud de incorporación de cambios. El flujo de trabajo no la fusiona automáticamente. En repositorios grandes, añade un `paths:` filtro en `on.push` para que el flujo de trabajo solo se ejecute cuando cambie la documentación.

### Opcional: cuadernos e imágenes

Para los cuadernos, añade `-nb` al comando de traducción y configura `notebook=True` en el paso de revisión. Para el texto de las imágenes, pasa el [selector de proveedor y los secretos necesarios](#prerequisites) en el paso de traducción `env`, añade `-img` al comando y añade `translated_images/` al paso de solicitud de incorporación de cambios `add-paths`. Revisa visualmente las imágenes traducidas; la revisión determinista no certifica el texto de las imágenes ni la precisión lingüística.

## Configuración de GitHub App

Usa una GitHub App aprobada cuando tu organización requiera una identidad de App o cuando la solicitud de incorporación de cambios generada deba activar CI posterior sin el paso de `GITHUB_TOKEN` aprobación. Una App no elude la política de la organización; los administradores siguen controlando su instalación y sus permisos.

### Paso 1: Crear o instalar una GitHub App

Usa una App proporcionada por la organización, si está disponible, o crea una con acceso de lectura y/escritura a **Contenidos** y **Solicitudes de incorporación de cambios**. Instálala en el repositorio de destino con las aprobaciones de la organización que sean necesarias.

Guarda:

- ID de la App
- Contenido de la clave privada

Guárdalos como secretos del repositorio:

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### Paso 2: Generar un token de App

Añade este paso justo antes del paso existente de solicitud de incorporación de cambios. Para la plantilla del README, usa la misma condición de éxito para que las vistas previas y las traducciones fallidas no soliciten un token de App:

```yaml
      - name: Authenticate GitHub App
        id: generate_token
        if: ${{ !inputs.preview && steps.translate.outcome == 'success' && steps.review.outcome == 'success' }}
        uses: actions/create-github-app-token@v2
        with:
          app-id: ${{ secrets.GH_APP_ID }}
          private-key: ${{ secrets.GH_APP_PRIVATE_KEY }}
          permission-contents: write
          permission-pull-requests: write
```

Luego cambia solo la entrada `token` del paso existente de solicitud de incorporación de cambios a `${{ steps.generate_token.outputs.token }}`. Mantén sin cambios su condición de éxito, rama, cuerpo de la solicitud y `add-paths` . De forma predeterminada, el token se limita al repositorio actual. Al adaptar la configuración estándar en vez de la plantilla del README, omite lo anterior: ese flujo de trabajo usa la condición de éxito predeterminada, por lo que la creación del token y de la solicitud de incorporación de cambios solo se ejecuta si la traducción y la revisión se completan correctamente. `if` sin cambios.

Consulta la [acción create-github-app-token](https://github.com/actions/create-github-app-token/tree/v2) oficial para obtener información sobre la instalación y los permisos del token.

## Límites de los ejecutores

Los ejecutores alojados en GitHub tienen una duración máxima de trabajo. Los repositorios grandes o muchos idiomas de destino pueden superar ese límite.

Para cargas de trabajo de traducción grandes:

- Traduce menos idiomas por ejecución.
- Usa indicadores de contenido como `-md`, `-nb`, o `-img`.
- Usa un ejecutor autohospedado si el tamaño del repositorio o la latencia del modelo hacen que los ejecutores alojados no sean fiables.

## Revisión en CI

Usa `co-op-review` cuando una solicitud de incorporación de cambios deba validar las traducciones generadas sin llamar a proveedores de LLM o Vision.

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` es un comando de revisión determinista en versión beta. Sus comprobaciones y el esquema de salida pueden cambiar, pero está diseñado para ser seguro en CI porque no escribe archivos ni llama a proveedores de modelos.