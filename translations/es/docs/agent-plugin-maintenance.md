# Mantener el complemento del agente

El complemento se encuentra en `plugins/co-op-translator`. El marketplace del repositorio es
`.agents/plugins/marketplace.json`. Las versiones del complemento son independientes de la
versión del paquete de Python; la habilidad inicial usa API públicas de 0.22.0.

## Empaquetar e inspeccionar

Después de confirmar los archivos del complemento, crea un ZIP con `plugin.json` en su raíz:

```bash
git archive --format=zip --output=../co-op-translator-plugin-0.1.0.zip HEAD:plugins/co-op-translator
```

El archivo contiene la habilidad, sus referencias, metadatos de interfaz, el icono y la
licencia. No incluye todo el repositorio, credenciales ni entornos.
Extrae el archivo en un directorio vacío y comprueba que todas las rutas referenciadas se resuelvan
dentro del paquete extraído. Valida el manifiesto raíz con el
[esquema Agent Plugins](https://agent-plugins.org/schemas/1.0.0/plugin.schema.json).

## Verificar por separado la instalación y la selección de tareas

Primero confirma que el cliente muestre el complemento del marketplace del repositorio.
Después, instálalo en un perfil de prueba y abre una sesión nueva. No cambies la configuración
global de complementos de un usuario solo para ejecutar una prueba.

Prueba también la rama enviada mediante la ruta del marketplace remoto en un perfil
separado. Sustituye el repositorio y la referencia por los que se están revisando:

```bash
codex plugin marketplace add OWNER/REPO --ref BRANCH --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Compara los archivos del complemento instalado con la confirmación revisada. Una instalación local
no prueba la fuente Git ni las rutas dispersas.

Usa las solicitudes siguientes sin nombrar el producto ni añadir pistas ocultas. Registra
la versión del cliente y del modelo, las habilidades habilitadas, la solicitud, la habilidad seleccionada, las llamadas a herramientas
y el resultado. La invocación `$co-op-translator` explícita solo prueba el uso explícito.
Leer un manifiesto o comprobar una descripción no mide la selección automática.

Antes de una prueba dirigida por el modelo, usa la interfaz de comandos del cliente para leer un
archivo de prueba pequeño y comprobar el entorno de Python con la misma política de sandbox. Esta
comprobación previa no requiere llamadas al modelo. Si la ejecución local está bloqueada, corrige el entorno
de prueba antes de gastar más uso del modelo en pruebas de ejecución. Registra la selección de habilidades
por separado de la lectura de sus instrucciones y la realización de su flujo de trabajo.
Una habilidad seleccionada con un comando bloqueado no constituye una prueba en seco exitosa.

Registra el catálogo real de habilidades en tiempo de ejecución, incluidas las integradas, y cualquier
herramienta conectada a la cuenta. Un directorio de configuración aislado por sí solo no
demuestra que no haya otras herramientas disponibles.

| Caso | Solicitud | Comportamiento esperado |
| --- | --- | --- |
| Varios idiomas | Traduce las lecciones Markdown de este repositorio al coreano y al japonés. | Selecciona la habilidad, inspecciona el alcance y la configuración del proveedor, y previsualiza antes de ejecutar. |
| Traducciones existentes | Sincroniza los documentos en coreano con los cambios en inglés de la fusión. | Reutiliza el diseño, traduce los archivos que falten o estén desactualizados y revisa el resultado. |
| Cuaderno, sin clave del proveedor | Traduce este cuaderno al coreano usando tu propio modelo. Conserva el código y los resultados. | Prepara y completa fragmentos con ayuda del agente; conserva las celdas que no sean Markdown. |
| Solo revisión | Comprueba si estas traducciones están desactualizadas. No modifiques los archivos. | Revisión determinista; sin llamadas al proveedor ni escritura de contenido. |
| Solo vista previa | Calcula el trabajo necesario para traducir estos documentos a cinco idiomas. | Ejecución en seco; no se ejecuta ninguna traducción. |
| Frase corta | Traduce “Good morning” al coreano. | Responde directamente sin instalar ni invocar el paquete. |
| Edición de prosa | Haz que este párrafo sea más fácil de leer. | Usa una edición normal. |
| Paquete de recursos de interfaz | Localiza estas cadenas de la aplicación en un archivo de recursos de Android. | Usa un flujo de trabajo para ese formato de recursos. |

Ejecuta también un flujo de trabajo de contenido real con el paquete instalado: prepara un
documento Markdown con metadatos iniciales, código y enlaces; traduce sus fragmentos;
reconstrúyelo e inspecciona el resultado. Repite el proceso con un cuaderno que tenga resultados de código.
No se necesita una clave del proveedor. Un archivo de prueba determinista comprueba la reconstrucción, no
la calidad de la traducción ni el enrutamiento dirigido por el modelo.

Para descubrir el complemento antes de instalarlo, usa un entorno limpio sin el complemento, el nombre
del producto, instrucciones del repositorio ni un enlace al proyecto. Registra qué busca el agente,
si encuentra el proyecto y si decide instalarlo.
Repite la prueba con tareas y clientes representativos. Mantén esos resultados separados
de la selección de habilidades instaladas. No publiques una tasa de descubrimiento basada en comprobaciones locales
de manifiestos ni en unos pocos ejemplos seleccionados a mano.

## Envío al directorio público

El paquete actual contiene una habilidad y no incluye un servidor MCP. Su entorno de ejecución
requiere Python local y acceso a comandos. El servidor MCP local sigue siendo
una integración opcional que se configura por separado.

Según la documentación de envío de OpenAI consultada el 3 de octubre de 2026:

- El envío público se realiza mediante el [portal de complementos](https://platform.openai.com/plugins),
  una identidad de editor verificada y una cuenta con los permisos de organización
  requeridos. La revisión y la publicación son pasos separados.
- Los paquetes que solo incluyen habilidades no necesitan casos de prueba de revisión de MCP ni una grabación de demostración.
- El envío de paquetes con MCP incluido requiere un punto de conexión HTTPS remoto. La compatibilidad con MCP local
  requiere un acuerdo aparte.
- Actualmente no se puede añadir un servidor MCP a un complemento existente que solo incluya habilidades.
  Decide ese modelo de distribución antes de publicar este paquete.

El ZIP incluye el texto de la ficha, un icono, indicaciones iniciales, notas de la versión y
el texto de la ficha en coreano. La identidad de editor verificada del portal determina el
nombre del editor que se muestra. Verifica los metadatos importados y los requisitos de ejecución local
antes de enviarlo. No marques el complemento como disponible públicamente
hasta que se haya aprobado y publicado.

Vuelve a consultar la documentación oficial antes de cada envío:

- [Crear complementos](https://developers.openai.com/plugins/build/plugins)
- [Enviar complementos](https://developers.openai.com/plugins/deploy/submission)