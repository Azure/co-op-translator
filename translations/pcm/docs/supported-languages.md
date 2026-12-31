# Languages wey e support

Co-op Translator dey support these language codes for text, notebook, and image translation output.

If you wan add new language, update the language and font mappings under `src/co_op_translator/fonts/` and test the language before you open pull request.

| Language Code | Language Name | Font | RTL Support | Known Issues |
| --- | --- | --- | --- | --- |
| en | English | NotoSans-Medium.ttf | No | No |
| fr | French | NotoSans-Medium.ttf | No | No |
| es | Spanish | NotoSans-Medium.ttf | No | No |
| de | German | NotoSans-Medium.ttf | No | No |
| ru | Russian | NotoSans-Medium.ttf | No | No |
| ar | Arabic | NotoSansArabic-Medium.ttf | Yes | No |
| fa | Persian (Farsi) | NotoSansArabic-Medium.ttf | Yes | No |
| ur | Urdu | NotoSansArabic-Medium.ttf | Yes | No |
| zh-CN | Chinese (Simplified) | NotoSansCJK-Medium.ttc | No | No |
| zh-MO | Chinese (Traditional, Macau) | NotoSansCJK-Medium.ttc | No | No |
| zh-HK | Chinese (Traditional, Hong Kong) | NotoSansCJK-Medium.ttc | No | No |
| zh-TW | Chinese (Traditional, Taiwan) | NotoSansCJK-Medium.ttc | No | No |
| ja | Japanese | NotoSansCJK-Medium.ttc | No | No |
| ko | Korean | NotoSansCJK-Medium.ttc | No | No |
| hi | Hindi | NotoSansDevanagari-Medium.ttf | No | No |
| bn | Bengali | NotoSansBengali-Medium.ttf | No | No |
| mr | Marathi | NotoSansDevanagari-Medium.ttf | No | No |
| ne | Nepali | NotoSansDevanagari-Medium.ttf | No | No |
| pa | Punjabi (Gurmukhi) | NotoSansGurmukhi-Medium.ttf | No | No |
| pt-PT | Portuguese (Portugal) | NotoSans-Medium.ttf | No | No |
| pt-BR | Portuguese (Brazil) | NotoSans-Medium.ttf | No | No |
| it | Italian | NotoSans-Medium.ttf | No | No |
| lt | Lithuanian | NotoSans-Medium.ttf | No | No |
| pl | Polish | NotoSans-Medium.ttf | No | No |
| tr | Turkish | NotoSans-Medium.ttf | No | No |
| el | Greek | NotoSans-Medium.ttf | No | No |
| th | Thai | NotoSansThai-Medium.ttf | No | No |
| sv | Swedish | NotoSans-Medium.ttf | No | No |
| da | Danish | NotoSans-Medium.ttf | No | No |
| no | Norwegian | NotoSans-Medium.ttf | No | No |
| fi | Finnish | NotoSans-Medium.ttf | No | No |
| nl | Dutch | NotoSans-Medium.ttf | No | No |
| he | Hebrew | NotoSansHebrew-Medium.ttf | Yes | No |
| vi | Vietnamese | NotoSans-Medium.ttf | No | No |
| id | Indonesian | NotoSans-Medium.ttf | No | No |
| ms | Malay | NotoSans-Medium.ttf | No | No |
| tl | Tagalog (Filipino) | NotoSans-Medium.ttf | No | No |
| sw | Swahili | NotoSans-Medium.ttf | No | No |
| hu | Hungarian | NotoSans-Medium.ttf | No | No |
| cs | Czech | NotoSans-Medium.ttf | No | No |
| sk | Slovak | NotoSans-Medium.ttf | No | No |
| ro | Romanian | NotoSans-Medium.ttf | No | No |
| bg | Bulgarian | NotoSans-Medium.ttf | No | No |
| sr | Serbian (Cyrillic) | NotoSans-Medium.ttf | No | No |
| hr | Croatian | NotoSans-Medium.ttf | No | No |
| sl | Slovenian | NotoSans-Medium.ttf | No | No |
| uk | Ukrainian | NotoSans-Medium.ttf | No | No |
| my | Burmese (Myanmar) | NotoSansMyanmar-Medium.ttf | No | No |
| ta | Tamil | NotoSansTamil-Medium.ttf | No | No |
| et | Estonian | NotoSans-Medium.ttf | No | No |
| pcm | Nigerian Pidgin | NotoSans-Medium.ttf | No | No |
| te | Telugu | NotoSans-Medium.ttf | No | No |
| ml | Malayalam | NotoSans-Medium.ttf | No | No |
| kn | Kannada | NotoSans-Medium.ttf | No | No |
| km | Khmer | NotoSansKhmer-Medium.ttf | No | No |

## Languages Wey No Dey Support For Now

| Language Code | Language Name | Status | Reason |
| --- | --- | --- | --- |
| mni | Manipuri (Meitei Mayek) | Dem no support am for now | Current model deployments no dey reliably produce valid Meitei Mayek output. Dem no include am for `all` translations, and explicit requests go fail before any model call. Dem go check support again after future model updates and restore am once translation quality checks pass. |

## Script Quality Validation

Some languages dey use scripts wey models no dey generate reliably. Weak model fit leave the English source as e be, write the target language with Latin letters, or switch go another script. To stop this kind output from being saved as successful translation, a language fit declare `script_quality` policy inside `src/co_op_translator/fonts/font_language_mappings.yml`:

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

After dem translate each chunk, dem remove code spans, placeholders, URLs, link destinations, and HTML tags, then classify the remaining letters by Unicode block. Dem go reject the chunk when fewer than `min_required_share` of the letters dey inside `required_blocks`, or more than `max_forbidden_share` dey inside `forbidden_blocks`. Latin letters fit take the remaining share so product names, identifiers, and acronyms fit stay in Latin script. Dem no dey judge chunks wey get fewer than `min_letters` letters (default 20) inside dem.

Dem go retry rejected chunk once with the same prompt. If the retry still fail, the file go fail with `script_quality` error instead of dem writing am, and the `block_retry` translation event go carry the measured shares. Agent Framework jobs dey apply the same check in `finish_markdown_agent_translation` and raise `ValueError` wey name the chunks wey fail.

Languages wey no get `script_quality` block no dey affected.

## Add Language

To add support for new language:

1. Add the language code and display name to the language utilities.
2. Add or map font inside `src/co_op_translator/fonts/font_language_mappings.yml`.
3. Test Markdown and image translation output.
4. Open pull request with the mapping and validation notes.