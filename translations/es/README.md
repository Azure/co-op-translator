# Co-op Translator

Mantén actualizada la documentación multilingüe de GitHub a medida que evoluciona el contenido de origen.

Co-op Translator detecta cambios en el contenido de origen, actualiza las traducciones obsoletas y conserva los enlaces y la estructura de Markdown, los cuadernos de Jupyter y las imágenes.

**Con un agente de IA?** Instala la [habilidad de Co-op Translator](./docs/agents.md) para traducir la documentación del repositorio, sincronizar los archivos modificados y revisar los resultados. Úsala cuando haya varios idiomas, documentos enlazados o actualizaciones periódicas que requieran un flujo de trabajo repetible.

Traduce Markdown y cuadernos con **Azure OpenAI, OpenAI o Anthropic**. La traducción de imágenes usa de forma predeterminada **GPT-6.1 Terra en Azure OpenAI**. Lee y traduce el texto en una sola solicitud; después, el renderizador existente lo coloca en la imagen original. [Configura Terra o elige Document Intelligence Read](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Si se configuran credenciales de Document Intelligence, se vuelve a intentar procesar la imagen y el idioma con una respuesta no válida de Azure OpenAI, usando OCR y traducción de texto por separado.

> [!WARNING]
> **Actualización desde 0.24.x** — Si no se selecciona ningún proveedor de imágenes, ahora las ejecuciones de imágenes envían la imagen completa a Azure OpenAI. Configura tu implementación de Terra antes de actualizar o establece `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` para usar OCR por separado. Para conservar temporalmente el proveedor anterior, establece `azure_computer_vision` de forma explícita. Microsoft retirará [Image Analysis 4.0 el 25 de septiembre de 2028](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options). Las ejecuciones que solo procesan texto no se ven afectadas.

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![Paquete de Python](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![Contenedor: GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![Licencia: MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![Descargas mensuales](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[Empezar](#get-started)** · **[Ver repositorios reales](#see-co-op-translator-in-real-repositories)** · **[Leer la documentación](https://azure.github.io/co-op-translator/)**

## Mira el resultado y pruébalo

Mira Co-op Translator en uso en **AI Agents for Beginners**: la misma sección del archivo README en inglés y coreano.

| Inglés | Coreano |
| --- | --- |
| [![README en inglés: primeros pasos](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![README en coreano: primeros pasos](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[Contenido de origen en inglés](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [Traducción al coreano](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[Prueba el pequeño ejemplo de traducción](./docs/first-translation.md)**: previsualiza dos archivos Markdown sin credenciales, tradúcelos, edita el contenido de origen y revisa las diferencias de traducción y los resultados de la revisión.

La CLI actualiza los archivos modificados y omite las traducciones que no han cambiado.

**Editar traducciones manualmente?** Cuando cambia el contenido de origen, los flujos de trabajo predeterminados de la CLI y Actions vuelven a traducir todo el archivo afectado y pueden sobrescribir tu redacción. Revisa cada actualización antes de combinarla. Para conservar las ediciones humanas aprobadas a nivel de bloque Markdown, se requiere un proveedor opcional de estado de traducción de la [API de Python](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

Las integraciones de Python pueden elegir una implementación independiente de [Azure para la recuperación de Markdown](./docs/api.md#configure-markdown-recovery-models).

## ¿Por qué Co-op Translator?

La traducción no termina cuando un modelo devuelve el texto. La documentación de un repositorio debe mantenerse completa, fácil de navegar y sincronizada después de cada cambio en el contenido de origen.

| Problema | Cómo ayuda Co-op Translator |
| --- | --- |
| El contenido de origen cambia continuamente | Los hashes del contenido de origen y los metadatos específicos de cada idioma permiten identificar archivos obsoletos y omitir las traducciones que no han cambiado. |
| Los documentos extensos no caben en una única respuesta fiable del modelo | Markdown se divide en fragmentos manejables, con reintentos y una nueva división en fragmentos para las secciones que fallan. |
| Los modelos pueden alterar la estructura o los destinos de Markdown | Las comprobaciones de estructura y la protección basada en analizadores conservan las URL, el código y la estructura de Markdown. |
| Los enlaces deben seguir el árbol del repositorio traducido | Se reescriben los enlaces relativos de Markdown, cuadernos, imágenes y archivos README para `translations/<lang>/...`. |
| Un repositorio contiene más que prosa | Un solo flujo de trabajo puede gestionar Markdown, cuadernos de Jupyter, texto de imágenes y revisiones a nivel de repositorio. |

## Mira Co-op Translator en repositorios reales

Co-op Translator se ha utilizado en repositorios educativos de código abierto de Microsoft que combinan lecciones, ejemplos de código, enlaces, cuadernos y recursos complementarios.

| Repositorio | Traducciones |
| --- | --- |
| [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) | [Explorar traducciones](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) | [Explorar traducciones](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [MCP for Beginners](https://github.com/microsoft/mcp-for-beginners) | [Explorar traducciones](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>Explora otros repositorios educativos multilingües de Microsoft</summary>

- [LangChain4j for Beginners](https://github.com/microsoft/LangChain4j-for-Beginners)
- [AZD for Beginners](https://github.com/microsoft/AZD-for-beginners)
- [Edge AI for Beginners](https://github.com/microsoft/edgeai-for-beginners)
- [Building AI Agents from Zero to Production](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)
- [MCP Server and PostgreSQL Sample - Retail Sales Analysis](https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail)
- [Generative AI for Beginners using .NET](https://github.com/microsoft/Generative-AI-for-beginners-dotnet)
- [Generative AI for Beginners using Java](https://github.com/microsoft/generative-ai-for-beginners-java)
- [ML for Beginners](https://aka.ms/ml-beginners)
- [Data Science for Beginners](https://aka.ms/datascience-beginners)
- [AI for Beginners](https://aka.ms/ai-beginners)
- [Cybersecurity for Beginners](https://github.com/microsoft/Security-101)
- [Web Dev for Beginners](https://aka.ms/webdev-beginners)
- [IoT for Beginners](https://aka.ms/iot-beginners)
- [PhiCookBook](https://github.com/microsoft/PhiCookBook)

</details>

## Empezar

Instala Co-op Translator y previsualiza el trabajo sin configurar credenciales de proveedores:

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

Configura [las credenciales de Azure OpenAI, OpenAI o Anthropic](./docs/configuration.md), y luego ejecuta la traducción y la revisión determinista:

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Para la primera ejecución, empieza por [Elegir el flujo de trabajo](./docs/workflows.md). Compara la traducción local, la automatización con Python, GitHub Actions, los contenedores y la integración con agentes o editores.

Para sitios de documentación con una carpeta de traducción personalizada, usa
`translate -r docs --translations-dir i18n -l "ko" -md` para escribir en
`docs/i18n/ko/`. Consulta la [referencia de la CLI](./docs/cli.md#common-examples) para conocer las reglas de rutas.

Para lotes de texto más grandes, usa `translate -l "ko ja" -md --concurrency 4` para procesar hasta cuatro traducciones de archivo e/idioma a la vez. El valor predeterminado es uno. Consulta [la concurrencia de texto](./docs/cli.md#text-concurrency) para conocer el alcance y el uso.

¿Quieres primero una solicitud de incorporación de cambios con la traducción? Sigue [Tu primera solicitud de incorporación de cambios para traducir un README](./docs/github-actions.md#your-first-readme-translation-pr): elige un idioma, previsualiza el trabajo y luego genera y revisa una traducción de README antes de combinarla. No hace falta configurar ningún servicio de imágenes.

## Cómo funciona

1. **Planificar:** analiza el repositorio, normaliza los códigos de idioma e identifica contenido de origen nuevo u obsoleto.
2. **Traducir:** procesa Markdown, las celdas de cuadernos y el texto de las imágenes con los proveedores configurados. Los agentes host de MCP pueden traducir fragmentos de Markdown y cuadernos.
3. **Conservar la estructura:** protege el código y los destinos de las URL y, después, reescribe las rutas relativas para el árbol del repositorio traducido.
4. **Registrar y revisar:** guarda metadatos específicos de cada idioma para que las ejecuciones posteriores puedan omitir archivos sin cambios e informar sobre traducciones ausentes, obsoletas o estructuralmente incompletas.

El contenido traducido permanece en el repositorio, donde se puede revisar, versionar y actualizar junto con el contenido de origen.

Los archivos de origen y las celdas de los cuadernos ahora usan SHA-256. Al actualizar, los metadatos MD5 anteriores marcan las traducciones como obsoletas una sola vez. Previsualiza los archivos afectados con `translate -l "ko" -md --dry-run` antes de ejecutar un lote de traducción de pago.

Los metadatos específicos de cada idioma registran la vigencia de las traducciones; más información sobre [la gestión de traducciones como artefactos de software versionados](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## Elige tu interfaz

| Interfaz | Ideal para | Guía |
| --- | --- | --- |
| CLI | Trabajo y scripts en repositorios locales | [Referencia de la CLI](./docs/cli.md) |
| API de Python | Aplicaciones y automatización personalizada | [API de Python](./docs/api.md) |
| Servidor MCP | Flujos de trabajo con agentes y editores, incluida la traducción de fragmentos de Markdown y cuadernos por parte de agentes host | [Servidor MCP](./docs/mcp.md) |
| GitHub Actions | Traducción de repositorios en CI | [GitHub Actions](./docs/github-actions.md) |
| Contenedor | Ejecuciones aisladas o repetibles de la CLI | [Ejecución rápida](#container) |

### Contenedor

Ejecución rápida en contenedor con Bash o Zsh:

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

Ejecución rápida en contenedor con PowerShell:

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## Recomendado por Microsoft

- **La serie The Future of AI de Microsoft:** [Desbloquea la colaboración global con Co-op Translator: automatiza la traducción de Markdown e imágenes con Azure AI Foundry](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **Ver en Microsoft:** [Cómo mejorar la accesibilidad multilingüe con Co-op Translator: estudio de caso sobre Phi-3 Cookbook](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [Domina varios idiomas: descubre Co-op Translator con Azure](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![Ver en Microsoft: Co-op Translator y Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## Casos prácticos y análisis técnicos de ingeniería

### Casos prácticos

- [Automatización de la traducción de Markdown e imágenes con Co-op Translator: estudio de caso de Phi-3 Cookbook](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [Traducción de los planes de estudio de AI y ML for Beginners en menos de un día](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### Análisis técnicos de ingeniería

- [Repensar la traducción de documentación: tratar las traducciones como activos de software versionados](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [Cómo corregir Markdown dañado en traducciones con IA: reforzar una canalización de producción](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## Documentación

- [Sitio de documentación](https://azure.github.io/co-op-translator/)
- [Elegir el flujo de trabajo](./docs/workflows.md)
- [Configuración](./docs/configuration.md)
- [Configuración de Azure AI](./docs/azure-ai-setup.md)
- [Referencia de la CLI](./docs/cli.md)
- [API de Python](./docs/api.md)
- [Servidor MCP](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [Plantilla de idiomas para README](./docs/readme-languages-template.md)
- [Idiomas admitidos](./docs/supported-languages.md)
- [Solución de problemas](./docs/troubleshooting.md)

### Guía específica de Microsoft

> [!NOTE]
> Solo para los responsables de mantenimiento de los repositorios “For Beginners” de Microsoft.

- [Actualizar la lista de «otros cursos»](./docs/microsoft-beginners.md)

## Idiomas admitidos y clonación

Co-op Translator admite más de 50 códigos de idioma y configuración regional. Despliega esta sección para explorar los archivos README traducidos y ver cómo clonar el repositorio sin los recursos de traducción.

<details>
<summary>Ver los idiomas admitidos y las instrucciones de sparse-checkout</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Árabe](../ar/README.md) | [Bengalí](../bn/README.md) | [Búlgaro](../bg/README.md) | [Birmano (Myanmar)](../my/README.md) | [Chino (Simplificado)](../zh-CN/README.md) | [Chino (Tradicional, Hong Kong)](../zh-HK/README.md) | [Chino (Tradicional, Macao)](../zh-MO/README.md) | [Chino (Tradicional, Taiwán)](../zh-TW/README.md) | [Croata](../hr/README.md) | [Checo](../cs/README.md) | [Danés](../da/README.md) | [Neerlandés](../nl/README.md) | [Estonio](../et/README.md) | [Finés](../fi/README.md) | [Francés](../fr/README.md) | [Alemán](../de/README.md) | [Griego](../el/README.md) | [Hebreo](../he/README.md) | [Hindi](../hi/README.md) | [Húngaro](../hu/README.md) | [Indonesio](../id/README.md) | [Italiano](../it/README.md) | [Japonés](../ja/README.md) | [Canarés](../kn/README.md) | [Jemer](../km/README.md) | [Coreano](../ko/README.md) | [Lituano](../lt/README.md) | [Malayo](../ms/README.md) | [Malabar](../ml/README.md) | [Maratí](../mr/README.md) | [Nepalí](../ne/README.md) | [Pidgin nigeriano](../pcm/README.md) | [Noruego](../no/README.md) | [Persa (Farsi)](../fa/README.md) | [Polaco](../pl/README.md) | [Portugués (Brasil)](../pt-BR/README.md) | [Portugués (Portugal)](../pt-PT/README.md) | [Punyabí (Gurmují)](../pa/README.md) | [Rumano](../ro/README.md) | [Ruso](../ru/README.md) | [Serbio (Cirílico)](../sr/README.md) | [Eslovaco](../sk/README.md) | [Esloveno](../sl/README.md) | [Español](./README.md) | [Suajili](../sw/README.md) | [Sueco](../sv/README.md) | [Tagalo (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Tailandés](../th/README.md) | [Turco](../tr/README.md) | [Ucraniano](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamita](../vi/README.md)

> **Preferir clonar localmente?**
>
> Este repositorio incluye traducciones a más de 50 idiomas, lo que aumenta considerablemente el tamaño de la descarga. Para clonar sin las traducciones, usa una extracción dispersa:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/Azure/co-op-translator.git
> cd co-op-translator
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/Azure/co-op-translator.git
> cd co-op-translator
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Esto te proporciona todo lo que necesitas para completar el curso y descargarlo mucho más rápido.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## Colaborar

¿Conoces algún idioma y has notado un problema con una traducción? [Haz tu primera contribución sin programar](./CONTRIBUTING.md#your-first-contribution-no-coding-required) compartiendo un ejemplo o revisando una corrección sugerida.

Consulta [CONTRIBUTING.md](./CONTRIBUTING.md) para obtener información sobre la configuración del entorno de desarrollo, las convenciones de código y cómo crear solicitudes de incorporación de cambios.

[![Colaboradores de co-op-translator](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## Código de conducta

Este proyecto ha adoptado el [Código de conducta de código abierto de Microsoft](https://opensource.microsoft.com/codeofconduct/).
Para obtener más información, consulta las [preguntas frecuentes sobre el Código de conducta](https://opensource.microsoft.com/codeofconduct/faq/) o ponte en contacto con [opencode@microsoft.com](mailto:opencode@microsoft.com) si tienes preguntas o comentarios adicionales.

## IA responsable

Microsoft se compromete a ayudar a sus clientes a usar sus productos de IA de manera responsable, compartir lo aprendido y crear asociaciones basadas en la confianza mediante herramientas como las Notas de transparencia y las Evaluaciones de impacto. Muchos de estos recursos se pueden encontrar en [https://aka.ms/RAI](https://aka.ms/RAI).
El enfoque de Microsoft respecto a la IA responsable se basa en sus principios de IA: equidad, fiabilidad y seguridad, privacidad y protección, inclusión, transparencia y rendición de cuentas.

Los modelos de lenguaje natural, imagen y voz a gran escala, como los que se usan en este ejemplo, pueden comportarse de maneras injustas, poco fiables u ofensivas y, por tanto, causar daños. Consulta la [nota de transparencia del servicio Azure OpenAI](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) para informarte sobre los riesgos y las limitaciones.

El enfoque recomendado para mitigar estos riesgos consiste en incluir en la arquitectura un sistema de seguridad que pueda detectar y prevenir comportamientos perjudiciales. [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) proporciona una capa independiente de protección capaz de detectar contenido perjudicial generado por usuarios y por IA en aplicaciones y servicios. Azure AI Content Safety incluye API de texto e imágenes que permiten detectar material perjudicial. También contamos con Content Safety Studio, una herramienta interactiva que permite ver, explorar y probar código de ejemplo para detectar contenido perjudicial en distintas modalidades. La siguiente [documentación de inicio rápido](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) te guía para enviar solicitudes al servicio.

Otro aspecto que se debe tener en cuenta es el rendimiento general de la aplicación. En las aplicaciones multimodales y multimodelo, entendemos por rendimiento que el sistema funcione tal y como esperan tú y tus usuarios, lo que incluye no generar resultados perjudiciales. Es importante evaluar el rendimiento general de la aplicación mediante [métricas de calidad de generación, riesgo y seguridad](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

Puedes evaluar tu aplicación de IA en el entorno de desarrollo con el [SDK de prompt flow](https://microsoft.github.io/promptflow/index.html). A partir de un conjunto de datos de prueba o de un objetivo, las generaciones de tu aplicación de IA generativa se miden cuantitativamente mediante evaluadores integrados o evaluadores personalizados de tu elección. Para empezar a evaluar tu sistema con el SDK de prompt flow, puedes seguir la [guía de inicio rápido](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk). Una vez que ejecutes una evaluación, podrás [visualizar los resultados en Azure AI Studio](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## Marcas comerciales

Este proyecto puede contener marcas comerciales o logotipos de proyectos, productos o servicios. El uso autorizado de las marcas comerciales o los logotipos de Microsoft
está sujeto a y debe cumplir
[las directrices de marcas y branding de Microsoft](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
El uso de marcas comerciales o logotipos de Microsoft en versiones modificadas de este proyecto no debe causar confusión ni insinuar el patrocinio de Microsoft.
Todo uso de marcas comerciales o logotipos de terceros está sujeto a las políticas de dichos terceros.

## Obtener ayuda

Si tienes problemas con el proyecto, abre un [issue de GitHub](https://github.com/Azure/co-op-translator/issues). Para preguntas sobre la creación de aplicaciones de IA, utiliza los canales de la comunidad de Microsoft Foundry:

[![Discord de Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Foro para desarrolladores de Microsoft Foundry](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)