# Ondersteunde talen

Co-op Translator ondersteunt de volgende taalcodes voor tekst-, notebook- en afbeeldingsvertalingen.

Als je een nieuwe taal wilt toevoegen, werk dan de taal- en lettertypetoewijzingen bij in `src/co_op_translator/fonts/` en test de taal voordat je een pull request opent.

| Taalcode | Taalnaam | Lettertype | Ondersteuning voor RTL | Bekende problemen |
| --- | --- | --- | --- | --- |
| en | Engels | NotoSans-Medium.ttf | Nee | Nee |
| fr | Frans | NotoSans-Medium.ttf | Nee | Nee |
| es | Spaans | NotoSans-Medium.ttf | Nee | Nee |
| de | Duits | NotoSans-Medium.ttf | Nee | Nee |
| ru | Russisch | NotoSans-Medium.ttf | Nee | Nee |
| ar | Arabisch | NotoSansArabic-Medium.ttf | Ja | Nee |
| fa | Perzisch (Farsi) | NotoSansArabic-Medium.ttf | Ja | Nee |
| ur | Urdu | NotoSansArabic-Medium.ttf | Ja | Nee |
| zh-CN | Chinees (Vereenvoudigd) | NotoSansCJK-Medium.ttc | Nee | Nee |
| zh-MO | Chinees (Traditioneel, Macau) | NotoSansCJK-Medium.ttc | Nee | Nee |
| zh-HK | Chinees (Traditioneel, Hongkong) | NotoSansCJK-Medium.ttc | Nee | Nee |
| zh-TW | Chinees (Traditioneel, Taiwan) | NotoSansCJK-Medium.ttc | Nee | Nee |
| ja | Japans | NotoSansCJK-Medium.ttc | Nee | Nee |
| ko | Koreaans | NotoSansCJK-Medium.ttc | Nee | Nee |
| hi | Hindi | NotoSansDevanagari-Medium.ttf | Nee | Nee |
| bn | Bengaals | NotoSansBengali-Medium.ttf | Nee | Nee |
| mr | Marathi | NotoSansDevanagari-Medium.ttf | Nee | Nee |
| ne | Nepalees | NotoSansDevanagari-Medium.ttf | Nee | Nee |
| pa | Punjabi (Gurmukhi) | NotoSansGurmukhi-Medium.ttf | Nee | Nee |
| pt-PT | Portugees (Portugal) | NotoSans-Medium.ttf | Nee | Nee |
| pt-BR | Portugees (Brazilië) | NotoSans-Medium.ttf | Nee | Nee |
| it | Italiaans | NotoSans-Medium.ttf | Nee | Nee |
| lt | Litouws | NotoSans-Medium.ttf | Nee | Nee |
| pl | Pools | NotoSans-Medium.ttf | Nee | Nee |
| tr | Turks | NotoSans-Medium.ttf | Nee | Nee |
| el | Grieks | NotoSans-Medium.ttf | Nee | Nee |
| th | Thai | NotoSansThai-Medium.ttf | Nee | Nee |
| sv | Zweeds | NotoSans-Medium.ttf | Nee | Nee |
| da | Deens | NotoSans-Medium.ttf | Nee | Nee |
| no | Noors | NotoSans-Medium.ttf | Nee | Nee |
| fi | Fins | NotoSans-Medium.ttf | Nee | Nee |
| nl | Nederlands | NotoSans-Medium.ttf | Nee | Nee |
| he | Hebreeuws | NotoSansHebrew-Medium.ttf | Ja | Nee |
| vi | Vietnamees | NotoSans-Medium.ttf | Nee | Nee |
| id | Indonesisch | NotoSans-Medium.ttf | Nee | Nee |
| ms | Maleis | NotoSans-Medium.ttf | Nee | Nee |
| tl | Tagalog (Filipijns) | NotoSans-Medium.ttf | Nee | Nee |
| sw | Swahili | NotoSans-Medium.ttf | Nee | Nee |
| hu | Hongaars | NotoSans-Medium.ttf | Nee | Nee |
| cs | Tsjechisch | NotoSans-Medium.ttf | Nee | Nee |
| sk | Slowaaks | NotoSans-Medium.ttf | Nee | Nee |
| ro | Roemeens | NotoSans-Medium.ttf | Nee | Nee |
| bg | Bulgaars | NotoSans-Medium.ttf | Nee | Nee |
| sr | Servisch (Cyrillisch) | NotoSans-Medium.ttf | Nee | Nee |
| hr | Kroatisch | NotoSans-Medium.ttf | Nee | Nee |
| sl | Sloveens | NotoSans-Medium.ttf | Nee | Nee |
| uk | Oekraïens | NotoSans-Medium.ttf | Nee | Nee |
| my | Birmaans (Myanmar) | NotoSansMyanmar-Medium.ttf | Nee | Nee |
| ta | Tamil | NotoSansTamil-Medium.ttf | Nee | Nee |
| et | Ests | NotoSans-Medium.ttf | Nee | Nee |
| pcm | Nigeriaans pidgin | NotoSans-Medium.ttf | Nee | Nee |
| te | Telugu | NotoSans-Medium.ttf | Nee | Nee |
| ml | Malayalam | NotoSans-Medium.ttf | Nee | Nee |
| kn | Kannada | NotoSans-Medium.ttf | Nee | Nee |
| km | Khmer | NotoSansKhmer-Medium.ttf | Nee | Nee |

## Tijdelijk niet-ondersteunde talen

| Taalcode | Taalnaam | Status | Reden |
| --- | --- | --- | --- |
| mni | Manipuri (Meitei Mayek) | Tijdelijk niet ondersteund | De huidige modelimplementaties produceren niet betrouwbaar geldige uitvoer in Meitei Mayek. Deze taal is uitgesloten van `all` vertalingen en expliciete verzoeken mislukken voordat er een model wordt aangeroepen. De ondersteuning wordt na toekomstige modelupdates opnieuw beoordeeld en hersteld zodra de kwaliteitscontroles voor vertalingen slagen. |

## Validatie van schriftkwaliteit

Sommige talen worden geschreven met schriften die modellen niet betrouwbaar genereren. Een zwak model kan de Engelse brontekst laten staan, de doeltaal in Latijnse letters omzetten of terugvallen op een ander schrift. Om te voorkomen dat dergelijke uitvoer als een geslaagde vertaling wordt opgeslagen, kan een taal een `script_quality` beleid opgeven in `src/co_op_translator/fonts/font_language_mappings.yml`:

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

Nadat elk tekstsegment is vertaald, worden codefragmenten, plaatshouders, URL's, linkbestemmingen en HTML-tags verwijderd en worden de resterende letters ingedeeld op basis van Unicode-blok. Het segment wordt afgewezen wanneer minder dan `min_required_share` van de letters binnen `required_blocks`valt, of meer dan `max_forbidden_share` binnen `forbidden_blocks`valt. Latijnse letters zijn toegestaan tot het resterende aandeel, zodat productnamen, identifiers en acroniemen in het Latijnse schrift kunnen blijven staan. Tekstsegmenten met minder dan `min_letters` letters ((standaard 20)) worden niet beoordeeld.

Een afgewezen tekstsegment wordt eenmaal opnieuw geprobeerd met dezelfde prompt. Als ook de nieuwe poging mislukt, mislukt het bestand met een `script_quality` fout in plaats van te worden opgeslagen, en bevat de `block_retry` vertaalgebeurtenis de gemeten verhoudingen. Agent Framework-taken passen dezelfde controle toe in `finish_markdown_agent_translation` en genereren een `ValueError` met de namen van de mislukte tekstsegmenten.

Talen zonder een `script_quality` blok worden niet beïnvloed.

## Een taal toevoegen

Zo voeg je ondersteuning voor een nieuwe taal toe:

1. Voeg de taalcode en weergavenaam toe aan de taalhulpprogramma's.
2. Voeg een lettertype toe of wijs er een toe in `src/co_op_translator/fonts/font_language_mappings.yml`.
3. Test de vertaling van Markdown en afbeeldingen.
4. Open een pull request met de toewijzing en validatienotities.