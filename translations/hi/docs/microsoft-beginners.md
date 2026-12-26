# Microsoft Beginners रिपॉज़िटरीज़

यह पेज उन Microsoft "For Beginners" रिपॉज़िटरीज़ के अनुरक्षकों के लिए है, जो साझा "Other Courses" README अनुभाग का उपयोग करते हैं।

Co-op Translator के अधिकांश उपयोगकर्ताओं को इस पेज की आवश्यकता नहीं है।

## Other Courses अनुभाग को अपने-आप सिंक करें

अपने README में "Other Courses" अनुभाग के चारों ओर ये मार्कर जोड़ें:

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

जब भी Co-op Translator CLI या GitHub Actions के ज़रिए चलता है, तो यह मार्करों के बीच की सामग्री को पैकेज किए गए टेम्पलेट से बदल देता है।

## साझा टेम्पलेट अपडेट करें

टेम्पलेट का स्रोत यहाँ है:

```text
src/co_op_translator/templates/other_courses.md
```

साझा सामग्री अपडेट करने के लिए:

1. टेम्पलेट में बदलाव करें।
2. Co-op Translator के लिए पुल अनुरोध खोलें।
3. बदलाव जारी होने के बाद, लक्षित रिपॉज़िटरी में Co-op Translator चलाएँ।

## Sparse Checkout संबंधी सलाह

बड़े कोर्स रिपॉज़िटरीज़ में कई अनुवादित आउटपुट शामिल होने पर उन्हें क्लोन करना महँगा पड़ सकता है। आप जनरेट किए गए भाषा अनुभागों में यह सलाह शामिल कर सकते हैं:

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