# מאגרי Microsoft למתחילים

הדף הזה מיועד למתחזקים של מאגרי Microsoft "For Beginners" המשתמשים במקטע README המשותף "קורסים אחרים".

רוב המשתמשים ב-Co-op Translator אינם זקוקים לדף הזה.

## סנכרון אוטומטי של מקטע הקורסים האחרים

הוסיפו את הסמנים האלה מסביב למקטע "קורסים אחרים" בקובץ ה-README שלכם:

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

בכל פעם ש-Co-op Translator פועל דרך ה-CLI או GitHub Actions, הוא מחליף את התוכן שבין הסמנים בתבנית המצורפת.

## עדכון התבנית המשותפת

מקור התבנית נמצא בכתובת:

```text
src/co_op_translator/templates/other_courses.md
```

כדי לעדכן את התוכן המשותף:

1. ערכו את התבנית.
2. פתחו בקשת משיכה אל Co-op Translator.
3. לאחר פרסום השינוי, הפעילו את Co-op Translator במאגר היעד.

## המלצה לגבי Sparse Checkout

מאגרי קורסים גדולים עלולים להיות יקרים לשכפול כשהם כוללים פלטים מתורגמים רבים. אפשר לכלול את ההמלצה הזו במקטעי השפה שנוצרים:

```markdown
> **Prefer to Clone Locally?**
>
> This repository includes many language translations, which can significantly increase download size. To clone without translations, use sparse checkout:
>
> ```bash
> git clone --filter=blob:none --sparse https://github.com/org/repo.git
> cd repo
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
```