# مخازن Microsoft Beginners

این صفحه برای نگه‌داران مخازن «For Beginners» مایکروسافت است که از بخش مشترک «Other Courses» در README استفاده می‌کنند.

بیشتر کاربران Co-op Translator نیازی به این صفحه ندارند.

## همگام‌سازی خودکار بخش Other Courses

این نشانگرها را در README در دو سوی بخش «Other Courses» قرار دهید:

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

هر بار که Co-op Translator از طریق CLI یا GitHub Actions اجرا می‌شود، محتوای بین نشانگرها را با الگوی بسته‌بندی‌شده جایگزین می‌کند.

## به‌روزرسانی الگوی مشترک

منبع الگو در این مسیر قرار دارد:

```text
src/co_op_translator/templates/other_courses.md
```

برای به‌روزرسانی محتوای مشترک:

1. الگو را ویرایش کنید.
2. یک درخواست ادغام برای Co-op Translator باز کنید.
3. پس از انتشار تغییر، Co-op Translator را در مخزن مقصد اجرا کنید.

## هشدار درباره دریافت جزئی مخزن

وقتی مخازن بزرگ دوره‌ها خروجی‌های ترجمه‌شده زیادی داشته باشند، شبیه‌سازی آن‌ها می‌تواند پرهزینه شود. می‌توانید این هشدار را در بخش‌های زبانِ تولیدشده قرار دهید:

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