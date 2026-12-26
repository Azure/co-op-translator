# MCP সার্ভার

Co-op Translator এজেন্ট, এডিটর এবং MCP-সামঞ্জস্যপূর্ণ ক্লায়েন্টের জন্য একটি Model Context Protocol সার্ভার অন্তর্ভুক্ত করে।

ডিফল্ট স্থানীয় সেটআপে, ব্যবহারকারীদের আলাদা সার্ভার হাতে চালু রাখতে হয় না। তারা তাদের MCP ক্লায়েন্ট কনফিগার করেন, এবং ক্লায়েন্টটি চালু করে `co-op-translator-mcp` স্বয়ংক্রিয়ভাবে `stdio` যখন Co-op Translator-এর টুলগুলো দরকার হয়।

CLI, Python API এবং MCP-এর মধ্যে কোনটি বেছে নেবেন তা ঠিক করতে চাইলে, শুরু করুন [আপনার কর্মপ্রবাহ বেছে নিন](workflows.md).

যখন কোনো এজেন্ট বা এডিটরের Co-op Translator-কে সরাসরি কল করা দরকার, তখন MCP ব্যবহার করুন:

| ব্যবহারকারীর লক্ষ্য | MCP টুল |
| --- | --- |
| একটি Markdown নথি, নোটবুক বা ছবি অনুবাদ করা | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| হোস্ট এজেন্ট মডেল ব্যবহার করে Markdown বা নোটবুকের বিষয়বস্তু অনুবাদ করা | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| আউটপুটের পাথ বেছে নেওয়ার পর অনূদিত Markdown বা নোটবুকের লিংক পুনর্লিখন করা | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| CLI-এর মতো সম্পূর্ণ একটি রিপোজিটরি অনুবাদ করা | `run_translation`, `translate_project` |
| LLM ক্রেডেনশিয়াল ছাড়া অনূদিত আউটপুট পর্যালোচনা করা | `run_review` |
| সক্ষমতা এবং পরিবেশের অবস্থা পরীক্ষা করা | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

MCP সার্ভারটি একই পাবলিক Python API ব্যবহার করে, যা নথিভুক্ত করা হয়েছে [Python API](api.md). প্রোভাইডার-নির্ভর টুলগুলো CLI এবং Python API-এর মতোই কনফিগার করা প্রোভাইডার ব্যবহার করে। এজেন্ট-সহায়তাপ্রাপ্ত টুলগুলো MCP হোস্ট এজেন্টের অনুবাদের জন্য অংশ প্রস্তুত করে, তারপর Co-op Translator ব্যবহার করে চূড়ান্ত Markdown বা নোটবুক পুনর্গঠন করে।

## ধাপ ১: Co-op Translator ইনস্টল ও কনফিগার করুন

আপনার MCP ক্লায়েন্ট যে Python পরিবেশ ব্যবহার করবে, সেখানে Co-op Translator ইনস্টল করুন:

```bash
pip install co-op-translator
```

এই রিপোজিটরি থেকে স্থানীয়ভাবে ডেভেলপমেন্টের জন্য প্যাকেজটি editable mode-এ ইনস্টল করুন:

```bash
pip install -e .
```

আপনার MCP ক্লায়েন্ট যে অনুবাদ মোড ব্যবহার করবে, সেটি বেছে নিন:

| মোড | যে কাজে ব্যবহার করবেন | ক্রেডেনশিয়াল |
| --- | --- | --- |
| প্রোভাইডার-নির্ভর | Co-op Translator কল করে `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`অথবা `run_translation`. | অনুবাদের জন্য Azure OpenAI, OpenAI অথবা Anthropic প্রয়োজন। ছবি অনুবাদের জন্য একটি ইমেজ প্রোভাইডারও প্রয়োজন। |
| এজেন্ট-সহায়তাপ্রাপ্ত | MCP হোস্ট এজেন্ট ফেরত দেওয়া অংশগুলো অনুবাদ করে `start_markdown_agent_translation` অথবা `start_notebook_agent_translation`. | Markdown বা নোটবুকের অংশ অনুবাদের জন্য Co-op Translator-এর LLM প্রোভাইডার ক্রেডেনশিয়াল লাগে না। এজেন্ট-সহায়তাপ্রাপ্ত মোডে এখনো ছবি অনুবাদ অন্তর্ভুক্ত নয়। |

আপনি যদি Codex বা Claude Code-এর মতো এজেন্টের মধ্যে Markdown বা নোটবুক অনুবাদ দিয়ে শুরু করেন, তাহলে এজেন্ট-সহায়তাপ্রাপ্ত মোড দিয়ে শুরু করুন। Co-op Translator-কে আপনার কনফিগার করা প্রোভাইডারগুলো ব্যবহার করতে দিতে চাইলে, ছবি অনুবাদ করলে, অথবা CLI-এর মতো রিপোজিটরি-স্তরের অনুবাদ চালালে প্রোভাইডার-নির্ভর মোড ব্যবহার করুন।

প্রোভাইডার-নির্ভর কর্মপ্রবাহের জন্য একটি প্রোভাইডার কনফিগার করুন:

```bash
# Azure OpenAI
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"

# Or OpenAI
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"

# Or Anthropic
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

ছবির জন্য ডিফল্ট হলো [Azure OpenAI-তে GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai). এর বদলে আলাদা OCR ব্যবহার করতে চাইলে, Document Intelligence Read এভাবে কনফিগার করুন।

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! নোট
    এজেন্ট-সহায়তাপ্রাপ্ত মোডে বর্তমানে Markdown এবং নোটবুকের Markdown সেল অন্তর্ভুক্ত। ছবি অনুবাদে এখনো নির্বাচিত ইমেজ প্রোভাইডারসহ প্রোভাইডার-নির্ভর ইমেজ পাইপলাইন ব্যবহৃত হয়।

## ধাপ ২: আপনার MCP ক্লায়েন্ট কনফিগার করুন

সাধারণ স্থানীয় `stdio` সেটআপে, আপনার MCP ক্লায়েন্ট কনফিগারেশনে Co-op Translator যোগ করুন। ক্লায়েন্টটি প্রক্রিয়াটি স্বয়ংক্রিয়ভাবে চালু ও বন্ধ করবে।

ইনস্টল করা প্যাকেজের কনফিগারেশন:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "co-op-translator-mcp",
      "args": []
    }
  }
}
```

Windows-এ সোর্স চেকআউটের কনফিগারেশন:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "C:\\Users\\you\\dev\\co-op-translator\\.venv\\Scripts\\python.exe",
      "args": ["-m", "co_op_translator.mcp.server"],
      "cwd": "C:\\Users\\you\\dev\\co-op-translator"
    }
  }
}
```

macOS বা Linux-এ সোর্স চেকআউটের কনফিগারেশন:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "/Users/you/dev/co-op-translator/.venv/bin/python",
      "args": ["-m", "co_op_translator.mcp.server"],
      "cwd": "/Users/you/dev/co-op-translator"
    }
  }
}
```

MCP ক্লায়েন্ট কনফিগারেশন পরিবর্তনের পর, নতুন সার্ভারটি শনাক্ত করার জন্য ক্লায়েন্টটি পুনরায় চালু করুন বা রিলোড করুন।

## ধাপ ৩: ক্লায়েন্টে সার্ভারটি যাচাই করুন

MCP ক্লায়েন্টকে উপলভ্য টুলের তালিকা দেখাতে বলুন, অথবা প্রথমে কেবল-পঠনযোগ্য সহায়কগুলোর কোনো একটি কল করুন:

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

শুরুতে যাচাই করার জন্য উপযোগী:

| টুল | কী যাচাই করবেন |
| --- | --- |
| `get_api_overview` | নিশ্চিত করে যে সার্ভারে সংযোগ করা যাচ্ছে এবং উপলভ্য কর্মপ্রবাহগুলো দেখায়। |
| `list_supported_languages` | নিশ্চিত করে যে প্যাকেজ করা ভাষার ডেটা লোড করা যায়। |
| `get_configuration_status` | গোপন মান প্রকাশ না করে LLM এবং Vision প্রোভাইডারের উপলভ্যতা নিশ্চিত করে। |

## ধাপ ৪: একটি কর্মপ্রবাহ বেছে নিন

### আলাদা ফাইল বা নথি অনুবাদ করুন

যখন MCP ক্লায়েন্টের কাছে আগে থেকেই নথির বিষয়বস্তু বা ছবির পাথ থাকে এবং Co-op Translator-এর কনফিগার করা অনুবাদ প্রোভাইডারগুলো ব্যবহার করা উচিত, তখন প্রোভাইডার-নির্ভর কনটেন্ট টুল ব্যবহার করুন।

Markdown-এর জন্য:

1. কল করুন `translate_markdown_content` দিয়ে `document`, `language_code`এবং ঐচ্ছিকভাবে `source_path`.
2. অনূদিত ফলাফলটি Co-op Translator-এর আউটপুট লেআউটে লেখা হলে, কল করুন `rewrite_markdown_paths`.
3. ক্লায়েন্টকে চূড়ান্তটি লিখতে বা ফেরত দিতে দিন `content`.

নোটবুকের জন্য:

1. কল করুন `translate_notebook_content` নোটবুক JSON দিয়ে এবং `language_code`.
2. কল করুন `rewrite_notebook_paths` যদি অনূদিত নোটবুকের লিংকগুলো লক্ষ্য পাথ অনুযায়ী সমন্বয় করতে হয়।
3. চূড়ান্ত নোটবুক JSON লিখুন বা ফেরত দিন।

ছবির জন্য:

1. কল করুন `translate_image_content` দিয়ে `image_path`, `language_code`এবং ঐচ্ছিক `root_dir` অথবা `fast_mode`.
2. ফেরত পাওয়া `data_base64` পড়ুন এবং `mime_type`.
3. যদি `output_path` দেওয়া হয়, অনূদিত ছবিটিও সেই পাথে সংরক্ষিত হয়।

কনটেন্ট টুলগুলো প্রজেক্ট শনাক্তকরণ, মেটাডেটা আপডেট, দাবিত্যাগ বা স্বয়ংক্রিয় পাথ পুনর্লিখন করে না। Co-op Translator-এর LLM প্রোভাইডার ক্রেডেনশিয়াল ছাড়া হোস্ট এজেন্টকে Markdown বা নোটবুকের অংশ অনুবাদ করাতে চাইলে, নিচের এজেন্ট-সহায়তাপ্রাপ্ত কর্মপ্রবাহ ব্যবহার করুন।

### হোস্ট এজেন্ট মডেল দিয়ে অনুবাদ করুন

যখন Co-op Translator-এর জন্য LLM প্রোভাইডার কনফিগার করার বদলে MCP হোস্ট এজেন্ট—যেমন কোনো কোডিং সহকারী—অনূদিত লেখা তৈরি করুক, তখন এজেন্ট-সহায়তাপ্রাপ্ত টুল ব্যবহার করুন।

চ্যাট-ভিত্তিক MCP ক্লায়েন্টে সাধারণত নিজে টুল JSON লিখতে হয় না। এজেন্টকে এজেন্ট-সহায়তাপ্রাপ্ত কর্মপ্রবাহ ব্যবহার করতে বলুন:

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

নোটবুকের জন্য একই ধরন ব্যবহার করুন:

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

আপনার MCP ক্লায়েন্ট সার্ভার প্রম্পট সমর্থন করলে, ব্যবহার করুন `agent_assisted_markdown_translation_prompt` একই কর্মপ্রবাহের নির্দেশনা ক্লায়েন্টকে লোড করাতে।

Markdown-এর জন্য:

1. কল করুন `start_markdown_agent_translation` দিয়ে `document`, `language_code`এবং ঐচ্ছিকভাবে `source_path`.
2. হোস্ট এজেন্টে ফেরত পাওয়া প্রতিটি অংশ অনুবাদ করুন, অংশটির নির্দেশনা অনুসরণ করে `prompt`.
3. কল করুন `finish_markdown_agent_translation` মূল `job` এবং অনূদিত অংশগুলো দিয়ে, ব্যবহার করে `chunk_id` এবং `translated_text`.
4. বিষয়বস্তু অনূদিত লক্ষ্য পাথে লেখা হলে, কল করুন `rewrite_markdown_paths`.

নোটবুকের জন্য:

1. কল করুন `start_notebook_agent_translation` নোটবুক JSON দিয়ে এবং `language_code`.
2. হোস্ট এজেন্টে ফেরত পাওয়া প্রতিটি অংশ অনুবাদ করুন।
3. কল করুন `finish_notebook_agent_translation` মূল `job` এবং অনূদিত অংশগুলো দিয়ে।
4. কল করুন `rewrite_notebook_paths` যদি অনূদিত নোটবুকের লিংকগুলো লক্ষ্য পাথ অনুযায়ী সমন্বয় করতে হয়।

এজেন্ট-সহায়তাপ্রাপ্ত টুলগুলো Co-op Translator থেকে কনফিগার করা LLM প্রোভাইডারকে কল করে না। ফেরত পাওয়া অংশগুলো অনুবাদের দায়িত্ব হোস্ট এজেন্টের। Co-op Translator Markdown-এর অংশ বিভাজন, প্লেসহোল্ডার সংরক্ষণ, frontmatter পুনর্গঠন, নোটবুকের সেল প্রতিস্থাপন এবং অনুবাদ-পরবর্তী স্বাভাবিকীকরণ সামলায়।

### সম্পূর্ণ রিপোজিটরি অনুবাদ করুন

ব্যবহার করুন `run_translation` যখন ব্যবহারকারী চান Co-op Translator যেন `translate` CLI-এর মতো আচরণ করে।

রিপোজিটরি অনুবাদে ডিফল্টভাবে `dry_run=true` ব্যবহৃত হয়, যাতে ফাইলে পরিবর্তন করার আগে এজেন্ট কাজের পরিধি পরীক্ষা করতে পারে:

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

এর `run_translation` ফলাফলে একটি `events` অ্যারে থাকে, যেখানে সংস্করণযুক্ত
`co-op.translation.event.v1` অগ্রগতির ইভেন্ট থাকে। MCP ক্লায়েন্টদের যেমন ক্ষেত্র ব্যবহার করা উচিত
যেমন `type`, `stage_key`, `completed`, `total`এবং `current_path` এর পরিবর্তে
সংগৃহীত কনসোল টেক্সট পার্স করা। পাস করুন `json_events_path` ঐ ইভেন্টগুলোও লিখতে
একটি NDJSON ফাইলে।

লেখার অনুমতি দিতে, কলকারীকে দুটোই সেট করতে হবে `dry_run=false` এবং `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` এর জন্য একটি সামঞ্জস্য-উপনাম হিসেবে প্রকাশ করা হয়েছে `run_translation`.

### অনূদিত আউটপুট পর্যালোচনা করুন

ব্যবহার করুন `run_review` LLM বা Vision ক্রেডেনশিয়াল ছাড়া নির্ধারিত যাচাইয়ের জন্য:

!!! নোট "Beta"
    MCP বিটা `run_review` API প্রকাশ করে। কেবল-পঠনযোগ্য পর্যালোচনার কর্মপ্রবাহে এটি নিরাপদ, তবে পর্যালোচনার যাচাই এবং সমস্যার স্কিমা পরিবর্তিত হতে পারে।

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

উপলভ্য থাকলে ফলাফলে সংগৃহীত টেক্সট আউটপুট এবং কাঠামোবদ্ধ পর্যালোচনা সারাংশ থাকে।

## ম্যানুয়ালি সার্ভার চালানো

ম্যানুয়াল রান মূলত ডিবাগিংয়ের জন্য অথবা দীর্ঘক্ষণ চলমান সার্ভারের মতো আচরণ করে এমন ট্রান্সপোর্টের জন্য।

ডিফল্ট stdio সার্ভার ডিবাগ করুন:

```bash
co-op-translator-mcp
```

সোর্স চেকআউট থেকে চালান:

```bash
python -m co_op_translator.mcp.server
```

দীর্ঘক্ষণ চলমান HTTP বা SSE সার্ভার চালান:

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

স্থানীয় এডিটর এবং এজেন্ট ইন্টিগ্রেশনের জন্য, ধাপ ২-এর ক্লায়েন্ট-পরিচালিত `stdio` কনফিগারেশন ব্যবহার করাই শ্রেয়।

## টুলসমূহ

| টুল | উদ্দেশ্য | ফাইল লেখে |
| --- | --- | --- |
| `translate_markdown_content` | একটি Markdown স্ট্রিং অনুবাদ করে। | না |
| `translate_notebook_content` | নোটবুক JSON-এ Markdown সেল অনুবাদ করে। | না |
| `translate_image_content` | একটি ছবির টেক্সট অনুবাদ করে এবং base64 ছবির ডেটা ফেরত দেয়। | ঐচ্ছিক, কেবল তখনই যখন `output_path` দেওয়া হয় |
| `start_markdown_agent_translation` | Co-op Translator-এর LLM ক্রেডেনশিয়াল ছাড়াই হোস্ট এজেন্টের অনুবাদের জন্য Markdown-এর অংশ প্রস্তুত করে। | না |
| `finish_markdown_agent_translation` | হোস্ট এজেন্টের অনূদিত অংশ থেকে Markdown পুনর্গঠন করে। | না |
| `start_notebook_agent_translation` | হোস্ট এজেন্টের অনুবাদের জন্য নোটবুকের Markdown সেলের অংশ প্রস্তুত করে। | না |
| `finish_notebook_agent_translation` | হোস্ট এজেন্টের অনূদিত অংশ থেকে নোটবুক JSON পুনর্গঠন করে। | না |
| `rewrite_markdown_paths` | অনূদিত লক্ষ্য পাথের জন্য Markdown-এর মূল অংশ এবং frontmatter-এর পাথ পুনর্লিখন করে। | না |
| `rewrite_notebook_paths` | নোটবুকের Markdown সেলের ভেতরের পাথ পুনর্লিখন করে। | না |
| `run_translation` | CLI-এর মতো প্রজেক্ট-স্তরের অনুবাদ চালায়। | হ্যাঁ, যখন `dry_run=false` এবং `confirm_write=true` |
| `translate_project` | এর জন্য সামঞ্জস্য-উপনাম `run_translation`. | হ্যাঁ, যখন `dry_run=false` এবং `confirm_write=true` |
| `run_review` | নির্ধারিত পর্যালোচনা যাচাই চালায়। | না |
| `get_configuration_status` | গোপন তথ্য প্রকাশ না করে কনফিগার করা LLM এবং Vision প্রোভাইডারগুলোর প্রতিবেদন দেয়। | না |
| `list_supported_languages` | সমর্থিত লক্ষ্য ভাষার কোডের তালিকা দেয়। | না |
| `get_api_overview` | উপলভ্য MCP কর্মপ্রবাহ এবং টুলের বিবরণ দেয়। | না |

## রিসোর্স

| রিসোর্স URI | উদ্দেশ্য |
| --- | --- |
| `co-op://api` | কর্মপ্রবাহ এবং টুলের JSON সারসংক্ষেপ। |
| `co-op://supported-languages` | সমর্থিত ভাষার কোডের JSON তালিকা। |
| `co-op://configuration` | গোপন তথ্য ছাড়া প্রোভাইডারের উপলভ্যতার JSON সারসংক্ষেপ। |

## প্রম্পট

| প্রম্পট | উদ্দেশ্য |
| --- | --- |
| `translate_markdown_document_prompt` | ঐচ্ছিক পাথ পুনর্লিখনসহ কনটেন্ট অনুবাদের মধ্য দিয়ে MCP ক্লায়েন্টকে নির্দেশনা দেয়। |
| `agent_assisted_markdown_translation_prompt` | Co-op Translator-এর LLM প্রোভাইডার ক্রেডেনশিয়াল ছাড়া হোস্ট এজেন্টের মাধ্যমে Markdown অনুবাদ করাতে MCP ক্লায়েন্টকে নির্দেশনা দেয়। |
| `translate_repository_prompt` | আগে ড্রাই-রান করে রিপোজিটরি অনুবাদ করতে MCP ক্লায়েন্টকে নির্দেশনা দেয়। |

## কপি-পেস্টের উদাহরণ

Markdown বিষয়বস্তু অনুবাদ করুন:

```json
{
  "tool": "translate_markdown_content",
  "arguments": {
    "document": "# Hello\n\nWelcome to the course.",
    "language_code": "ko",
    "source_path": "docs/guide.md"
  }
}
```

অনূদিত Markdown-এর লিংক পুনর্লিখন করুন:

```json
{
  "tool": "rewrite_markdown_paths",
  "arguments": {
    "content": "[Setup](../setup.md)\n\n![Hero](images/hero.png)",
    "source_path": "docs/guide.md",
    "target_path": "translations/ko/docs/guide.md",
    "policy": {
      "language_code": "ko",
      "root_dir": ".",
      "translations_dir": "translations",
      "translated_images_dir": "translated_images",
      "translation_types": ["markdown", "images"]
    }
  }
}
```

হোস্ট এজেন্ট মডেল দিয়ে Markdown অনুবাদ করুন:

```json
{
  "tool": "start_markdown_agent_translation",
  "arguments": {
    "document": "# Hello\n\nUse `pip install` to get started.",
    "language_code": "ko",
    "source_path": "docs/guide.md"
  }
}
```

হোস্ট এজেন্ট ফেরত পাওয়া প্রতিটি অংশ অনুবাদ করার পর, সম্পূর্ণ `job` অবজেক্টটি ব্যবহার করে কাজটি সম্পন্ন করুন, যা ফেরত দিয়েছে `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

রিপোজিটরি অনুবাদের প্রিভিউ দেখুন:

```json
{
  "tool": "run_translation",
  "arguments": {
    "language_codes": "ko",
    "root_dir": ".",
    "markdown": true,
    "dry_run": true
  }
}
```

## সমস্যা সমাধান

| সমস্যা | কী চেষ্টা করবেন |
| --- | --- |
| MCP ক্লায়েন্ট খুঁজে পাচ্ছে না `co-op-translator-mcp`. | Python এক্সিকিউটেবলের পরম পাথ এবং `["-m", "co_op_translator.mcp.server"]` সোর্স চেকআউট কনফিগারেশন ব্যবহার করুন। |
| সার্ভারের তালিকা দেখা যাচ্ছে, কিন্তু অনুবাদ ব্যর্থ হচ্ছে। | কল করুন `get_configuration_status` এবং নিশ্চিত করুন যে একটি LLM প্রোভাইডার উপলভ্য। |
| আপনি প্রোভাইডার ক্রেডেনশিয়াল ছাড়া Markdown বা নোটবুক অনুবাদ করতে চান। | ব্যবহার করুন `start_markdown_agent_translation` / `finish_markdown_agent_translation` অথবা নোটবুকের সমতুল্য টুলগুলো, যাতে হোস্ট এজেন্ট অংশগুলো অনুবাদ করে। |
| ছবি অনুবাদ ব্যর্থ হচ্ছে। | নির্বাচিত ইমেজ প্রোভাইডারের ক্রেডেনশিয়াল পরীক্ষা করুন এবং কল করুন `get_configuration_status`. |
| রিপোজিটরি অনুবাদে ফাইল লেখা হচ্ছে না। | সেট করুন `dry_run=false` এবং `confirm_write=true` কেবল ব্যবহারকারীর স্পষ্ট অনুমোদনের পর। |
| ক্লায়েন্ট কনফিগারেশনের পরিবর্তন দেখা যাচ্ছে না। | MCP ক্লায়েন্ট পুনরায় চালু করুন বা রিলোড করুন। |

## নিরাপত্তা-সংক্রান্ত নোট

- MCP টুল কল হোস্ট অ্যাপ্লিকেশন দ্বারা মডেল-নিয়ন্ত্রিত, তাই ডিফল্টভাবে রিপোজিটরি অনুবাদ ড্রাই-রান মোডে চলে।
- সম্পূর্ণ রিপোজিটরি অনুবাদ করলে অনেক ফাইল তৈরি, হালনাগাদ বা মুছে যেতে পারে। সেট করার আগে ব্যবহারকারীর স্পষ্ট অনুমোদন নিন `confirm_write=true`.
- কনফিগারেশনের অবস্থা টুল কখনো API key, endpoint বা অন্য কোনো গোপন মান ফেরত দেয় না।
- ছবি অনুবাদ করলে base64 ছবির ডেটা ফেরত আসে। বড় ছবির কারণে টুলের প্রতিক্রিয়াও বড় হতে পারে।
- এজেন্ট-সহায়তাপ্রাপ্ত টুলগুলো সোর্সের অংশ এবং প্রম্পট MCP হোস্টে পাঠায়। কেবল এমন কনটেন্টের ক্ষেত্রেই এগুলো ব্যবহার করুন, যা ব্যবহারকারী ওই হোস্টের এজেন্ট মডেলে পাঠাতে স্বচ্ছন্দ।