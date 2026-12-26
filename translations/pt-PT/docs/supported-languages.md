# Idiomas suportados

O Co-op Translator suporta os seguintes códigos de idioma para as traduções de texto, notebooks e imagens.

Se pretender adicionar um novo idioma, atualize os mapeamentos de idiomas e tipos de letra em `src/co_op_translator/fonts/` e teste o idioma antes de abrir um pedido de pull request.

| Código do idioma | Nome do idioma | Tipo de letra | Suporte RTL | Problemas conhecidos |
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
| bn | Bengalês | NotoSansBengali-Medium.ttf | Não | Não |
| mr | Marata | NotoSansDevanagari-Medium.ttf | Não | Não |
| ne | Nepalês | NotoSansDevanagari-Medium.ttf | Não | Não |
| pa | Punjabi (Gurmukhi) | NotoSansGurmukhi-Medium.ttf | Não | Não |
| pt-PT | Português (Portugal) | NotoSans-Medium.ttf | Não | Não |
| pt-BR | Português (Brasil) | NotoSans-Medium.ttf | Não | Não |
| it | Italiano | NotoSans-Medium.ttf | Não | Não |
| lt | Lituano | NotoSans-Medium.ttf | Não | Não |
| pl | Polaco | NotoSans-Medium.ttf | Não | Não |
| tr | Turco | NotoSans-Medium.ttf | Não | Não |
| el | Grego | NotoSans-Medium.ttf | Não | Não |
| th | Tailandês | NotoSansThai-Medium.ttf | Não | Não |
| sv | Sueco | NotoSans-Medium.ttf | Não | Não |
| da | Dinamarquês | NotoSans-Medium.ttf | Não | Não |
| no | Norueguês | NotoSans-Medium.ttf | Não | Não |
| fi | Finlandês | NotoSans-Medium.ttf | Não | Não |
| nl | Neerlandês | NotoSans-Medium.ttf | Não | Não |
| he | Hebraico | NotoSansHebrew-Medium.ttf | Sim | Não |
| vi | Vietnamita | NotoSans-Medium.ttf | Não | Não |
| id | Indonésio | NotoSans-Medium.ttf | Não | Não |
| ms | Malaio | NotoSans-Medium.ttf | Não | Não |
| tl | Tagalo (Filipino) | NotoSans-Medium.ttf | Não | Não |
| sw | Suaíli | NotoSans-Medium.ttf | Não | Não |
| hu | Húngaro | NotoSans-Medium.ttf | Não | Não |
| cs | Checo | NotoSans-Medium.ttf | Não | Não |
| sk | Eslovaco | NotoSans-Medium.ttf | Não | Não |
| ro | Romeno | NotoSans-Medium.ttf | Não | Não |
| bg | Búlgaro | NotoSans-Medium.ttf | Não | Não |
| sr | Sérvio (Cirílico) | NotoSans-Medium.ttf | Não | Não |
| hr | Croata | NotoSans-Medium.ttf | Não | Não |
| sl | Esloveno | NotoSans-Medium.ttf | Não | Não |
| uk | Ucraniano | NotoSans-Medium.ttf | Não | Não |
| my | Birmanês (Myanmar) | NotoSansMyanmar-Medium.ttf | Não | Não |
| ta | Tâmil | NotoSansTamil-Medium.ttf | Não | Não |
| et | Estónio | NotoSans-Medium.ttf | Não | Não |
| pcm | Pidgin nigeriano | NotoSans-Medium.ttf | Não | Não |
| te | Telugu | NotoSans-Medium.ttf | Não | Não |
| ml | Malaiala | NotoSans-Medium.ttf | Não | Não |
| kn | Canarês | NotoSans-Medium.ttf | Não | Não |
| km | Khmer | NotoSansKhmer-Medium.ttf | Não | Não |

## Idiomas temporariamente não suportados

| Código do idioma | Nome do idioma | Estado | Motivo |
| --- | --- | --- | --- |
| mni | Manipuri (Meitei Mayek) | Temporariamente não suportado | As implementações atuais dos modelos não geram de forma fiável resultados válidos em Meitei Mayek. Este idioma está excluído das `all` traduções, e os pedidos explícitos falham antes de qualquer chamada ao modelo. O suporte será reavaliado após futuras atualizações dos modelos e restabelecido assim que as verificações da qualidade da tradução forem aprovadas. |

## Validação da qualidade da escrita

Alguns idiomas são escritos em sistemas de escrita que os modelos não conseguem gerar de forma fiável. Um modelo de baixa qualidade pode deixar o texto-fonte em inglês, transliterar o idioma de destino usando letras latinas ou recorrer a outro sistema de escrita. Para impedir que esse resultado seja guardado como uma tradução bem-sucedida, um idioma pode declarar uma `script_quality` política em `src/co_op_translator/fonts/font_language_mappings.yml`:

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

Depois de cada segmento ser traduzido, os trechos de código, os marcadores de posição, os URLs, os destinos das ligações e as etiquetas HTML são removidos, e as letras restantes são classificadas por bloco Unicode. O segmento é rejeitado quando menos de `min_required_share` das letras se encontram dentro de `required_blocks`ou mais de `max_forbidden_share` se encontram dentro de `forbidden_blocks`As letras latinas são permitidas até à proporção restante para que os nomes de produtos, identificadores e acrónimos possam continuar a ser escritos com letras latinas. Os segmentos com menos de `min_letters` letras ((predefinição: 20)) não são avaliados.

Um segmento rejeitado é tentado novamente uma vez com o mesmo pedido. Se a nova tentativa também falhar, o ficheiro falha com um erro de `script_quality` em vez de ser escrito, e o evento de tradução `block_retry` inclui as proporções medidas. As tarefas do Agent Framework aplicam a mesma verificação em `finish_markdown_agent_translation` e geram um erro de `ValueError` que identifica os segmentos com falhas.

Os idiomas sem um bloco `script_quality` não são afetados.

## Adicionar um idioma

Para adicionar suporte a um novo idioma:

1. Adicione o código do idioma e o nome apresentado aos utilitários de idiomas.
2. Adicione ou mapeie um tipo de letra em `src/co_op_translator/fonts/font_language_mappings.yml`.
3. Teste os resultados da tradução de Markdown e de imagens.
4. Abra um pedido de pull request com o mapeamento e as notas de validação.