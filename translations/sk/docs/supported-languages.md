# Podporované jazyky

Co-op Translator podporuje nasledujúce kódy jazykov pre výstupy prekladov textu, poznámkových blokov a obrázkov.

Ak chcete pridať nový jazyk, aktualizujte mapovania jazykov a písiem v `src/co_op_translator/fonts/` a pred odoslaním žiadosti o zlúčenie jazyk otestujte.

| Kód jazyka | Názov jazyka | Písmo | Podpora RTL | Známe problémy |
| --- | --- | --- | --- | --- |
| en | Angličtina | NotoSans-Medium.ttf | Nie | Nie |
| fr | Francúzština | NotoSans-Medium.ttf | Nie | Nie |
| es | Španielčina | NotoSans-Medium.ttf | Nie | Nie |
| de | Nemčina | NotoSans-Medium.ttf | Nie | Nie |
| ru | Ruština | NotoSans-Medium.ttf | Nie | Nie |
| ar | Arabčina | NotoSansArabic-Medium.ttf | Áno | Nie |
| fa | Perzština (fársí) | NotoSansArabic-Medium.ttf | Áno | Nie |
| ur | Urdčina | NotoSansArabic-Medium.ttf | Áno | Nie |
| zh-CN | Čínština (zjednodušená) | NotoSansCJK-Medium.ttc | Nie | Nie |
| zh-MO | Čínština (tradičná, Macao) | NotoSansCJK-Medium.ttc | Nie | Nie |
| zh-HK | Čínština (tradičná, Hongkong) | NotoSansCJK-Medium.ttc | Nie | Nie |
| zh-TW | Čínština (tradičná, Taiwan) | NotoSansCJK-Medium.ttc | Nie | Nie |
| ja | Japončina | NotoSansCJK-Medium.ttc | Nie | Nie |
| ko | Kórejčina | NotoSansCJK-Medium.ttc | Nie | Nie |
| hi | Hindčina | NotoSansDevanagari-Medium.ttf | Nie | Nie |
| bn | Bengálčina | NotoSansBengali-Medium.ttf | Nie | Nie |
| mr | Maráthčina | NotoSansDevanagari-Medium.ttf | Nie | Nie |
| ne | Nepálčina | NotoSansDevanagari-Medium.ttf | Nie | Nie |
| pa | Pandžábčina (gurmukhí) | NotoSansGurmukhi-Medium.ttf | Nie | Nie |
| pt-PT | Portugalčina (Portugalsko) | NotoSans-Medium.ttf | Nie | Nie |
| pt-BR | Portugalčina (Brazília) | NotoSans-Medium.ttf | Nie | Nie |
| it | Taliančina | NotoSans-Medium.ttf | Nie | Nie |
| lt | Litovčina | NotoSans-Medium.ttf | Nie | Nie |
| pl | Poľština | NotoSans-Medium.ttf | Nie | Nie |
| tr | Turečtina | NotoSans-Medium.ttf | Nie | Nie |
| el | Gréčtina | NotoSans-Medium.ttf | Nie | Nie |
| th | Thajčina | NotoSansThai-Medium.ttf | Nie | Nie |
| sv | Švédčina | NotoSans-Medium.ttf | Nie | Nie |
| da | Dánčina | NotoSans-Medium.ttf | Nie | Nie |
| no | Nórčina | NotoSans-Medium.ttf | Nie | Nie |
| fi | Fínčina | NotoSans-Medium.ttf | Nie | Nie |
| nl | Holandčina | NotoSans-Medium.ttf | Nie | Nie |
| he | Hebrejčina | NotoSansHebrew-Medium.ttf | Áno | Nie |
| vi | Vietnamčina | NotoSans-Medium.ttf | Nie | Nie |
| id | Indonézština | NotoSans-Medium.ttf | Nie | Nie |
| ms | Malajčina | NotoSans-Medium.ttf | Nie | Nie |
| tl | Tagalčina (Filipínčina) | NotoSans-Medium.ttf | Nie | Nie |
| sw | Svahilčina | NotoSans-Medium.ttf | Nie | Nie |
| hu | Maďarčina | NotoSans-Medium.ttf | Nie | Nie |
| cs | Čeština | NotoSans-Medium.ttf | Nie | Nie |
| sk | Slovenčina | NotoSans-Medium.ttf | Nie | Nie |
| ro | Rumunčina | NotoSans-Medium.ttf | Nie | Nie |
| bg | Bulharčina | NotoSans-Medium.ttf | Nie | Nie |
| sr | Srbčina (cyrilika) | NotoSans-Medium.ttf | Nie | Nie |
| hr | Chorvátčina | NotoSans-Medium.ttf | Nie | Nie |
| sl | Slovinčina | NotoSans-Medium.ttf | Nie | Nie |
| uk | Ukrajinčina | NotoSans-Medium.ttf | Nie | Nie |
| my | Barmčina (mjanmarské písmo) | NotoSansMyanmar-Medium.ttf | Nie | Nie |
| ta | Tamilčina | NotoSansTamil-Medium.ttf | Nie | Nie |
| et | Estónčina | NotoSans-Medium.ttf | Nie | Nie |
| pcm | Nigérijský pidžin | NotoSans-Medium.ttf | Nie | Nie |
| te | Telugčina | NotoSans-Medium.ttf | Nie | Nie |
| ml | Malajálamčina | NotoSans-Medium.ttf | Nie | Nie |
| kn | Kannadčina | NotoSans-Medium.ttf | Nie | Nie |
| km | Kmérčina | NotoSansKhmer-Medium.ttf | Nie | Nie |

## Dočasne nepodporované jazyky

| Kód jazyka | Názov jazyka | Stav | Dôvod |
| --- | --- | --- | --- |
| mni | Manipuri (meitei mayek) | Dočasne nepodporované | Aktuálne nasadenia modelov nevytvárajú spoľahlivo platný výstup v písme meitei mayek. Je vylúčené z `all` prekladov a explicitné požiadavky zlyhajú ešte pred volaním modelu. Podpora sa opätovne posúdi po budúcich aktualizáciách modelov a obnoví sa, keď budú splnené kontroly kvality prekladu. |

## Overovanie kvality písma

Niektoré jazyky sa zapisujú písmami, ktoré modely nevytvárajú spoľahlivo. Slabší model môže ponechať pôvodný anglický text, prepísať cieľový jazyk latinkou alebo použiť iné písmo. Aby sa takýto výstup nezapísal ako úspešný preklad, jazyk môže deklarovať `script_quality` politiku v `src/co_op_translator/fonts/font_language_mappings.yml`:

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

Po preklade každého segmentu sa odstránia úseky kódu, zástupné symboly, adresy URL, ciele odkazov a značky HTML a zostávajúce písmená sa klasifikujú podľa bloku Unicode. Segment sa odmietne, ak menej ako `min_required_share` písmen spadá do `required_blocks`alebo viac ako `max_forbidden_share` spadá do `forbidden_blocks`Latinské písmená sú povolené až do zostávajúceho podielu, aby názvy produktov, identifikátory a skratky mohli zostať zapísané latinkou. Segmenty s menej ako `min_letters` písmenami (predvolene 20) sa neposudzujú.

Odmietnutý segment sa raz zopakuje s rovnakým promptom. Ak zlyhá aj opakovaný pokus, spracovanie súboru zlyhá s chybou `script_quality` namiesto jeho zápisu a udalosť `block_retry` prekladu obsahuje namerané podiely. Úlohy Agent Framework uplatňujú rovnakú kontrolu v `finish_markdown_agent_translation` a vyvolajú chybu `ValueError` s uvedením neúspešných segmentov.

Jazyky bez bloku `script_quality` nie sú ovplyvnené.

## Pridanie jazyka

Ak chcete pridať podporu nového jazyka:

1. Pridajte kód jazyka a zobrazovaný názov do jazykových utilít.
2. Pridajte alebo namapujte písmo v `src/co_op_translator/fonts/font_language_mappings.yml`.
3. Otestujte výstup prekladu Markdownu a obrázkov.
4. Odošlite žiadosť o zlúčenie s mapovaním a poznámkami k overeniu.