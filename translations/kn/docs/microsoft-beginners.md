# Microsoft Beginners ರೆಪೊಸಿಟರಿಗಳು

ಈ ಪುಟವು ಹಂಚಿದ "Other Courses" README ವಿಭಾಗವನ್ನು ಬಳಸುವ Microsoft "For Beginners" ರೆಪೊಸಿಟರಿಗಳ ನಿರ್ವಹಣಾಕರ್ತರಿಗಾಗಿ ಇದೆ.

ಹೆಚ್ಚಿನ Co-op Translator ಬಳಕೆದಾರರಿಗೆ ಈ ಪುಟದ ಅಗತ್ಯವಿಲ್ಲ.

## Other Courses ವಿಭಾಗವನ್ನು ಸ್ವಯಂ-ಸಿಂಕ್ ಮಾಡಿ

ನಿಮ್ಮ README ಯಲ್ಲಿನ "Other Courses" ವಿಭಾಗದ ಸುತ್ತ ಈ ಗುರುತುಗಳನ್ನು ಸೇರಿಸಿ:

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

Co-op Translator CLI ಅಥವಾ GitHub Actions ಮೂಲಕ ಕಾರ್ಯನಿರ್ವಹಿಸುವ ಪ್ರತಿ ಬಾರಿಯೂ, ಗುರುತುಗಳ ನಡುವಿನ ವಿಷಯವನ್ನು ಪ್ಯಾಕೇಜ್ ಮಾಡಲಾದ ಟೆಂಪ್ಲೇಟ್‌ನಿಂದ ಬದಲಾಯಿಸುತ್ತದೆ.

## ಹಂಚಿದ ಟೆಂಪ್ಲೇಟ್ ಅನ್ನು ನವೀಕರಿಸಿ

ಟೆಂಪ್ಲೇಟ್‌ನ ಮೂಲ ಇರುವ ಸ್ಥಳ:

```text
src/co_op_translator/templates/other_courses.md
```

ಹಂಚಿದ ವಿಷಯವನ್ನು ನವೀಕರಿಸಲು:

1. ಟೆಂಪ್ಲೇಟ್ ಅನ್ನು ಸಂಪಾದಿಸಿ.
2. Co-op Translator ಗೆ ಪುಲ್ ರಿಕ್ವೆಸ್ಟ್ ತೆರೆಯಿರಿ.
3. ಬದಲಾವಣೆ ಬಿಡುಗಡೆಯಾದ ನಂತರ, ಗುರಿ ರೆಪೊಸಿಟರಿಯಲ್ಲಿ Co-op Translator ಅನ್ನು ಚಲಾಯಿಸಿ.

## Sparse Checkout ಕುರಿತು ಸಲಹೆ

ಅನೇಕ ಅನುವಾದಿತ ಔಟ್‌ಪುಟ್‌ಗಳನ್ನು ಒಳಗೊಂಡಿರುವಾಗ ದೊಡ್ಡ ಕೋರ್ಸ್ ರೆಪೊಸಿಟರಿಗಳನ್ನು ಕ್ಲೋನ್ ಮಾಡಲು ಹೆಚ್ಚಿನ ಸಂಪನ್ಮೂಲಗಳು ಬೇಕಾಗಬಹುದು. ರಚಿಸಲಾದ ಭಾಷಾ ವಿಭಾಗಗಳಲ್ಲಿ ಈ ಸಲಹೆಯನ್ನು ಸೇರಿಸಬಹುದು:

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