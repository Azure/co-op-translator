# ওয়ার্কফ্লো কমান্ড

প্রজেক্টের Python পরিবেশ ব্যবহার করে এবং সোর্স রুট থেকে কমান্ড চালান,
যদি না স্পষ্টভাবে অন্য রুট দেওয়া হয়। উদাহরণের ভাষাগুলোর বদলে
ব্যবহারকারীর নির্বাচিত ভাষাগুলো বসান।

## রিপোজিটরির অনুবাদ ও সিঙ্ক্রোনাইজেশন

ডিফল্ট লেআউটে Markdown ও notebooks-এর জন্য `translations/<lang>/` শুধু

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

ব্যবহার করুন `-md` যখন notebooks পরিধির বাইরে থাকে। কনটেন্ট-টাইপ ফ্ল্যাগ ছাড়া,
অনুবাদে ছবিও অন্তর্ভুক্ত হয় এবং Vision কনফিগারেশন প্রয়োজন হয়।
রিভিউ CLI একসঙ্গে Markdown ও notebooks পরীক্ষা করে; ব্যবহার করুন `run_review` এর সঙ্গে
আরও সীমিত পরিসরে রিভিউ দরকার হলে স্পষ্টভাবে টাইপ উল্লেখ করুন। ত্রুটি পেলে রিভিউ একটি শূন্য-বহির্ভূত এক্সিট
স্ট্যাটাস দেয়, অথবা `RuntimeError` Python-এর মাধ্যমে ত্রুটি জানায়। কোনো এক্সিকিউশন ব্যর্থতা হিসেবে বিবেচনা করার আগে
প্রতিবেদিত সমস্যাগুলো পরীক্ষা করুন।

দ্বিতীয় কমান্ডটি প্রোভাইডারের সঙ্গে যোগাযোগ করে এবং ফাইল লেখে। স্বাভাবিক অর্কেস্ট্রেশন
এছাড়াও README ভাষার টেবিল হালনাগাদ করতে, পুরোনো ভাষার ফোল্ডার স্থানান্তর করতে এবং
অনাথ অনুবাদ পরিষ্কার করতে পারে। চূড়ান্ত ডিফ পরীক্ষা করুন। `-y` ইন্টারঅ্যাকটিভ
প্রম্পট সরায়; এটি ব্যবহারকারীর অনুমোদনের পরিধি বাড়ায় না।

কাঠামোবদ্ধ অগ্রগতি ব্যবহার করে `co-op.translation.event.v1`। পড়ুন `type`, `stage_key`,
`language`, `current_path`, `completed`এবং `total` থাকলে। গণনাগুলো
প্রতিটি ধাপের জন্য আলাদা। শুধু শেষ ইভেন্ট নয়, ত্রুটি ও চূড়ান্ত রিভিউও পরীক্ষা করুন।
`--dry-run` কোনো ইভেন্ট ফাইল লেখে না।

কাস্টম লেআউটের জন্য পাবলিক API ব্যবহার করুন। নতুনতর
CLI আউটপুট-ডিরেক্টরি ফ্ল্যাগের ওপর নির্ভর না করেই এটি কাজ করে:

```python
from co_op_translator.api import run_review, run_translation

settings = dict(
    language_codes="ko ja",
    root_dir="./docs",
    translations_dir="i18n",
    markdown=True,
)
run_translation(**settings, dry_run=True)
# After checking the preview, run these in the same environment:
run_translation(**settings, json_events_path="translation-events.ndjson")
run_translation(**settings, dry_run=True)
run_review(**settings)
```

কাস্টম লেআউট সাবধানে রিভিউ করুন: কোনো ডায়াগনস্টিক যদি তৈরি করা অনুবাদগুলোকে
সোর্স ফাইল হিসেবে বিবেচনা করে, তাহলে গণনাটি ব্যাখ্যা করার আগে ফাইল খোঁজার নিয়ম ও বাদ দেওয়ার বিষয়গুলো পরীক্ষা করুন।
রিভিউ পাস করানোর জন্য অনুবাদ মুছবেন না বা সতর্কবার্তার কোনো পুরো শ্রেণি চাপা দেবেন না।

আগে থেকে থাকা MCP-এর জন্য, কল করুন `run_translation` একই সেটিংস ব্যবহার করে এবং
`dry_run=true`। ইতিমধ্যে অনুমোদিত কাজ সম্পাদন করতে, সেট করুন `dry_run=false` এবং
`confirm_write=true`পরীক্ষা করুন `ok`, `error`এবং `events`। ব্যবহার করুন `run_review`
এরপর। টুলের নাম হোস্টভেদে আলাদা নেমস্পেসে থাকতে পারে।

## এজেন্ট-সহায়তায় Markdown

পাবলিক Python API ও MCP একই প্রস্তুত//সম্পন্ন চুক্তি ব্যবহার করে। Python-এর ক্ষেত্রে,
কাজ এবং অনূদিত অংশগুলো UTF-8 JSON হিসেবে সোর্স স্ক্যানের বাইরে সংরক্ষণ করুন, যদি
আলাদা কমান্ডগুলোর মধ্যে অবস্থা ভাগ করে নিতে হয়। শেল প্রসেসগুলোর মধ্যে
শুধু মেমরিতে কাজের অবস্থা ধরে রাখবেন না।

```python
from co_op_translator.api import (
    start_markdown_agent_translation,
    finish_markdown_agent_translation,
)

job = start_markdown_agent_translation(
    document=source_text,
    language_code="ko",
    source_path="docs/guide.md",
)
# Read job["chunks"]. Translate each chunk["source"] using chunk["prompt"].
# Keep every placeholder exactly as returned. Use chunk["id"] as chunk_id.
translated_chunks = [
    {"chunk_id": chunk_id, "translated_text": translated_text}
    for chunk_id, translated_text in completed_translations
]
result = finish_markdown_agent_translation(job, translated_chunks)
# Inspect result["warnings"], then use result["content"].
```

`source_text` এবং `completed_translations` উপরেরগুলো হলো হোস্ট এজেন্টের সরবরাহ করা সোর্স ও প্রকৃত
অনুবাদ। এগুলো স্বয়ংক্রিয় প্রোভাইডার লুপ নয়। গন্তব্যে আপেক্ষিক পাথ বদলে গেলে, সংরক্ষণের আগে কল করুন
এবং পুনর্লিখিত কোডের উদাহরণগুলো পরীক্ষা করুন: `rewrite_markdown_paths`
সংরক্ষণের আগে

```python
from co_op_translator.api import rewrite_markdown_paths

content = rewrite_markdown_paths(
    result["content"],
    source_path="docs/guide.md",
    target_path="translations/ko/docs/guide.md",
    policy={
        "language_code": "ko",
        "root_dir": ".",
        "translations_dir": "translations",
        "translation_types": ["markdown"],
    },
)
```

MCP-এর ক্ষেত্রে, সম্পূর্ণ মূল `job` এবং অনূদিত অংশগুলো পাঠান
`finish_markdown_agent_translation`তারপর ফেরত পাওয়া `content`.

## এজেন্ট-সহায়তায় notebooks

ব্যবহার করুন `start_notebook_agent_translation(notebook, language_code, source_path)` এবং
`finish_notebook_agent_translation(job, translated_chunks)` এর বদলে। ফেরত পাওয়া Markdown-সেলের অংশগুলো অনুবাদ করুন। সেল ID, কোড, আউটপুট, এক্সিকিউশনের
গণনা এবং notebook-এর মেটাডেটা অক্ষুণ্ণ রাখুন। পরিবর্তিত পাথের জন্য ব্যবহার করুন
। `rewrite_notebook_paths` পরিবর্তিত পাথের জন্য।
ফিনিশ ফলাফলে JSON স্ট্রিংটি সংরক্ষিত হয় `result["notebook"]`এ; Markdown
ব্যবহার করে `result["content"]`। পরীক্ষা করুন `result["warnings"]`; notebook-এর
JSON পার্স করুন এবং সোর্সের সঙ্গে Markdown-বহির্ভূত সেলগুলো তুলনা করুন।

## কনফিগারেশন ও বর্তমান নির্দেশিকা

বিদ্যমান কনফিগারেশন ব্যবহার করুন। রিপোজিটরি ব্যাচের জন্য Azure OpenAI, OpenAI বা
Anthropic-এর ক্রেডেনশিয়াল লাগে; ছবির টেক্সটের জন্য Azure AI Vision-ও দরকার। উপরের
হোস্ট-এজেন্ট মোডে ওই প্রোভাইডার ক্রেডেনশিয়াল লাগে না।

- [প্রোভাইডার কনফিগারেশন](https://azure.github.io/co-op-translator/configuration/)
- [Python API](https://azure.github.io/co-op-translator/api/)
- [MCP সেটআপ ও টুল](https://azure.github.io/co-op-translator/mcp/)
- [CLI নির্দেশিকা](https://azure.github.io/co-op-translator/cli/)

আচরণে অমিল থাকলে ইনস্টল করা সংস্করণের সহায়তা ও এই নির্দেশিকাগুলো দেখুন।