# Understøttede sprog

Co-op Translator understøtter følgende sprogkoder til oversættelse af tekst, notesbøger og billeder.

Hvis du vil tilføje et nyt sprog, skal du opdatere sprog- og skrifttypetilknytningerne under `src/co_op_translator/fonts/` og teste sproget, før du åbner en pull request.

| Sprogkode | Sprognavn | Skrifttype | RTL-understøttelse | Kendte problemer |
| --- | --- | --- | --- | --- |
| en | Engelsk | NotoSans-Medium.ttf | Nej | Nej |
| fr | Fransk | NotoSans-Medium.ttf | Nej | Nej |
| es | Spansk | NotoSans-Medium.ttf | Nej | Nej |
| de | Tysk | NotoSans-Medium.ttf | Nej | Nej |
| ru | Russisk | NotoSans-Medium.ttf | Nej | Nej |
| ar | Arabisk | NotoSansArabic-Medium.ttf | Ja | Nej |
| fa | Persisk (Farsi) | NotoSansArabic-Medium.ttf | Ja | Nej |
| ur | Urdu | NotoSansArabic-Medium.ttf | Ja | Nej |
| zh-CN | Kinesisk (Forenklet) | NotoSansCJK-Medium.ttc | Nej | Nej |
| zh-MO | Kinesisk (Traditionel, Macao) | NotoSansCJK-Medium.ttc | Nej | Nej |
| zh-HK | Kinesisk (Traditionel, Hongkong) | NotoSansCJK-Medium.ttc | Nej | Nej |
| zh-TW | Kinesisk (Traditionel, Taiwan) | NotoSansCJK-Medium.ttc | Nej | Nej |
| ja | Japansk | NotoSansCJK-Medium.ttc | Nej | Nej |
| ko | Koreansk | NotoSansCJK-Medium.ttc | Nej | Nej |
| hi | Hindi | NotoSansDevanagari-Medium.ttf | Nej | Nej |
| bn | Bengali | NotoSansBengali-Medium.ttf | Nej | Nej |
| mr | Marathi | NotoSansDevanagari-Medium.ttf | Nej | Nej |
| ne | Nepalesisk | NotoSansDevanagari-Medium.ttf | Nej | Nej |
| pa | Punjabi (Gurmukhi) | NotoSansGurmukhi-Medium.ttf | Nej | Nej |
| pt-PT | Portugisisk (Portugal) | NotoSans-Medium.ttf | Nej | Nej |
| pt-BR | Portugisisk (Brasilien) | NotoSans-Medium.ttf | Nej | Nej |
| it | Italiensk | NotoSans-Medium.ttf | Nej | Nej |
| lt | Litauisk | NotoSans-Medium.ttf | Nej | Nej |
| pl | Polsk | NotoSans-Medium.ttf | Nej | Nej |
| tr | Tyrkisk | NotoSans-Medium.ttf | Nej | Nej |
| el | Græsk | NotoSans-Medium.ttf | Nej | Nej |
| th | Thai | NotoSansThai-Medium.ttf | Nej | Nej |
| sv | Svensk | NotoSans-Medium.ttf | Nej | Nej |
| da | Dansk | NotoSans-Medium.ttf | Nej | Nej |
| no | Norsk | NotoSans-Medium.ttf | Nej | Nej |
| fi | Finsk | NotoSans-Medium.ttf | Nej | Nej |
| nl | Hollandsk | NotoSans-Medium.ttf | Nej | Nej |
| he | Hebraisk | NotoSansHebrew-Medium.ttf | Ja | Nej |
| vi | Vietnamesisk | NotoSans-Medium.ttf | Nej | Nej |
| id | Indonesisk | NotoSans-Medium.ttf | Nej | Nej |
| ms | Malajisk | NotoSans-Medium.ttf | Nej | Nej |
| tl | Tagalog (Filippinsk) | NotoSans-Medium.ttf | Nej | Nej |
| sw | Swahili | NotoSans-Medium.ttf | Nej | Nej |
| hu | Ungarsk | NotoSans-Medium.ttf | Nej | Nej |
| cs | Tjekkisk | NotoSans-Medium.ttf | Nej | Nej |
| sk | Slovakisk | NotoSans-Medium.ttf | Nej | Nej |
| ro | Rumænsk | NotoSans-Medium.ttf | Nej | Nej |
| bg | Bulgarsk | NotoSans-Medium.ttf | Nej | Nej |
| sr | Serbisk (Kyrillisk) | NotoSans-Medium.ttf | Nej | Nej |
| hr | Kroatisk | NotoSans-Medium.ttf | Nej | Nej |
| sl | Slovensk | NotoSans-Medium.ttf | Nej | Nej |
| uk | Ukrainsk | NotoSans-Medium.ttf | Nej | Nej |
| my | Burmesisk (Myanmar) | NotoSansMyanmar-Medium.ttf | Nej | Nej |
| ta | Tamilsk | NotoSansTamil-Medium.ttf | Nej | Nej |
| et | Estisk | NotoSans-Medium.ttf | Nej | Nej |
| pcm | Nigeriansk pidgin | NotoSans-Medium.ttf | Nej | Nej |
| te | Telugu | NotoSans-Medium.ttf | Nej | Nej |
| ml | Malayalam | NotoSans-Medium.ttf | Nej | Nej |
| kn | Kannada | NotoSans-Medium.ttf | Nej | Nej |
| km | Khmer | NotoSansKhmer-Medium.ttf | Nej | Nej |

## Midlertidigt ikke-understøttede sprog

| Sprogkode | Sprognavn | Status | Årsag |
| --- | --- | --- | --- |
| mni | Manipuri (Meitei Mayek) | Midlertidigt ikke understøttet | De aktuelle modelinstallationer producerer ikke pålideligt gyldige resultater på Meitei Mayek. Det er udelukket fra `all` oversættelser, og eksplicitte anmodninger afvises, før der foretages et modelkald. Understøttelsen vil blive revurderet efter fremtidige modelopdateringer og genindført, når kvalitetstjek af oversættelsen er bestået. |

## Validering af skriptkvalitet

Nogle sprog skrives med skriftsystemer, som modellerne ikke genererer pålideligt. En svag model kan lade den engelske kildetekst stå, gengive målsproget med latinske bogstaver eller skifte til et andet skriftsystem. For at forhindre, at sådant output gemmes som en vellykket oversættelse, kan et sprog erklære en `script_quality` politik i `src/co_op_translator/fonts/font_language_mappings.yml`:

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

Når hver del er oversat, fjernes kodeafsnit, pladsholdere, URL'er, linkdestinationer og HTML-tags, og de resterende bogstaver klassificeres efter Unicode-blok. Delen afvises, når færre end `min_required_share` af bogstaverne falder inden for `required_blocks`, eller mere end `max_forbidden_share` falder inden for `forbidden_blocks`. Latinske bogstaver er tilladt op til den resterende andel, så produktnavne, identifikatorer og akronymer kan forblive skrevet med latinsk skrift. Dele med færre end `min_letters` bogstaver ((standard: 20)) vurderes ikke.

En afvist del forsøges oversat igen én gang med samme prompt. Hvis det andet forsøg også mislykkes, mislykkes filen med en `script_quality` fejl i stedet for at blive skrevet, og oversættelseshændelsen indeholder de målte andele. Agent Framework-job anvender samme kontrol i `block_retry` og udløser en `finish_markdown_agent_translation` med angivelse af de dele, der mislykkedes. `ValueError` fejl med navne på de mislykkede dele.

Sprog uden en `script_quality` blok påvirkes ikke.

## Tilføj et sprog

Sådan tilføjer du understøttelse af et nyt sprog:

1. Føj sprogkoden og visningsnavnet til sprogværktøjerne.
2. Tilføj eller tilknyt en skrifttype i `src/co_op_translator/fonts/font_language_mappings.yml`.
3. Test oversættelse af Markdown og billeder.
4. Åbn en pull request med tilknytningen og valideringsnoterne.