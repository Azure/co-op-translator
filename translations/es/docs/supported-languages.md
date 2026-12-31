# Idiomas admitidos

Co-op Translator admite los siguientes códigos de idioma para las traducciones de texto, cuadernos e imágenes.

Si quieres añadir un idioma, actualiza las asignaciones de idioma y fuente en `src/co_op_translator/fonts/` y prueba el idioma antes de abrir una solicitud de incorporación de cambios.

| Código de idioma | Nombre del idioma | Fuente | Compatibilidad con RTL | Problemas conocidos |
| --- | --- | --- | --- | --- |
| en | Inglés | NotoSans-Medium.ttf | No | No |
| fr | Francés | NotoSans-Medium.ttf | No | No |
| es | Español | NotoSans-Medium.ttf | No | No |
| de | Alemán | NotoSans-Medium.ttf | No | No |
| ru | Ruso | NotoSans-Medium.ttf | No | No |
| ar | Árabe | NotoSansArabic-Medium.ttf | Sí | No |
| fa | Persa (Farsi) | NotoSansArabic-Medium.ttf | Sí | No |
| ur | Urdu | NotoSansArabic-Medium.ttf | Sí | No |
| zh-CN | Chino (Simplificado) | NotoSansCJK-Medium.ttc | No | No |
| zh-MO | Chino (Tradicional, Macao) | NotoSansCJK-Medium.ttc | No | No |
| zh-HK | Chino (Tradicional, Hong Kong) | NotoSansCJK-Medium.ttc | No | No |
| zh-TW | Chino (Tradicional, Taiwán) | NotoSansCJK-Medium.ttc | No | No |
| ja | Japonés | NotoSansCJK-Medium.ttc | No | No |
| ko | Coreano | NotoSansCJK-Medium.ttc | No | No |
| hi | Hindi | NotoSansDevanagari-Medium.ttf | No | No |
| bn | Bengalí | NotoSansBengali-Medium.ttf | No | No |
| mr | Maratí | NotoSansDevanagari-Medium.ttf | No | No |
| ne | Nepalí | NotoSansDevanagari-Medium.ttf | No | No |
| pa | Punyabí (Gurmují) | NotoSansGurmukhi-Medium.ttf | No | No |
| pt-PT | Portugués (Portugal) | NotoSans-Medium.ttf | No | No |
| pt-BR | Portugués (Brasil) | NotoSans-Medium.ttf | No | No |
| it | Italiano | NotoSans-Medium.ttf | No | No |
| lt | Lituano | NotoSans-Medium.ttf | No | No |
| pl | Polaco | NotoSans-Medium.ttf | No | No |
| tr | Turco | NotoSans-Medium.ttf | No | No |
| el | Griego | NotoSans-Medium.ttf | No | No |
| th | Tailandés | NotoSansThai-Medium.ttf | No | No |
| sv | Sueco | NotoSans-Medium.ttf | No | No |
| da | Danés | NotoSans-Medium.ttf | No | No |
| no | Noruego | NotoSans-Medium.ttf | No | No |
| fi | Finés | NotoSans-Medium.ttf | No | No |
| nl | Neerlandés | NotoSans-Medium.ttf | No | No |
| he | Hebreo | NotoSansHebrew-Medium.ttf | Sí | No |
| vi | Vietnamita | NotoSans-Medium.ttf | No | No |
| id | Indonesio | NotoSans-Medium.ttf | No | No |
| ms | Malayo | NotoSans-Medium.ttf | No | No |
| tl | Tagalo (Filipino) | NotoSans-Medium.ttf | No | No |
| sw | Suajili | NotoSans-Medium.ttf | No | No |
| hu | Húngaro | NotoSans-Medium.ttf | No | No |
| cs | Checo | NotoSans-Medium.ttf | No | No |
| sk | Eslovaco | NotoSans-Medium.ttf | No | No |
| ro | Rumano | NotoSans-Medium.ttf | No | No |
| bg | Búlgaro | NotoSans-Medium.ttf | No | No |
| sr | Serbio (Cirílico) | NotoSans-Medium.ttf | No | No |
| hr | Croata | NotoSans-Medium.ttf | No | No |
| sl | Esloveno | NotoSans-Medium.ttf | No | No |
| uk | Ucraniano | NotoSans-Medium.ttf | No | No |
| my | Birmano (Myanmar) | NotoSansMyanmar-Medium.ttf | No | No |
| ta | Tamil | NotoSansTamil-Medium.ttf | No | No |
| et | Estonio | NotoSans-Medium.ttf | No | No |
| pcm | Pidgin nigeriano | NotoSans-Medium.ttf | No | No |
| te | Telugu | NotoSans-Medium.ttf | No | No |
| ml | Malayalam | NotoSans-Medium.ttf | No | No |
| kn | Canarés | NotoSans-Medium.ttf | No | No |
| km | Jemer | NotoSansKhmer-Medium.ttf | No | No |

## Idiomas temporalmente no admitidos

| Código de idioma | Nombre del idioma | Estado | Motivo |
| --- | --- | --- | --- |
| mni | Manipuri (Meitei Mayek) | Temporalmente no admitido | Las implementaciones actuales del modelo no producen de manera fiable resultados válidos en Meitei Mayek. Se excluye de `all` las traducciones, y las solicitudes explícitas fallan antes de que se invoque ningún modelo. La compatibilidad se volverá a evaluar tras futuras actualizaciones del modelo y se restablecerá cuando se superen las comprobaciones de calidad de la traducción. |

## Validación de la calidad de la escritura

Algunos idiomas se escriben con alfabetos que los modelos no generan de forma fiable. Un modelo de bajo rendimiento puede dejar intacto el texto fuente en inglés, transcribir el idioma de destino con letras latinas o recurrir a otro alfabeto. Para evitar que estos resultados se guarden como traducciones satisfactorias, un idioma puede declarar una `script_quality` política en `src/co_op_translator/fonts/font_language_mappings.yml`:

```yaml
mni:
  name: "Manipuri (Meitei Mayek)"
  font: "NotoSansMeeteiMayek-Medium.ttf"
  script_quality:
    required_blocks: ["ABC0-ABFF", "AAE0-AAFF"]   # Meetei Mayek + Extensions
    forbidden_blocks: ["0980-09FF"]               # Bengali script
    min_required_share: 0.6
    max_forbidden_share: 0.02
```

Después de traducir cada fragmento, se eliminan los segmentos de código, los marcadores de posición, las URL, los destinos de los enlaces y las etiquetas HTML, y las letras restantes se clasifican según el bloque Unicode. El fragmento se rechaza cuando menos de `min_required_share` de las letras corresponden a `required_blocks`, o cuando más de `max_forbidden_share` corresponden a `forbidden_blocks`. Se permite que las letras latinas ocupen la proporción restante para que los nombres de productos, identificadores y siglas puedan conservarse en escritura latina. Los fragmentos con menos de `min_letters` letras (20 de forma predeterminada) no se evalúan.

Los fragmentos rechazados se vuelven a intentar una vez con la misma indicación. Si el nuevo intento también falla, el archivo falla con un error de `script_quality` en lugar de guardarse, y el evento de traducción `block_retry` incluye las proporciones medidas. Los trabajos de Agent Framework aplican la misma comprobación en `finish_markdown_agent_translation` y generan un error de `ValueError` que indica los fragmentos que han fallado.

Los idiomas sin un bloque de `script_quality` no se ven afectados.

## Añadir un idioma

Para añadir compatibilidad con un idioma nuevo:

1. Añade el código del idioma y el nombre mostrado a las utilidades de idiomas.
2. Añade o asigna una fuente en `src/co_op_translator/fonts/font_language_mappings.yml`.
3. Prueba el resultado de la traducción de Markdown e imágenes.
4. Abre una solicitud de incorporación de cambios con la asignación y las notas de validación.