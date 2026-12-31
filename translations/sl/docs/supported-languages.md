# Podprti jeziki

Co-op Translator podpira naslednje jezikovne kode za prevajanje besedila, zvezkov in slik.

Če želite dodati nov jezik, posodobite preslikave jezikov in pisav v `src/co_op_translator/fonts/` in jezik preizkusite, preden odprete zahtevo za vključitev sprememb.

| Jezikovna koda | Ime jezika | Pisava | Podpora za pisanje od desne proti levi | Znane težave |
| --- | --- | --- | --- | --- |
| en | angleščina | NotoSans-Medium.ttf | Ne | Ne |
| fr | francoščina | NotoSans-Medium.ttf | Ne | Ne |
| es | španščina | NotoSans-Medium.ttf | Ne | Ne |
| de | nemščina | NotoSans-Medium.ttf | Ne | Ne |
| ru | ruščina | NotoSans-Medium.ttf | Ne | Ne |
| ar | arabščina | NotoSansArabic-Medium.ttf | Da | Ne |
| fa | perzijščina (farsi) | NotoSansArabic-Medium.ttf | Da | Ne |
| ur | urdujščina | NotoSansArabic-Medium.ttf | Da | Ne |
| zh-CN | kitajščina (poenostavljena) | NotoSansCJK-Medium.ttc | Ne | Ne |
| zh-MO | kitajščina (tradicionalna, Makav) | NotoSansCJK-Medium.ttc | Ne | Ne |
| zh-HK | kitajščina (tradicionalna, Hongkong) | NotoSansCJK-Medium.ttc | Ne | Ne |
| zh-TW | kitajščina (tradicionalna, Tajvan) | NotoSansCJK-Medium.ttc | Ne | Ne |
| ja | japonščina | NotoSansCJK-Medium.ttc | Ne | Ne |
| ko | korejščina | NotoSansCJK-Medium.ttc | Ne | Ne |
| hi | hindijščina | NotoSansDevanagari-Medium.ttf | Ne | Ne |
| bn | bengalščina | NotoSansBengali-Medium.ttf | Ne | Ne |
| mr | maratščina | NotoSansDevanagari-Medium.ttf | Ne | Ne |
| ne | nepalščina | NotoSansDevanagari-Medium.ttf | Ne | Ne |
| pa | pandžabščina (gurmuki) | NotoSansGurmukhi-Medium.ttf | Ne | Ne |
| pt-PT | portugalščina (Portugalska) | NotoSans-Medium.ttf | Ne | Ne |
| pt-BR | portugalščina (Brazilija) | NotoSans-Medium.ttf | Ne | Ne |
| it | italijanščina | NotoSans-Medium.ttf | Ne | Ne |
| lt | litovščina | NotoSans-Medium.ttf | Ne | Ne |
| pl | poljščina | NotoSans-Medium.ttf | Ne | Ne |
| tr | turščina | NotoSans-Medium.ttf | Ne | Ne |
| el | grščina | NotoSans-Medium.ttf | Ne | Ne |
| th | tajščina | NotoSansThai-Medium.ttf | Ne | Ne |
| sv | švedščina | NotoSans-Medium.ttf | Ne | Ne |
| da | danščina | NotoSans-Medium.ttf | Ne | Ne |
| no | norveščina | NotoSans-Medium.ttf | Ne | Ne |
| fi | finščina | NotoSans-Medium.ttf | Ne | Ne |
| nl | nizozemščina | NotoSans-Medium.ttf | Ne | Ne |
| he | hebrejščina | NotoSansHebrew-Medium.ttf | Da | Ne |
| vi | vietnamščina | NotoSans-Medium.ttf | Ne | Ne |
| id | indonezijščina | NotoSans-Medium.ttf | Ne | Ne |
| ms | malajščina | NotoSans-Medium.ttf | Ne | Ne |
| tl | tagaloščina (filipinščina) | NotoSans-Medium.ttf | Ne | Ne |
| sw | svahilščina | NotoSans-Medium.ttf | Ne | Ne |
| hu | madžarščina | NotoSans-Medium.ttf | Ne | Ne |
| cs | češčina | NotoSans-Medium.ttf | Ne | Ne |
| sk | slovaščina | NotoSans-Medium.ttf | Ne | Ne |
| ro | romunščina | NotoSans-Medium.ttf | Ne | Ne |
| bg | bolgarščina | NotoSans-Medium.ttf | Ne | Ne |
| sr | srbščina (cirilica) | NotoSans-Medium.ttf | Ne | Ne |
| hr | hrvaščina | NotoSans-Medium.ttf | Ne | Ne |
| sl | slovenščina | NotoSans-Medium.ttf | Ne | Ne |
| uk | ukrajinščina | NotoSans-Medium.ttf | Ne | Ne |
| my | burmanščina (mjanmarščina) | NotoSansMyanmar-Medium.ttf | Ne | Ne |
| ta | tamilščina | NotoSansTamil-Medium.ttf | Ne | Ne |
| et | estonščina | NotoSans-Medium.ttf | Ne | Ne |
| pcm | nigerijska pidžinščina | NotoSans-Medium.ttf | Ne | Ne |
| te | telugu | NotoSans-Medium.ttf | Ne | Ne |
| ml | malajalamščina | NotoSans-Medium.ttf | Ne | Ne |
| kn | kanadščina | NotoSans-Medium.ttf | Ne | Ne |
| km | kmerski jezik | NotoSansKhmer-Medium.ttf | Ne | Ne |

## Začasno nepodprti jeziki

| Jezikovna koda | Ime jezika | Stanje | Razlog |
| --- | --- | --- | --- |
| mni | manipurščina (meitei majek) | Začasno ni podprto | Trenutne uvedbe modelov ne ustvarjajo zanesljivo veljavnega izpisa v pisavi meitei majek. Zato je izključena iz `all` prevodov, izrecne zahteve pa so zavrnjene, še preden se izvede klic modela. Podpora bo ponovno ocenjena po prihodnjih posodobitvah modelov in obnovljena, ko bodo preverjanja kakovosti prevoda uspešna. |

## Preverjanje kakovosti pisave

Nekateri jeziki se zapisujejo s pisavami, ki jih modeli ne ustvarjajo zanesljivo. Šibkejši model lahko pusti angleško izvirno besedilo nespremenjeno, zapiše ciljni jezik z latinico ali uporabi drugo pisavo. Da takšen izpis ne bi bil shranjen kot uspešen prevod, lahko jezik določi `script_quality` pravilnik v `src/co_op_translator/fonts/font_language_mappings.yml`:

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

Po prevodu vsakega odseka se odstranijo razponi kode, nadomestni znaki, URL-ji, cilji povezav in oznake HTML, preostale črke pa se razvrstijo po bloku Unicode. Odsek je zavrnjen, če manj kot `min_required_share` črk spada v `required_blocks`, ali če več kot `max_forbidden_share` črk spada v `forbidden_blocks`. Delež latinice do preostalega dovoljenega deleža je dovoljen, zato lahko imena izdelkov, identifikatorji in kratice ostanejo zapisani z latinico. Odseki z manj kot `min_letters` črkami ((privzeto 20)) se ne preverjajo.

Zavrnjen odsek se enkrat znova poskusi prevesti z istim pozivom. Če tudi ponovni poskus ne uspe, se datoteka zaključi z napako `script_quality` namesto da bi bila shranjena, dogodek prevajanja pa vsebuje izmerjene deleže. Opravila Agent Framework uporabljajo enako preverjanje v `block_retry` in sprožijo napako `finish_markdown_agent_translation` z navedbo neuspešnih odsekov. `ValueError` Jezikov, ki nimajo bloka

, to ne zadeva. `script_quality` Dodajanje jezika

## Za dodajanje podpore za nov jezik:

V pripomočke za jezike dodajte jezikovno kodo in prikazno ime.

1. Dodajte pisavo ali določite njeno preslikavo v
2. Preizkusite prevajanje izpisa Markdown in slik. `src/co_op_translator/fonts/font_language_mappings.yml`.
3. Odprite zahtevo za vključitev sprememb s preslikavo in opombami o preverjanju.
4. .