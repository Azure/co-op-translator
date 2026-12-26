# Поддържани езици

Co-op Translator поддържа следните езикови кодове за превод на текст, бележници и изображения.

Ако искате да добавите нов език, актуализирайте съпоставянията на език и шрифт в `src/co_op_translator/fonts/` и тествайте езика, преди да отворите заявка за изтегляне.

| Езиков код | Име на езика | Шрифт | Поддръжка на RTL | Известни проблеми |
| --- | --- | --- | --- | --- |
| en | Английски | NotoSans-Medium.ttf | Не | Не |
| fr | Френски | NotoSans-Medium.ttf | Не | Не |
| es | Испански | NotoSans-Medium.ttf | Не | Не |
| de | Немски | NotoSans-Medium.ttf | Не | Не |
| ru | Руски | NotoSans-Medium.ttf | Не | Не |
| ar | Арабски | NotoSansArabic-Medium.ttf | Да | Не |
| fa | Персийски (Фарси) | NotoSansArabic-Medium.ttf | Да | Не |
| ur | Урду | NotoSansArabic-Medium.ttf | Да | Не |
| zh-CN | Китайски (Опростен) | NotoSansCJK-Medium.ttc | Не | Не |
| zh-MO | Китайски (Традиционен, Макао) | NotoSansCJK-Medium.ttc | Не | Не |
| zh-HK | Китайски (Традиционен, Хонконг) | NotoSansCJK-Medium.ttc | Не | Не |
| zh-TW | Китайски (Традиционен, Тайван) | NotoSansCJK-Medium.ttc | Не | Не |
| ja | Японски | NotoSansCJK-Medium.ttc | Не | Не |
| ko | Корейски | NotoSansCJK-Medium.ttc | Не | Не |
| hi | Хинди | NotoSansDevanagari-Medium.ttf | Не | Не |
| bn | Бенгалски | NotoSansBengali-Medium.ttf | Не | Не |
| mr | Маратхи | NotoSansDevanagari-Medium.ttf | Не | Не |
| ne | Непалски | NotoSansDevanagari-Medium.ttf | Не | Не |
| pa | Панджаби (Гурмукхи) | NotoSansGurmukhi-Medium.ttf | Не | Не |
| pt-PT | Португалски (Португалия) | NotoSans-Medium.ttf | Не | Не |
| pt-BR | Португалски (Бразилия) | NotoSans-Medium.ttf | Не | Не |
| it | Италиански | NotoSans-Medium.ttf | Не | Не |
| lt | Литовски | NotoSans-Medium.ttf | Не | Не |
| pl | Полски | NotoSans-Medium.ttf | Не | Не |
| tr | Турски | NotoSans-Medium.ttf | Не | Не |
| el | Гръцки | NotoSans-Medium.ttf | Не | Не |
| th | Тайски | NotoSansThai-Medium.ttf | Не | Не |
| sv | Шведски | NotoSans-Medium.ttf | Не | Не |
| da | Датски | NotoSans-Medium.ttf | Не | Не |
| no | Норвежки | NotoSans-Medium.ttf | Не | Не |
| fi | Фински | NotoSans-Medium.ttf | Не | Не |
| nl | Нидерландски | NotoSans-Medium.ttf | Не | Не |
| he | Иврит | NotoSansHebrew-Medium.ttf | Да | Не |
| vi | Виетнамски | NotoSans-Medium.ttf | Не | Не |
| id | Индонезийски | NotoSans-Medium.ttf | Не | Не |
| ms | Малайски | NotoSans-Medium.ttf | Не | Не |
| tl | Тагалог (Филипински) | NotoSans-Medium.ttf | Не | Не |
| sw | Суахили | NotoSans-Medium.ttf | Не | Не |
| hu | Унгарски | NotoSans-Medium.ttf | Не | Не |
| cs | Чешки | NotoSans-Medium.ttf | Не | Не |
| sk | Словашки | NotoSans-Medium.ttf | Не | Не |
| ro | Румънски | NotoSans-Medium.ttf | Не | Не |
| bg | Български | NotoSans-Medium.ttf | Не | Не |
| sr | Сръбски (Кирилица) | NotoSans-Medium.ttf | Не | Не |
| hr | Хърватски | NotoSans-Medium.ttf | Не | Не |
| sl | Словенски | NotoSans-Medium.ttf | Не | Не |
| uk | Украински | NotoSans-Medium.ttf | Не | Не |
| my | Бирмански (Мианмар) | NotoSansMyanmar-Medium.ttf | Не | Не |
| ta | Тамилски | NotoSansTamil-Medium.ttf | Не | Не |
| et | Естонски | NotoSans-Medium.ttf | Не | Не |
| pcm | Нигерийски пиджин | NotoSans-Medium.ttf | Не | Не |
| te | Телугу | NotoSans-Medium.ttf | Не | Не |
| ml | Малаялам | NotoSans-Medium.ttf | Не | Не |
| kn | Каннада | NotoSans-Medium.ttf | Не | Не |
| km | Кхмерски | NotoSansKhmer-Medium.ttf | Не | Не |

## Временно неподдържани езици

| Езиков код | Име на езика | Състояние | Причина |
| --- | --- | --- | --- |
| mni | Манипури (Мейтей майек) | Временно неподдържан | Текущите внедрявания на моделите не генерират надеждно валиден текст на мейтей майек. Той е изключен от `all` преводите и изричните заявки се отхвърлят преди извикването на модел. Поддръжката ще бъде преоценена след бъдещи актуализации на моделите и ще бъде възстановена, след като проверките за качество на превода бъдат успешно преминати. |

## Проверка на качеството на писмеността

Някои езици се пишат с писмености, които моделите не генерират надеждно. Слаб модел може да остави английския изходен текст непроменен, да транслитерира целевия език с латински букви или да премине към друга писменост. За да не бъде такъв изход записан като успешен превод, за даден език може да се зададе `script_quality` правило в `src/co_op_translator/fonts/font_language_mappings.yml`:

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

След превода на всеки сегмент кодовите фрагменти, заместителите, URL адресите, целевите адреси на връзките и HTML етикетите се премахват, а останалите букви се класифицират според Unicode блоковете. Сегментът се отхвърля, когато по-малко от `min_required_share` от буквите попадат в `required_blocks`, или повече от `max_forbidden_share` попадат в `forbidden_blocks`. Латинските букви са разрешени до оставащия дял, за да могат имената на продуктите, идентификаторите и акронимите да останат с латинска писменост. Сегментите с по-малко от `min_letters` букви (по подразбиране 20) не се оценяват.

Отхвърленият сегмент се опитва отново веднъж със същата подкана. Ако и повторният опит е неуспешен, обработката на файла се прекратява с грешка `script_quality` вместо файлът да бъде записан, а събитието за превод `block_retry` съдържа измерените дялове. Задачите на Agent Framework прилагат същата проверка в `finish_markdown_agent_translation` и генерират грешка `ValueError` с имената на сегментите, при които е възникнала грешка.

Езиците без блок `script_quality` не се засягат.

## Добавяне на език

За да добавите поддръжка за нов език:

1. Добавете езиковия код и показваното име към помощните програми за езици.
2. Добавете или съпоставете шрифт в `src/co_op_translator/fonts/font_language_mappings.yml`.
3. Тествайте превода на Markdown и изображения.
4. Отворете заявка за изтегляне с описанието на съпоставянето и бележките за проверката.