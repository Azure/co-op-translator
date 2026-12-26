# Microsoft ప్రారంభకుల రిపోజిటరీలు

భాగస్వామ్య "Other Courses" README విభాగాన్ని ఉపయోగించే Microsoft "For Beginners" రిపోజిటరీల నిర్వహణకర్తల కోసం ఈ పేజీ ఉంది.

చాలా మంది Co-op Translator వినియోగదారులకు ఈ పేజీ అవసరం లేదు.

## Other Courses విభాగాన్ని స్వయంచాలకంగా సమకాలీకరించండి

మీ READMEలోని "Other Courses" విభాగం చుట్టూ ఈ మార్కర్‌లను జోడించండి:

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

Co-op Translator CLI లేదా GitHub Actions ద్వారా అమలైన ప్రతిసారీ, మార్కర్‌ల మధ్య ఉన్న కంటెంట్‌ను ప్యాకేజీతో వచ్చిన టెంప్లేట్‌తో భర్తీ చేస్తుంది.

## భాగస్వామ్య టెంప్లేట్‌ను నవీకరించండి

టెంప్లేట్ మూలం ఇక్కడ ఉంది:

```text
src/co_op_translator/templates/other_courses.md
```

భాగస్వామ్య కంటెంట్‌ను నవీకరించడానికి:

1. టెంప్లేట్‌ను సవరించండి.
2. Co-op Translatorకు పుల్ రిక్వెస్ట్‌ను తెరవండి.
3. మార్పు విడుదలైన తర్వాత, లక్ష్య రిపోజిటరీలో Co-op Translatorను అమలు చేయండి.

## Sparse Checkout సూచన

అనేక అనువాద అవుట్‌పుట్‌లను కలిగి ఉన్నప్పుడు, పెద్ద కోర్సు రిపోజిటరీలను క్లోన్ చేయడం ఖర్చుతో కూడుకున్నదిగా మారవచ్చు. రూపొందించిన భాషా విభాగాల్లో ఈ సూచనను చేర్చవచ్చు:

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