# ឃ្លាំង Microsoft សម្រាប់អ្នកចាប់ផ្តើម

ទំព័រនេះសម្រាប់អ្នកថែទាំឃ្លាំង Microsoft «For Beginners» ដែលប្រើផ្នែក README «Other Courses» រួមគ្នា។

អ្នកប្រើ Co-op Translator ភាគច្រើនមិនចាំបាច់ប្រើទំព័រនេះទេ។

## ធ្វើសមកាលកម្មផ្នែក Other Courses ដោយស្វ័យប្រវត្តិ

បន្ថែមសញ្ញាសម្គាល់ទាំងនេះជុំវិញផ្នែក «Other Courses» នៅក្នុង README របស់អ្នក៖

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

រាល់ពេលដែល Co-op Translator ដំណើរការតាម CLI ឬ GitHub Actions វានឹងជំនួសខ្លឹមសាររវាងសញ្ញាសម្គាល់ទាំងនេះដោយគំរូដែលបានដាក់បញ្ចូល។

## ធ្វើបច្ចុប្បន្នភាពគំរូរួម

ប្រភពគំរូមាននៅ៖

```text
src/co_op_translator/templates/other_courses.md
```

ដើម្បីធ្វើបច្ចុប្បន្នភាពខ្លឹមសាររួម៖

1. កែសម្រួលគំរូ។
2. បើកសំណើទាញយក (pull request) ទៅកាន់ Co-op Translator។
3. បន្ទាប់ពីការផ្លាស់ប្តូរត្រូវបានចេញផ្សាយ សូមដំណើរការ Co-op Translator នៅក្នុងឃ្លាំងគោលដៅ។

## ការណែនាំអំពី Sparse Checkout

ឃ្លាំងវគ្គសិក្សាធំៗអាចចំណាយធនធានច្រើនក្នុងការក្លូន នៅពេលដែលមានលទ្ធផលបកប្រែជាច្រើន។ អ្នកអាចបញ្ចូលការណែនាំនេះនៅក្នុងផ្នែកភាសាដែលបានបង្កើត៖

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