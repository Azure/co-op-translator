# Támogatott nyelvek

A Co-op Translator a következő nyelvkódokat támogatja szövegek, jegyzetfüzetek és képek fordításához.

Új nyelv hozzáadásához frissítse a nyelvi és betűkészlet-megfeleltetéseket itt: `src/co_op_translator/fonts/` és tesztelje a nyelvet a lekéréses kérelem megnyitása előtt.

| Nyelvkód | Nyelv neve | Betűkészlet | Jobbról balra írás támogatása | Ismert problémák |
| --- | --- | --- | --- | --- |
| en | Angol | NotoSans-Medium.ttf | Nem | Nem |
| fr | Francia | NotoSans-Medium.ttf | Nem | Nem |
| es | Spanyol | NotoSans-Medium.ttf | Nem | Nem |
| de | Német | NotoSans-Medium.ttf | Nem | Nem |
| ru | Orosz | NotoSans-Medium.ttf | Nem | Nem |
| ar | Arab | NotoSansArabic-Medium.ttf | Igen | Nem |
| fa | Perzsa (fárszi) | NotoSansArabic-Medium.ttf | Igen | Nem |
| ur | Urdu | NotoSansArabic-Medium.ttf | Igen | Nem |
| zh-CN | Kínai (Egyszerűsített) | NotoSansCJK-Medium.ttc | Nem | Nem |
| zh-MO | Kínai (Hagyományos, Makaó) | NotoSansCJK-Medium.ttc | Nem | Nem |
| zh-HK | Kínai (Hagyományos, Hongkong) | NotoSansCJK-Medium.ttc | Nem | Nem |
| zh-TW | Kínai (Hagyományos, Tajvan) | NotoSansCJK-Medium.ttc | Nem | Nem |
| ja | Japán | NotoSansCJK-Medium.ttc | Nem | Nem |
| ko | Koreai | NotoSansCJK-Medium.ttc | Nem | Nem |
| hi | Hindi | NotoSansDevanagari-Medium.ttf | Nem | Nem |
| bn | Bengáli | NotoSansBengali-Medium.ttf | Nem | Nem |
| mr | Maráthi | NotoSansDevanagari-Medium.ttf | Nem | Nem |
| ne | Nepáli | NotoSansDevanagari-Medium.ttf | Nem | Nem |
| pa | Pandzsábi (Gurmukhi) | NotoSansGurmukhi-Medium.ttf | Nem | Nem |
| pt-PT | Portugál (Portugália) | NotoSans-Medium.ttf | Nem | Nem |
| pt-BR | Portugál (Brazília) | NotoSans-Medium.ttf | Nem | Nem |
| it | Olasz | NotoSans-Medium.ttf | Nem | Nem |
| lt | Litván | NotoSans-Medium.ttf | Nem | Nem |
| pl | Lengyel | NotoSans-Medium.ttf | Nem | Nem |
| tr | Török | NotoSans-Medium.ttf | Nem | Nem |
| el | Görög | NotoSans-Medium.ttf | Nem | Nem |
| th | Thai | NotoSansThai-Medium.ttf | Nem | Nem |
| sv | Svéd | NotoSans-Medium.ttf | Nem | Nem |
| da | Dán | NotoSans-Medium.ttf | Nem | Nem |
| no | Norvég | NotoSans-Medium.ttf | Nem | Nem |
| fi | Finn | NotoSans-Medium.ttf | Nem | Nem |
| nl | Holland | NotoSans-Medium.ttf | Nem | Nem |
| he | Héber | NotoSansHebrew-Medium.ttf | Igen | Nem |
| vi | Vietnámi | NotoSans-Medium.ttf | Nem | Nem |
| id | Indonéz | NotoSans-Medium.ttf | Nem | Nem |
| ms | Maláj | NotoSans-Medium.ttf | Nem | Nem |
| tl | Tagalog (Filipínó) | NotoSans-Medium.ttf | Nem | Nem |
| sw | Szuahéli | NotoSans-Medium.ttf | Nem | Nem |
| hu | Magyar | NotoSans-Medium.ttf | Nem | Nem |
| cs | Cseh | NotoSans-Medium.ttf | Nem | Nem |
| sk | Szlovák | NotoSans-Medium.ttf | Nem | Nem |
| ro | Román | NotoSans-Medium.ttf | Nem | Nem |
| bg | Bolgár | NotoSans-Medium.ttf | Nem | Nem |
| sr | Szerb (Cirill) | NotoSans-Medium.ttf | Nem | Nem |
| hr | Horvát | NotoSans-Medium.ttf | Nem | Nem |
| sl | Szlovén | NotoSans-Medium.ttf | Nem | Nem |
| uk | Ukrán | NotoSans-Medium.ttf | Nem | Nem |
| my | Burmai (Mianmari) | NotoSansMyanmar-Medium.ttf | Nem | Nem |
| ta | Tamil | NotoSansTamil-Medium.ttf | Nem | Nem |
| et | Észt | NotoSans-Medium.ttf | Nem | Nem |
| pcm | Nigériai pidzsin | NotoSans-Medium.ttf | Nem | Nem |
| te | Telugu | NotoSans-Medium.ttf | Nem | Nem |
| ml | Malajálam | NotoSans-Medium.ttf | Nem | Nem |
| kn | Kannada | NotoSans-Medium.ttf | Nem | Nem |
| km | Khmer | NotoSansKhmer-Medium.ttf | Nem | Nem |

## Ideiglenesen nem támogatott nyelvek

| Nyelvkód | Nyelv neve | Állapot | Indok |
| --- | --- | --- | --- |
| mni | Manipuri (Meitei Mayek) | Ideiglenesen nem támogatott | A jelenlegi modelltelepítések nem állítanak elő megbízhatóan érvényes Meitei Mayek kimenetet. Ezért kimarad a `all` fordításokból, és a kifejezett kérések már a modell meghívása előtt hibát jeleznek. A támogatást a jövőbeli modellfrissítések után újraértékeljük, és akkor állítjuk vissza, ha a fordítás minőségi ellenőrzései sikeresek. |

## Írásrendszer-minőség ellenőrzése

Egyes nyelvek írásrendszerét a modellek nem tudják megbízhatóan előállítani. Egy gyenge modell változatlanul hagyhatja az angol forrásszöveget, latin betűkkel írhatja át a célnyelvet, vagy másik írásrendszerre válthat. Annak megakadályozására, hogy az ilyen kimenet sikeres fordításként kerüljön mentésre, egy nyelv megadhat egy `script_quality` szabályzatot itt: `src/co_op_translator/fonts/font_language_mappings.yml`:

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

Az egyes szövegrészek fordítása után eltávolítjuk a kódspaneket, helyőrzőket, URL-eket, hivatkozások célcímeit és HTML-címkéit, a fennmaradó betűket pedig az Unicode-blokkjuk alapján osztályozzuk. A szövegrészt elutasítjuk, ha a betűk kevesebb mint `min_required_share` része esik a következő tartományba: `required_blocks`, vagy ha több mint `max_forbidden_share` esik a következő tartományba: `forbidden_blocks`. A fennmaradó arány erejéig latin betűk is megengedettek, így a terméknevek, azonosítók és betűszavak latin írásrendszerűek maradhatnak. A `min_letters` betűnél rövidebb szövegrészeket (alapértelmezés szerint 20) nem értékeljük.

Az elutasított szövegrészt egyszer újrapróbáljuk ugyanazzal a prompttal. Ha az újrapróbálkozás is sikertelen, a fájl mentés helyett `script_quality` hibával leáll, a `block_retry` fordítási esemény pedig tartalmazza a mért arányokat. Az Agent Framework-feladatok ugyanezt az ellenőrzést alkalmazzák a következő helyen: `finish_markdown_agent_translation` és egy `ValueError` hibát jelez, amely megnevezi a sikertelen szövegrészeket.

Azok a nyelvek, amelyeknek nincs `script_quality` blokkjuk, nem érintettek.

## Nyelv hozzáadása

Új nyelv támogatásának hozzáadásához:

1. Adja hozzá a nyelvkódot és a megjelenített nevet a nyelvi segédfüggvényekhez.
2. Adjon hozzá vagy rendeljen hozzá egy betűkészletet itt: `src/co_op_translator/fonts/font_language_mappings.yml`.
3. Tesztelje a Markdown- és képfordítás kimenetét.
4. Nyissa meg a lekéréses kérelmet a megfeleltetésekkel és az ellenőrzési megjegyzésekkel.