# שפות נתמכות

Co-op Translator תומך בקודי השפה הבאים עבור פלטי תרגום של טקסט, מחברות ותמונות.

כדי להוסיף שפה חדשה, עדכנו את מיפויי השפות והגופנים תחת `src/co_op_translator/fonts/` ובדקו את השפה לפני פתיחת בקשת משיכה.

| קוד שפה | שם השפה | גופן | תמיכה בכתיבה מימין לשמאל | בעיות ידועות |
| --- | --- | --- | --- | --- |
| en | אנגלית | NotoSans-Medium.ttf | לא | לא |
| fr | צרפתית | NotoSans-Medium.ttf | לא | לא |
| es | ספרדית | NotoSans-Medium.ttf | לא | לא |
| de | גרמנית | NotoSans-Medium.ttf | לא | לא |
| ru | רוסית | NotoSans-Medium.ttf | לא | לא |
| ar | ערבית | NotoSansArabic-Medium.ttf | כן | לא |
| fa | פרסית (פארסי) | NotoSansArabic-Medium.ttf | כן | לא |
| ur | אורדו | NotoSansArabic-Medium.ttf | כן | לא |
| zh-CN | סינית (מפושטת) | NotoSansCJK-Medium.ttc | לא | לא |
| zh-MO | סינית (מסורתית, מקאו) | NotoSansCJK-Medium.ttc | לא | לא |
| zh-HK | סינית (מסורתית, הונג קונג) | NotoSansCJK-Medium.ttc | לא | לא |
| zh-TW | סינית (מסורתית, טאיוואן) | NotoSansCJK-Medium.ttc | לא | לא |
| ja | יפנית | NotoSansCJK-Medium.ttc | לא | לא |
| ko | קוריאנית | NotoSansCJK-Medium.ttc | לא | לא |
| hi | הינדית | NotoSansDevanagari-Medium.ttf | לא | לא |
| bn | בנגלית | NotoSansBengali-Medium.ttf | לא | לא |
| mr | מרטהית | NotoSansDevanagari-Medium.ttf | לא | לא |
| ne | נפאלית | NotoSansDevanagari-Medium.ttf | לא | לא |
| pa | פנג'אבית (גורמוקי) | NotoSansGurmukhi-Medium.ttf | לא | לא |
| pt-PT | פורטוגזית (פורטוגל) | NotoSans-Medium.ttf | לא | לא |
| pt-BR | פורטוגזית (ברזיל) | NotoSans-Medium.ttf | לא | לא |
| it | איטלקית | NotoSans-Medium.ttf | לא | לא |
| lt | ליטאית | NotoSans-Medium.ttf | לא | לא |
| pl | פולנית | NotoSans-Medium.ttf | לא | לא |
| tr | טורקית | NotoSans-Medium.ttf | לא | לא |
| el | יוונית | NotoSans-Medium.ttf | לא | לא |
| th | תאית | NotoSansThai-Medium.ttf | לא | לא |
| sv | שוודית | NotoSans-Medium.ttf | לא | לא |
| da | דנית | NotoSans-Medium.ttf | לא | לא |
| no | נורווגית | NotoSans-Medium.ttf | לא | לא |
| fi | פינית | NotoSans-Medium.ttf | לא | לא |
| nl | הולנדית | NotoSans-Medium.ttf | לא | לא |
| he | עברית | NotoSansHebrew-Medium.ttf | כן | לא |
| vi | וייטנאמית | NotoSans-Medium.ttf | לא | לא |
| id | אינדונזית | NotoSans-Medium.ttf | לא | לא |
| ms | מלאית | NotoSans-Medium.ttf | לא | לא |
| tl | טאגאלוג (פיליפינית) | NotoSans-Medium.ttf | לא | לא |
| sw | סווהילית | NotoSans-Medium.ttf | לא | לא |
| hu | הונגרית | NotoSans-Medium.ttf | לא | לא |
| cs | צ'כית | NotoSans-Medium.ttf | לא | לא |
| sk | סלובקית | NotoSans-Medium.ttf | לא | לא |
| ro | רומנית | NotoSans-Medium.ttf | לא | לא |
| bg | בולגרית | NotoSans-Medium.ttf | לא | לא |
| sr | סרבית (קירילית) | NotoSans-Medium.ttf | לא | לא |
| hr | קרואטית | NotoSans-Medium.ttf | לא | לא |
| sl | סלובנית | NotoSans-Medium.ttf | לא | לא |
| uk | אוקראינית | NotoSans-Medium.ttf | לא | לא |
| my | בורמזית (מיאנמרית) | NotoSansMyanmar-Medium.ttf | לא | לא |
| ta | טמילית | NotoSansTamil-Medium.ttf | לא | לא |
| et | אסטונית | NotoSans-Medium.ttf | לא | לא |
| pcm | פידג'ין ניגרי | NotoSans-Medium.ttf | לא | לא |
| te | טלוגו | NotoSans-Medium.ttf | לא | לא |
| ml | מלאיאלאם | NotoSans-Medium.ttf | לא | לא |
| kn | קנאדה | NotoSans-Medium.ttf | לא | לא |
| km | חמרית | NotoSansKhmer-Medium.ttf | לא | לא |

## שפות שאינן נתמכות זמנית

| קוד שפה | שם השפה | סטטוס | סיבה |
| --- | --- | --- | --- |
| mni | מניפורית (מייטיי מאייק) | אינה נתמכת זמנית | פריסות המודלים הנוכחיות אינן מפיקות באופן אמין פלט תקין בכתב מייטיי מאייק. שפה זו אינה נכללת ב `all` התרגומים, ובקשות מפורשות נכשלות לפני שמתבצעת קריאה כלשהי למודל. התמיכה תיבחן מחדש לאחר עדכוני מודל עתידיים ותוחזר לאחר מעבר מוצלח של בדיקות איכות התרגום. |

## אימות איכות הכתב

שפות מסוימות נכתבות בכתבים שהמודלים אינם מפיקים באופן אמין. מודל חלש עשוי להשאיר את הטקסט המקורי באנגלית, לתעתק את שפת היעד באותיות לטיניות או לעבור לכתב אחר. כדי למנוע שמירה של פלט כזה כתרגום מוצלח, ניתן להגדיר לשפה `script_quality` מדיניות בתוך `src/co_op_translator/fonts/font_language_mappings.yml`:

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

לאחר תרגום כל מקטע, טווחי קוד, מצייני מקום, כתובות URL, יעדי קישורים ותגיות HTML מוסרים, והאותיות שנותרו מסווגות לפי בלוק Unicode. המקטע נדחה כאשר פחות מ- `min_required_share` מהאותיות נמצאות בתוך `required_blocks`, או כאשר יותר מ- `max_forbidden_share` נמצאות בתוך `forbidden_blocks`. אותיות לטיניות מותרות עד לשיעור הנותר, כדי ששמות מוצרים, מזהים וראשי תיבות יוכלו להישאר בכתב לטיני. מקטעים הכוללים פחות מ- `min_letters` אותיות (20 כברירת מחדל) אינם נבדקים.

מקטע שנדחה נשלח לניסיון חוזר אחד עם אותה הנחיה. אם גם הניסיון החוזר נכשל, עיבוד הקובץ נכשל עם שגיאת `script_quality` במקום שהקובץ יישמר, ואירוע ה `block_retry` translation כולל את השיעורים שנמדדו. משימות Agent Framework מבצעות את אותה בדיקה ב `finish_markdown_agent_translation` ומעלות שגיאת `ValueError` המציינת את המקטעים שנכשלו.

בלוק `script_quality` אינן מושפעות.

## הוספת שפה

כדי להוסיף תמיכה בשפה חדשה:

1. הוסיפו את קוד השפה ואת השם המוצג שלה לכלי העזר של השפות.
2. הוסיפו גופן או מיפוי גופן ב- `src/co_op_translator/fonts/font_language_mappings.yml`.
3. בדקו את פלטי תרגום Markdown ותמונות.
4. פתחו בקשת משיכה הכוללת את המיפוי והערות האימות.