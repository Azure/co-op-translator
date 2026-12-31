# রক্ষণাবেক্ষণকারীর নির্দেশিকা

এই পৃষ্ঠায় API, CLI এবং ডকুমেন্টেশন সাইট কীভাবে একসঙ্গে কাজ করে তার সারসংক্ষেপ দেওয়া হয়েছে।

## সর্বজনীন API-এর সীমানা

স্থিতিশীল Python API রপ্তানি করা হয়:

```python
co_op_translator.api
```

সর্বজনীন API-টি বিষয়বস্তু অনুবাদের সহায়ক, পাথ পুনর্লিখনের সহায়ক, প্রকল্প পরিচালনা এবং পর্যালোচনার কাজে ভাগ করা হয়েছে:

```python
from co_op_translator.api import (
    ImageTranslationOptions,
    MarkdownTranslationOptions,
    NotebookTranslationOptions,
    TranslationBaseline,
    TranslationStateProvider,
    TranslationUpdate,
    run_review,
    run_translation,
    rewrite_markdown_paths,
    rewrite_notebook_paths,
    translate_image_content,
    translate_markdown_content,
    translate_notebook_content,
    translate_project,
)
```

`TranslationStateProvider` হোস্টেড ইন্টিগ্রেশনগুলোর জন্য স্থায়ী সংরক্ষণের সীমানা।
এটিকে তৈরি করা প্রার্থী অনুবাদগুলোকে গৃহীত বেসলাইন থেকে আলাদা রাখতে হবে, যাতে
একত্রিত না হওয়া কোনো অনুবাদই সত্যের উৎস হয়ে উঠতে না পারে।

নতুন সর্বজনীন API যোগ করার সময় হালনাগাদ করুন:

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- প্রাসঙ্গিক API পরীক্ষাগুলো `tests/co_op_translator/`, যেমন `test_api.py` অথবা `test_review_api.py`

নিম্নস্তরের `core` মডিউলগুলোকে স্থিতিশীল API হিসেবে নথিভুক্ত করা এড়িয়ে চলুন, যদি না প্রকল্পটি সরাসরি সেগুলোর সমর্থন দেওয়ার পরিকল্পনা করে।

## CLI এন্ট্রি পয়েন্ট

প্যাকেজটি এই Poetry স্ক্রিপ্টগুলো নির্ধারণ করে:

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` স্ক্রিপ্টের নাম অনুযায়ী পাঠায়:

- `translate` কল করে `co_op_translator.cli.translate.translate_command`
- `evaluate` কল করে `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` কল করে `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` কল করে `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` এড়িয়ে যায় `__main__.py` এবং সরাসরি কল করে `co_op_translator.mcp.server:main` ।

CLI অপশন যোগ বা পরিবর্তন করার সময় হালনাগাদ করুন:

- প্রাসঙ্গিক `src/co_op_translator/cli/*.py` কমান্ড
- `docs/cli.md`
- আচরণ পরিবর্তিত হলে CLI-সম্পর্কিত পরীক্ষাগুলো

## MCP সার্ভার

MCP সার্ভারটি এখানে বাস্তবায়িত হয়েছে:

```python
co_op_translator.mcp.server
```

সার্ভারটি ইচ্ছাকৃতভাবে নিম্নস্তরের `core` মডিউলগুলোকে কল না করে সর্বজনীন Python API-কে মোড়ক হিসেবে ব্যবহার করে। এই সীমানা বজায় রাখুন, যাতে MCP ক্লায়েন্ট, Python কলকারী এবং CLI একই আচরণ পায়।

MCP টুল যোগ বা পরিবর্তন করার সময় হালনাগাদ করুন:

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` সর্বজনীন API-এর পরিসর পরিবর্তিত হলে

রিপোজিটরির অনুবাদ সরঞ্জামগুলো MCP-এর মাধ্যমে মডেল থেকে আহ্বান করা যায় এবং অনেক ফাইলে লিখতে পারে। রাখুন `dry_run=True` ডিফল্ট হিসেবে এবং বাধ্যতামূলক করুন `confirm_write=True` ড্রাই-রান ছাড়া প্রকল্প অনুবাদের আগে।

## অনুবাদের ধাপ

উচ্চ-স্তরের প্রকল্প অনুবাদপ্রবাহটি হলো:

1. CLI আর্গুমেন্ট বা API প্যারামিটার পার্স করুন।
2. LLM কনফিগারেশন যাচাই করুন `LLMConfig`.
3. ছবি অনুবাদ নির্বাচন করা হলে কনফিগার করা ছবি প্রদানকারী যাচাই করুন।
4. ভাষার কোডগুলো স্বাভাবিকীকরণ করুন।
5. পুরোনো ভাষা ফোল্ডারের উপনাম শনাক্ত করুন।
6. অনুবাদের পরিমাণ অনুমান করুন।
7. README-এর ভাষা/কোর্স বিভাগ প্রযোজ্য ক্ষেত্রে হালনাগাদ করুন।
8. প্রকল্প অনুবাদের দায়িত্ব দিন `ProjectTranslator`.
9. `ProjectTranslator` ফাইল প্রক্রিয়াকরণের দায়িত্ব দেয় `TranslationManager`.

`TranslationManager` কেন্দ্রভিত্তিক ফাইল-ধরনের mixin দিয়ে গঠিত:

- `ProjectMarkdownTranslationMixin` Markdown ফাইল পড়া, বিষয়বস্তু অনুবাদ, পাথ পুনর্লিখন, মেটাডেটা, দাবিত্যাগ এবং লেখা পরিচালনা করে।
- `ProjectNotebookTranslationMixin` নোটবুক ফাইল পড়া, Markdown-সেলের অনুবাদ, পাথ পুনর্লিখন, মেটাডেটা, দাবিত্যাগ এবং লেখা পরিচালনা করে।
- `ProjectImageTranslationMixin` ছবি খোঁজা, লেখা শনাক্তকরণ/অনুবাদ, রেন্ডার করা ছবি লেখা এবং মেটাডেটা পরিচালনা করে।

নিম্নস্তরের বিষয়বস্তু API-গুলো প্রকল্পের কর্মপ্রবাহ এড়িয়ে চলে:

1. `translate_markdown_content` এবং `translate_notebook_content` শুধু মেমরিতে থাকা বিষয়বস্তু অনুবাদ করে।
2. `translate_image_content` একটি ছবির লেখা অনুবাদ করে এবং রেন্ডার করা ছবি অবজেক্ট ফেরত দেয়।
3. `rewrite_markdown_paths` এবং `rewrite_notebook_paths` স্পষ্ট পোস্ট-প্রসেসিং সহায়ক। এগুলো কোনো অনুবাদ করে না এবং প্রকল্পে কিছু লেখে না।

## পর্যালোচনা প্রবাহ

নির্ধারিত পর্যালোচনা প্রবাহটি হলো:

1. CLI আর্গুমেন্ট বা API প্যারামিটার পার্স করুন।
2. অনুরোধ করা ভাষার কোডগুলো স্বাভাবিকীকরণ করুন।
3. এক বা একাধিক পর্যালোচনার লক্ষ্য তৈরি করুন `root_dir`, `root_dirs`, অথবা `groups`.
4. ঐচ্ছিকভাবে উৎস ফাইল সীমিত করুন `--changed-from`.
5. গঠন, অনুবাদের হালনাগাদ অবস্থা, Markdown-এর অখণ্ডতা এবং স্থানীয় লিংক//ছবির পথের জন্য নির্ধারিত পরীক্ষা চালান।
6. সাধারণ টেক্সট বা GitHub-ফ্লেভার্ড Markdown আউটপুট দিন।
7. পর্যালোচনায় ত্রুটি পাওয়া গেলে ব্যর্থতার সংকেত দিয়ে শেষ করুন।

পর্যালোচনা প্রবাহে API কী লাগে না এবং স্থানীয় পরীক্ষা বা ঐচ্ছিক ভোক্তা CI-এর জন্য এটি উপলভ্য থাকে। এই রিপোজিটরিতে `co-op-review` প্রতিটি pull request-এ স্বয়ংক্রিয়ভাবে চালানো হয় না।

## পিন করা নির্ভরতা হালনাগাদ করা

এখানে `pyproject.toml`নির্ভরতা পরিবর্তন করার পরে, চালান `poetry lock` এবং দিয়ে উভয় এক্সপোর্ট পুনরায় তৈরি করুন `poetry-plugin-export`। SHA-256 হ্যাশগুলো অক্ষুণ্ণ রাখুন।

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

রাখুন `az-ai-healthcheck[vision]` এবং `pyjwt[crypto]` এর মধ্যে `requirements.txt` যদি এক্সপোর্টার অতিরিক্ত নামগুলো বাদ দেয়। চালান `python -m pytest tests/test_dependency_manifests.py` লক ফাইলের সঙ্গে সংস্করণ, হ্যাশ এবং অতিরিক্ত উপাদান মিলিয়ে দেখতে।

বিল্ড, ডকস এবং Poetry বুটস্ট্র্যাপ পরিবেশের জন্য আলাদা `requirements-*.in` ফাইল রয়েছে। কোনো একটি হালনাগাদ করতে সংশ্লিষ্ট হেডারে থাকা কমান্ডটি চালান `.txt` দিয়ে। ফাজ কাজটি Python 3.12-এর Linux x86-64 হুইল ব্যবহার করে `--upgrade`-এ `requirements-fuzz.txt`.

## ডকুমেন্টেশন সাইট

ডকস সাইটের কনফিগারেশন করা হয়েছে:

```text
mkdocs.yml
requirements-docs.txt
docs/
```

এই `docs/` ডিরেক্টরিটিই ডকুমেন্টেশনের প্রামাণ্য উৎস। প্রকল্প ইচ্ছাকৃতভাবে অন্য কোনো প্রকাশিত ডকুমেন্টেশন ক্ষেত্র তৈরি না করলে, এই ডিরেক্টরির বাইরে নতুন ব্যবহারকারী-নির্দেশিকা যোগ করবেন না।

স্থানীয়ভাবে বিল্ড করুন:

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

স্থানীয়ভাবে প্রিভিউ দেখুন:

```bash
python -m mkdocs serve
```

তৈরি করা সাইটটি এখানে লেখা হয় `site/`-এ, যা git দ্বারা উপেক্ষিত।

## GitHub Pages কর্মপ্রবাহ

`.github/workflows/docs.yml` pull request-এ সাইটটি বিল্ড করে এবং পুশের সময় প্রকাশ করে `main`.

কর্মপ্রবাহটি ইনস্টল করে:

```bash
pip install --require-hashes -r requirements-docs.txt
```

ডকস কর্মপ্রবাহে শুধু ডকুমেন্টেশন টুলচেইন ইনস্টল করা হয়। `mkdocs.yml` নির্দেশ করে `mkdocstrings` এর দিকে `src/` যাতে পুরো রানটাইম নির্ভরতা-সমষ্টি ইনস্টল না করেই সোর্স ট্রি থেকে সর্বজনীন API পৃষ্ঠাগুলো রেন্ডার করা যায়। ভবিষ্যতে API ডকুমেন্টেশন বিল্ডের সময় ঐচ্ছিক রানটাইম প্রদানকারী ইমপোর্ট করার প্রয়োজন হলে, হালনাগাদ করুন `.github/workflows/docs.yml` এবং এই নির্দেশিকাটিও একসঙ্গে।

## ডকুমেন্টেশনের মানদণ্ড

ডকুমেন্টেশনের পরিবর্তন মার্জ করার আগে চালান:

```bash
python -m mkdocs build --strict
git diff --check
```

ত্রুটিপূর্ণ লিংক, অবৈধ নেভিগেশন এন্ট্রি এবং API রেন্ডারিংয়ের সমস্যা শুরুতেই শনাক্ত করতে কঠোর বিল্ড ব্যবহার করুন।