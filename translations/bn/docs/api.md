# Python API

স্থিতিশীল পাবলিক Python API রপ্তানি করা হয়েছে `co_op_translator.api`থেকে। বেশিরভাগ ইন্টিগ্রেশনে নিচের কর্মপ্রবাহগুলোর যেকোনো একটি ব্যবহৃত হয়:

| পরিস্থিতি | কখন ব্যবহার করবেন | প্রধান API |
| --- | --- | --- |
| আলাদা ফাইল বা নথি অনুবাদ করুন | আপনার অ্যাপ্লিকেশন সোর্স কনটেন্ট পড়ে, অনুবাদের জন্য Co-op Translator-কে কল করে এবং ফলাফল কোথায় সংরক্ষণ হবে তা নির্ধারণ করে। | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| হোস্ট-এজেন্ট অনুবাদের জন্য কনটেন্ট প্রস্তুত করুন | আপনার MCP হোস্ট বা অ্যাপ্লিকেশন মডেল অংশগুলো অনুবাদ করবে, আর Co-op Translator সেগুলো ভাগ করা ও পুনর্গঠনের কাজ সামলাবে। | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| একটি সম্পূর্ণ রিপোজিটরি অনুবাদ করুন | আপনি চান Python API CLI-এর মতো আচরণ করুক এবং ফাইল খোঁজা, আউটপুট পাথ, মেটাডেটা, পরিষ্কার করা ও ফাইল লেখার কাজ সামলাক। | `run_translation` |

এর অধীনস্থ বেশিরভাগ নিম্নস্তরের মডিউল `core`, `config`, `review`এবং `utils` এই API এন্ট্রি পয়েন্টগুলো ব্যবহার করে এমন বাস্তবায়ন-সংক্রান্ত বিস্তারিত বিষয়।

MCP ক্লায়েন্টরা একই পাবলিক API ব্যবহার করে [MCP Server](mcp.md)এর মাধ্যমে। সরাসরি Python কল করার সময় এই পৃষ্ঠা ব্যবহার করুন, আর কোনো এজেন্ট বা এডিটরের কাছে Co-op Translator উন্মুক্ত করতে MCP নির্দেশিকা ব্যবহার করুন। CLI, Python API এবং MCP-এর মধ্যে কোনটি বেছে নেবেন তা ঠিক করতে হলে শুরু করুন [আপনার কর্মপ্রবাহ বেছে নিন](workflows.md).

## প্রথমবারের API কর্মপ্রবাহ

Python কোড থেকে Co-op Translator কল করলে এখান থেকে শুরু করুন:

1. এখানে বর্ণিত পদ্ধতিতে একটি LLM প্রদানকারী কনফিগার করুন [কনফিগারেশন](configuration.md)যদি আপনি শুধু হোস্ট-এজেন্ট অনুবাদের জন্য Markdown বা notebook অংশ প্রস্তুত না করে থাকেন।
2. আপনার অ্যাপ্লিকেশন ফাইলের ইনপুট/ও আউটপুটের দায়িত্ব নেবে কি না, তা স্থির করুন।
3. আপনার অ্যাপ্লিকেশন যখন আলাদা ফাইল পড়ে ও লেখে, তখন কনটেন্ট API ব্যবহার করুন।
4. ব্যবহার করুন `run_translation` যখন Co-op Translator-কে CLI-এর মতো একটি রিপোজিটরি প্রক্রিয়া করতে হবে।
5. ব্যবহার করুন `run_review` স্বয়ংক্রিয় কর্মপ্রবাহে নির্ধারিত যাচাই দরকার হলে অনুবাদের পরে।

| লক্ষ্য | যে API দিয়ে শুরু করবেন |
| --- | --- |
| একটি Markdown স্ট্রিং বা ফাইল অনুবাদ করুন | `translate_markdown_content` |
| একটি notebook পেলোড অনুবাদ করুন | `translate_notebook_content` |
| একটি ছবি অনুবাদ করুন | `translate_image_content` |
| হোস্ট এজেন্টকে Markdown বা notebook-এর অংশ অনুবাদ করতে দিন | `start_markdown_agent_translation` অথবা `start_notebook_agent_translation` |
| আউটপুট পাথ বেছে নেওয়ার পর অনূদিত লিংকগুলো পুনর্লিখন করুন | `rewrite_markdown_paths` অথবা `rewrite_notebook_paths` |
| একটি সম্পূর্ণ রিপোজিটরি অনুবাদ করুন | `run_translation` |
| অনূদিত আউটপুট পর্যালোচনা করুন | `run_review` |

## পরিস্থিতি ১: আলাদা ফাইল বা নথি অনুবাদ করুন

আপনার কাছে আগে থেকেই কোনো ফাইল, এডিটর বাফার, notebook পেলোড, MCP অনুরোধ বা কাস্টম পাইপলাইন ইনপুট থাকলে এই কর্মপ্রবাহ ব্যবহার করুন। ফাইলের ইনপুট/ও আউটপুটের দায়িত্ব আপনার কোডের:

1. সোর্স কনটেন্ট পড়ুন।
2. একটি কনটেন্ট অনুবাদ API কল করুন।
3. অনূদিত কনটেন্ট কোনো প্রজেক্টের অনুবাদ ফোল্ডারে লেখা হলে ঐচ্ছিকভাবে পাথ পুনর্লিখন API কল করুন।
4. আপনার অ্যাপ্লিকেশন থেকে ফলাফল সংরক্ষণ করুন বা ফেরত দিন।

কনটেন্ট অনুবাদ API-গুলো প্রজেক্টে ফাইল খোঁজে না, মেটাডেটা লেখে না, ডিসক্লেইমার যোগ করে না এবং স্বয়ংক্রিয়ভাবে লিংক পুনর্লিখন করে না।

### Markdown ফাইল

```python
import asyncio
from pathlib import Path

from co_op_translator.api import (
    rewrite_markdown_paths,
    translate_markdown_content,
)


async def main() -> None:
    source_path = Path("docs/guide.md")
    target_path = Path("translations/ko/docs/guide.md")

    translated = await translate_markdown_content(
        source_path.read_text(encoding="utf-8"),
        "ko",
        {"source_path": source_path},
    )

    rewritten = rewrite_markdown_paths(
        translated,
        source_path=source_path,
        target_path=target_path,
        policy={
            "language_code": "ko",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["markdown", "images"],
        },
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten, encoding="utf-8")


asyncio.run(main())
```

অনূদিত Markdown যদি Co-op Translator প্রজেক্টের বিন্যাসে না থাকে, তাহলে `rewrite_markdown_paths` বাদ দিয়ে অনূদিত স্ট্রিং সরাসরি সংরক্ষণ করুন।

### Notebook ফাইল

```python
import asyncio
from pathlib import Path

from co_op_translator.api import (
    rewrite_notebook_paths,
    translate_notebook_content,
)


async def main() -> None:
    source_path = Path("docs/tutorial.ipynb")
    target_path = Path("translations/ja/docs/tutorial.ipynb")

    translated_json = await translate_notebook_content(
        source_path.read_text(encoding="utf-8"),
        "ja",
        {"source_path": source_path},
    )

    rewritten_json = rewrite_notebook_paths(
        translated_json,
        source_path=source_path,
        target_path=target_path,
        policy={
            "language_code": "ja",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["notebook", "images"],
        },
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten_json, encoding="utf-8")


asyncio.run(main())
```

`translate_notebook_content` Markdown সেলগুলো অনুবাদ করে এবং Markdown নয় এমন সেলগুলো অপরিবর্তিত রাখে। পাথ পুনর্লিখন শুধু Markdown সেলগুলোতে প্রয়োগ করা হয়।

### ছবি ফাইল

```python
from pathlib import Path

from co_op_translator.api import translate_image_content

source_path = Path("docs/images/hero.png")
target_path = Path("translated_images/fr/hero.png")

translated_image = translate_image_content(
    source_path,
    "fr",
    {
        "root_dir": ".",
        "fast_mode": False,
    },
)

target_path.parent.mkdir(parents=True, exist_ok=True)
translated_image.save(target_path)
```

`translate_image_content` সোর্স ছবি পড়ে এবং রেন্ডার করা `PIL.Image.Image`ফেরত দেয়। এটি অনূদিত ছবির মেটাডেটা লেখে না।

## পরিস্থিতি ২: একটি সম্পূর্ণ রিপোজিটরি অনুবাদ করুন

আপনি যখন চান Python API যেন আচরণ করে `translate` CLI-এর মতো। `run_translation` সমর্থিত ফাইল খুঁজে বের করে, নির্বাচিত কনটেন্টের ধরন অনুবাদ করে, পাথ পুনর্লিখন করে, আউটপুট ফাইল লেখে, মেটাডেটা হালনাগাদ করে এবং পরিষ্কার করার মতো অনুবাদ-রক্ষণাবেক্ষণের কাজ সম্পাদন করে।

`run_translation` প্রজেক্ট অর্কেস্ট্রেশনের জন্য পছন্দের এন্ট্রি পয়েন্ট। `translate_project` একই আচরণসহ সামঞ্জস্যপূর্ণ অ্যালিয়াস হিসেবে রপ্তানি করা হয়েছে।

বর্তমান রিপোজিটরির Markdown ফাইলগুলো কোরীয় ও জাপানি ভাষায় অনুবাদ করুন:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

নির্দিষ্ট প্রজেক্ট রুট থেকে শুধু notebook অনুবাদ করুন:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

ফাইল না লিখে অনুবাদের পরিমাণের পূর্বরূপ দেখুন:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

এজেন্ট রান-এর জন্য স্পষ্ট সোর্স, আউটপুট, আবিষ্কার ও কনটেক্সট সেটিং ব্যবহার করুন:

```python
run_translation(
    language_codes="ko ja",
    source="docs",
    output="docs/i18n",
    include=["guides/**/*.md"],
    exclude=["archive/**"],
    markdown=True,
    context_file="translation-context.md",
    dry_run=True,
    plan_json_path="artifacts/translation-plan.json",
)
```

`source` এবং `output` হলো `root_dir` এর অ্যালিয়াস `translations_dir`.
শেয়ার করা পাথ রিজলভার স্বয়ংক্রিয়ভাবে সোর্সের ভেতরে থাকা আউটপুট ডিরেক্টরি বাদ দেয়।
কনটেক্সট স্ট্রিং বা UTF-8 কনটেক্সট ফাইল যোগ করা হয়
বাধ্যতামূলক সিনট্যাক্স-সংরক্ষণ নিয়মের পরে এবং সোর্স কনটেন্টের আগে।

প্রতিটি অনুবাদ ধাপের মধ্যে টেক্সট ফাইলগুলো সমসাময়িকভাবে অনুবাদ করুন:

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` অবশ্যই ধনাত্মক পূর্ণসংখ্যা হতে হবে এবং ডিফল্ট মান `1`। এটি সক্রিয়
ফাইল/ভাষার কাজের সংখ্যা সীমাবদ্ধ করে; এর মধ্যে পুরোনো অনুবাদ এবং শুধু README-র ভাষাও রয়েছে।
ছবির ক্ষেত্রে আগের সমসাময়িকতার সেটিং অপরিবর্তিত থাকে, আর রুট ও গ্রুপগুলো এখনও
ক্রমিকভাবে চলে। আপনার প্রদানকারীর কোটা অনুযায়ী সীমা বেছে নিন; এটি
প্রতি মিনিটে অনুরোধের হার সীমিত করার ব্যবস্থা নয়। কাজগুলো ক্রমের বাইরে শেষ হলেও ফলাফলগুলো তাদের ইনপুট
ফাইল/ও ভাষার জোড়ার সঙ্গে যুক্ত থাকে।

ইন্টিগ্রেশনের জন্য কাঠামোবদ্ধ অগ্রগতি ইভেন্ট রেকর্ড করুন:

```python
from co_op_translator.api import TranslationEvent, run_translation


def on_event(event: TranslationEvent) -> None:
    payload = event.to_dict()
    # Store payload in your job-event table or stream it to your UI.


run_translation(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    progress_callback=on_event,
)
```

ইভেন্টগুলো সংস্করণযুক্ত স্কিমা ব্যবহার করে `co-op.translation.event.v1`। ইন্টিগ্রেশনগুলোর উচিত
স্থিতিশীল ফিল্ডের ওপর নির্ভর করা, যেমন `type` এবং `stage_key`, ব্যবহারকারীর জন্য প্রদর্শিত
কনসোল টেক্সট বা `stage_label`এর ওপর নয়। প্রতিটি ইভেন্টে থাকে `schema`, `type`,
`run_id`এবং `timestamp`; ধরন-নির্দিষ্ট ফিল্ডে থাকে ফাইল ও ভাষা,
পুনঃচেষ্টার ব্লক ও প্রচেষ্টা, ধাপের অগ্রগতি, অনুমান এবং অনুবাদিত ও ব্যর্থ কাজের
চূড়ান্ত সংখ্যা। ইভেন্টে প্রদানকারীর পরিচয়-তথ্য, প্রম্পট বা
অনূদিত নথির বিষয়বস্তু থাকে না।

যখন `plan_json_path` সেট করা থাকে, পরিকল্পনাটি ব্যবহার করে
`co-op.translation.plan.v1`। এতে সমাধান করা পাথ, অন্তর্ভুক্তি ও বর্জনের
প্যাটার্ন, ভাষা, নতুন/পুরোনো/বর্তমান ফাইল-ভাষার জোড়া, অনুমান এবং
প্রদানকারীর অ্যাক্সেস দরকার কি না—তা রেকর্ড করা হয়। একাধিক রুটের পরিকল্পনায় থাকে `plans`
প্রতি রুটের রেকর্ডের একটি অ্যারে।

একটি কলে একাধিক কনটেন্ট রুট অনুবাদ করুন:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

নির্দিষ্ট আউটপুট গ্রুপে অনুবাদ লিখুন:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ja",
    markdown=True,
    groups=[
        ("./course-a", "./localized/course-a"),
        ("./course-b", "./localized/course-b"),
    ],
)
```

প্রতিটি ভাষার অধীনে নেস্টেড সাবডিরেক্টরি রাখতে হলে প্রতি-ভাষার প্লেসহোল্ডার ব্যবহার করুন:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    groups=[
        ("./course", "./translations/<lang>/course"),
    ],
)
```

যদি এগুলোর কোনোটিই `markdown`, `notebook`, অথবা `images` সেট করা না থাকে, তাহলে API সব সমর্থিত ধরন অনুবাদ করে: Markdown, notebook এবং ছবি।

<a id="configure-markdown-recovery-models"></a>

**Markdown পুনরুদ্ধার মডেল কনফিগার করুন**

Python অনুবাদ রান-এর জন্য একটি প্রাথমিক ও একটি পুনরুদ্ধার মডেল বেছে নিতে প্রথমে কনফিগার করা Azure OpenAI রিসোর্স থেকে ডিপ্লয়মেন্টের নাম দিন।
প্রথম কনফিগার করা Azure OpenAI রিসোর্স থেকে

```python
from co_op_translator.api import MarkdownModelOptions, run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    markdown_models=MarkdownModelOptions(
        primary_deployment="markdown-primary",
        recovery_deployment="markdown-recovery",
        max_recovery_calls=20,
    ),
)
```

প্রাথমিক ডিপ্লয়মেন্ট কোনো অংশের আউটপুট যাচাইয়ে দুবার ব্যর্থ হলে, Co-op Translator
সেই অংশের জন্য একবার পুনরুদ্ধার ডিপ্লয়মেন্ট ব্যবহার করে। অনুবাদক যদি
অংশটির শুরুর দিক যাচাই করে থাকে, তাহলে শুধু অনুপস্থিত অংশটুকু পাঠায়। বাজেট
এই রান-এর সব ফাইল ও গ্রুপজুড়ে প্রযোজ্য। একাধিক ভাষার
অনুরোধ থাকলে বাজেট সমানভাবে ভাগ হয়; অতিরিক্ত কলগুলো
অনুরোধের ক্রম অনুযায়ী বরাদ্দ করা হয়। ভাষার সংখ্যা বাজেটের চেয়ে বেশি হলে,
রান-এ বাজেট থাকা পর্যন্ত প্রতিটি ভাষা একটি করে কল ব্যবহার করতে পারে।

লিংক বা কোডের অবস্থান যাচাই ব্যর্থ হলে, পুনঃচেষ্টায় সম্পাদনাযোগ্য
টেক্সট অংশগুলো অনুবাদ করা হয়, মূল Markdown-এ পুনরায় জোড়া লাগানো হয় এবং
ফলাফল যাচাই করা হয়। Markdown মডেলের স্পষ্ট রাউটিং থাকলে, যাচাইয়ে প্রতিটি
লাইনে সুরক্ষিত লিংক ও কোড মার্কারের আসল ক্রম বজায় থাকে এবং ঐ
মার্কারগুলোর বাইরে নতুন Markdown কোড যোগ হলে তা প্রত্যাখ্যান করা হয়।

### অনুবাদ অবস্থা প্রদানকারী দিয়ে গৃহীত মানব সম্পাদনা সংরক্ষণ করুন

ডিফল্টরূপে, Co-op Translator ফাইলের স্তরে কাজ চালিয়ে যায়। সোর্স হ্যাশ
মিলে গেলে সম্পন্ন ফাইলগুলো বাদ দেওয়া হয়, আর ব্যর্থ ফাইলগুলো পরের রান-এ
আবার চেষ্টা করা হয়। Markdown সোর্স পুরোনো হয়ে গেলে পুরো অনূদিত ফাইলটি নতুন করে তৈরি করা হয়।
সংরক্ষিত ব্লক-স্তরের পুনরারম্ভ অবস্থা বর্তমানে উপলভ্য নয়। হোস্ট করা
ইন্টিগ্রেশন চাইলে একটি `TranslationStateProvider` দিতে পারে, যাতে অপরিবর্তিত সোর্স ব্লকের মানব
সম্পাদনাগুলো সংরক্ষিত থাকে।

প্রদানকারী সর্বশেষ গৃহীত সোর্স/ও টার্গেট জোড়া দেয় এবং প্রতিটি নতুন
প্রার্থী রেকর্ড করে। গ্রহণের দায়িত্ব ইন্টিগ্রেশনের—উদাহরণস্বরূপ,
একটি অনুবাদ পুল রিকোয়েস্ট মার্জ হওয়ার পরে:

```python
from pathlib import Path

from co_op_translator.api import (
    TranslationBaseline,
    TranslationUpdate,
    run_translation,
)


class DatabaseTranslationState:
    def load_baseline(
        self,
        *,
        source_path: Path,
        translation_path: Path,
        language_code: str,
    ) -> TranslationBaseline | None:
        row = load_accepted_translation(
            source_path=source_path,
            translation_path=translation_path,
            language_code=language_code,
        )
        if row is None:
            return None
        return TranslationBaseline(
            source_text=row.source_text,
            target_text=row.target_text,
            revision=row.accepted_revision,
        )

    def record_candidate(
        self,
        *,
        source_path: Path,
        translation_path: Path,
        language_code: str,
        source_text: str,
        target_text: str,
        update: TranslationUpdate,
    ) -> None:
        save_translation_candidate(
            source_path=source_path,
            translation_path=translation_path,
            language_code=language_code,
            source_text=source_text,
            target_text=target_text,
            mode=update.mode,
            fallback_reason=update.fallback_reason,
        )


run_translation(
    language_codes="ko",
    root_dir="./course",
    markdown=True,
    translation_state_provider=DatabaseTranslationState(),
)
```

বৈধ গৃহীত বেসলাইন থাকা Markdown ফাইলের ক্ষেত্রে Co-op Translator
শীর্ষ-স্তরের Markdown ব্লকগুলোর মিল নির্ধারণ করে। অপরিবর্তিত সোর্স ব্লকের জন্য বর্তমান অনূদিত
ব্লকগুলো পুনর্ব্যবহার করা হয়, মানুষের করা সম্পাদনাসহ; পরিবর্তিত বা যোগ করা সোর্স ব্লকগুলো
অনুবাদের জন্য পাঠানো হয়; মুছে ফেলা সোর্স ব্লকগুলো বাদ দেওয়া হয়। মিল নির্ধারণ অস্পষ্ট হলে,
টার্গেটের কাঠামো বদলে গেলে, কোনো ব্লকের অনুবাদ অবৈধ হলে বা বেসলাইন
না থাকলে, Co-op Translator নিরাপদে আগের সম্পূর্ণ-ফাইল
অনুবাদের পদ্ধতিতে ফিরে যায়।

এই API নথির অনুবাদ-অবস্থা সংরক্ষণ করে, নথি-জুড়ে ব্যবহৃত বাক্যাংশ বা
অনুচ্ছেদের অনুবাদ-স্মৃতি নয়। বর্তমানে এটি Markdown প্রজেক্ট
অনুবাদের ক্ষেত্রে প্রযোজ্য। Notebook ও ছবির আচরণ অপরিবর্তিত। `update=True`
দিলে এখনও সম্পূর্ণ নতুন করে তৈরি করার অনুরোধ জানানো হয়।

এক বা একাধিক ফাইল অনুবাদ করা না গেলে, `run_translation` প্রজেক্ট কর্মপ্রবাহ শেষ হওয়ার পরে
`PartialTranslationError` উত্থাপন করে,
যাতে অনুপস্থিত আউটপুটসহ রান-কে সফল বলে না জানানো হয়। এর `translated`, `failed`,
এবং `errors` ফিল্ডগুলো আংশিক ফলাফল বর্ণনা করে। ব্যর্থ ফাইলগুলোর জন্য ইন্টিগ্রেশনগুলোর উচিত
আগে গৃহীত অনুবাদ-অবস্থা ধরে রাখা।

## অনূদিত আউটপুট পর্যালোচনা করুন

`run_review` LLM বা Vision পরিচয়-তথ্য ছাড়াই নির্ধারিত অনুবাদ যাচাই চালায়।

!!! নোট “বিটা”
    `run_review` একটি বিটা নির্ধারিত পর্যালোচনা API। এটি মডেল প্রদানকারীকে কল করে না বা ফাইল লেখে না, তবে যাচাই ও সমস্যার স্কিমা পরিবর্তিত হতে পারে।

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

শুধু README অনুবাদের পরে, পর্যালোচনার জন্য একই পরিসর ব্যবহার করুন:

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` শুধু পর্যালোচনা করে `README.md` কনফিগার করা প্রতিটি সোর্স রুটের অধীনে,
কাস্টম `groups` ও আউটপুট ডিরেক্টরিসহ। অন্যান্য নথি এবং নেস্টেড
README বাদ পড়ে। সোর্স README না থাকলে `ValueError`উত্থাপিত হয়; ব্যর্থ
অনুবাদ যাচাইয়ের ক্ষেত্রে উত্থাপিত হয় `RuntimeError`.

বেস রেফারেন্সের তুলনায় পরিবর্তিত ফাইলগুলোই শুধু পর্যালোচনা করুন এবং GitHub-ধাঁচের আউটপুট দেখান:

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    changed_from="origin/main",
    output_format="github",
)
```

## কপি-পেস্টযোগ্য API উদাহরণ

ফাইলে না লিখে Markdown কনটেন্ট অনুবাদ করুন:

```python
import asyncio

from co_op_translator.api import translate_markdown_content


async def main() -> None:
    translated = await translate_markdown_content(
        "# Hello\n\nWelcome to the course.",
        "ko",
    )
    print(translated)


asyncio.run(main())
```

Markdown অনুবাদের আগে ব্যাকটিক-ঘেরা, ইনডেন্ট করা ও ইনলাইন কোড, HTTP(S) URL,
GitHub ফ্র্যাগমেন্টের গন্তব্য, Markdown লিংক ও ছবির গন্তব্য এবং
`href`/`src` HTML অ্যাট্রিবিউট সুরক্ষিত রাখে, তারপর টেক্সট মডেলে পাঠায়। দৃশ্যমান লিংকের
লেবেল, HTML টেক্সট এবং আশপাশের গদ্য অনুবাদযোগ্য থাকে। এনভায়রনমেন্ট
ভেরিয়েবলের নাম, শেল কমান্ড, ফাইল পাথ এবং প্রোগ্রামিং শনাক্তকারী কোড
স্প্যানে রাখুন, অথবা স্পষ্ট সংরক্ষণ-নির্দেশনা দিন `context` অথবা
`context_file`.

Markdown লিংক অনুবাদ ও পুনর্লিখন করুন:

```python
import asyncio

from co_op_translator.api import rewrite_markdown_paths, translate_markdown_content


async def main() -> None:
    translated = await translate_markdown_content(
        "[Setup](../setup.md)\n\n![Hero](images/hero.png)",
        "ko",
        {"source_path": "docs/guide.md"},
    )
    rewritten = rewrite_markdown_paths(
        translated,
        source_path="docs/guide.md",
        target_path="translations/ko/docs/guide.md",
        policy={
            "language_code": "ko",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["markdown", "images"],
        },
    )
    print(rewritten)


asyncio.run(main())
```

Python থেকে একটি রিপোজিটরি অনুবাদ করুন:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

একাধিক রুট অনুবাদ করুন:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=[
        "./docs",
        "./labs",
    ],
)
```

শব্দকোষের পরিভাষা সংরক্ষণ করুন:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    markdown=True,
    glossaries=[
        "Co-op Translator",
        "Azure AI Foundry",
        "GitHub Actions",
    ],
)
```

## পাবলিক এন্ট্রি পয়েন্ট

```python
from co_op_translator.api import (
    ImageTranslationOptions,
    MarkdownTranslationOptions,
    NotebookTranslationOptions,
    TranslationBaseline,
    TranslationStateProvider,
    TranslationUpdate,
    finish_markdown_agent_translation,
    finish_notebook_agent_translation,
    run_review,
    run_translation,
    rewrite_markdown_paths,
    rewrite_notebook_paths,
    start_markdown_agent_translation,
    start_notebook_agent_translation,
    translate_image_content,
    translate_markdown_content,
    translate_notebook_content,
    translate_project,
)
```

::: co_op_translator.api.translate_markdown_content

::: co_op_translator.api.translate_notebook_content

::: co_op_translator.api.translate_image_content

::: co_op_translator.api.start_markdown_agent_translation

::: co_op_translator.api.finish_markdown_agent_translation

::: co_op_translator.api.start_notebook_agent_translation

::: co_op_translator.api.finish_notebook_agent_translation

::: co_op_translator.api.rewrite_markdown_paths

::: co_op_translator.api.rewrite_notebook_paths

::: co_op_translator.api.MarkdownTranslationOptions

::: co_op_translator.api.NotebookTranslationOptions

::: co_op_translator.api.ImageTranslationOptions

::: co_op_translator.api.TranslationBaseline

::: co_op_translator.api.TranslationStateProvider

::: co_op_translator.api.TranslationUpdate

::: co_op_translator.api.run_translation

::: co_op_translator.api.translate_project

::: co_op_translator.api.run_review

## কনটেন্ট অনুবাদ API

কনটেন্ট অনুবাদ API-গুলো এমন ইন্টিগ্রেশনের জন্য, যেগুলোর কাছে আগে থেকেই মেমরিতে কনটেন্ট আছে—যেমন এডিটর এক্সটেনশন, MCP টুল, notebook প্রসেসর বা কাস্টম পাইপলাইন।

| ফাংশন | ইনপুট | আউটপুট | ফাইলের ইনপুট/ও আউটপুট | নোট |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | না | অ্যাসিঙ্ক্রোনাস। শুধু Markdown কনটেন্ট অনুবাদ করে। এটি লিংক পুনর্লিখন করে না, মেটাডেটা লেখে না বা ডিসক্লেইমার যোগ করে না। |
| `translate_notebook_content` | Notebook JSON `str` অথবা `dict` | Notebook JSON `str` | না | অ্যাসিঙ্ক্রোনাস। Markdown সেলগুলো অনুবাদ করে এবং Markdown নয় এমন সেলগুলো অপরিবর্তিত রাখে। এটি লিংক পুনর্লিখন করে না, মেটাডেটা লেখে না বা ডিসক্লেইমার যোগ করে না। |
| `translate_image_content` | ছবির পাথ | `PIL.Image.Image` | শুধু সোর্স ছবিটি পড়ে | সিঙ্ক্রোনাস। ছবির লেখা বের করে অনুবাদ করে, তারপর রেন্ডার করা ছবি ফেরত দেয়। অনূদিত ছবির মেটাডেটা সংরক্ষণ করে না। |

`translate_markdown_content` এবং `translate_notebook_content` ঐচ্ছিক `source_path` তাদের অপশনের মাধ্যমে। পাথটি অনুবাদকের কাছে প্রসঙ্গ হিসেবে পাঠানো হয়; অনুবাদের পর প্রকল্প-নির্দিষ্ট পাথ পুনর্লিখনের দায়িত্ব কলারদের।

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

একই অপশনগুলো ডিকশনারি হিসেবেও পাঠানো যায়:

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## এজেন্ট-সহায়তাপ্রাপ্ত অনুবাদ API

এজেন্ট-সহায়তাপ্রাপ্ত API-গুলো Co-op Translator থেকে কনফিগার করা LLM প্রদানকারীকে কল করে না। এগুলো হোস্ট এজেন্টের অনুবাদের জন্য Markdown বা নোটবুকের অংশ প্রস্তুত করে, তারপর অনূদিত অংশগুলো থেকে চূড়ান্ত বিষয়বস্তু পুনর্গঠন করে।

| ফাংশন | উদ্দেশ্য |
| --- | --- |
| `start_markdown_agent_translation` | অংশ, প্রম্পট এবং পুনর্গঠন অবস্থা-সহ স্বয়ংসম্পূর্ণ Markdown কাজ ফেরত দেয়। |
| `finish_markdown_agent_translation` | কাজ এবং হোস্ট-এজেন্টের অনূদিত অংশ থেকে Markdown পুনর্গঠন করে। |
| `start_notebook_agent_translation` | হোস্ট-এজেন্টের অনুবাদের জন্য Markdown-সেলের অংশ-সহ নোটবুকের কাজ ফেরত দেয়। |
| `finish_notebook_agent_translation` | কোড সেল, আউটপুট এবং মেটাডেটা অক্ষুণ্ণ রেখে নোটবুকের JSON পুনর্গঠন করে। |

এই কর্মপ্রবাহটি মূলত MCP হোস্টের জন্য। Co-op Translator-কে প্রদানকারীর কল পরিচালনা করতে দিয়ে যদি প্রোডাকশন রিপোজিটরি অনুবাদ করতে চান, ব্যবহার করুন `translate_markdown_content`, `translate_notebook_content`, অথবা `run_translation`.

## পাথ পুনর্লিখন API

পাথ পুনর্লিখন API কোনো অনুবাদ করে না। কলাররা সোর্স পাথ, অনূদিত লক্ষ্য পাথ এবং প্রকল্পের বিন্যাস জানার পর এগুলো লিংক ও frontmatter-এর পাথ হালনাগাদ করে।

| ফাংশন | পরিধি | নোট |
| --- | --- | --- |
| `rewrite_markdown_paths` | Markdown-এর মূল অংশ এবং frontmatter | অনূদিত লক্ষ্যের জন্য Markdown লিংক এবং সমর্থিত frontmatter পাথের ক্ষেত্রগুলো পুনর্লিখন করে। |
| `rewrite_notebook_paths` | নোটবুক JSON-এর Markdown সেল | প্রতিটি Markdown সেলে Markdown পাথ পুনর্লিখন প্রয়োগ করে এবং Markdown নয় এমন সেল অপরিবর্তিত রাখে। |

আর্গুমেন্টটি `policy` নিম্নলিখিত ক্ষেত্রগুলো-সহ একটি ডিকশনারি হতে পারে:

| ক্ষেত্র | আবশ্যক | উদ্দেশ্য |
| --- | --- | --- |
| `language_code` | হ্যাঁ | লক্ষ্য ভাষার কোড, যেমন `"ko"` অথবা `"pt-BR"`. |
| `root_dir` | না | সোর্স প্রকল্পের রুট। ডিফল্ট হলো `"."`. |
| `translations_dir` | না | টেক্সট অনুবাদের আউটপুট ডিরেক্টরি। ডিফল্ট হলো `translations` এর অধীনে `root_dir`. |
| `translated_images_dir` | না | অনূদিত ছবির আউটপুট ডিরেক্টরি। ডিফল্ট হলো `translated_images` এর অধীনে `root_dir`. |
| `translation_types` | না | সক্রিয় অনুবাদের ধরন। ডিফল্ট হলো Markdown, নোটবুক এবং ছবি। |
| `lang_subdir` | না | প্রতিটি ভাষার ফোল্ডারের অধীনে ঐচ্ছিক সাবডিরেক্টরি। |

## প্রকল্প অনুবাদের প্যারামিটার

| প্যারামিটার | ধরন | ডিফল্ট | উদ্দেশ্য |
| --- | --- | --- | --- |
| `language_codes` | `str` | আবশ্যক | স্পেস দিয়ে আলাদা করা লক্ষ্য ভাষার কোড, যেমন `"ko ja fr"`, অথবা `"all"`. অ্যালিয়াস কোডগুলোকে ক্যানোনিক্যাল BCP 47 মানে স্বাভাবিকীকরণ করা হয়। |
| `root_dir` | `str` | `"."` | একটি অনুবাদ লক্ষ্যের জন্য প্রকল্পের রুট। `root_dirs` অথবা `groups` দেওয়া থাকলে এটি উপেক্ষা করা হয়। |
| `source` | `str \| Path \| None` | `None` | একটি অনুবাদ লক্ষ্যের জন্য `root_dir` এর অ্যালিয়াস। |
| `update` | `bool` | `False` | নির্বাচিত ভাষাগুলোর বিদ্যমান অনুবাদ মুছে পুনরায় তৈরি করে। |
| `images` | `bool` | `False` | এর মাধ্যমে ছবির অনুবাদ অন্তর্ভুক্ত করে [কনফিগার করা প্রদানকারী](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | Markdown অনুবাদ অন্তর্ভুক্ত করে। |
| `notebook` | `bool` | `False` | Jupyter নোটবুক অনুবাদ অন্তর্ভুক্ত করে। |
| `debug` | `bool` | `False` | ডিবাগ লগিং চালু করে। |
| `save_logs` | `bool` | `False` | রুট `logs/` ডিরেক্টরির অধীনে DEBUG-স্তরের লগ ফাইল সংরক্ষণ করে। |
| `yes` | `bool` | `True` | প্রোগ্রাম্যাটিক এবং CI ব্যবহারের জন্য প্রম্পটগুলোতে স্বয়ংক্রিয়ভাবে সম্মতি দেয়। |
| `add_disclaimer` | `bool` | `False` | অনূদিত Markdown এবং নোটবুকে মেশিন অনুবাদের দাবিত্যাগ যোগ করে। |
| `translations_dir` | `str \| None` | `None` | কাস্টম টেক্সট অনুবাদ আউটপুট ডিরেক্টরি। আপেক্ষিক পাথগুলো প্রতিটি রুটের সাপেক্ষে নির্ধারিত হয়। |
| `output` | `str \| Path \| None` | `None` | এর অ্যালিয়াস `translations_dir`. |
| `image_dir` | `str \| None` | `None` | কাস্টম অনূদিত ছবির আউটপুট ডিরেক্টরি। আপেক্ষিক পাথগুলো প্রতিটি রুটের সাপেক্ষে নির্ধারিত হয়। |
| `root_dirs` | `Iterable[str] \| None` | `None` | একই আউটপুট সেটিংস ব্যবহার করা একাধিক রুট। |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | সুস্পষ্ট `(root_dir, translations_dir)` জোড়া। এর অগ্রাধিকার `root_dirs`. |
| `repo_url` | `str \| None` | `None` | README ভাষার টেবিলের নির্দেশনা রেন্ডার করার সময় ব্যবহৃত রিপোজিটরি URL। |
| `glossaries` | `Iterable[str] \| None` | `None` | অনুবাদের সময় সংরক্ষণযোগ্য শব্দকোষের পরিভাষা। পুনরাবৃত্তি ও ফাঁকা পরিভাষাগুলো স্বাভাবিকীকরণ করা হয়। |
| `dry_run` | `bool` | `False` | ফাইলে কোনো কিছু না লিখে অনুবাদের পরিমাণ অনুমান করুন এবং স্থানান্তরের আচরণের প্রিভিউ দেখুন। |
| `concurrency` | `int` | `1` | প্রতিটি ধাপে একসঙ্গে চলা সর্বোচ্চ টেক্সট ফাইল/ভাষার অনুবাদ। অবশ্যই ধনাত্মক পূর্ণসংখ্যা হতে হবে; ছবির সমসাময়িকতা পরিবর্তন করে না। |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | ঐচ্ছিক Azure ডিপ্লয়মেন্টের নাম এবং Markdown অংশ পুনরুদ্ধারের জন্য পুরো রানজুড়ে প্রযোজ্য বাজেট। |
| `include` | `Iterable[str] \| None` | `None` | প্রদত্ত যেকোনো glob-এর সঙ্গে মেলে এমন সোর্স পাথ অন্তর্ভুক্ত করে। |
| `exclude` | `Iterable[str] \| None` | `None` | প্রদত্ত যেকোনো glob-এর সঙ্গে মেলে এমন সোর্স পাথ বাদ দেয়। সমাধান করা আউটপুট ট্রি সোর্সের অধীনে থাকলে সবসময় বাদ দেওয়া হয়। |
| `context` | `str \| None` | `None` | বাধ্যতামূলক সিনট্যাক্সের নিয়মের পরে প্রয়োগ করা পরিভাষা ও শৈলীসংক্রান্ত নির্দেশনা। |
| `context_file` | `str \| Path \| None` | `None` | অনুবাদের প্রসঙ্গ-সহ UTF-8 ফাইল। যখন `context` এটিও সেট করা থাকে, তখন ফাইলের বিষয়বস্তু এর পরে যুক্ত করা হয়। |
| `progress_callback` | `Callable \| None` | `None` | পায় `co-op.translation.event.v1` অবজেক্ট। |
| `json_events_path` | `str \| Path \| None` | `None` | NDJSON হিসেবে অগ্রগতির ইভেন্ট লেখে। ড্রাই রান চলাকালে নিষ্ক্রিয় থাকে। |
| `plan_json_path` | `str \| Path \| None` | `None` | একটি `co-op.translation.plan.v1` পরিকল্পনা লেখে, ড্রাই রান চলাকালেও। |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | ক্রমবর্ধমান Markdown হালনাগাদের জন্য ঐচ্ছিক স্বীকৃত-বেসলাইন এবং প্রার্থী সংরক্ষণ অ্যাডাপ্টার। এটি বাদ দিলে বিদ্যমান সম্পূর্ণ-ফাইলের আচরণ বজায় থাকে। |

## পর্যালোচনার প্যারামিটার

`run_review` ইচ্ছাকৃতভাবে `run_translation` স্বাক্ষরের অনুরূপ রাখা হয়েছে, যাতে স্বয়ংক্রিয় প্রক্রিয়াগুলো ন্যূনতম শর্তভেদে অনুবাদ এবং পর্যালোচনা কর্মপ্রবাহের মধ্যে পরিবর্তন করতে পারে।

| প্যারামিটার | ধরন | ডিফল্ট | উদ্দেশ্য |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | পর্যালোচনার জন্য লক্ষ্য ভাষার ফোল্ডার। স্পেস দিয়ে আলাদা করা স্ট্রিং এবং iterable গ্রহণ করা হয়। `"all"` প্রতিটি আবিষ্কৃত অনুবাদের ভাষা পর্যালোচনা করে। |
| `root_dir` | `str` | `"."` | একটি পর্যালোচনা লক্ষ্যের জন্য প্রকল্পের রুট। `root_dirs` অথবা `groups` দেওয়া থাকলে এটি উপেক্ষা করা হয়। |
| `markdown` | `bool` | `False` | Markdown এবং MDX সোর্স ফাইল অন্তর্ভুক্ত করে। |
| `notebook` | `bool` | `False` | Jupyter নোটবুকের সোর্স ফাইল অন্তর্ভুক্ত করে। |
| `images` | `bool` | `False` | অনুবাদ অপশনের সঙ্গে সামঞ্জস্য রাখার জন্য সংরক্ষিত। Markdown থেকে ছবির লিংক রেফারেন্স যাচাই করা হয়। |
| `translations_dir` | `str \| None` | `None` | কাস্টম টেক্সট অনুবাদ আউটপুট ডিরেক্টরি। আপেক্ষিক পাথগুলো প্রতিটি রুটের সাপেক্ষে নির্ধারিত হয়। |
| `include` | `Iterable[str] \| None` | `None` | প্রদত্ত যেকোনো glob-এর সঙ্গে মেলে এমন সোর্স পাথ অন্তর্ভুক্ত করে। |
| `exclude` | `Iterable[str] \| None` | `None` | প্রদত্ত যেকোনো glob-এর সঙ্গে মেলে এমন সোর্স পাথ বাদ দেয়। নেস্টেড আউটপুট ট্রি স্বয়ংক্রিয়ভাবে বাদ দেওয়া হয়। |
| `root_dirs` | `Iterable[str] \| None` | `None` | একই আউটপুট সেটিংস ব্যবহার করা একাধিক রুট। |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | সুস্পষ্ট `(root_dir, translations_dir)` জোড়া। এর অগ্রাধিকার `root_dirs`. |
| `changed_from` | `str \| None` | `None` | পরিবর্তিত সোর্স ফাইলে পর্যালোচনা সীমাবদ্ধ করতে ব্যবহৃত Git ref। |
| `readme_only` | `bool` | `False` | শুধু `README.md` প্রতিটি সোর্স রুটের অধীনে পর্যালোচনা করে। সোর্স README না থাকলে `ValueError`. |
| `output_format` | `str` | `"text"` | পর্যালোচনার আউটপুট ফরম্যাট। সমর্থিত মান হলো `"text"`, `"github"`, এবং `"json"`. |
| `fail_on_warnings` | `bool` | `False` | ত্রুটির পাশাপাশি সতর্কবার্তাকেও ব্যর্থতা হিসেবে গণ্য করে। |
| `debug` | `bool` | `False` | ডিবাগ লগিং চালু করে। |
| `save_logs` | `bool` | `False` | রুট `logs/` ডিরেক্টির অধীনে DEBUG-স্তরের লগ ফাইল সংরক্ষণ করে। |

যদি `markdown`, `notebook`, অথবা `images` এর কোনোটিই সেট করা না থাকে, তাহলে প্রযোজ্য ক্ষেত্রে API Markdown, নোটবুক এবং ছবির লিংক রেফারেন্স পর্যালোচনা করে। পর্যালোচনায় LLM প্রদানকারীকে কল করা হয় না এবং API কী প্রয়োজন হয় না।

JSON পর্যালোচনার আউটপুটে `co-op.translation.verification.v1`ব্যবহার করা হয়। এতে জানানো হয়
সমাধান করা সোর্স ফাইল ও ভাষা, অবস্থা ও সমস্যার সংখ্যা, এবং
সোর্সের সাম্প্রতিকতা, Markdown কাঠামো, আপাত সম্পূর্ণতা, সুরক্ষিত
লিটারাল এবং লিংকের জন্য বুলিয়ান মান; এরপর থাকে কাঠামোবদ্ধ সমস্যার রেকর্ড। অনুপস্থিত ব্লক,
পুনরাবৃত্ত ব্লক এবং সন্দেহজনকভাবে অনূদিত না হওয়া গদ্য শনাক্ত করতে নির্ধারিত
হিউরিস্টিক ব্যবহার করা হয়। এই যাচাইগুলো সম্ভাব্য ক্ষতি বা বাদ পড়া বিষয় চিহ্নিত করে;
ভাষাগত শুদ্ধতা বা শৈলীর মান পরিমাপ করে না।

## কনফিগারেশনের আবশ্যকতা

প্রদানকারী-নির্ভর অনুবাদ API-গুলো অনুবাদের আগে প্রদানকারী কনফিগারেশন আবশ্যক করে:

- Markdown এবং নোটবুক অনুবাদের জন্য একটি LLM প্রদানকারী প্রয়োজন। Azure OpenAI, OpenAI, অথবা Anthropic কনফিগার করুন।
- ছবি অনুবাদে [কনফিগার করা ছবি প্রদানকারী](configuration.md#azure-ai-vision).
- `run_translation` প্রকল্প অনুবাদ শুরু হওয়ার আগে হালকা সংযোগ যাচাই চালায়।
- এজেন্ট-সহায়তাপ্রাপ্ত `start_*_agent_translation` এবং `finish_*_agent_translation` API-গুলো Co-op Translator-এর LLM প্রদানকারীকে কল করে না। হোস্ট অ্যাপ্লিকেশন বা MCP এজেন্ট প্রস্তুত করা অংশগুলো অনুবাদ করে।
- `rewrite_markdown_paths`, `rewrite_notebook_paths`, এবং `run_review` নির্ধারিত এবং এগুলোর জন্য প্রদানকারীর পরিচয়পত্র প্রয়োজন হয় না।

প্রয়োজনীয় Azure OpenAI ভেরিয়েবল:

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

প্রয়োজনীয় OpenAI ভেরিয়েবল:

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

প্রয়োজনীয় Anthropic ভেরিয়েবল:

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` এবং `ANTHROPIC_MAX_TOKENS` ঐচ্ছিক। Co-op Translator 0.22.0 থেকে শুরু করে সব প্রদানকারীর জন্য Microsoft Agent Framework-ই ডিফল্ট মডেল ক্লায়েন্ট। Semantic Kernel সাময়িকভাবে এখনও নির্বাচন করা যায় `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`, তবে তা করলে অবমূল্যায়ন-সংক্রান্ত সতর্কবার্তা দেখানো হয়; দেখুন [কনফিগারেশন](configuration.md#model-client-backend) ধাপে ধাপে অপসারণের পরিকল্পনার জন্য।

ছবির ডিফল্ট হলো [Azure OpenAI-তে GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai). এর পরিবর্তে আলাদা OCR ব্যবহার করতে, Document Intelligence Read নিম্নরূপ কনফিগার করুন।

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` নির্ধারিতভাবে কাজ করে এবং এর জন্য LLM বা Azure AI Vision কনফিগারেশনের প্রয়োজন হয় না।

## আচরণসংক্রান্ত নোট

- কন্টেন্ট অনুবাদ API-গুলো অনুবাদকে প্রজেক্ট পাথ পুনর্লিখন থেকে আলাদা রাখে। কল করুন `rewrite_markdown_paths` অথবা `rewrite_notebook_paths` অনূদিত কন্টেন্টের প্রজেক্ট-সাপেক্ষ লিংকগুলো নির্দিষ্ট গন্তব্যের জন্য সমন্বয় করার প্রয়োজন হলে স্পষ্টভাবে।
- প্রজেক্ট অর্কেস্ট্রেশন API-গুলো কন্টেন্ট অনুবাদের সঙ্গে প্রজেক্ট-সংক্রান্ত আচরণ যুক্ত করে; এর মধ্যে রয়েছে ফাইল খোঁজা, লেখা, পাথ পুনর্লিখন, মেটাডেটা, পরিষ্কার করা এবং ঐচ্ছিক ডিসক্লেইমার।
- `run_translation` CLI-তে ব্যবহৃত একই Rich-ভিত্তিক রিপোর্টারের মাধ্যমে অগ্রগতি ও আনুমানিক হিসাবের সারাংশ দেখায়। ইন্টারঅ্যাকটিভ নয় এমন আউটপুট সাধারণ টেক্সট হিসেবে দেখানো হয়।
- `dry_run=True` ভার্চুয়াল README আপডেট ব্যবহার করে আনুমানিক হিসাব করে, কিন্তু README বা অনুবাদ ফাইল লেখে না।
- `groups` ক্রম অনুসারে প্রক্রিয়া করা হয়। কাজ শুরু হওয়ার আগে একটি সামগ্রিক আনুমানিক হিসাব দেখানো হয়।
- ছবি অনুবাদ নির্বাচন করা হলে, অনুবাদ শুরু হওয়ার আগে Vision কনফিগারেশন অনুপস্থিত থাকলে ত্রুটি দেখায়।
- বিদ্যমান alias-ভিত্তিক ভাষার ফোল্ডার শনাক্ত করা হয় এবং রান চলাকালীন সেগুলোকে প্রামাণ্য ভাষার ফোল্ডার নামে স্থানান্তর করা যায়।
- `run_review` অনূদিত ফাইল অনুপস্থিত থাকলে, অনুবাদ মেটাডেটা অনুপস্থিত বা পুরোনো হলে, Markdown frontmatter ত্রুটিপূর্ণ হলে/কোড ফেন্স ত্রুটিপূর্ণ হলে এবং অনূদিত নোটবুকের JSON অবৈধ হলে ব্যর্থ হয়।
- `run_review` স্থানীয় Markdown ও ছবির লিংকের লক্ষ্যবস্তু অনুপস্থিত থাকলে, ডিফল্টভাবে সতর্কবার্তা দেখায়।

## অভ্যন্তরীণ কল-পথ

API-টি CLI-তে ব্যবহৃত একই মূল বাস্তবায়নের কাছে কাজ অর্পণ করে:

অনুবাদ:

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`অথবা `translate_image_content` মেমরিতে অনুবাদের জন্য।
2. `co_op_translator.api.translation.rewrite_markdown_paths` অথবা `rewrite_notebook_paths` স্পষ্টভাবে পাথ-পরবর্তী প্রক্রিয়াকরণের জন্য।
3. `co_op_translator.api.translation.run_translation` সম্পূর্ণ প্রজেক্ট অর্কেস্ট্রেশনের জন্য।
4. `co_op_translator.config.Config`, `LLMConfig`এবং `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. Markdown, নোটবুক ও ছবির জন্য নির্দিষ্ট প্রজেক্ট অনুবাদ মিক্সিন।
8. এর অধীনে Markdown, নোটবুক, টেক্সট ও ছবি অনুবাদক `co_op_translator.core`.

পর্যালোচনা:

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. এর অধীনে নির্ধারিত যাচাইগুলো `co_op_translator.review.checks`

নিচের ক্লাসগুলো রক্ষণাবেক্ষণকারীদের কাজে লাগে, তবে প্যাকেজ-স্তরের স্থিতিশীল API হিসেবে রপ্তানি করা হয় না।

| ক্লাস | মডিউল | দায়িত্ব |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | প্রজেক্ট-স্তরের অনুবাদ, ডিরেক্টরি ব্যবস্থাপনা, প্রতিটি ভাষার মেটাডেটা স্বাভাবিকীকরণ এবং Markdown, নোটবুক ও ছবি অনুবাদকদের কাছে কাজ অর্পণের সমন্বয় করে। |
| `TranslationManager` | `co_op_translator.core.project.translation` | Markdown, নোটবুক ও ছবির অ্যাসিঙ্ক্রোনাস ফাইল প্রক্রিয়াকরণ, পুরোনো অনুবাদ শনাক্তকরণ এবং অনুবাদ মেটাডেটা আপডেটের কাজ করে। |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | Markdown ফাইল পড়া, কন্টেন্ট অনুবাদ, পাথ পুনর্লিখন, মেটাডেটা, ডিসক্লেইমার এবং ফাইল লেখার সমন্বয় করে। |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | নোটবুক ফাইল পড়া, Markdown সেল অনুবাদ, পাথ পুনর্লিখন, মেটাডেটা, ডিসক্লেইমার এবং ফাইল লেখার সমন্বয় করে। |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | উৎস ছবি খোঁজা, ছবি অনুবাদ, আউটপুট পাথ, মেটাডেটা এবং ফাইল লেখার সমন্বয় করে। |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | অনূদিত Markdown জোড়া খুঁজে বের করে, অনুবাদের গুণমান মূল্যায়ন করে এবং কম-আস্থার মেরামত কর্মপ্রবাহের জন্য আস্থার মেটাডেটা পড়ে। |
| `ReviewRunner` | `co_op_translator.review.runner` | উৎস ফাইল, লক্ষ্য ভাষা এবং কনফিগার করা অনুবাদ রুটজুড়ে নির্ধারিত পর্যালোচনা যাচাইয়ের সমন্বয় করে। |
| `ReviewTarget` | `co_op_translator.review.targets` | একটি উৎস রুট এবং সেই রুটের জন্য পর্যালোচনা করা অনুবাদ আউটপুট ডিরেক্টরির বর্ণনা দেয়। |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | পুরোনো alias ভাষার ফোল্ডার শনাক্ত করে এবং প্রামাণ্য BCP 47 ফোল্ডারে স্থানান্তরের পরিকল্পনা প্রস্তুত করে। |
| `Config` | `co_op_translator.config.base_config` | লোড করে `.env` ফাইল এবং যাচাই করে যে প্রয়োজনীয় LLM ও ঐচ্ছিক Vision প্রদানকারীগুলো কনফিগার করা আছে কি না। |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | স্বয়ংক্রিয়ভাবে Azure OpenAI, OpenAI বা Anthropic শনাক্ত করে, প্রয়োজনীয় পরিবেশ ভেরিয়েবল যাচাই করে এবং প্রদানকারীর সংযোগ পরীক্ষা চালায়। |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | নির্বাচিত ছবি প্রদানকারী শনাক্ত করে এবং ছবি অনুবাদের জন্য সংযোগ পরীক্ষা চালায়। |