# Palaikomos kalbos

„Co-op Translator“ palaiko šiuos kalbų kodus tekstui, bloknotams ir vaizdams versti.

Norėdami pridėti naują kalbą, atnaujinkite kalbų ir šriftų susiejimus faile `src/co_op_translator/fonts/` ir prieš pateikdami pull request patikrinkite, ar kalba veikia.

| Kalbos kodas | Kalbos pavadinimas | Šriftas | Rašoma iš dešinės į kairę | Žinomos problemos |
| --- | --- | --- | --- | --- |
| en | Anglų | NotoSans-Medium.ttf | Ne | Ne |
| fr | Prancūzų | NotoSans-Medium.ttf | Ne | Ne |
| es | Ispanų | NotoSans-Medium.ttf | Ne | Ne |
| de | Vokiečių | NotoSans-Medium.ttf | Ne | Ne |
| ru | Rusų | NotoSans-Medium.ttf | Ne | Ne |
| ar | Arabų | NotoSansArabic-Medium.ttf | Taip | Ne |
| fa | Persų (Farsi) | NotoSansArabic-Medium.ttf | Taip | Ne |
| ur | Urdu | NotoSansArabic-Medium.ttf | Taip | Ne |
| zh-CN | Kinų (Supaprastinta) | NotoSansCJK-Medium.ttc | Ne | Ne |
| zh-MO | Kinų (Tradicinė, Makao) | NotoSansCJK-Medium.ttc | Ne | Ne |
| zh-HK | Kinų (Tradicinė, Honkongas) | NotoSansCJK-Medium.ttc | Ne | Ne |
| zh-TW | Kinų (Tradicinė, Taivanas) | NotoSansCJK-Medium.ttc | Ne | Ne |
| ja | Japonų | NotoSansCJK-Medium.ttc | Ne | Ne |
| ko | Korėjiečių | NotoSansCJK-Medium.ttc | Ne | Ne |
| hi | Hindi | NotoSansDevanagari-Medium.ttf | Ne | Ne |
| bn | Bengalų | NotoSansBengali-Medium.ttf | Ne | Ne |
| mr | Maratų | NotoSansDevanagari-Medium.ttf | Ne | Ne |
| ne | Nepalų | NotoSansDevanagari-Medium.ttf | Ne | Ne |
| pa | Pandžabų (Gurmukhi) | NotoSansGurmukhi-Medium.ttf | Ne | Ne |
| pt-PT | Portugalų (Portugalija) | NotoSans-Medium.ttf | Ne | Ne |
| pt-BR | Portugalų (Brazilija) | NotoSans-Medium.ttf | Ne | Ne |
| it | Italų | NotoSans-Medium.ttf | Ne | Ne |
| lt | Lietuvių | NotoSans-Medium.ttf | Ne | Ne |
| pl | Lenkų | NotoSans-Medium.ttf | Ne | Ne |
| tr | Turkų | NotoSans-Medium.ttf | Ne | Ne |
| el | Graikų | NotoSans-Medium.ttf | Ne | Ne |
| th | Tajų | NotoSansThai-Medium.ttf | Ne | Ne |
| sv | Švedų | NotoSans-Medium.ttf | Ne | Ne |
| da | Danų | NotoSans-Medium.ttf | Ne | Ne |
| no | Norvegų | NotoSans-Medium.ttf | Ne | Ne |
| fi | Suomių | NotoSans-Medium.ttf | Ne | Ne |
| nl | Olandų | NotoSans-Medium.ttf | Ne | Ne |
| he | Hebrajų | NotoSansHebrew-Medium.ttf | Taip | Ne |
| vi | Vietnamiečių | NotoSans-Medium.ttf | Ne | Ne |
| id | Indoneziečių | NotoSans-Medium.ttf | Ne | Ne |
| ms | Malajų | NotoSans-Medium.ttf | Ne | Ne |
| tl | Tagalų (Filipiniečių) | NotoSans-Medium.ttf | Ne | Ne |
| sw | Svahilių | NotoSans-Medium.ttf | Ne | Ne |
| hu | Vengrų | NotoSans-Medium.ttf | Ne | Ne |
| cs | Čekų | NotoSans-Medium.ttf | Ne | Ne |
| sk | Slovakų | NotoSans-Medium.ttf | Ne | Ne |
| ro | Rumunų | NotoSans-Medium.ttf | Ne | Ne |
| bg | Bulgarų | NotoSans-Medium.ttf | Ne | Ne |
| sr | Serbų (Kirilica) | NotoSans-Medium.ttf | Ne | Ne |
| hr | Kroatų | NotoSans-Medium.ttf | Ne | Ne |
| sl | Slovėnų | NotoSans-Medium.ttf | Ne | Ne |
| uk | Ukrainiečių | NotoSans-Medium.ttf | Ne | Ne |
| my | Birmiečių (Mianmaro raštas) | NotoSansMyanmar-Medium.ttf | Ne | Ne |
| ta | Tamilų | NotoSansTamil-Medium.ttf | Ne | Ne |
| et | Estų | NotoSans-Medium.ttf | Ne | Ne |
| pcm | Nigerijos pidžinų | NotoSans-Medium.ttf | Ne | Ne |
| te | Telugų | NotoSans-Medium.ttf | Ne | Ne |
| ml | Malajalių | NotoSans-Medium.ttf | Ne | Ne |
| kn | Kanadų | NotoSans-Medium.ttf | Ne | Ne |
| km | Khmerų | NotoSansKhmer-Medium.ttf | Ne | Ne |

## Laikinai nepalaikomos kalbos

| Kalbos kodas | Kalbos pavadinimas | Būsena | Priežastis |
| --- | --- | --- | --- |
| mni | Manipurių (Meitei Mayek) | Laikinai nepalaikoma | Dabartiniai modelių diegimai nepatikimai generuoja tinkamą Meitei Mayek tekstą. Ši kalba neįtraukiama į `all` vertimus, o aiškiai pateikti vertimo prašymai atmetami dar prieš kreipiantis į modelį. Palaikymas bus įvertintas iš naujo po būsimų modelių atnaujinimų ir atkurtas, kai kalba sėkmingai praeis vertimo kokybės patikras. |

## Rašto kokybės tikrinimas

Kai kurios kalbos rašomos rašmenimis, kurių modeliai patikimai negeneruoja. Silpnas modelis gali palikti anglišką šaltinio tekstą, užrašyti tikslinę kalbą lotyniškomis raidėmis arba pereiti prie kito rašto. Kad toks rezultatas nebūtų įrašytas kaip sėkmingas vertimas, kalbai galima nurodyti `script_quality` politiką faile `src/co_op_translator/fonts/font_language_mappings.yml`:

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

Išvertus kiekvieną fragmentą, pašalinami kodo fragmentai, vietaženkliai, URL adresai, nuorodų paskirties vietos ir HTML žymos, o likusios raidės suskirstomos pagal Unicode bloką. Fragmentas atmetamas, kai mažiau nei `min_required_share` raidžių patenka į `required_blocks`, arba daugiau nei `max_forbidden_share` patenka į `forbidden_blocks`. Likusią dalį gali sudaryti lotyniškos raidės, todėl produktų pavadinimai, identifikatoriai ir akronimai gali likti lotynišku raštu. Fragmentai, kuriuose yra mažiau nei `min_letters` raidžių ((numatytoji reikšmė – 20)) nevertinami.

Atmestas fragmentas vieną kartą verčiamas iš naujo naudojant tą pačią užklausą. Jei ir pakartotinis bandymas nepavyksta, failo apdorojimas baigiamas klaida `script_quality` užuot įrašius failą, o `block_retry` vertimo įvykyje pateikiamos išmatuotos dalys. „Agent Framework“ užduotims taikoma ta pati patikra faile `finish_markdown_agent_translation` ir pateikiama klaida `ValueError` kurioje nurodomi nepavykę fragmentai.

Kalbos, kurios neturi `script_quality` bloko, tai nepaveikia.

## Pridėti kalbą

Norėdami įtraukti naujos kalbos palaikymą:

1. Kalbų pagalbinėse priemonėse pridėkite kalbos kodą ir rodomą pavadinimą.
2. Faile pridėkite šriftą arba nurodykite jo susiejimą `src/co_op_translator/fonts/font_language_mappings.yml`.
3. Patikrinkite, ar tinkamai verčiamas Markdown tekstas ir vaizdai.
4. Pateikite pull request su susiejimu ir patikros pastabomis.