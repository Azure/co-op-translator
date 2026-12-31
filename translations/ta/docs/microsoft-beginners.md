# மைக்ரோசாஃப்ட் தொடக்கநிலையாளர் களஞ்சியங்கள்

பகிரப்பட்ட "Other Courses" README பிரிவைப் பயன்படுத்தும் மைக்ரோசாஃப்ட் "For Beginners" களஞ்சியங்களின் பராமரிப்பாளர்களுக்காக இந்தப் பக்கம் உள்ளது.

பெரும்பாலான Co-op Translator பயனர்களுக்கு இந்தப் பக்கம் தேவையில்லை.

## Other Courses பிரிவைத் தானாக ஒத்திசைத்தல்

உங்கள் README-இல் உள்ள "Other Courses" பிரிவைச் சுற்றி இந்தக் குறியீடுகளைச் சேர்க்கவும்:

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

CLI அல்லது GitHub Actions வழியாக Co-op Translator இயங்கும் ஒவ்வொரு முறையும், குறியீடுகளுக்கு இடையிலுள்ள உள்ளடக்கத்தைத் தொகுப்புடன் வழங்கப்படும் வார்ப்புருவால் அது மாற்றும்.

## பகிரப்பட்ட வார்ப்புருவைப் புதுப்பித்தல்

வார்ப்புருவின் மூலக் கோப்பு இங்கே உள்ளது:

```text
src/co_op_translator/templates/other_courses.md
```

பகிரப்பட்ட உள்ளடக்கத்தைப் புதுப்பிக்க:

1. வார்ப்புருவைத் திருத்தவும்.
2. Co-op Translator-க்கு pull request ஒன்றைத் திறக்கவும்.
3. மாற்றம் வெளியிடப்பட்ட பிறகு, இலக்கு களஞ்சியத்தில் Co-op Translator-ஐ இயக்கவும்.

## Sparse Checkout குறிப்பு

பல மொழிபெயர்க்கப்பட்ட வெளியீடுகளை உள்ளடக்கிய பெரிய பாடநெறிக் களஞ்சியங்களை குளோன் செய்வது செலவுமிக்கதாகலாம். உருவாக்கப்படும் மொழிப் பிரிவுகளில் இந்தக் குறிப்பைச் சேர்க்கலாம்:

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