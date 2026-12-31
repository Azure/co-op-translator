# Contribuir a Co-op Translator

## Tu primera contribución: no necesitas programar

¿Conoces un idioma y has detectado un problema de traducción? Puedes ayudar sin instalar Python, configurar una API ni escribir un prompt.

Abre un [informe de comentarios sobre la traducción](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml) y comparte:

1. ¿Qué idioma estás revisando?
2. ¿Dónde encontraste el problema? Incluye un enlace al documento y la sección.
3. ¿Qué dicen el texto original y la traducción actual?
4. ¿Qué cambiarías y por qué? Si no estás seguro, describe qué resulta confuso.

También puedes revisar la sugerencia de otra persona: explica si conserva el significado, proporciona contexto y menciona diferencias regionales o terminológicas. Un pequeño ejemplo es suficiente para empezar. Usa fragmentos públicos y no incluyas credenciales ni documentos privados.

Para una corrección de redacción específica de un curso, sigue el proceso de contribución de ese curso. Si se trata de un comportamiento de traducción recurrente, una estructura defectuosa o una regla lingüística reutilizable, repórtalo aquí y enlaza cualquier incidencia relacionada con el curso en lugar de copiar toda la conversación. Si no estás seguro, dilo; los responsables del mantenimiento pueden ayudarte a determinar el alcance.

Consulta [Contribuir con mejoras lingüísticas](docs/language-contributions.md) para ver un informe de la comunidad japonesa y el ejemplo existente de una regla lingüística. Informar y revisar ejemplos son contribuciones valiosas, aunque no envíes un cambio de código. Al describir las correcciones resultantes, los responsables del mantenimiento deben reconocer a quienes informaron y revisaron los problemas.

## Acuerdo para las solicitudes de incorporación de cambios

Este proyecto agradece las contribuciones y sugerencias. La mayoría de las contribuciones requieren que aceptes un
Acuerdo de licencia de colaborador (CLA) en el que declaras que tienes derecho a otorgarnos, y de hecho nos otorgas,
los derechos para usar tu contribución. Para obtener más detalles, visita https://cla.opensource.microsoft.com.

Cuando envíes una solicitud de incorporación de cambios, un bot de CLA determinará automáticamente si debes proporcionar
un CLA y marcará la solicitud de incorporación de cambios según corresponda (por ejemplo, comprobación de estado o comentario). Solo tienes que seguir las instrucciones
que proporcione el bot. Solo tendrás que hacerlo una vez para todos los repositorios que utilicen nuestro CLA.

## Configuración del entorno de desarrollo

Para configurar el entorno de desarrollo de este proyecto, recomendamos usar Poetry para administrar las dependencias. Usamos `pyproject.toml` para administrar las dependencias del proyecto y, por lo tanto, debes usar Poetry para instalarlas.

### Crear un entorno virtual

#### Con pip

```bash
python -m venv .venv
```

#### Con Poetry

Poetry crea y administra el entorno virtual del proyecto al instalar las dependencias:

```bash
poetry install
```

### Activar el entorno virtual

#### Tanto con pip como con Poetry

- Windows:

    ```bash
    .venv\Scripts\activate.bat
    ```

- Mac/Linux:

    ```bash
    source .venv/bin/activate
    ```

#### Con Poetry

```bash
poetry shell
```

### Instalar el paquete y los paquetes necesarios

#### Con Poetry (desde pyproject.toml)

```bash
poetry install
```

### Pruebas manuales

Antes de enviar una solicitud de incorporación de cambios, es importante probar la funcionalidad de traducción con documentación real:

1. Crea un directorio de prueba en el directorio raíz:
    ```bash
    mkdir test_docs
    ```

2. Copia en el directorio de prueba documentación Markdown e imágenes que quieras traducir. Por ejemplo:
    ```bash
    cp /path/to/your/docs/*.md test_docs/
    cp /path/to/your/images/*.png test_docs/
    ```

3. Instala el paquete localmente:
    ```bash
    pip install -e .
    ```

4. Ejecuta Co-op Translator con tus documentos de prueba:
    ```bash
    python -m co_op_translator --language-codes ko --root-dir test_docs
    ```

5. Revisa los archivos traducidos en `test_docs/translations` y `test_docs/translated_images` para verificar lo siguiente:
   - La calidad de la traducción
   - Que los comentarios de metadatos sean correctos
   - Que se conserve la estructura Markdown original
   - Que los enlaces y las imágenes funcionen correctamente

Estas pruebas manuales ayudan a garantizar que tus cambios funcionen bien en situaciones reales.

### Variables de entorno

1. Crea un archivo `.env` en el directorio raíz copiando el archivo proporcionado `.env.template` .
1. Completa las variables de entorno siguiendo las indicaciones.

> [!TIP]
>
> ### Opciones adicionales para el entorno de desarrollo
>
> Además de ejecutar el proyecto localmente, también puedes usar GitHub Codespaces o VS Code Dev Containers como alternativa para configurar el entorno de desarrollo.
>
> #### GitHub Codespaces
>
> Puedes ejecutar estos ejemplos virtualmente con GitHub Codespaces; no se requiere ninguna configuración adicional.
>
> El botón abrirá una instancia de VS Code basada en la web en tu navegador:
>
> 1. Abre la plantilla (esto puede tardar varios minutos):
>
>     [![Abrir en GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/azure/co-op-translator)
>
> #### Ejecución local con VS Code Dev Containers
>
> ⚠️ Esta opción solo funcionará si Docker Desktop tiene asignados al menos 16 GB de RAM. Si tienes menos de 16 GB de RAM, puedes probar la opción de [GitHub Codespaces](#github-codespaces) o [configurarlo localmente](#development-environment-setup).
>
> Otra opción relacionada es VS Code Dev Containers, que abrirá el proyecto en tu VS Code local mediante la [extensión Dev Containers](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers):
>
> 1. Inicia Docker Desktop (instálalo si aún no lo has hecho)
> 2. Abre el proyecto:
>
>    [![Abrir en Dev Containers](https://img.shields.io/static/v1?style=for-the-badge&label=Dev%20Containers&message=Open&color=blue&logo=visualstudiocode)](https://vscode.dev/redirect?url=vscode://ms-vscode-remote.remote-containers/cloneInVolume?url=https://github.com/azure/co-op-translator)


### Estilo de código

Usamos [Black](https://github.com/psf/black) como formateador de código Python para mantener un estilo uniforme en todo el proyecto. Black es un formateador de código estricto que reformatea automáticamente el código Python para ajustarlo al estilo de Black.

Para módulos que vuelven a exportar paquetes, como `__init__.py`, prefiere las importaciones explícitas y una lista explícita de `__all__` en lugar de importaciones comodín.

#### Configuración

La configuración de Black se especifica en nuestro `pyproject.toml`:

```toml
[tool.black]
line-length = 88
target-version = ['py311']
include = '\.pyi?$'
```

#### Instalar Black

Puedes instalar Black con Poetry (recomendado) o con pip:

##### Con Poetry

Black se instala automáticamente al configurar el entorno de desarrollo:
```bash
poetry install
```

##### Con pip

Si usas pip, puedes instalar Black directamente:
```bash
pip install black
```

#### Usar Black

##### Con Poetry

1. Formatea todos los archivos Python del proyecto:
    ```bash
    poetry run black .
    ```

2. Formatea un archivo o directorio específico:
    ```bash
    poetry run black path/to/file_or_directory
    ```

##### Con pip

1. Formatea todos los archivos Python del proyecto:
    ```bash
    black .
    ```

2. Formatea un archivo o directorio específico:
    ```bash
    black path/to/file_or_directory
    ```

> [!TIP]
> Recomendamos configurar tu editor para que formatee automáticamente el código con Black al guardar. La mayoría de los editores modernos admiten esta función mediante extensiones o complementos.

## Ejecutar Co-op Translator

Para ejecutar Co-op Translator con Poetry en tu entorno, sigue estos pasos:

1. Ve al directorio donde quieras realizar pruebas de traducción o crea una carpeta temporal para las pruebas.

2. Ejecuta el siguiente comando. Sustituye `-l ko` por el código del idioma al que quieras traducir. La opción `-d` indica el modo de depuración.

    ```bash
    poetry run co-op-translator translate -l ko -d
    ```

> [!NOTE]
> Asegúrate de que tu entorno de Poetry esté activado (poetry shell) antes de ejecutar el comando.

## Contribuir con un nuevo idioma

Agradecemos las contribuciones que añadan compatibilidad con nuevos idiomas. Antes de abrir una solicitud de incorporación de cambios, completa los siguientes pasos para facilitar la revisión.

1. Añade el idioma a la asignación de fuentes
   - Edita `src/co_op_translator/fonts/font_language_mappings.yml`
   - Añade una entrada con:
     - `code`: código de idioma similar a ISO (por ejemplo, `vi`)
     - `name`: nombre para mostrar fácil de entender
     - `font`: una fuente incluida en `src/co_op_translator/fonts/` que admita el sistema de escritura
     - `rtl`: `true` si se escribe de derecha a izquierda; en caso contrario, `false`

2. Incluye los archivos de fuentes necesarios (si es necesario)
   - Si se necesita una fuente nueva, verifica que su licencia sea compatible con la distribución de código abierto
   - Añade el archivo de fuente a `src/co_op_translator/fonts/`

3. Verificación local
   - Ejecuta traducciones para una pequeña muestra (Markdown, imágenes y notebooks, según corresponda)
   - Verifica que el resultado se muestre correctamente, incluidas las fuentes y cualquier diseño de derecha a izquierda, si corresponde

4. Actualiza la documentación
   - Asegúrate de que el idioma aparezca en `docs/supported-languages.md`
   - No es necesario modificar `docs/readme-languages-template.md` ; se genera a partir de la lista de idiomas admitidos

5. Abre una solicitud de incorporación de cambios
   - Describe el idioma añadido y cualquier consideración sobre las/licencias de fuentes
   - Adjunta capturas de pantalla de los resultados renderizados, si es posible

Ejemplo de entrada YAML:

```yaml
new_lang(code):
  name: "New Language"
  font: "NotoSans-Medium.ttf"
  rtl: false
```

### Prueba el nuevo idioma

Puedes probar el nuevo idioma ejecutando el siguiente comando:

```bash
# Create and activate a virtual environment
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
# Install the development package
pip install -e .
# Run the translation
translate -l "new_lang"
```

## Responsables del mantenimiento

### Estrategia de mensajes de confirmación y combinación

Para garantizar la coherencia y claridad del historial de confirmaciones del proyecto, seguimos un formato específico para los mensajes de confirmación **del mensaje de confirmación final** al usar la estrategia de **combinar mediante Squash** .

Cuando se combina una solicitud de incorporación de cambios ((PR)) , las confirmaciones individuales se condensan en una sola. El mensaje de confirmación final debe seguir el formato que se indica a continuación para mantener un historial limpio y coherente.

#### Formato del mensaje de confirmación (para combinar mediante squash)

Usamos el siguiente formato para los mensajes de confirmación:

```bash
<type>: <description> (#<PR number>)
```

- **tipo**: Indica la categoría de la confirmación. Usamos los siguientes tipos:
  - `Docs`: Para actualizaciones de documentación.
  - `Build`: Para cambios relacionados con el sistema de compilación o las dependencias, incluidas las actualizaciones de archivos de configuración, flujos de trabajo de CI o el Dockerfile.
  - `Core`: Para modificaciones de la funcionalidad principal o las características del proyecto, especialmente las que afectan a archivos del `src/co_op_translator/core` directorio.

- **descripción**: Un resumen conciso del cambio.
- **número de PR**: El número de la solicitud de incorporación de cambios asociada con la confirmación.

**Ejemplos**:

- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

> [!NOTE]
> Actualmente, los prefijos **`Docs`**, **`Core`**, y **`Build`** se añaden automáticamente a los títulos de las solicitudes de incorporación de cambios según las etiquetas aplicadas al código fuente modificado. Si se aplica la etiqueta correcta, normalmente no tienes que actualizar manualmente el título de la solicitud. Solo debes verificar que todo esté correcto y que el prefijo se haya generado adecuadamente.

#### Estrategia de combinación

Usamos **combinar mediante Squash** como estrategia predeterminada para las solicitudes de incorporación de cambios. Esta estrategia garantiza que los mensajes de confirmación sigan nuestro formato, aunque las confirmaciones individuales no lo hagan.

**Motivos**:

- Un historial del proyecto limpio y lineal.
- Coherencia en los mensajes de confirmación.
- Menos ruido por confirmaciones menores (por ejemplo, «corregir errata»).

Al combinar, asegúrate de que el mensaje de confirmación final siga el formato descrito anteriormente.

**Ejemplo de combinación mediante Squash**
Si una solicitud de incorporación de cambios contiene las siguientes confirmaciones:

- `fix typo`
- `update README`
- `adjust formatting`

Deben condensarse en:
`Docs: Improve documentation clarity and formatting (#65)`

### Proceso de publicación

En esta sección se describe la manera más sencilla para que los responsables del mantenimiento publiquen una nueva versión de Co-op Translator.

#### 1. Actualiza la versión en `pyproject.toml`

1. Decide cuál será el siguiente número de versión (seguimos el versionado semántico: `MAJOR.MINOR.PATCH`).
2. Edita `pyproject.toml` y actualiza el campo `version` en `[tool.poetry]`.
3. Abre una solicitud de incorporación de cambios específica que solo modifique la versión (y cualquier archivo de metadatos de bloqueo que se actualice automáticamente/si está presente).
4. Después de la revisión, usa **combinar mediante Squash** y asegúrate de que el mensaje de confirmación final siga el formato descrito anteriormente.

#### 2. Crea una publicación de GitHub

Antes de realizar la primera publicación confiable desde este repositorio, configura la publicación confiable de PyPI para el proyecto, de modo que el flujo de trabajo de GitHub Actions pueda intercambiar la identidad OIDC de GitHub por una carga a PyPI. Esto sustituye los tokens de API específicos del repositorio en el flujo de trabajo de publicación.

1. Ve a la página del repositorio en GitHub y abre **Publicaciones** → **Crear una nueva publicación**.
2. Crea una etiqueta nueva (por ejemplo, `v0.13.0`) desde la rama `main` .
3. Establece el título de la publicación para que coincida con la versión (por ejemplo, `v0.13.0`).
4. Haz clic en **Generar notas de la versión** para rellenar automáticamente el registro de cambios.
5. Opcionalmente, edita el texto (por ejemplo, para destacar los idiomas recién admitidos o los cambios importantes).
6. Publica la versión.
7. Confirma que el flujo de trabajo de publicación de PyPI se complete correctamente y que el nuevo paquete aparezca en la página del proyecto.