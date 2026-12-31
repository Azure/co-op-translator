# Microsoft Beginners रेपॉझिटरीज

हे पृष्ठ सामायिक "Other Courses" README विभाग वापरणाऱ्या Microsoft "For Beginners" रेपॉझिटरीजच्या देखभालकर्त्यांसाठी आहे.

बहुतेक Co-op Translator वापरकर्त्यांना या पृष्ठाची गरज नसते.

## Other Courses विभाग आपोआप सिंक करा

तुमच्या README मधील "Other Courses" विभागाभोवती हे मार्कर जोडा:

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

प्रत्येक वेळी Co-op Translator CLI किंवा GitHub Actions द्वारे चालवल्यावर, तो मार्करमधील मजकूर पॅकेज केलेल्या टेम्पलेटने बदलतो.

## सामायिक टेम्पलेट अद्ययावत करा

टेम्पलेटचा स्रोत येथे आहे:

```text
src/co_op_translator/templates/other_courses.md
```

सामायिक मजकूर अद्ययावत करण्यासाठी:

1. टेम्पलेट संपादित करा.
2. Co-op Translator कडे पुल रिक्वेस्ट उघडा.
3. बदल प्रसिद्ध झाल्यानंतर, लक्ष्य रेपॉझिटरीमध्ये Co-op Translator चालवा.

## Sparse Checkout बाबत सूचना

अनेक अनुवादित आउटपुट समाविष्ट असल्यास, मोठ्या अभ्यासक्रमांच्या रेपॉझिटरीज क्लोन करणे खर्चिक ठरू शकते. जनरेट केलेल्या भाषा विभागांमध्ये तुम्ही ही सूचना समाविष्ट करू शकता:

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