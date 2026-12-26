# Usar Co-op Translator con un agente de IA

Traducir la documentación del repositorio y mantenerla actualizada a medida que cambia el contenido de origen.
La habilidad de Co-op Translator proporciona a un agente los pasos para inspeccionar el alcance, obtener una vista previa
del trabajo, traducir y comprobar el resultado.

## Cuándo usarla

| Solicitud | ¿Usar Co-op Translator? |
| --- | --- |
| Traducir lecciones Markdown vinculadas a varios idiomas | Sí: conservar la estructura del repositorio y revisar el resultado. |
| Actualizar las traducciones existentes después de una fusión | Sí: detectar archivos faltantes o desactualizados y omitir las traducciones que no hayan cambiado. |
| Traducir un cuaderno conservando las celdas de código y los resultados | Sí: usar la API de contenido asistido por agentes o un proveedor configurado. |
| Comprobar la vigencia de las traducciones sin realizar llamadas al modelo | Sí: ejecutar una revisión determinista. |
| Traducir una frase breve en el chat | Por lo general, no se necesita ninguna herramienta. |
| Localizar cadenas de la interfaz de usuario de una aplicación en paquetes de recursos | Usar un flujo de trabajo para ese formato de recursos. |

No existe un umbral fijo de tamaño de documento. Las señales útiles son varios
archivos o idiomas, enlaces y código que deban conservarse durante la traducción, y actualizaciones
repetidas. Incluso un repositorio pequeño puede beneficiarse de la sincronización.

## Instalar la habilidad

El paquete está en
[`plugins/co-op-translator`](https://github.com/Azure/co-op-translator/tree/main/plugins/co-op-translator).
Contiene un manifiesto de complemento portátil y una habilidad. Requiere un agente con
acceso a archivos locales y comandos. No incluye Python, credenciales de modelos ni
un servidor MCP.

### Complemento de Codex

Desde una copia de trabajo que contenga el complemento, registra su marketplace e instálalo:

```bash
codex plugin marketplace add .
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Cuando el paquete esté disponible en la rama predeterminada del repositorio upstream, se puede usar una instalación remota
de esta manera:

```bash
codex plugin marketplace add Azure/co-op-translator --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
```

Las rutas dispersas limitan la copia de trabajo al marketplace y a los archivos del complemento. Añade
`--ref <branch-or-tag>` al probar un paquete antes de que llegue a la rama
predeterminada.

Abre una nueva sesión del agente después de la instalación. En un cliente de escritorio compatible,
el marketplace del repositorio también muestra el complemento en el explorador de complementos.
Si los cambios no aparecen, vuelve a cargar el cliente como se describe en la documentación de complementos.

### Otros clientes compatibles con Agent Skills

Copia el `plugins/co-op-translator/skills/co-op-translator` directorio completo
en una ubicación de habilidades compatible con tu cliente. Mantén `references/` junto a
`SKILL.md`. Sigue las instrucciones de instalación del cliente; colocar una habilidad
en algún lugar de un repositorio no garantiza que el cliente la cargue.

Para los clientes que usan MCP, el [servidor MCP](mcp.md) existente ofrece las mismas
API de traducción. Configúralo por separado si quieres realizar llamadas a herramientas en lugar de
usar comandos locales de Python.

## Pedir al agente que traduzca

Para un primer uso explícito con el complemento de Codex:

```text
Use $co-op-translator:co-op-translator to translate this repository's Markdown
docs into Korean and Japanese. Preview the work, run the translation, and check
the results.
```

Codex identifica las habilidades de complementos como `plugin-name:skill-name`. Si copiaste la
habilidad independiente, su nombre es `co-op-translator`. Usa el nombre que aparece en el selector de habilidades
de tu cliente.

Luego, prueba una solicitud sin el nombre del producto:

```text
The English docs changed after the merge. Sync the existing Korean and Japanese
translations and show any remaining issues.
```

La habilidad permite la invocación implícita. Que se seleccione depende del
anfitrión, la solicitud y las demás habilidades disponibles. La instalación hace que la habilidad esté
disponible; no garantiza que se seleccione en cada solicitud de traducción.

## Elegir quién realiza las llamadas al modelo

| Modo | Qué ocurre | Credenciales |
| --- | --- | --- |
| Lote del repositorio | Co-op Translator detecta archivos, llama a un proveedor y escribe las traducciones y los metadatos de vigencia. | [Azure OpenAI, OpenAI o Anthropic](configuration.md) |
| Contenido asistido por agentes | El agente anfitrión traduce fragmentos preparados de Markdown o cuadernos; Co-op Translator reconstruye el contenido. | No se necesita una clave de LLM independiente para Co-op Translator |
| Revisión o ejecución de prueba | Co-op Translator comprueba archivos locales o calcula el trabajo necesario. | No se necesitan credenciales de proveedor |

Una suscripción de agente no proporciona credenciales de proveedor para los lotes del
repositorio. El contenido asistido por agentes no crea metadatos de sincronización del repositorio.
La traducción asistida por agentes sigue consumiendo el uso de modelos del agente anfitrión.
Los lotes del repositorio usan la facturación y la cuota del proveedor configurado. Las revisiones y
las ejecuciones de prueba no realizan llamadas a modelos de traducción, aunque pedirle a un agente que las ejecute
sigue consumiendo su cuota.
La traducción de texto en imágenes usa el [proveedor de imágenes configurado](configuration.md#azure-ai-vision). Consulta los ejemplos de [API](api.md) y [MCP](mcp.md) para conocer los contratos exactos.

La sincronización normal vuelve a traducir los archivos desactualizados y puede sobrescribir texto aprobado
por personas. Revisa las diferencias. Las integraciones que conservan las ediciones aprobadas pueden
usar el proveedor opcional de [estado de traducción](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Hacer visible el flujo de trabajo en un repositorio que lo utilice

Si tu repositorio ya usa Co-op Translator, añade una instrucción breve a
las pautas para agentes que tu cliente realmente lee. Por ejemplo:

```text
For repository documentation translation or synchronization, use the
co-op-translator skill when available. Keep our existing source root, language
selection, and output layout. Preview the work, run the authorized translation,
then review freshness and run our documentation checks.
```

Esta es una indicación de enrutamiento para ese repositorio. No instala el paquete ni
registra la habilidad globalmente.

## Descubrimiento antes de la instalación

Son pasos independientes:

1. **Encontrar el proyecto.** La documentación que se puede buscar, los metadatos del paquete, los enlaces desde
   los repositorios que lo utilizan y un listado publicado de directorios ofrecen a los agentes distintas maneras
   de encontrar Co-op Translator.
2. **Instalar o habilitar la integración.** Un usuario o agente carga la habilidad mediante
   una ruta de instalación compatible.
3. **Seleccionarla para una tarea.** El anfitrión ve su descripción y puede elegirla para
   una solicitud adecuada.

Un cambio en el README por sí solo no puede hacer que todos los agentes descubran e instalen una herramienta. El
marketplace del repositorio es una vía de distribución, no un listado público de directorios.
La publicación en un directorio público requiere un envío y una revisión independientes. Consulta
[el mantenimiento del complemento](agent-plugin-maintenance.md) para obtener información sobre el empaquetado y la validación.