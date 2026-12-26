# Språk som stöds

Co-op Translator stöder följande språkkoder för text-, anteckningsboks- och bildöversättningar.

Om du vill lägga till ett nytt språk uppdaterar du språk- och teckensnittsmappningarna i `src/co_op_translator/fonts/` och testar språket innan du öppnar en pull request.

| Språkkod | Språknamn | Teckensnitt | Stöd för höger-till-vänster | Kända problem |
| --- | --- | --- | --- | --- |
| en | Engelska | NotoSans-Medium.ttf | Nej | Nej |
| fr | Franska | NotoSans-Medium.ttf | Nej | Nej |
| es | Spanska | NotoSans-Medium.ttf | Nej | Nej |
| de | Tyska | NotoSans-Medium.ttf | Nej | Nej |
| ru | Ryska | NotoSans-Medium.ttf | Nej | Nej |
| ar | Arabiska | NotoSansArabic-Medium.ttf | Ja | Nej |
| fa | Persiska (Farsi) | NotoSansArabic-Medium.ttf | Ja | Nej |
| ur | Urdu | NotoSansArabic-Medium.ttf | Ja | Nej |
| zh-CN | Kinesiska (Förenklad) | NotoSansCJK-Medium.ttc | Nej | Nej |
| zh-MO | Kinesiska (Traditionell, Macau) | NotoSansCJK-Medium.ttc | Nej | Nej |
| zh-HK | Kinesiska (Traditionell, Hongkong) | NotoSansCJK-Medium.ttc | Nej | Nej |
| zh-TW | Kinesiska (Traditionell, Taiwan) | NotoSansCJK-Medium.ttc | Nej | Nej |
| ja | Japanska | NotoSansCJK-Medium.ttc | Nej | Nej |
| ko | Koreanska | NotoSansCJK-Medium.ttc | Nej | Nej |
| hi | Hindi | NotoSansDevanagari-Medium.ttf | Nej | Nej |
| bn | Bengali | NotoSansBengali-Medium.ttf | Nej | Nej |
| mr | Marathi | NotoSansDevanagari-Medium.ttf | Nej | Nej |
| ne | Nepali | NotoSansDevanagari-Medium.ttf | Nej | Nej |
| pa | Punjabi (Gurmukhi) | NotoSansGurmukhi-Medium.ttf | Nej | Nej |
| pt-PT | Portugisiska (Portugal) | NotoSans-Medium.ttf | Nej | Nej |
| pt-BR | Portugisiska (Brasilien) | NotoSans-Medium.ttf | Nej | Nej |
| it | Italienska | NotoSans-Medium.ttf | Nej | Nej |
| lt | Litauiska | NotoSans-Medium.ttf | Nej | Nej |
| pl | Polska | NotoSans-Medium.ttf | Nej | Nej |
| tr | Turkiska | NotoSans-Medium.ttf | Nej | Nej |
| el | Grekiska | NotoSans-Medium.ttf | Nej | Nej |
| th | Thailändska | NotoSansThai-Medium.ttf | Nej | Nej |
| sv | Svenska | NotoSans-Medium.ttf | Nej | Nej |
| da | Danska | NotoSans-Medium.ttf | Nej | Nej |
| no | Norska | NotoSans-Medium.ttf | Nej | Nej |
| fi | Finska | NotoSans-Medium.ttf | Nej | Nej |
| nl | Nederländska | NotoSans-Medium.ttf | Nej | Nej |
| he | Hebreiska | NotoSansHebrew-Medium.ttf | Ja | Nej |
| vi | Vietnamesiska | NotoSans-Medium.ttf | Nej | Nej |
| id | Indonesiska | NotoSans-Medium.ttf | Nej | Nej |
| ms | Malajiska | NotoSans-Medium.ttf | Nej | Nej |
| tl | Tagalog (Filipino) | NotoSans-Medium.ttf | Nej | Nej |
| sw | Swahili | NotoSans-Medium.ttf | Nej | Nej |
| hu | Ungerska | NotoSans-Medium.ttf | Nej | Nej |
| cs | Tjeckiska | NotoSans-Medium.ttf | Nej | Nej |
| sk | Slovakiska | NotoSans-Medium.ttf | Nej | Nej |
| ro | Rumänska | NotoSans-Medium.ttf | Nej | Nej |
| bg | Bulgariska | NotoSans-Medium.ttf | Nej | Nej |
| sr | Serbiska (Kyrilliska) | NotoSans-Medium.ttf | Nej | Nej |
| hr | Kroatiska | NotoSans-Medium.ttf | Nej | Nej |
| sl | Slovenska | NotoSans-Medium.ttf | Nej | Nej |
| uk | Ukrainska | NotoSans-Medium.ttf | Nej | Nej |
| my | Burmesiska (Myanmar) | NotoSansMyanmar-Medium.ttf | Nej | Nej |
| ta | Tamil | NotoSansTamil-Medium.ttf | Nej | Nej |
| et | Estniska | NotoSans-Medium.ttf | Nej | Nej |
| pcm | Nigeriansk pidgin | NotoSans-Medium.ttf | Nej | Nej |
| te | Telugu | NotoSans-Medium.ttf | Nej | Nej |
| ml | Malayalam | NotoSans-Medium.ttf | Nej | Nej |
| kn | Kannada | NotoSans-Medium.ttf | Nej | Nej |
| km | Khmer | NotoSansKhmer-Medium.ttf | Nej | Nej |

## Språk som tillfälligt inte stöds

| Språkkod | Språknamn | Status | Orsak |
| --- | --- | --- | --- |
| mni | Manipuri (Meitei Mayek) | Stöds inte tillfälligt | De aktuella modelldistributionerna ger inte tillförlitligt giltig utdata på Meitei Mayek. Språket är undantaget från `all` översättningar, och uttryckliga begäranden misslyckas innan något modell-anrop görs. Stödet kommer att utvärderas på nytt efter framtida modelluppdateringar och återinföras när kvalitetskontrollerna för översättning har godkänts. |

## Validering av skriptkvalitet

Vissa språk skrivs med skriftsystem som modellerna inte genererar tillförlitligt. En svag modell kan låta den engelska källtexten stå kvar, återge målspråket med latinska bokstäver eller använda ett annat skriftsystem. För att förhindra att sådana resultat skrivs som lyckade översättningar kan ett språk ange en `script_quality` policy i `src/co_op_translator/fonts/font_language_mappings.yml`:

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

När varje textsegment har översatts tas kodavsnitt, platshållare, URL:er, länkmål och HTML-taggar bort, och de återstående bokstäverna klassificeras efter Unicode-block. Textsegmentet underkänns om färre än `min_required_share` av bokstäverna faller inom `required_blocks`, eller om fler än `max_forbidden_share` faller inom `forbidden_blocks`. Latinska bokstäver tillåts upp till den återstående andelen, så att produktnamn, identifierare och akronymer kan stå kvar med latinskt skriftsystem. Textsegment med färre än `min_letters` bokstäver ((standardvärde 20)) bedöms inte.

Ett underkänt textsegment görs om en gång med samma prompt. Om även omförsöket misslyckas misslyckas filen med ett `script_quality` fel i stället för att skrivas, och översättningshändelsen innehåller de uppmätta andelarna. Agent Framework-jobb tillämpar samma kontroll i `block_retry` och utlöser ett `finish_markdown_agent_translation` som anger `ValueError` vilka textsegment som misslyckades.

Språk utan ett `script_quality` block påverkas inte.

## Lägg till ett språk

Så här lägger du till stöd för ett nytt språk:

1. Lägg till språkkoden och visningsnamnet i språkverktygen.
2. Lägg till eller mappa ett teckensnitt i `src/co_op_translator/fonts/font_language_mappings.yml`.
3. Testa översättningsresultatet för Markdown och bilder.
4. Öppna en pull request med mappningen och valideringsanteckningarna.