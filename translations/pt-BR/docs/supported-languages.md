# Idiomas compatíveis

O Co-op Translator oferece suporte aos seguintes códigos de idioma para saídas de tradução de texto, notebooks e imagens.

Se quiser adicionar um novo idioma, atualize os mapeamentos de idioma e de fonte em `src/co_op_translator/fonts/` e teste o idioma antes de abrir uma solicitação de pull.

| Código do idioma | Nome do idioma | Fonte | Suporte a RTL | Problemas conhecidos |
| --- | --- | --- | --- | --- |
| en | Inglês | NotoSans-Medium.ttf | Não | Não |
| fr | Francês | NotoSans-Medium.ttf | Não | Não |
| es | Espanhol | NotoSans-Medium.ttf | Não | Não |
| de | Alemão | NotoSans-Medium.ttf | Não | Não |
| ru | Russo | NotoSans-Medium.ttf | Não | Não |
| ar | Árabe | NotoSansArabic-Medium.ttf | Sim | Não |
| fa | Persa (Farsi) | NotoSansArabic-Medium.ttf | Sim | Não |
| ur | Urdu | NotoSansArabic-Medium.ttf | Sim | Não |
| zh-CN | Chinês (Simplificado) | NotoSansCJK-Medium.ttc | Não | Não |
| zh-MO | Chinês (Tradicional, Macau) | NotoSansCJK-Medium.ttc | Não | Não |
| zh-HK | Chinês (Tradicional, Hong Kong) | NotoSansCJK-Medium.ttc | Não | Não |
| zh-TW | Chinês (Tradicional, Taiwan) | NotoSansCJK-Medium.ttc | Não | Não |
| ja | Japonês | NotoSansCJK-Medium.ttc | Não | Não |
| ko | Coreano | NotoSansCJK-Medium.ttc | Não | Não |
| hi | Hindi | NotoSansDevanagari-Medium.ttf | Não | Não |
| bn | Bengali | NotoSansBengali-Medium.ttf | Não | Não |
| mr | Marathi | NotoSansDevanagari-Medium.ttf | Não | Não |
| ne | Nepalês | NotoSansDevanagari-Medium.ttf | Não | Não |
| pa | Punjabi (Gurmukhi) | NotoSansGurmukhi-Medium.ttf | Não | Não |
| pt-PT | Português (Portugal) | NotoSans-Medium.ttf | Não | Não |
| pt-BR | Português (Brasil) | NotoSans-Medium.ttf | Não | Não |
| it | Italiano | NotoSans-Medium.ttf | Não | Não |
| lt | Lituano | NotoSans-Medium.ttf | Não | Não |
| pl | Polonês | NotoSans-Medium.ttf | Não | Não |
| tr | Turco | NotoSans-Medium.ttf | Não | Não |
| el | Grego | NotoSans-Medium.ttf | Não | Não |
| th | Tailandês | NotoSansThai-Medium.ttf | Não | Não |
| sv | Sueco | NotoSans-Medium.ttf | Não | Não |
| da | Dinamarquês | NotoSans-Medium.ttf | Não | Não |
| no | Norueguês | NotoSans-Medium.ttf | Não | Não |
| fi | Finlandês | NotoSans-Medium.ttf | Não | Não |
| nl | Holandês | NotoSans-Medium.ttf | Não | Não |
| he | Hebraico | NotoSansHebrew-Medium.ttf | Sim | Não |
| vi | Vietnamita | NotoSans-Medium.ttf | Não | Não |
| id | Indonésio | NotoSans-Medium.ttf | Não | Não |
| ms | Malaio | NotoSans-Medium.ttf | Não | Não |
| tl | Tagalo (Filipino) | NotoSans-Medium.ttf | Não | Não |
| sw | Suaíli | NotoSans-Medium.ttf | Não | Não |
| hu | Húngaro | NotoSans-Medium.ttf | Não | Não |
| cs | Tcheco | NotoSans-Medium.ttf | Não | Não |
| sk | Eslovaco | NotoSans-Medium.ttf | Não | Não |
| ro | Romeno | NotoSans-Medium.ttf | Não | Não |
| bg | Búlgaro | NotoSans-Medium.ttf | Não | Não |
| sr | Sérvio (Cirílico) | NotoSans-Medium.ttf | Não | Não |
| hr | Croata | NotoSans-Medium.ttf | Não | Não |
| sl | Esloveno | NotoSans-Medium.ttf | Não | Não |
| uk | Ucraniano | NotoSans-Medium.ttf | Não | Não |
| my | Birmanês (Mianmar) | NotoSansMyanmar-Medium.ttf | Não | Não |
| ta | Tâmil | NotoSansTamil-Medium.ttf | Não | Não |
| et | Estoniano | NotoSans-Medium.ttf | Não | Não |
| pcm | Pidgin nigeriano | NotoSans-Medium.ttf | Não | Não |
| te | Telugu | NotoSans-Medium.ttf | Não | Não |
| ml | Malaiala | NotoSans-Medium.ttf | Não | Não |
| kn | Canarês | NotoSans-Medium.ttf | Não | Não |
| km | Khmer | NotoSansKhmer-Medium.ttf | Não | Não |

## Idiomas temporariamente sem suporte

| Código do idioma | Nome do idioma | Status | Motivo |
| --- | --- | --- | --- |
| mni | Manipuri (Meitei Mayek) | Temporariamente sem suporte | As implantações atuais do modelo não geram de forma confiável uma saída válida em Meitei Mayek. Ele está excluído das `all` traduções, e solicitações explícitas falham antes de qualquer chamada ao modelo. O suporte será reavaliado após futuras atualizações do modelo e restabelecido quando as verificações de qualidade da tradução forem aprovadas. |

## Validação da qualidade da escrita

Alguns idiomas são escritos em sistemas de escrita que os modelos não geram de forma confiável. Um modelo fraco pode manter o texto original em inglês, transliterar o idioma de destino usando letras latinas ou recorrer a outro sistema de escrita. Para evitar que esse tipo de saída seja salvo como uma tradução bem-sucedida, um idioma pode declarar uma `script_quality` política em `src/co_op_translator/fonts/font_language_mappings.yml`:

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

Após a tradução de cada trecho, os trechos de código, espaços reservados, URLs, destinos de links e tags HTML são removidos, e as letras restantes são classificadas por bloco Unicode. O trecho é rejeitado quando menos de `min_required_share` das letras estão dentro de `required_blocks`, ou quando mais de `max_forbidden_share` estão dentro de `forbidden_blocks`As letras latinas são permitidas até a proporção restante para que nomes de produtos, identificadores e siglas possam permanecer no alfabeto latino. Trechos com menos de `min_letters` letras (padrão 20) não são avaliados.

Um trecho rejeitado é tentado novamente uma vez com o mesmo prompt. Se a nova tentativa também falhar, o arquivo falha com um `script_quality` erro, em vez de ser salvo, e o evento de `block_retry` tradução registra as proporções medidas. Os trabalhos do Agent Framework aplicam a mesma verificação em `finish_markdown_agent_translation` e geram um `ValueError` que identifica os trechos com falha.

Os idiomas sem um `script_quality` bloco não são afetados.

## Adicionar um idioma

Para adicionar suporte a um novo idioma:

1. Adicione o código e o nome de exibição do idioma aos utilitários de idioma.
2. Adicione ou associe uma fonte em `src/co_op_translator/fonts/font_language_mappings.yml`.
3. Teste a saída da tradução de Markdown e de imagens.
4. Abra uma solicitação de pull com o mapeamento e as notas de validação.