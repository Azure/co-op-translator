# مستودعات Microsoft للمبتدئين

هذه الصفحة مخصّصة للمشرفين على مستودعات Microsoft "للمبتدئين" التي تستخدم قسم README المشترك "دورات أخرى".

لا يحتاج معظم مستخدمي Co-op Translator إلى هذه الصفحة.

## المزامنة التلقائية لقسم الدورات الأخرى

أضف هذه العلامات حول قسم "الدورات الأخرى" في ملف README:

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

في كل مرة يُشغَّل فيها Co-op Translator عبر CLI أو GitHub Actions، يستبدل المحتوى الموجود بين العلامات بالقالب المضمّن في الحزمة.

## تحديث القالب المشترك

يوجد مصدر القالب في:

```text
src/co_op_translator/templates/other_courses.md
```

لتحديث المحتوى المشترك:

1. حرّر القالب.
2. افتح طلب دمج إلى Co-op Translator.
3. بعد إصدار التغيير، شغّل Co-op Translator في المستودع المستهدف.

## تنبيه بشأن السحب المتناثر

قد تصبح استنساخات مستودعات الدورات التدريبية الكبيرة مكلفة عند احتوائها على العديد من المخرجات المترجمة. يمكنك تضمين هذا التنبيه في أقسام اللغات المُنشأة:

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