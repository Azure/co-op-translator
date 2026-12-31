# Microsoft Beginners रिपोजिटरीहरू

यो पृष्ठ साझा "Other Courses" README खण्ड प्रयोग गर्ने Microsoft "For Beginners" रिपोजिटरीका अनुरक्षकहरूका लागि हो।

Co-op Translator का अधिकांश प्रयोगकर्ताहरूलाई यो पृष्ठ आवश्यक पर्दैन।

## Other Courses खण्ड स्वतः सिङ्क गर्नुहोस्

तपाईंको README मा "Other Courses" खण्डको वरिपरि यी मार्करहरू थप्नुहोस्:

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

Co-op Translator CLI वा GitHub Actions मार्फत चल्दा, यसले प्रत्येक पटक मार्करहरूबीचको सामग्रीलाई प्याकेज गरिएको टेम्प्लेटले प्रतिस्थापन गर्छ।

## साझा टेम्प्लेट अद्यावधिक गर्नुहोस्

टेम्प्लेटको स्रोत यहाँ छ:

```text
src/co_op_translator/templates/other_courses.md
```

साझा सामग्री अद्यावधिक गर्न:

1. टेम्प्लेट सम्पादन गर्नुहोस्।
2. Co-op Translator मा पुल अनुरोध खोल्नुहोस्।
3. परिवर्तन जारी भएपछि, लक्षित रिपोजिटरीमा Co-op Translator चलाउनुहोस्।

## Sparse Checkout सम्बन्धी सूचना

धेरै अनुवादित आउटपुट समावेश हुँदा ठूला पाठ्यक्रम रिपोजिटरीहरू क्लोन गर्न महँगो पर्न सक्छ। तपाईंले उत्पन्न भाषा खण्डहरूमा यो सूचना समावेश गर्न सक्नुहुन्छ।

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