# Microsoft Beginners রিপোজিটরিগুলি

এই পৃষ্ঠাটি Microsoft "For Beginners" রিপোজিটরিগুলোর রক্ষণাবেক্ষণকারীদের জন্য, যেগুলোতে শেয়ার করা "Other Courses" README বিভাগটি ব্যবহার করা হয়।

Co-op Translator-এর বেশিরভাগ ব্যবহারকারীর এই পৃষ্ঠাটির প্রয়োজন নেই।

## Other Courses বিভাগটি স্বয়ংক্রিয়ভাবে সিঙ্ক করুন

আপনার README-তে "Other Courses" বিভাগের চারপাশে এই মার্কারগুলো যোগ করুন:

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

Co-op Translator CLI বা GitHub Actions-এর মাধ্যমে চলার সময় প্রতিবার মার্কারগুলোর মধ্যবর্তী বিষয়বস্তু প্যাকেজ করা টেমপ্লেট দিয়ে প্রতিস্থাপন করে।

## শেয়ার করা টেমপ্লেট হালনাগাদ করুন

টেমপ্লেটটির সোর্স এখানে রয়েছে:

```text
src/co_op_translator/templates/other_courses.md
```

শেয়ার করা বিষয়বস্তু হালনাগাদ করতে:

1. টেমপ্লেটটি সম্পাদনা করুন।
2. Co-op Translator-এ একটি pull request খুলুন।
3. পরিবর্তনটি রিলিজ হওয়ার পর, লক্ষ্য রিপোজিটরিতে Co-op Translator চালান।

## Sparse Checkout সংক্রান্ত পরামর্শ

অনেক অনূদিত আউটপুট অন্তর্ভুক্ত থাকলে বড় কোর্স রিপোজিটরিগুলো ক্লোন করতে বেশ সময় ও খরচ লাগতে পারে। তৈরি করা ভাষা বিভাগগুলোতে আপনি এই পরামর্শটি অন্তর্ভুক্ত করতে পারেন:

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