# Podporované jazyky

Co-op Translator podporuje následující kódy jazyků pro překlad textu, poznámkových bloků a obrázků.

Chcete-li přidat nový jazyk, aktualizujte mapování jazyků a písem v `src/co_op_translator/fonts/` a před otevřením žádosti o začlenění změny jazyk otestujte.

| Kód jazyka | Název jazyka | Písmo | Podpora RTL | Známé problémy |
| --- | --- | --- | --- | --- |
| en | angličtina | NotoSans-Medium.ttf | Ne | Ne |
| fr | francouzština | NotoSans-Medium.ttf | Ne | Ne |
| es | španělština | NotoSans-Medium.ttf | Ne | Ne |
| de | němčina | NotoSans-Medium.ttf | Ne | Ne |
| ru | ruština | NotoSans-Medium.ttf | Ne | Ne |
| ar | arabština | NotoSansArabic-Medium.ttf | Ano | Ne |
| fa | perština (fársí) | NotoSansArabic-Medium.ttf | Ano | Ne |
| ur | urdština | NotoSansArabic-Medium.ttf | Ano | Ne |
| zh-CN | čínština (zjednodušená) | NotoSansCJK-Medium.ttc | Ne | Ne |
| zh-MO | čínština (tradiční, Macao) | NotoSansCJK-Medium.ttc | Ne | Ne |
| zh-HK | čínština (tradiční, Hongkong) | NotoSansCJK-Medium.ttc | Ne | Ne |
| zh-TW | čínština (tradiční, Tchaj-wan) | NotoSansCJK-Medium.ttc | Ne | Ne |
| ja | japonština | NotoSansCJK-Medium.ttc | Ne | Ne |
| ko | korejština | NotoSansCJK-Medium.ttc | Ne | Ne |
| hi | hindština | NotoSansDevanagari-Medium.ttf | Ne | Ne |
| bn | bengálština | NotoSansBengali-Medium.ttf | Ne | Ne |
| mr | maráthština | NotoSansDevanagari-Medium.ttf | Ne | Ne |
| ne | nepálština | NotoSansDevanagari-Medium.ttf | Ne | Ne |
| pa | paňdžábština (gurmukhí) | NotoSansGurmukhi-Medium.ttf | Ne | Ne |
| pt-PT | portugalština (Portugalsko) | NotoSans-Medium.ttf | Ne | Ne |
| pt-BR | portugalština (Brazílie) | NotoSans-Medium.ttf | Ne | Ne |
| it | italština | NotoSans-Medium.ttf | Ne | Ne |
| lt | litevština | NotoSans-Medium.ttf | Ne | Ne |
| pl | polština | NotoSans-Medium.ttf | Ne | Ne |
| tr | turečtina | NotoSans-Medium.ttf | Ne | Ne |
| el | řečtina | NotoSans-Medium.ttf | Ne | Ne |
| th | thajština | NotoSansThai-Medium.ttf | Ne | Ne |
| sv | švédština | NotoSans-Medium.ttf | Ne | Ne |
| da | dánština | NotoSans-Medium.ttf | Ne | Ne |
| no | norština | NotoSans-Medium.ttf | Ne | Ne |
| fi | finština | NotoSans-Medium.ttf | Ne | Ne |
| nl | nizozemština | NotoSans-Medium.ttf | Ne | Ne |
| he | hebrejština | NotoSansHebrew-Medium.ttf | Ano | Ne |
| vi | vietnamština | NotoSans-Medium.ttf | Ne | Ne |
| id | indonéština | NotoSans-Medium.ttf | Ne | Ne |
| ms | malajština | NotoSans-Medium.ttf | Ne | Ne |
| tl | tagalština (filipínština) | NotoSans-Medium.ttf | Ne | Ne |
| sw | svahilština | NotoSans-Medium.ttf | Ne | Ne |
| hu | maďarština | NotoSans-Medium.ttf | Ne | Ne |
| cs | čeština | NotoSans-Medium.ttf | Ne | Ne |
| sk | slovenština | NotoSans-Medium.ttf | Ne | Ne |
| ro | rumunština | NotoSans-Medium.ttf | Ne | Ne |
| bg | bulharština | NotoSans-Medium.ttf | Ne | Ne |
| sr | srbština (cyrilice) | NotoSans-Medium.ttf | Ne | Ne |
| hr | chorvatština | NotoSans-Medium.ttf | Ne | Ne |
| sl | slovinština | NotoSans-Medium.ttf | Ne | Ne |
| uk | ukrajinština | NotoSans-Medium.ttf | Ne | Ne |
| my | barmština (myanmarské písmo) | NotoSansMyanmar-Medium.ttf | Ne | Ne |
| ta | tamilština | NotoSansTamil-Medium.ttf | Ne | Ne |
| et | estonština | NotoSans-Medium.ttf | Ne | Ne |
| pcm | nigerijský pidžin | NotoSans-Medium.ttf | Ne | Ne |
| te | telugština | NotoSans-Medium.ttf | Ne | Ne |
| ml | malajálamština | NotoSans-Medium.ttf | Ne | Ne |
| kn | kannadština | NotoSans-Medium.ttf | Ne | Ne |
| km | khmerština | NotoSansKhmer-Medium.ttf | Ne | Ne |

## Dočasně nepodporované jazyky

| Kód jazyka | Název jazyka | Stav | Důvod |
| --- | --- | --- | --- |
| mni | manipurština (Meitei Mayek) | Dočasně nepodporováno | Současná nasazení modelů nedokážou spolehlivě vytvářet správný výstup v písmu Meitei Mayek. Toto písmo je vyloučeno z `all` překladů a explicitní požadavky jsou odmítnuty ještě před voláním modelu. Podpora bude znovu posouzena po budoucích aktualizacích modelu a obnovena, jakmile budou splněny kontroly kvality překladu. |

## Ověřování kvality písma

Některé jazyky se zapisují písmem, které modely nevytvářejí spolehlivě. Slabší model může ponechat anglický zdrojový text, přepsat cílový jazyk latinkou nebo přejít na jiné písmo. Aby se takový výstup nezapisoval jako úspěšný překlad, může jazyk deklarovat `script_quality` zásadu v `src/co_op_translator/fonts/font_language_mappings.yml`:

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

Po překladu každého segmentu se odstraní části kódu, zástupné symboly, adresy URL, cíle odkazů a značky HTML a zbývající písmena se zařadí podle bloku Unicode. Segment je odmítnut, pokud do `min_required_share` písmen spadá méně než `required_blocks`nebo pokud do `max_forbidden_share` spadá více než `forbidden_blocks`. Latinská písmena jsou povolena až do zbývajícího podílu, aby názvy produktů, identifikátory a zkratky mohly zůstat v latince. Segmenty s méně než `min_letters` písmeny ((výchozí hodnota 20)) se nehodnotí.

Odmítnutý segment se jednou znovu zkusí přeložit se stejným zadáním. Pokud se nezdaří ani opakovaný pokus, zpracování souboru skončí chybou `script_quality` místo jeho zápisu a událost `block_retry` překladu bude obsahovat naměřené podíly. Úlohy Agent Framework používají stejnou kontrolu v `finish_markdown_agent_translation` a vyvolají chybu `ValueError` s uvedením neúspěšných segmentů.

Jazyků bez bloku `script_quality` se toto netýká.

## Přidání jazyka

Chcete-li přidat podporu nového jazyka:

1. Přidejte kód jazyka a zobrazovaný název do jazykových nástrojů.
2. Přidejte písmo nebo namapujte existující písmo v `src/co_op_translator/fonts/font_language_mappings.yml`.
3. Otestujte výstup překladu Markdownu a obrázků.
4. Otevřete žádost o začlenění změny s mapováním a poznámkami k ověření.