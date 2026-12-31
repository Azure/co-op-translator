# Microsoft തുടക്കക്കാർക്കായുള്ള ശേഖരങ്ങൾ

പങ്കിട്ട "Other Courses" README വിഭാഗം ഉപയോഗിക്കുന്ന Microsoft "For Beginners" ശേഖരങ്ങളുടെ പരിപാലകർക്കായുള്ളതാണ് ഈ പേജ്.

മിക്ക Co-op Translator ഉപയോക്താക്കൾക്കും ഈ പേജ് ആവശ്യമില്ല.

## Other Courses വിഭാഗം സ്വയമേവ സമന്വയിപ്പിക്കുക

നിങ്ങളുടെ README-യിലെ "Other Courses" വിഭാഗത്തിന് ചുറ്റും ഈ മാർക്കറുകൾ ചേർക്കുക:

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

CLI വഴിയോ GitHub Actions വഴിയോ Co-op Translator പ്രവർത്തിപ്പിക്കുന്ന ഓരോ തവണയും, മാർക്കറുകൾക്കിടയിലെ ഉള്ളടക്കം പാക്കേജ് ചെയ്ത ടെംപ്ലേറ്റ് ഉപയോഗിച്ച് അത് മാറ്റിസ്ഥാപിക്കുന്നു.

## പങ്കിട്ട ടെംപ്ലേറ്റ് അപ്‌ഡേറ്റ് ചെയ്യുക

ടെംപ്ലേറ്റിന്റെ ഉറവിടം ഇവിടെ ലഭ്യമാണ്:

```text
src/co_op_translator/templates/other_courses.md
```

പങ്കിട്ട ഉള്ളടക്കം അപ്‌ഡേറ്റ് ചെയ്യാൻ:

1. ടെംപ്ലേറ്റ് എഡിറ്റ് ചെയ്യുക.
2. Co-op Translator-ലേക്ക് ഒരു പുൾ റിക്വസ്റ്റ് തുറക്കുക.
3. മാറ്റം റിലീസ് ചെയ്ത ശേഷം, ലക്ഷ്യ ശേഖരത്തിൽ Co-op Translator പ്രവർത്തിപ്പിക്കുക.

## Sparse Checkout സംബന്ധിച്ച അറിയിപ്പ്

നിരവധി വിവർത്തനം ചെയ്ത ഔട്ട്പുട്ടുകൾ ഉൾപ്പെടുമ്പോൾ, വലിയ കോഴ്‌സ് ശേഖരങ്ങൾ ക്ലോൺ ചെയ്യുന്നതിനുള്ള ചെലവ് കൂടുതലാകാം. സൃഷ്ടിച്ച ഭാഷാ വിഭാഗങ്ങളിൽ നിങ്ങൾക്ക് ഈ അറിയിപ്പ് ഉൾപ്പെടുത്താം:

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