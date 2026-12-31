# Microsoft کے ابتدائی سیکھنے والوں کی ریپوزٹریز

یہ صفحہ Microsoft کے "For Beginners" ریپوزٹریز کے منتظمین کے لیے ہے، جو مشترکہ "Other Courses" README سیکشن استعمال کرتے ہیں۔

Co-op Translator کے زیادہ تر صارفین کو اس صفحے کی ضرورت نہیں ہوتی۔

## Other Courses سیکشن کو خودکار طور پر ہم آہنگ کریں

اپنے README میں "Other Courses" سیکشن کے اردگرد یہ مارکر شامل کریں:

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

جب بھی Co-op Translator CLI یا GitHub Actions کے ذریعے چلتا ہے، یہ مارکرز کے درمیان موجود مواد کو پیک کیے گئے ٹیمپلیٹ سے بدل دیتا ہے۔

## مشترکہ ٹیمپلیٹ کو اپ ڈیٹ کریں

ٹیمپلیٹ کا ماخذ یہاں موجود ہے:

```text
src/co_op_translator/templates/other_courses.md
```

مشترکہ مواد کو اپ ڈیٹ کرنے کے لیے:

1. ٹیمپلیٹ میں ترمیم کریں۔
2. Co-op Translator کو پل ریکویسٹ کھولیں۔
3. تبدیلی جاری ہونے کے بعد، ہدف ریپوزٹری میں Co-op Translator چلائیں۔

## Sparse Checkout سے متعلق انتباہ

جب بڑی کورس ریپوزٹریز میں بہت سے ترجمہ شدہ آؤٹ پٹس شامل ہوں تو انہیں کلون کرنا مہنگا پڑ سکتا ہے۔ آپ اس انتباہ کو تیار کردہ زبان کے سیکشنز میں شامل کر سکتے ہیں:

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