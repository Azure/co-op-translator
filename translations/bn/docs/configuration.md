# কনফিগারেশন

Co-op Translator-এর জন্য একটি ভাষা মডেল প্রদানকারী প্রয়োজন। ছবি অনুবাদের জন্য আরও একটি [ছবি প্রদানকারী](#azure-ai-vision).

কনফিগারেশন পরিবেশ ভেরিয়েবল থেকে পড়া হয়। স্থানীয় প্রকল্পের ক্ষেত্রে, সেগুলো রাখুন `.env` প্রকল্পের মূল ডিরেক্টরির একটি ফাইলে।

Azure রিসোর্স সেটআপের জন্য দেখুন [Azure AI সেটআপ](azure-ai-setup.md).

## স্থানীয় রানটাইম সেটআপ

স্থানীয়ভাবে CLI চালানোর আগে একটি ভার্চুয়াল এনভায়রনমেন্ট ব্যবহার করুন। Co-op Translator Python 3.11 থেকে 3.14 পর্যন্ত সমর্থন করে।

CLI-এর স্বাভাবিক ব্যবহারের জন্য, একটি ভার্চুয়াল এনভায়রনমেন্টের ভেতরে প্রকাশিত প্যাকেজটি ইনস্টল করুন:

### Windows (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install co-op-translator
translate --help
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install co-op-translator
translate --help
```

### রিপোজিটরি ডেভেলপমেন্ট

রিপোজিটরি ডেভেলপমেন্টের জন্য, এর পরিবর্তে প্রকল্পের মূল ডিরেক্টরি থেকে নির্ভরশীলতাগুলো ইনস্টল করুন:

```bash
poetry install
poetry run translate --help
```

CLI ব্যবহারযোগ্য হলে, এখানে একটি ভাষা মডেল প্রদানকারী কনফিগার করুন `.env`.

## প্রদানকারী নির্বাচন

টুলটি এই ক্রমানুসারে স্বয়ংক্রিয়ভাবে প্রদানকারী শনাক্ত করে:

1. Azure OpenAI
2. OpenAI
3. Anthropic

প্রিভিউয়ের মতো ক্ষেত্রে ব্যতীত অনুবাদের জন্য প্রদানকারীর পরিচয়পত্র প্রয়োজন, যেমন `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`, এবং `run_review` এগুলো নির্ধারিত রক্ষণাবেক্ষণ কার্যক্রম, যেগুলোর জন্য প্রদানকারীর পরিচয়পত্র প্রয়োজন হয় না।

## মডেল ক্লায়েন্ট ব্যাকএন্ড

Co-op Translator 0.22.0 থেকে Azure OpenAI, OpenAI এবং Anthropic ডিফল্টভাবে Microsoft Agent Framework ব্যবহার করে। স্বাভাবিক ব্যবহারের জন্য কোনো ব্যাকএন্ড সেটিং প্রয়োজন নেই।

সামঞ্জস্যের জন্য Semantic Kernel সাময়িকভাবে উপলভ্য রয়েছে। স্পষ্টভাবে এটি নির্বাচন করতে সেট করুন:

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

Semantic Kernel ব্যবহার করলে অবচিত হওয়ার একটি সতর্কবার্তা দেখানো হয়। সামঞ্জস্য পরীক্ষার ফলাফল এবং ব্যবহারকারীদের মতামতের ভিত্তিতে, 0.23.0 সংস্করণে Semantic Kernel-কে ঐচ্ছিক নির্ভরশীলতায় সরানো এবং 0.24.0 সংস্করণে ইন্টিগ্রেশনটি সরিয়ে ফেলার পরিকল্পনা রয়েছে। Anthropic-এর জন্য প্রয়োজন `agent-framework`; স্পষ্টভাবে নির্বাচন করলে `semantic-kernel` Anthropic-এর ক্ষেত্রে কনফিগারেশন ত্রুটি দেখা দেয়। অবৈধ মানের ক্ষেত্রে নীরবে ডিফল্টে ফিরে না গিয়ে, প্রদানকারী-নির্ভর অনুবাদক চালু করার সময়ই ত্রুটি দেখা দেয়। রোলআউট অনুসরণ করুন এবং প্রতিবন্ধকতাগুলো জানান [GitHub ইস্যু #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

আপনার মডেল Azure AI Foundry বা Azure OpenAI Service-এ ডেপ্লয় করা থাকলে Azure OpenAI ব্যবহার করুন।

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

অনুবাদ শুরু হওয়ার আগে সংযোগ পরীক্ষা এন্ডপয়েন্ট, API কী, API সংস্করণ এবং ডেপ্লয়মেন্টের নাম ব্যবহার করে।

## OpenAI

OpenAI API-তে সরাসরি কল করার সময় OpenAI ব্যবহার করুন।

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` প্রয়োজন, কারণ API কলের জন্য অনুবাদকের একটি স্পষ্ট চ্যাট মডেল দরকার।

ফাঁকা রাখুন `OPENAI_ORG_ID` এবং `OPENAI_BASE_URL` ডিফল্ট সেটআপের জন্য। আপনার অ্যাকাউন্টে প্রয়োজন হলেই শুধু একটি organization ID যোগ করুন, অথবা কাস্টম এন্ডপয়েন্ট ব্যবহার করলেই শুধু base URL যোগ করুন। ঐচ্ছিক সেটিংয়ের জন্য প্লেসহোল্ডার মান কপি করবেন না।

## Anthropic Claude

Claude API-তে সরাসরি কল করার সময় Anthropic ব্যবহার করুন। তৈরি করুন একটি [Anthropic API কী](https://platform.claude.com/docs/en/get-started) এবং বেছে নিন একটি সমর্থিত [Claude মডেল ID](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` এবং `ANTHROPIC_MODEL` প্রয়োজন। সেট করার দরকার নেই `CO_OP_TRANSLATOR_MODEL_CLIENT`; Agent Framework-ই ডিফল্ট ব্যাকএন্ড।

ফাঁকা রাখুন `ANTHROPIC_BASE_URL` Anthropic API-এর জন্য। কাস্টম এন্ডপয়েন্ট ব্যবহার করলেই কেবল এটি সেট করুন।

`ANTHROPIC_MAX_TOKENS` ডিফল্টভাবে `8192`ব্যবহৃত হয়, যা Meitei Mayek-এর মতো টোকেন-ঘন স্ক্রিপ্টের জন্য জায়গা রাখে। আপনার মডেল বা Anthropic-সামঞ্জস্যপূর্ণ এন্ডপয়েন্ট এর চেয়ে কম আউটপুট সীমা নির্ধারণ করলে মানটি কমিয়ে দিন।

## Azure AI Vision

ছবি অনুবাদের ডিফল্ট হলো [Azure OpenAI-তে GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai)। এটি Terra চ্যাট ডেপ্লয়মেন্ট ব্যবহার করে, অথবা ভিন্ন টেক্সট মডেলের ক্ষেত্রে, নামযুক্ত ডেপ্লয়মেন্টটি ব্যবহার করে `gpt-6.1-terra`সেট করুন `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` কাস্টম ডেপ্লয়মেন্টের জন্য। আলাদা OCR কী ডিফল্ট পরিবর্তন করে না।

আলাদা OCR-এর জন্য, আপনার বিদ্যমান টেক্সট প্রদানকারীর পাশাপাশি Document Intelligence Read কনফিগার করুন (Azure OpenAI, OpenAI অথবা Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

লেগ্যাসি প্রদানকারীর জন্য প্রয়োজন `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`। Microsoft Image Analysis 4.0 অবসর দেবে **২৫ সেপ্টেম্বর, ২০২৮**. [মাইগ্রেশনের ধাপগুলো দেখুন](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

যদি ছবি অনুবাদ নির্বাচন করা হয় `-img`, `images=True`, অথবা কোনো content-type ফিল্টার না থাকে, তাহলে অনুবাদ শুরু হওয়ার আগে টুলটি Vision কনফিগারেশন যাচাই করে।

## একাধিক পরিচয়পত্র সেট

একই সূচক দিয়ে ভেরিয়েবলের শেষে প্রত্যয় যোগ করে কনফিগারেশন স্তরটি একাধিক পরিচয়পত্র সেট সমর্থন করে:

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"

AZURE_OPENAI_API_KEY_2="..."
AZURE_OPENAI_ENDPOINT_2="https://<resource-2>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_2="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_2="<deployment-2>"
AZURE_OPENAI_API_VERSION_2="2024-12-01-preview"
```

প্রতিটি সেট সম্পূর্ণ হতে হবে। অনুবাদ চলার আগে হেলথ চেক একটি কার্যকর সেট নির্বাচন করে।

OpenAI এবং Anthropic একই প্রত্যয় রীতি সমর্থন করে। ঐচ্ছিক মানসহ, একটি পরিচয়পত্র সেটের প্রতিটি ভেরিয়েবলে একই প্রত্যয় রাখুন, যেমন `OPENAI_BASE_URL_1` অথবা `ANTHROPIC_BASE_URL_1`.

## কমান্ডের প্রয়োজনীয়তা

| কমান্ড বা API | LLM প্রয়োজন | Vision প্রয়োজন | মন্তব্য |
| --- | --- | --- | --- |
| `translate -md` | হ্যাঁ | না | শুধু Markdown অনুবাদ করে। |
| `translate -nb` | হ্যাঁ | না | শুধু নোটবুক অনুবাদ করে। |
| `translate -img` | হ্যাঁ | হ্যাঁ | শুধু ছবি অনুবাদ করে। |
| `translate` কোনো type flag ছাড়া | হ্যাঁ | হ্যাঁ | ডিফল্ট মোডে Markdown, নোটবুক এবং ছবি অন্তর্ভুক্ত থাকে। |
| `evaluate` | হ্যাঁ | না | LLM মূল্যায়ন ব্যবহার করে, যদি না `--fast` নির্বাচন করা হয়। |
| `migrate-links` | না | না | প্রদানকারীর কল ছাড়াই স্থানীয় লিংক মাইগ্রেশন সম্পন্ন করে। |
| `co-op-review` | না | না | নির্ধারিত অনুবাদ কাঠামো, হালনাগাদ অবস্থা, Markdown, নোটবুক এবং স্থানীয় লিংক যাচাই চালায়। |
| `run_translation(markdown=True)` | হ্যাঁ | না | প্রোগ্রামগতভাবে Markdown অনুবাদ। |
| `run_translation(images=True)` | হ্যাঁ | হ্যাঁ | প্রোগ্রামগতভাবে ছবি অনুবাদ। |
| `run_review(...)` | না | না | প্রোগ্রামগতভাবে নির্ধারিত পর্যালোচনা। |

## আউটপুট ডিরেক্টরি

ডিফল্ট টেক্সট অনুবাদের আউটপুট:

```text
translations/<language-code>/<source-relative-path>
```

ডিফল্ট অনূদিত ছবির আউটপুট:

```text
translated_images/<language-code>/<source-relative-path>
```

Python API দিয়ে এই ডিরেক্টরিগুলো ওভাররাইড করা যায় `translations_dir` এবং `image_dir`.