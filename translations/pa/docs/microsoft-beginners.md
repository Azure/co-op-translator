# Microsoft ਸ਼ੁਰੂਆਤੀ ਰਿਪੋਜ਼ਟਰੀਆਂ

ਇਹ ਪੰਨਾ Microsoft ਦੀਆਂ "For Beginners" ਰਿਪੋਜ਼ਟਰੀਆਂ ਦੇ ਰੱਖ-ਰਖਾਅਕਾਰਾਂ ਲਈ ਹੈ, ਜੋ ਸਾਂਝੇ "Other Courses" README ਭਾਗ ਦੀ ਵਰਤੋਂ ਕਰਦੀਆਂ ਹਨ।

Co-op Translator ਦੇ ਜ਼ਿਆਦਾਤਰ ਵਰਤੋਂਕਾਰਾਂ ਨੂੰ ਇਸ ਪੰਨੇ ਦੀ ਲੋੜ ਨਹੀਂ ਹੈ।

## "Other Courses" ਭਾਗ ਨੂੰ ਆਪਣੇ-ਆਪ ਸਿੰਕ ਕਰੋ

ਆਪਣੇ README ਵਿੱਚ "Other Courses" ਭਾਗ ਦੇ ਆਲੇ-ਦੁਆਲੇ ਇਹ ਮਾਰਕਰ ਸ਼ਾਮਲ ਕਰੋ:

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

ਹਰ ਵਾਰ ਜਦੋਂ Co-op Translator CLI ਜਾਂ GitHub Actions ਰਾਹੀਂ ਚੱਲਦਾ ਹੈ, ਤਾਂ ਇਹ ਮਾਰਕਰਾਂ ਦੇ ਵਿਚਕਾਰਲੀ ਸਮੱਗਰੀ ਨੂੰ ਪੈਕੇਜ ਕੀਤੇ ਟੈਂਪਲੇਟ ਨਾਲ ਬਦਲ ਦਿੰਦਾ ਹੈ।

## ਸਾਂਝਾ ਟੈਂਪਲੇਟ ਅੱਪਡੇਟ ਕਰੋ

ਟੈਂਪਲੇਟ ਦਾ ਸਰੋਤ ਇੱਥੇ ਹੈ:

```text
src/co_op_translator/templates/other_courses.md
```

ਸਾਂਝੀ ਸਮੱਗਰੀ ਅੱਪਡੇਟ ਕਰਨ ਲਈ:

1. ਟੈਂਪਲੇਟ ਸੋਧੋ।
2. Co-op Translator ਲਈ ਪੁੱਲ ਰਿਕਵੈਸਟ ਖੋਲ੍ਹੋ।
3. ਤਬਦੀਲੀ ਜਾਰੀ ਹੋਣ ਤੋਂ ਬਾਅਦ, ਲਕਸ਼ਿਤ ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ Co-op Translator ਚਲਾਓ।

## Sparse Checkout ਬਾਰੇ ਸਲਾਹ

ਵੱਡੀਆਂ ਕੋਰਸ ਰਿਪੋਜ਼ਟਰੀਆਂ ਨੂੰ ਕਲੋਨ ਕਰਨ ਲਈ ਵੱਧ ਸਰੋਤਾਂ ਦੀ ਲੋੜ ਪੈ ਸਕਦੀ ਹੈ, ਜੇ ਉਨ੍ਹਾਂ ਵਿੱਚ ਬਹੁਤ ਸਾਰੇ ਅਨੁਵਾਦਿਤ ਆਉਟਪੁੱਟ ਸ਼ਾਮਲ ਹੋਣ। ਤੁਸੀਂ ਇਹ ਸਲਾਹ ਤਿਆਰ ਕੀਤੇ ਭਾਸ਼ਾ ਭਾਗਾਂ ਵਿੱਚ ਸ਼ਾਮਲ ਕਰ ਸਕਦੇ ਹੋ:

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