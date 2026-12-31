# Podržani jezici

Co-op Translator podržava sljedeće jezične kodove za prijevod teksta, bilježnica i slika.

Ako želite dodati novi jezik, ažurirajte mapiranja jezika i fontova u `src/co_op_translator/fonts/` i testirajte jezik prije slanja zahtjeva za povlačenje promjena.

| Jezični kod | Naziv jezika | Font | Podrška za RTL | Poznati problemi |
| --- | --- | --- | --- | --- |
| en | engleski | NotoSans-Medium.ttf | Ne | Ne |
| fr | francuski | NotoSans-Medium.ttf | Ne | Ne |
| es | španjolski | NotoSans-Medium.ttf | Ne | Ne |
| de | njemački | NotoSans-Medium.ttf | Ne | Ne |
| ru | ruski | NotoSans-Medium.ttf | Ne | Ne |
| ar | arapski | NotoSansArabic-Medium.ttf | Da | Ne |
| fa | perzijski (farsi) | NotoSansArabic-Medium.ttf | Da | Ne |
| ur | urdu | NotoSansArabic-Medium.ttf | Da | Ne |
| zh-CN | kineski (pojednostavljeni) | NotoSansCJK-Medium.ttc | Ne | Ne |
| zh-MO | kineski (tradicionalni, Makao) | NotoSansCJK-Medium.ttc | Ne | Ne |
| zh-HK | kineski (tradicionalni, Hong Kong) | NotoSansCJK-Medium.ttc | Ne | Ne |
| zh-TW | kineski (tradicionalni, Tajvan) | NotoSansCJK-Medium.ttc | Ne | Ne |
| ja | japanski | NotoSansCJK-Medium.ttc | Ne | Ne |
| ko | korejski | NotoSansCJK-Medium.ttc | Ne | Ne |
| hi | hindski | NotoSansDevanagari-Medium.ttf | Ne | Ne |
| bn | bengalski | NotoSansBengali-Medium.ttf | Ne | Ne |
| mr | marathi | NotoSansDevanagari-Medium.ttf | Ne | Ne |
| ne | nepalski | NotoSansDevanagari-Medium.ttf | Ne | Ne |
| pa | pandžapski (gurmuki) | NotoSansGurmukhi-Medium.ttf | Ne | Ne |
| pt-PT | portugalski (Portugal) | NotoSans-Medium.ttf | Ne | Ne |
| pt-BR | portugalski (Brazil) | NotoSans-Medium.ttf | Ne | Ne |
| it | talijanski | NotoSans-Medium.ttf | Ne | Ne |
| lt | litavski | NotoSans-Medium.ttf | Ne | Ne |
| pl | poljski | NotoSans-Medium.ttf | Ne | Ne |
| tr | turski | NotoSans-Medium.ttf | Ne | Ne |
| el | grčki | NotoSans-Medium.ttf | Ne | Ne |
| th | tajski | NotoSansThai-Medium.ttf | Ne | Ne |
| sv | švedski | NotoSans-Medium.ttf | Ne | Ne |
| da | danski | NotoSans-Medium.ttf | Ne | Ne |
| no | norveški | NotoSans-Medium.ttf | Ne | Ne |
| fi | finski | NotoSans-Medium.ttf | Ne | Ne |
| nl | nizozemski | NotoSans-Medium.ttf | Ne | Ne |
| he | hebrejski | NotoSansHebrew-Medium.ttf | Da | Ne |
| vi | vijetnamski | NotoSans-Medium.ttf | Ne | Ne |
| id | indonezijski | NotoSans-Medium.ttf | Ne | Ne |
| ms | malajski | NotoSans-Medium.ttf | Ne | Ne |
| tl | tagalog (filipinski) | NotoSans-Medium.ttf | Ne | Ne |
| sw | svahili | NotoSans-Medium.ttf | Ne | Ne |
| hu | mađarski | NotoSans-Medium.ttf | Ne | Ne |
| cs | češki | NotoSans-Medium.ttf | Ne | Ne |
| sk | slovački | NotoSans-Medium.ttf | Ne | Ne |
| ro | rumunjski | NotoSans-Medium.ttf | Ne | Ne |
| bg | bugarski | NotoSans-Medium.ttf | Ne | Ne |
| sr | srpski (ćirilica) | NotoSans-Medium.ttf | Ne | Ne |
| hr | hrvatski | NotoSans-Medium.ttf | Ne | Ne |
| sl | slovenski | NotoSans-Medium.ttf | Ne | Ne |
| uk | ukrajinski | NotoSans-Medium.ttf | Ne | Ne |
| my | burmanski (mjanmarsko pismo) | NotoSansMyanmar-Medium.ttf | Ne | Ne |
| ta | tamilski | NotoSansTamil-Medium.ttf | Ne | Ne |
| et | estonski | NotoSans-Medium.ttf | Ne | Ne |
| pcm | nigerijski pidžin | NotoSans-Medium.ttf | Ne | Ne |
| te | teluški | NotoSans-Medium.ttf | Ne | Ne |
| ml | malajalamski | NotoSans-Medium.ttf | Ne | Ne |
| kn | kanada | NotoSans-Medium.ttf | Ne | Ne |
| km | kmerski | NotoSansKhmer-Medium.ttf | Ne | Ne |

## Privremeno nepodržani jezici

| Jezični kod | Naziv jezika | Status | Razlog |
| --- | --- | --- | --- |
| mni | manipuri (meitei mayek) | Privremeno nepodržano | Trenutačne implementacije modela ne daju pouzdano valjan izlaz na pismu Meitei Mayek. Zato je ono isključeno iz `all` prijevoda, a izričiti zahtjevi ne uspijevaju prije pozivanja modela. Podrška će se ponovno procijeniti nakon budućih ažuriranja modela i vratiti kada prođe provjere kvalitete prijevoda. |

## Provjera kvalitete pisma

Neki se jezici pišu pismima koja modeli ne generiraju pouzdano. Slabiji model može ostaviti izvorni tekst na engleskom, zapisati ciljni jezik latinicom ili prijeći na drugo pismo. Kako se takav izlaz ne bi zapisao kao uspješan prijevod, za jezik se može definirati `script_quality` pravilo u `src/co_op_translator/fonts/font_language_mappings.yml`:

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

Nakon prijevoda svakog odsječka uklanjaju se rasponi koda, rezervirana mjesta, URL-ovi, odredišta poveznica i HTML oznake, a preostala se slova razvrstavaju prema Unicode bloku. Odsječak se odbacuje ako manje od `min_required_share` slova pripada `required_blocks`, ili ako više od `max_forbidden_share` pripada `forbidden_blocks`. Latinična su slova dopuštena do preostalog udjela kako bi nazivi proizvoda, identifikatori i kratice mogli ostati zapisani latinicom. Odsječci s manje od `min_letters` slova ((zadano 20)) ne podliježu provjeri.

Odbijeni odsječak ponovno se pokušava prevesti jednom, uz isti upit. Ako i ponovni pokušaj ne uspije, obrada datoteke završava pogreškom `script_quality` umjesto zapisivanja, a događaj prijevoda `block_retry` sadrži izmjerene udjele. Zadaci Agent Framework primjenjuju istu provjeru u `finish_markdown_agent_translation` i izazivaju pogrešku `ValueError` u kojoj su navedeni neuspjeli odsječci.

Jezici bez `script_quality` bloka nisu obuhvaćeni.

## Dodavanje jezika

Da biste dodali podršku za novi jezik:

1. Dodajte jezični kod i prikazni naziv u pomoćne programe za jezike.
2. Dodajte font ili definirajte njegovo mapiranje u `src/co_op_translator/fonts/font_language_mappings.yml`.
3. Testirajte izlaz prijevoda Markdowna i slika.
4. Pošaljite zahtjev za povlačenje promjena s mapiranjem i bilješkama o provjeri.