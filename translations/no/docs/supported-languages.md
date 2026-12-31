# Språk som støttes

Co-op Translator støtter følgende språkkoder for tekst-, notatbok- og bildeoversettelser.

Hvis du vil legge til et nytt språk, oppdaterer du språk- og skrifttilordningene under `src/co_op_translator/fonts/` og tester språket før du åpner en pull request.

| Språkkode | Språknavn | Skrift | Støtte for RTL | Kjente problemer |
| --- | --- | --- | --- | --- |
| en | Engelsk | NotoSans-Medium.ttf | Nei | Nei |
| fr | Fransk | NotoSans-Medium.ttf | Nei | Nei |
| es | Spansk | NotoSans-Medium.ttf | Nei | Nei |
| de | Tysk | NotoSans-Medium.ttf | Nei | Nei |
| ru | Russisk | NotoSans-Medium.ttf | Nei | Nei |
| ar | Arabisk | NotoSansArabic-Medium.ttf | Ja | Nei |
| fa | Persisk (Farsi) | NotoSansArabic-Medium.ttf | Ja | Nei |
| ur | Urdu | NotoSansArabic-Medium.ttf | Ja | Nei |
| zh-CN | Kinesisk (Forenklet) | NotoSansCJK-Medium.ttc | Nei | Nei |
| zh-MO | Kinesisk (Tradisjonell, Macao) | NotoSansCJK-Medium.ttc | Nei | Nei |
| zh-HK | Kinesisk (Tradisjonell, Hongkong) | NotoSansCJK-Medium.ttc | Nei | Nei |
| zh-TW | Kinesisk (Tradisjonell, Taiwan) | NotoSansCJK-Medium.ttc | Nei | Nei |
| ja | Japansk | NotoSansCJK-Medium.ttc | Nei | Nei |
| ko | Koreansk | NotoSansCJK-Medium.ttc | Nei | Nei |
| hi | Hindi | NotoSansDevanagari-Medium.ttf | Nei | Nei |
| bn | Bengali | NotoSansBengali-Medium.ttf | Nei | Nei |
| mr | Marathi | NotoSansDevanagari-Medium.ttf | Nei | Nei |
| ne | Nepali | NotoSansDevanagari-Medium.ttf | Nei | Nei |
| pa | Punjabi (Gurmukhi) | NotoSansGurmukhi-Medium.ttf | Nei | Nei |
| pt-PT | Portugisisk (Portugal) | NotoSans-Medium.ttf | Nei | Nei |
| pt-BR | Portugisisk (Brasil) | NotoSans-Medium.ttf | Nei | Nei |
| it | Italiensk | NotoSans-Medium.ttf | Nei | Nei |
| lt | Litauisk | NotoSans-Medium.ttf | Nei | Nei |
| pl | Polsk | NotoSans-Medium.ttf | Nei | Nei |
| tr | Tyrkisk | NotoSans-Medium.ttf | Nei | Nei |
| el | Gresk | NotoSans-Medium.ttf | Nei | Nei |
| th | Thai | NotoSansThai-Medium.ttf | Nei | Nei |
| sv | Svensk | NotoSans-Medium.ttf | Nei | Nei |
| da | Dansk | NotoSans-Medium.ttf | Nei | Nei |
| no | Norsk | NotoSans-Medium.ttf | Nei | Nei |
| fi | Finsk | NotoSans-Medium.ttf | Nei | Nei |
| nl | Nederlandsk | NotoSans-Medium.ttf | Nei | Nei |
| he | Hebraisk | NotoSansHebrew-Medium.ttf | Ja | Nei |
| vi | Vietnamesisk | NotoSans-Medium.ttf | Nei | Nei |
| id | Indonesisk | NotoSans-Medium.ttf | Nei | Nei |
| ms | Malayisk | NotoSans-Medium.ttf | Nei | Nei |
| tl | Tagalog (Filippinsk) | NotoSans-Medium.ttf | Nei | Nei |
| sw | Swahili | NotoSans-Medium.ttf | Nei | Nei |
| hu | Ungarsk | NotoSans-Medium.ttf | Nei | Nei |
| cs | Tsjekkisk | NotoSans-Medium.ttf | Nei | Nei |
| sk | Slovakisk | NotoSans-Medium.ttf | Nei | Nei |
| ro | Rumensk | NotoSans-Medium.ttf | Nei | Nei |
| bg | Bulgarsk | NotoSans-Medium.ttf | Nei | Nei |
| sr | Serbisk (Kyrillisk) | NotoSans-Medium.ttf | Nei | Nei |
| hr | Kroatisk | NotoSans-Medium.ttf | Nei | Nei |
| sl | Slovensk | NotoSans-Medium.ttf | Nei | Nei |
| uk | Ukrainsk | NotoSans-Medium.ttf | Nei | Nei |
| my | Burmesisk (Myanmar) | NotoSansMyanmar-Medium.ttf | Nei | Nei |
| ta | Tamil | NotoSansTamil-Medium.ttf | Nei | Nei |
| et | Estisk | NotoSans-Medium.ttf | Nei | Nei |
| pcm | Nigeriansk pidgin | NotoSans-Medium.ttf | Nei | Nei |
| te | Telugu | NotoSans-Medium.ttf | Nei | Nei |
| ml | Malayalam | NotoSans-Medium.ttf | Nei | Nei |
| kn | Kannada | NotoSans-Medium.ttf | Nei | Nei |
| km | Khmer | NotoSansKhmer-Medium.ttf | Nei | Nei |

## Språk som midlertidig ikke støttes

| Språkkode | Språknavn | Status | Årsak |
| --- | --- | --- | --- |
| mni | Manipuri (Meitei Mayek) | Midlertidig ikke støttet | De gjeldende modelldistribusjonene produserer ikke pålitelig gyldig Meitei Mayek-utdata. Språket er utelatt fra `all` oversettelser, og eksplisitte forespørsler avvises før et modellkall foretas. Støtten vil bli vurdert på nytt etter fremtidige modelloppdateringer og gjeninnføres når kvalitetskontrollene for oversettelser bestås. |

## Validering av skriptkvalitet

Noen språk skrives med skriftsystemer som modellene ikke genererer pålitelig. En svak modell kan la den engelske kildeteksten stå, skrive målspråket med latinske bokstaver eller bruke et annet skriftsystem. For å hindre at slike utdata blir lagret som en vellykket oversettelse, kan et språk angi en `script_quality` policy i `src/co_op_translator/fonts/font_language_mappings.yml`:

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

Når hver del er oversatt, fjernes kodeområder, plassholdere, URL-er, lenkemål og HTML-tagger, og de gjenværende bokstavene klassifiseres etter Unicode-blokk. Delen avvises når færre enn `min_required_share` av bokstavene faller innenfor `required_blocks`, eller når mer enn `max_forbidden_share` faller innenfor `forbidden_blocks`. Latinske bokstaver tillates opptil den resterende andelen, slik at produktnavn, identifikatorer og akronymer kan beholdes med latinsk skrift. Deler med færre enn `min_letters` bokstaver (standardverdi 20) vurderes ikke.

En avvist del forsøkes oversatt på nytt én gang med samme instruksjon. Hvis det nye forsøket også mislykkes, mislykkes filen med en `script_quality` feil i stedet for å bli skrevet, og `block_retry` oversettelseshendelsen inneholder de målte andelene. Agent Framework-jobber utfører den samme kontrollen i `finish_markdown_agent_translation` og utløser en `ValueError` som oppgir delene som mislyktes.

Språk uten en `script_quality` blokk påvirkes ikke.

## Legg til et språk

Slik legger du til støtte for et nytt språk:

1. Legg til språkkoden og visningsnavnet i språkverktøyene.
2. Legg til eller tilordne en skrift i `src/co_op_translator/fonts/font_language_mappings.yml`.
3. Test oversettelsesutdata for Markdown og bilder.
4. Åpne en pull request med tilordningen og valideringsmerknadene.