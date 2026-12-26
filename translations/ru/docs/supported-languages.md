# Поддерживаемые языки

Co-op Translator поддерживает следующие коды языков для перевода текста, блокнотов и изображений.

Чтобы добавить новый язык, обновите сопоставления языков и шрифтов в `src/co_op_translator/fonts/` и проверьте язык перед отправкой запроса на включение изменений.

| Код языка | Название языка | Шрифт | Поддержка RTL | Известные проблемы |
| --- | --- | --- | --- | --- |
| en | Английский | NotoSans-Medium.ttf | Нет | Нет |
| fr | Французский | NotoSans-Medium.ttf | Нет | Нет |
| es | Испанский | NotoSans-Medium.ttf | Нет | Нет |
| de | Немецкий | NotoSans-Medium.ttf | Нет | Нет |
| ru | Русский | NotoSans-Medium.ttf | Нет | Нет |
| ar | Арабский | NotoSansArabic-Medium.ttf | Да | Нет |
| fa | Персидский (Фарси) | NotoSansArabic-Medium.ttf | Да | Нет |
| ur | Урду | NotoSansArabic-Medium.ttf | Да | Нет |
| zh-CN | Китайский (Упрощённый) | NotoSansCJK-Medium.ttc | Нет | Нет |
| zh-MO | Китайский (Традиционный, Макао) | NotoSansCJK-Medium.ttc | Нет | Нет |
| zh-HK | Китайский (Традиционный, Гонконг) | NotoSansCJK-Medium.ttc | Нет | Нет |
| zh-TW | Китайский (Традиционный, Тайвань) | NotoSansCJK-Medium.ttc | Нет | Нет |
| ja | Японский | NotoSansCJK-Medium.ttc | Нет | Нет |
| ko | Корейский | NotoSansCJK-Medium.ttc | Нет | Нет |
| hi | Хинди | NotoSansDevanagari-Medium.ttf | Нет | Нет |
| bn | Бенгальский | NotoSansBengali-Medium.ttf | Нет | Нет |
| mr | Маратхи | NotoSansDevanagari-Medium.ttf | Нет | Нет |
| ne | Непальский | NotoSansDevanagari-Medium.ttf | Нет | Нет |
| pa | Панджаби (Гурмукхи) | NotoSansGurmukhi-Medium.ttf | Нет | Нет |
| pt-PT | Португальский (Португалия) | NotoSans-Medium.ttf | Нет | Нет |
| pt-BR | Португальский (Бразилия) | NotoSans-Medium.ttf | Нет | Нет |
| it | Итальянский | NotoSans-Medium.ttf | Нет | Нет |
| lt | Литовский | NotoSans-Medium.ttf | Нет | Нет |
| pl | Польский | NotoSans-Medium.ttf | Нет | Нет |
| tr | Турецкий | NotoSans-Medium.ttf | Нет | Нет |
| el | Греческий | NotoSans-Medium.ttf | Нет | Нет |
| th | Тайский | NotoSansThai-Medium.ttf | Нет | Нет |
| sv | Шведский | NotoSans-Medium.ttf | Нет | Нет |
| da | Датский | NotoSans-Medium.ttf | Нет | Нет |
| no | Норвежский | NotoSans-Medium.ttf | Нет | Нет |
| fi | Финский | NotoSans-Medium.ttf | Нет | Нет |
| nl | Нидерландский | NotoSans-Medium.ttf | Нет | Нет |
| he | Иврит | NotoSansHebrew-Medium.ttf | Да | Нет |
| vi | Вьетнамский | NotoSans-Medium.ttf | Нет | Нет |
| id | Индонезийский | NotoSans-Medium.ttf | Нет | Нет |
| ms | Малайский | NotoSans-Medium.ttf | Нет | Нет |
| tl | Тагальский (Филиппинский) | NotoSans-Medium.ttf | Нет | Нет |
| sw | Суахили | NotoSans-Medium.ttf | Нет | Нет |
| hu | Венгерский | NotoSans-Medium.ttf | Нет | Нет |
| cs | Чешский | NotoSans-Medium.ttf | Нет | Нет |
| sk | Словацкий | NotoSans-Medium.ttf | Нет | Нет |
| ro | Румынский | NotoSans-Medium.ttf | Нет | Нет |
| bg | Болгарский | NotoSans-Medium.ttf | Нет | Нет |
| sr | Сербский (Кириллица) | NotoSans-Medium.ttf | Нет | Нет |
| hr | Хорватский | NotoSans-Medium.ttf | Нет | Нет |
| sl | Словенский | NotoSans-Medium.ttf | Нет | Нет |
| uk | Украинский | NotoSans-Medium.ttf | Нет | Нет |
| my | Бирманский (Мьянма) | NotoSansMyanmar-Medium.ttf | Нет | Нет |
| ta | Тамильский | NotoSansTamil-Medium.ttf | Нет | Нет |
| et | Эстонский | NotoSans-Medium.ttf | Нет | Нет |
| pcm | Нигерийский пиджин | NotoSans-Medium.ttf | Нет | Нет |
| te | Телугу | NotoSans-Medium.ttf | Нет | Нет |
| ml | Малаялам | NotoSans-Medium.ttf | Нет | Нет |
| kn | Каннада | NotoSans-Medium.ttf | Нет | Нет |
| km | Кхмерский | NotoSansKhmer-Medium.ttf | Нет | Нет |

## Временно не поддерживаемые языки

| Код языка | Название языка | Статус | Причина |
| --- | --- | --- | --- |
| mni | Манипури (Мейтей-майек) | Временно не поддерживается | Текущие развёрнутые модели не всегда корректно создают текст на мейтей-майек. Этот язык исключён из `all` переводов, а явные запросы завершаются ошибкой до вызова модели. Поддержка будет пересмотрена после будущих обновлений моделей и восстановлена, когда проверки качества перевода пройдут успешно. |

## Проверка качества письменности

Некоторые языки используют письменности, которые модели не всегда надёжно генерируют. Слабая модель может оставить исходный английский текст без изменений, записать целевой язык латиницей или использовать другую письменность. Чтобы такой результат не сохранялся как успешный перевод, для языка можно задать `script_quality` политику в `src/co_op_translator/fonts/font_language_mappings.yml`:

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

После перевода каждого фрагмента из него удаляются блоки кода, заполнители, URL-адреса, адреса ссылок и HTML-теги, а оставшиеся буквы классифицируются по блокам Unicode. Фрагмент отклоняется, если менее `min_required_share` букв попадают в `required_blocks`или более `max_forbidden_share` попадают в `forbidden_blocks`. Латинские буквы допускаются в оставшейся доле, чтобы названия продуктов, идентификаторы и аббревиатуры могли оставаться латиницей. Фрагменты, в которых менее `min_letters` букв ((по умолчанию 20)) не проверяются.

Отклонённый фрагмент повторно обрабатывается один раз с тем же запросом. Если повторная попытка тоже не проходит проверку, обработка файла завершается ошибкой `script_quality` вместо сохранения, а событие `block_retry` перевода содержит измеренные доли. Задания Agent Framework проходят ту же проверку в `finish_markdown_agent_translation` и вызывают ошибку `ValueError` с указанием фрагментов, не прошедших проверку.

На языки без блока `script_quality` это не влияет.

## Добавление языка

Чтобы добавить поддержку нового языка:

1. Добавьте код языка и отображаемое название в утилиты для работы с языками.
2. Добавьте шрифт или сопоставьте его в `src/co_op_translator/fonts/font_language_mappings.yml`.
3. Проверьте результат перевода Markdown и изображений.
4. Отправьте запрос на включение изменений, указав сопоставления и примечания о проверке.