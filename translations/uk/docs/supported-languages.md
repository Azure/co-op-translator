# Підтримувані мови

Co-op Translator підтримує наведені нижче коди мов для перекладу тексту, блокнотів і зображень.

Щоб додати нову мову, оновіть зіставлення мов і шрифтів у `src/co_op_translator/fonts/` і протестуйте мову, перш ніж відкривати запит на злиття.

| Код мови | Назва мови | Шрифт | Підтримка RTL | Відомі проблеми |
| --- | --- | --- | --- | --- |
| en | Англійська | NotoSans-Medium.ttf | Ні | Ні |
| fr | Французька | NotoSans-Medium.ttf | Ні | Ні |
| es | Іспанська | NotoSans-Medium.ttf | Ні | Ні |
| de | Німецька | NotoSans-Medium.ttf | Ні | Ні |
| ru | Російська | NotoSans-Medium.ttf | Ні | Ні |
| ar | Арабська | NotoSansArabic-Medium.ttf | Так | Ні |
| fa | Перська (фарсі) | NotoSansArabic-Medium.ttf | Так | Ні |
| ur | Урду | NotoSansArabic-Medium.ttf | Так | Ні |
| zh-CN | Китайська (спрощена) | NotoSansCJK-Medium.ttc | Ні | Ні |
| zh-MO | Китайська (традиційна, Макао) | NotoSansCJK-Medium.ttc | Ні | Ні |
| zh-HK | Китайська (традиційна, Гонконг) | NotoSansCJK-Medium.ttc | Ні | Ні |
| zh-TW | Китайська (традиційна, Тайвань) | NotoSansCJK-Medium.ttc | Ні | Ні |
| ja | Японська | NotoSansCJK-Medium.ttc | Ні | Ні |
| ko | Корейська | NotoSansCJK-Medium.ttc | Ні | Ні |
| hi | Гінді | NotoSansDevanagari-Medium.ttf | Ні | Ні |
| bn | Бенгальська | NotoSansBengali-Medium.ttf | Ні | Ні |
| mr | Маратхі | NotoSansDevanagari-Medium.ttf | Ні | Ні |
| ne | Непальська | NotoSansDevanagari-Medium.ttf | Ні | Ні |
| pa | Панджабі (гурмукхі) | NotoSansGurmukhi-Medium.ttf | Ні | Ні |
| pt-PT | Португальська (Португалія) | NotoSans-Medium.ttf | Ні | Ні |
| pt-BR | Португальська (Бразилія) | NotoSans-Medium.ttf | Ні | Ні |
| it | Італійська | NotoSans-Medium.ttf | Ні | Ні |
| lt | Литовська | NotoSans-Medium.ttf | Ні | Ні |
| pl | Польська | NotoSans-Medium.ttf | Ні | Ні |
| tr | Турецька | NotoSans-Medium.ttf | Ні | Ні |
| el | Грецька | NotoSans-Medium.ttf | Ні | Ні |
| th | Тайська | NotoSansThai-Medium.ttf | Ні | Ні |
| sv | Шведська | NotoSans-Medium.ttf | Ні | Ні |
| da | Данська | NotoSans-Medium.ttf | Ні | Ні |
| no | Норвезька | NotoSans-Medium.ttf | Ні | Ні |
| fi | Фінська | NotoSans-Medium.ttf | Ні | Ні |
| nl | Нідерландська | NotoSans-Medium.ttf | Ні | Ні |
| he | Іврит | NotoSansHebrew-Medium.ttf | Так | Ні |
| vi | В'єтнамська | NotoSans-Medium.ttf | Ні | Ні |
| id | Індонезійська | NotoSans-Medium.ttf | Ні | Ні |
| ms | Малайська | NotoSans-Medium.ttf | Ні | Ні |
| tl | Тагальська (філіппінська) | NotoSans-Medium.ttf | Ні | Ні |
| sw | Суахілі | NotoSans-Medium.ttf | Ні | Ні |
| hu | Угорська | NotoSans-Medium.ttf | Ні | Ні |
| cs | Чеська | NotoSans-Medium.ttf | Ні | Ні |
| sk | Словацька | NotoSans-Medium.ttf | Ні | Ні |
| ro | Румунська | NotoSans-Medium.ttf | Ні | Ні |
| bg | Болгарська | NotoSans-Medium.ttf | Ні | Ні |
| sr | Сербська (кирилиця) | NotoSans-Medium.ttf | Ні | Ні |
| hr | Хорватська | NotoSans-Medium.ttf | Ні | Ні |
| sl | Словенська | NotoSans-Medium.ttf | Ні | Ні |
| uk | Українська | NotoSans-Medium.ttf | Ні | Ні |
| my | Бірманська (м'янма) | NotoSansMyanmar-Medium.ttf | Ні | Ні |
| ta | Тамільська | NotoSansTamil-Medium.ttf | Ні | Ні |
| et | Естонська | NotoSans-Medium.ttf | Ні | Ні |
| pcm | Нігерійський піджин | NotoSans-Medium.ttf | Ні | Ні |
| te | Телугу | NotoSans-Medium.ttf | Ні | Ні |
| ml | Малаялам | NotoSans-Medium.ttf | Ні | Ні |
| kn | Каннада | NotoSans-Medium.ttf | Ні | Ні |
| km | Кхмерська | NotoSansKhmer-Medium.ttf | Ні | Ні |

## Тимчасово не підтримувані мови

| Код мови | Назва мови | Стан | Причина |
| --- | --- | --- | --- |
| mni | Маніпурі (мейтей-маєк) | Тимчасово не підтримується | Поточні розгортання моделей не забезпечують надійного результату мейтей-маєком. Цю мову виключено з `all` перекладів, а явні запити відхиляються до виклику моделі. Підтримку буде повторно оцінено після майбутніх оновлень моделей і відновлено, щойно перевірки якості перекладу будуть успішними. |

## Перевірка якості писемності

Деякі мови використовують писемності, які моделі не генерують надійно. Слабка модель може залишити вихідний текст англійською, записати цільову мову латинкою або перейти на іншу писемність. Щоб такий результат не зберігався як успішний переклад, для мови можна визначити `script_quality` політику в `src/co_op_translator/fonts/font_language_mappings.yml`:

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

Після перекладу кожного фрагмента з нього вилучаються ділянки коду, заповнювачі, URL-адреси, адреси посилань і HTML-теги, а решту літер класифікують за блоками Unicode. Фрагмент відхиляється, якщо менше ніж `min_required_share` літер належать до `required_blocks`або понад `max_forbidden_share` належать до `forbidden_blocks`. Літери латиниці дозволені в межах решти частки, щоб назви продуктів, ідентифікатори й абревіатури могли залишатися латиницею. Фрагменти, у яких менше ніж `min_letters` літер ((типово — 20)) не оцінюються.

Відхилений фрагмент повторно обробляється один раз із тим самим запитом. Якщо повторна спроба також не вдається, файл завершується помилкою з `script_quality` помилкою замість збереження, а подія перекладу містить виміряні частки. Завдання Agent Framework застосовують ту саму перевірку в `block_retry` і генерують `finish_markdown_agent_translation` із зазначенням `ValueError` невдалих фрагментів.

Мови без блоку `script_quality` не зачіпаються.

## Додати мову

Щоб додати підтримку нової мови:

1. Додайте код мови та її назву для відображення до мовних утиліт.
2. Додайте шрифт або зіставте його в `src/co_op_translator/fonts/font_language_mappings.yml`.
3. Перевірте результат перекладу Markdown і зображень.
4. Відкрийте запит на злиття з таблицею відповідностей і примітками щодо перевірки.