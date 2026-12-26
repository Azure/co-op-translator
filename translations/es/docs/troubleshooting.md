# Solución de problemas

Use esta página cuando una ejecución de traducción se complete inesperadamente, falle durante la configuración o genere resultados que deban revisarse.

## Primeros pasos

1. Primero ejecute un comando específico, como `translate -l "ko" -md`.
2. Añada `-d` para obtener registros de depuración en la consola.
3. Añada `-s` para guardar los registros de depuración en `<root-dir>/logs/`.
4. Ejecute `co-op-review` después de la traducción para comprobar la vigencia, la estructura y los enlaces locales.

```bash
translate -l "ko" -md -d -s
co-op-review -l "ko"
```

## Errores de configuración

### No hay ningún proveedor de modelos de lenguaje

Error:

```text
No language model configuration found.
```

Solución:

- Configure Azure OpenAI, OpenAI o Anthropic.
- Compruebe que las variables estén en el entorno donde se ejecuta el comando.
- Para uso local, colóquelas en `.env` en la raíz del proyecto.

Consulte [Configuración](configuration.md).

### Aviso de retirada del análisis de imágenes

La advertencia significa que la traducción de imágenes está usando Azure Vision Image Analysis 4.0. Microsoft lo retirará el 25 de septiembre de 2028. Las llamadas existentes podrán continuar hasta la retirada. [Elija un reemplazo](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) en su entorno local y en los flujos de trabajo de CI.

### Faltan credenciales del proveedor de imágenes

- Para Document Intelligence Read, establezca `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`, `AZURE_AI_SERVICE_API_KEY` y `AZURE_AI_SERVICE_ENDPOINT`.
- Para el proveedor predeterminado GPT-6.1 Terra, compruebe las credenciales de Azure OpenAI y la implementación. Si falta la implementación, verifique `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` en el recurso configurado.
- Para traducir solo texto, use `-md`, `-nb` o ambos.

### Clave o punto de conexión no válidos

Los síntomas pueden incluir `401`, errores de permisos redactados o errores de acceso al punto de conexión.

Solución:

- Confirme que la clave pertenezca al mismo recurso de Azure que el punto de conexión.
- Confirme que el recurso admita el proveedor de imágenes seleccionado al usar `-img`.
- Confirme que el nombre de la implementación de Azure OpenAI y la versión de API coincidan con su implementación.
- Ejecute con registros de depuración: `translate -l "ko" -md -d -s`.

## No se tradujo ningún archivo

Causas habituales:

- Las marcas seleccionadas no corresponden a sus archivos.
- Ya existen archivos traducidos.
- Los archivos de origen están en directorios excluidos.
- El comando se está ejecutando desde una raíz de proyecto incorrecta.

Comprobaciones:

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -nb --dry-run
translate -l "ko" -img --dry-run
```

Use `--root-dir` cuando el comando se ejecute fuera de la raíz del proyecto.

## Comportamiento inesperado de los enlaces

La reescritura de enlaces depende de los tipos de contenido seleccionados:

- `-nb` incluido: los enlaces de cuadernos pueden apuntar a cuadernos traducidos.
- `-nb` excluido: los enlaces de cuadernos pueden seguir apuntando a los cuadernos de origen.
- `-img` incluido: los enlaces de imágenes pueden apuntar a imágenes traducidas.
- `-img` excluido: los enlaces de imágenes pueden seguir apuntando a las imágenes de origen.

Ejecute una traducción completa del contenido cuando todos los enlaces internos deban priorizar los resultados traducidos:

```bash
translate -l "ko" -md -nb -img
```

Ejecute una revisión de enlaces después de la traducción:

```bash
co-op-review -l "ko"
```

## Problemas de representación de Markdown

Si el Markdown traducido se representa incorrectamente:

- Compruebe que el frontmatter empiece y termine con `---`.
- Compruebe que el número de bloques de código delimitados coincida entre los archivos de origen y los traducidos.
- Ejecute `co-op-review` para detectar problemas estructurales habituales.
- Vuelva a traducir el archivo específico si el resultado está dañado.

```bash
co-op-review -l "ko" --format github
```

## Se ejecutó la acción de GitHub, pero no se creó ninguna solicitud de incorporación de cambios

Si `peter-evans/create-pull-request` informa que la rama no está por delante de la base, el flujo de trabajo no encontró archivos para confirmar.

Causas probables:

- La ejecución de traducción no generó cambios.
- `.gitignore` excluye `translations/`, `translated_images/`, o cuadernos traducidos.
- `add-paths` no coincide con los directorios de salida generados.
- El paso de traducción finalizó antes de tiempo.

Soluciones:

1. Confirme que los archivos generados existan en `translations/` o `translated_images/`.
2. Confirme que `.gitignore` no ignore los resultados generados.
3. Use valores coincidentes de `add-paths`:

   ```yaml
   with:
     add-paths: |
       translations/
       translated_images/
   ```

4. Añada temporalmente marcas de depuración al comando de traducción:

   ```bash
   translate -l "ko" -md -d -s
   ```

5. Confirme que los permisos del flujo de trabajo incluyan:

   ```yaml
   permissions:
     contents: write
     pull-requests: write
   ```

## Calidad de la traducción

Las traducciones automáticas pueden requerir revisión humana. Use `evaluate` solo cuando quiera una puntuación de calidad experimental y flujos de trabajo de reparación de baja confianza.

!!! warning "Experimental"
    `evaluate` puede usar comprobaciones basadas en reglas y en LLM, y su modelo de puntuación y el comportamiento de los metadatos pueden cambiar. No lo incluya en las comprobaciones obligatorias de CI, a menos que su flujo de trabajo esté preparado para los cambios.

Para comprobaciones deterministas de CI, use `co-op-review` en su lugar.