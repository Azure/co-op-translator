# Contribuir a mejorar los idiomas

Tu conocimiento de idiomas puede ayudar a mejorar Co-op Translator. Empieza con un ejemplo, una corrección sugerida y una explicación mediante el [formulario de comentarios sobre traducciones](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml). No necesitas escribir código ni pagar por una ejecución del modelo.

## De un informe a una mejora compartida

1. Una persona colaboradora proporciona un fragmento del texto original, su traducción y el contexto.
2. Una persona revisora lingüística comprueba el significado, la naturalidad y si la sugerencia depende de una región o un curso específicos.
3. Una persona encargada del mantenimiento decide si la corrección corresponde al curso de origen, a una instrucción lingüística compartida, a la configuración de terminología o al código de traducción.
4. Si se trata de una regla compartida, la persona encargada del mantenimiento compara los resultados antes y después del cambio tanto en el ejemplo informado como en ejemplos no relacionados. Las personas colaboradoras pueden revisar estos resultados sin ejecutar la herramienta.
5. La PR resultante enlaza el informe y da crédito a quienes aportaron ejemplos y revisiones. El despliegue o la regeneración en los repositorios que la utilizan es un paso aparte.

Un informe no modifica automáticamente las indicaciones ni regenera las traducciones de los cursos. Las correcciones específicas de un curso deben seguir vinculadas al repositorio del curso. No des por sentado que una edición manual se conservará tras una retraducción posterior; confirma cómo funciona ese flujo de trabajo.

## Ejemplo existente: enlaces Markdown en japonés

El [archivo de instrucciones en japonés](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/templates/language/ja.md) indica al modelo que traduzca el texto del enlace y conserve la sintaxis Markdown y el destino del enlace. Por ejemplo, un enlace escrito como `[text](../../../docs/URL)` no debe convertirse en `「text」（URL）`.

Este es un ejemplo específico de una regla lingüística respaldada por una ilustración de resultados correctos e incorrectos. No demuestra que las instrucciones de las indicaciones por sí solas garanticen un Markdown correcto.

El [generador de indicaciones de Markdown](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/utils/markdown/prompts.py) carga `templates/language/<language_code>.md` mediante un código de idioma en minúsculas y sin espacios al principio ni al final. Si no existe ningún archivo, utiliza las instrucciones comunes. Esto describe la ruta de las indicaciones de Markdown; no des por sentado que todas las rutas de traducción de imágenes u otros contenidos utilizan las mismas instrucciones.

Las [pruebas de las indicaciones](https://github.com/Azure/co-op-translator/blob/main/tests/co_op_translator/utils/markdown/test_prompts.py) comprueban que se incluyan las instrucciones en japonés. Esto verifica el ensamblado de las indicaciones, no la calidad de la traducción.

## ¿Qué debe incluir una regla lingüística?

Propón una corrección acotada y reproducible, con un ejemplo del texto original, el comportamiento esperado y un contraejemplo en el que la regla no deba aplicarse. Conserva el significado, los marcadores de posición, el código, las URL y la estructura del documento. Evita convertir la preferencia de estilo de una persona o la terminología de un curso en una regla universal.

La [implementación actual del glosario](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/glossary.py) protege términos para evitar que se traduzcan. No es un diccionario de terminología del idioma de origen al idioma de destino. Habla sobre el comportamiento de la terminología nueva antes de prometérselo a quienes colaboran.

## Ejemplo de la comunidad: un informe en japonés sobre el nombre de un producto

En el [informe #527](https://github.com/Azure/co-op-translator/issues/527), @hyoshioka0128 señaló una traducción al japonés que modificó el nombre del producto `Co-op Translator` a `Co-op 翻訳`. El informe incluía un enlace al documento afectado y una captura de pantalla, lo que facilitaba encontrar el problema.

La persona colaboradora también enlazó una [PR relacionada con el curso](https://github.com/microsoft/AZD-for-beginners/pull/109). En el debate de la incidencia, la persona encargada del mantenimiento reconoció el informe y propuso investigar por qué había cambiado el nombre, incluyendo la protección de términos, el comportamiento del glosario y la ruta de traducción.

Esto muestra cómo un pequeño informe puede respaldar una investigación que va más allá de una corrección de redacción puntual. No es un resultado verificado de antes/después ni evidencia de que las instrucciones de Markdown para japonés anteriores hayan corregido este problema con el nombre del producto.

Puedes contribuir de la misma manera: comparte el texto original, la traducción actual, la corrección sugerida y por qué es importante. Añade un enlace al documento o una captura de pantalla si resulta útil. No necesitas diagnosticar la causa ni escribir una indicación antes de informar del problema.

## Validación antes de adoptar una regla

Utiliza las mismas muestras de origen, revisión del traductor, proveedor/modelo y configuración de generación para las ejecuciones de referencia y candidatas; cambia únicamente la instrucción propuesta. Registra el cambio real en las indicaciones y los resultados; repite los ejemplos cuando sea necesario para distinguir un efecto constante de la variabilidad de los resultados. Incluye el fallo informado, contextos contrastantes y ejemplos que ya se traduzcan correctamente.

| Muestra | Fuente/contexto | Resultado de referencia | Resultado candidato | Evaluación de la persona revisora |
| --- | --- | --- | --- | --- |
| Fallo informado | Por recopilar | No ejecutado | No ejecutado | Pendiente |
| Contraejemplo | Por recopilar | No ejecutado | No ejecutado | Pendiente |
| Ejemplo no afectado | Por recopilar | No ejecutado | No ejecutado | Pendiente |

Comprueba las invariantes estructurales por separado de los juicios lingüísticos. Una prueba satisfactoria de carga de las indicaciones no es una evaluación de calidad, y una única oración exacta esperada no es la única traducción válida. Si faltan el contexto, las ejecuciones del modelo o la revisión lingüística, deja la propuesta pendiente en lugar de afirmar que el problema está resuelto.