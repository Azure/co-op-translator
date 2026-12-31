# Подржани језици

Co-op Translator подржава следеће кодове језика за превод текста, бележница и слика.

Ако желите да додате нови језик, ажурирајте мапирања језика и фонтова у `src/co_op_translator/fonts/` и тестирајте језик пре слања захтева за спајање.

| Код језика | Назив језика | Фонт | Подршка за RTL | Познати проблеми |
| --- | --- | --- | --- | --- |
| en | енглески | NotoSans-Medium.ttf | Не | Не |
| fr | француски | NotoSans-Medium.ttf | Не | Не |
| es | шпански | NotoSans-Medium.ttf | Не | Не |
| de | немачки | NotoSans-Medium.ttf | Не | Не |
| ru | руски | NotoSans-Medium.ttf | Не | Не |
| ar | арапски | NotoSansArabic-Medium.ttf | Да | Не |
| fa | персијски (фарси) | NotoSansArabic-Medium.ttf | Да | Не |
| ur | урду | NotoSansArabic-Medium.ttf | Да | Не |
| zh-CN | кинески (поједностављени) | NotoSansCJK-Medium.ttc | Не | Не |
| zh-MO | кинески (традиционални, Макао) | NotoSansCJK-Medium.ttc | Не | Не |
| zh-HK | кинески (традиционални, Хонгконг) | NotoSansCJK-Medium.ttc | Не | Не |
| zh-TW | кинески (традиционални, Тајван) | NotoSansCJK-Medium.ttc | Не | Не |
| ja | јапански | NotoSansCJK-Medium.ttc | Не | Не |
| ko | корејски | NotoSansCJK-Medium.ttc | Не | Не |
| hi | хинди | NotoSansDevanagari-Medium.ttf | Не | Не |
| bn | бенгалски | NotoSansBengali-Medium.ttf | Не | Не |
| mr | марати | NotoSansDevanagari-Medium.ttf | Не | Не |
| ne | непалски | NotoSansDevanagari-Medium.ttf | Не | Не |
| pa | панџаби (гурмуки) | NotoSansGurmukhi-Medium.ttf | Не | Не |
| pt-PT | португалски (Португал) | NotoSans-Medium.ttf | Не | Не |
| pt-BR | португалски (Бразил) | NotoSans-Medium.ttf | Не | Не |
| it | италијански | NotoSans-Medium.ttf | Не | Не |
| lt | литвански | NotoSans-Medium.ttf | Не | Не |
| pl | пољски | NotoSans-Medium.ttf | Не | Не |
| tr | турски | NotoSans-Medium.ttf | Не | Не |
| el | грчки | NotoSans-Medium.ttf | Не | Не |
| th | тајландски | NotoSansThai-Medium.ttf | Не | Не |
| sv | шведски | NotoSans-Medium.ttf | Не | Не |
| da | дански | NotoSans-Medium.ttf | Не | Не |
| no | норвешки | NotoSans-Medium.ttf | Не | Не |
| fi | фински | NotoSans-Medium.ttf | Не | Не |
| nl | холандски | NotoSans-Medium.ttf | Не | Не |
| he | хебрејски | NotoSansHebrew-Medium.ttf | Да | Не |
| vi | вијетнамски | NotoSans-Medium.ttf | Не | Не |
| id | индонежански | NotoSans-Medium.ttf | Не | Не |
| ms | малајски | NotoSans-Medium.ttf | Не | Не |
| tl | тагалог (филипински) | NotoSans-Medium.ttf | Не | Не |
| sw | свахили | NotoSans-Medium.ttf | Не | Не |
| hu | мађарски | NotoSans-Medium.ttf | Не | Не |
| cs | чешки | NotoSans-Medium.ttf | Не | Не |
| sk | словачки | NotoSans-Medium.ttf | Не | Не |
| ro | румунски | NotoSans-Medium.ttf | Не | Не |
| bg | бугарски | NotoSans-Medium.ttf | Не | Не |
| sr | српски (ћирилица) | NotoSans-Medium.ttf | Не | Не |
| hr | хрватски | NotoSans-Medium.ttf | Не | Не |
| sl | словеначки | NotoSans-Medium.ttf | Не | Не |
| uk | украјински | NotoSans-Medium.ttf | Не | Не |
| my | бурмански (мјанмарско писмо) | NotoSansMyanmar-Medium.ttf | Не | Не |
| ta | тамилски | NotoSansTamil-Medium.ttf | Не | Не |
| et | естонски | NotoSans-Medium.ttf | Не | Не |
| pcm | нигеријски пиџин | NotoSans-Medium.ttf | Не | Не |
| te | телугу | NotoSans-Medium.ttf | Не | Не |
| ml | малајалам | NotoSans-Medium.ttf | Не | Не |
| kn | канада | NotoSans-Medium.ttf | Не | Не |
| km | кмерски | NotoSansKhmer-Medium.ttf | Не | Не |

## Привремено неподржани језици

| Код језика | Назив језика | Статус | Разлог |
| --- | --- | --- | --- |
| mni | манипури (меитеј мајек) | Привремено неподржан | Тренутна имплементација модела не даје поуздано важећи излаз на писму меитеј мајек. Он је изузет из `all` превода, а експлицитни захтеви се одбијају пре позива модела. Подршка ће бити поново процењена након будућих ажурирања модела и враћена када провере квалитета превода буду успешне. |

## Провера квалитета писма

Неки језици се пишу писмима која модели не генеришу поуздано. Модел слабијег квалитета може оставити енглески изворни текст, транслитерисати циљни језик латиницом или прећи на друго писмо. Да се такав излаз не би уписивао као успешан превод, језик може да дефинише `script_quality` правило у `src/co_op_translator/fonts/font_language_mappings.yml`:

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

Након превода сваког сегмента уклањају се делови кода, резервисана места, URL адресе, одредишта веза и HTML ознаке, а преостала слова се класификују према Уникод блоку. Сегмент се одбија када мање од `min_required_share` слова припада `required_blocks`, или када више од `max_forbidden_share` припада `forbidden_blocks`. Латинична слова су дозвољена до преосталог удела, тако да називи производа, идентификатори и акроними могу остати исписани латиницом. Сегменти са мање од `min_letters` слова (подразумевано 20) се не оцењују.

Одбијени сегмент се још једном преводи истим упитом. Ако и поновни покушај не успе, датотека се одбија са грешком `script_quality` уместо да буде уписана, а догађај `block_retry` превода садржи измерене уделе. Задаци Agent Framework примењују исту проверу у `finish_markdown_agent_translation` и покрећу грешку `ValueError` са називима сегмената који нису прошли проверу.

Језици без блока `script_quality` нису погођени.

## Додавање језика

Да бисте додали подршку за нови језик:

1. Додајте код језика и назив за приказ у услужне програме за језике.
2. Додајте фонт или мапирајте постојећи у `src/co_op_translator/fonts/font_language_mappings.yml`.
3. Тестирајте излаз превода Markdown-а и слика.
4. Пошаљите захтев за спајање са мапирањем и белешкама о провери.