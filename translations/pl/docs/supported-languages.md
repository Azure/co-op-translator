# Obsługiwane języki

Co-op Translator obsługuje następujące kody języków dla tekstu, notatników i tłumaczeń obrazów.

Aby dodać nowy język, zaktualizuj mapowania języka i czcionek w `src/co_op_translator/fonts/` i przetestuj język przed otwarciem pull requesta.

| Kod języka | Nazwa języka | Czcionka | Obsługa RTL | Znane problemy |
| --- | --- | --- | --- | --- |
| en | angielski | NotoSans-Medium.ttf | Nie | Nie |
| fr | francuski | NotoSans-Medium.ttf | Nie | Nie |
| es | hiszpański | NotoSans-Medium.ttf | Nie | Nie |
| de | niemiecki | NotoSans-Medium.ttf | Nie | Nie |
| ru | rosyjski | NotoSans-Medium.ttf | Nie | Nie |
| ar | arabski | NotoSansArabic-Medium.ttf | Tak | Nie |
| fa | perski (farsi) | NotoSansArabic-Medium.ttf | Tak | Nie |
| ur | urdu | NotoSansArabic-Medium.ttf | Tak | Nie |
| zh-CN | chiński (uproszczony) | NotoSansCJK-Medium.ttc | Nie | Nie |
| zh-MO | chiński (tradycyjny, Makau) | NotoSansCJK-Medium.ttc | Nie | Nie |
| zh-HK | chiński (tradycyjny, Hongkong) | NotoSansCJK-Medium.ttc | Nie | Nie |
| zh-TW | chiński (tradycyjny, Tajwan) | NotoSansCJK-Medium.ttc | Nie | Nie |
| ja | japoński | NotoSansCJK-Medium.ttc | Nie | Nie |
| ko | koreański | NotoSansCJK-Medium.ttc | Nie | Nie |
| hi | hindi | NotoSansDevanagari-Medium.ttf | Nie | Nie |
| bn | bengalski | NotoSansBengali-Medium.ttf | Nie | Nie |
| mr | marathi | NotoSansDevanagari-Medium.ttf | Nie | Nie |
| ne | nepalski | NotoSansDevanagari-Medium.ttf | Nie | Nie |
| pa | pendżabski (gurmukhi) | NotoSansGurmukhi-Medium.ttf | Nie | Nie |
| pt-PT | portugalski (Portugalia) | NotoSans-Medium.ttf | Nie | Nie |
| pt-BR | portugalski (Brazylia) | NotoSans-Medium.ttf | Nie | Nie |
| it | włoski | NotoSans-Medium.ttf | Nie | Nie |
| lt | litewski | NotoSans-Medium.ttf | Nie | Nie |
| pl | polski | NotoSans-Medium.ttf | Nie | Nie |
| tr | turecki | NotoSans-Medium.ttf | Nie | Nie |
| el | grecki | NotoSans-Medium.ttf | Nie | Nie |
| th | tajski | NotoSansThai-Medium.ttf | Nie | Nie |
| sv | szwedzki | NotoSans-Medium.ttf | Nie | Nie |
| da | duński | NotoSans-Medium.ttf | Nie | Nie |
| no | norweski | NotoSans-Medium.ttf | Nie | Nie |
| fi | fiński | NotoSans-Medium.ttf | Nie | Nie |
| nl | niderlandzki | NotoSans-Medium.ttf | Nie | Nie |
| he | hebrajski | NotoSansHebrew-Medium.ttf | Tak | Nie |
| vi | wietnamski | NotoSans-Medium.ttf | Nie | Nie |
| id | indonezyjski | NotoSans-Medium.ttf | Nie | Nie |
| ms | malajski | NotoSans-Medium.ttf | Nie | Nie |
| tl | tagalski (filipiński) | NotoSans-Medium.ttf | Nie | Nie |
| sw | suahili | NotoSans-Medium.ttf | Nie | Nie |
| hu | węgierski | NotoSans-Medium.ttf | Nie | Nie |
| cs | czeski | NotoSans-Medium.ttf | Nie | Nie |
| sk | słowacki | NotoSans-Medium.ttf | Nie | Nie |
| ro | rumuński | NotoSans-Medium.ttf | Nie | Nie |
| bg | bułgarski | NotoSans-Medium.ttf | Nie | Nie |
| sr | serbski (cyrylica) | NotoSans-Medium.ttf | Nie | Nie |
| hr | chorwacki | NotoSans-Medium.ttf | Nie | Nie |
| sl | słoweński | NotoSans-Medium.ttf | Nie | Nie |
| uk | ukraiński | NotoSans-Medium.ttf | Nie | Nie |
| my | birmański (mjanma) | NotoSansMyanmar-Medium.ttf | Nie | Nie |
| ta | tamilski | NotoSansTamil-Medium.ttf | Nie | Nie |
| et | estoński | NotoSans-Medium.ttf | Nie | Nie |
| pcm | nigeryjski pidżyn | NotoSans-Medium.ttf | Nie | Nie |
| te | telugu | NotoSans-Medium.ttf | Nie | Nie |
| ml | malajalam | NotoSans-Medium.ttf | Nie | Nie |
| kn | kannada | NotoSans-Medium.ttf | Nie | Nie |
| km | khmerski | NotoSansKhmer-Medium.ttf | Nie | Nie |

## Języki tymczasowo nieobsługiwane

| Kod języka | Nazwa języka | Status | Powód |
| --- | --- | --- | --- |
| mni | manipuri (meitei majek) | Tymczasowo nieobsługiwany | Bieżące wdrożenia modeli nie generują niezawodnie poprawnych tekstów w piśmie meitei majek. Język ten jest wykluczony z `all` tłumaczeń, a jawne żądania są odrzucane przed wywołaniem modelu. Obsługa zostanie ponownie oceniona po przyszłych aktualizacjach modeli i przywrócona po pomyślnym przejściu kontroli jakości tłumaczenia. |

## Walidacja jakości pisma

Niektóre języki zapisuje się pismami, których modele nie generują niezawodnie. Słabszy model może pozostawić angielski tekst źródłowy, zapisać język docelowy alfabetem łacińskim lub użyć innego pisma. Aby zapobiec zapisaniu takiego wyniku jako poprawnego tłumaczenia, dla języka można zadeklarować `script_quality` zasadę w `src/co_op_translator/fonts/font_language_mappings.yml`:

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

Po przetłumaczeniu każdego fragmentu usuwane są zakresy kodu, symbole zastępcze, adresy URL, miejsca docelowe linków i tagi HTML, a pozostałe litery są klasyfikowane według bloku Unicode. Fragment jest odrzucany, gdy mniej niż `min_required_share` liter należy do `required_blocks`lub więcej niż `max_forbidden_share` należy do `forbidden_blocks`Pozostały odsetek może składać się z liter łacińskich, dzięki czemu nazwy produktów, identyfikatory i akronimy mogą pozostać zapisane alfabetem łacińskim. Fragmenty zawierające mniej niż `min_letters` liter ((domyślnie 20)) nie podlegają ocenie.

Odrzucony fragment jest ponownie tłumaczony jeden raz przy użyciu tego samego promptu. Jeśli ponowna próba również się nie powiedzie, operacja na pliku kończy się błędem `script_quality` zamiast zapisu, a zdarzenie `block_retry` tłumaczenia zawiera zmierzone wartości procentowe. Zadania Agent Framework stosują tę samą kontrolę w `finish_markdown_agent_translation` i zgłaszają `ValueError` zawierający nazwy fragmentów, które nie przeszły walidacji.

Języki, które nie mają bloku `script_quality` nie podlegają tej kontroli.

## Dodawanie języka

Aby dodać obsługę nowego języka:

1. Dodaj kod języka i wyświetlaną nazwę w narzędziach językowych.
2. Dodaj czcionkę lub przypisz ją w `src/co_op_translator/fonts/font_language_mappings.yml`.
3. Przetestuj tłumaczenie Markdown i obrazów.
4. Otwórz pull request zawierający mapowanie i uwagi dotyczące walidacji.