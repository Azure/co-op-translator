# Azure AI সেটআপ

টেক্সট ও ছবি অনুবাদের জন্য Azure OpenAI কনফিগার করতে অথবা আলাদা OCR পরিষেবা যোগ করতে এই নির্দেশিকা ব্যবহার করুন।

## Azure Vision Image Analysis থেকে স্থানান্তর

!!! warning "Azure Vision Image Analysis 4.0 2028 সালের 25 সেপ্টেম্বর অবসর নিচ্ছে"
    Microsoft [Image Analysis 4.0-কে অবচিত ঘোষণা করেছে](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview-image-analysis)। অবসরের পর অনুরোধগুলো ব্যর্থ হবে। এই প্রদানকারীটি সাময়িকভাবে চালু রাখতে স্পষ্টভাবে সেট করুন `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision` এবং Azure AI Service-এর শংসাপত্রগুলো অক্ষুণ্ণ রাখুন।

0.25.0 থেকে, প্রদানকারী সেট না করা থাকলে বা খালি থাকলে নির্বাচন করা হয় **Azure OpenAI-তে GPT-6.1 Terra**. পৃথক OCR কী থাকলেও, এতে সম্পূর্ণ ছবিটি আপনার কনফিগার করা Azure OpenAI রিসোর্সে পাঠানো হয়। আপগ্রেড করার আগে আপনার ডেটা ব্যবস্থাপনার প্রয়োজনীয়তা ও ডিপ্লয়মেন্ট যাচাই করুন। এটি প্রভাবিত করে `translate -img`, কনটেন্ট-টাইপ ফ্ল্যাগ ছাড়া চালানো এবং ছবি অনুবাদ করা API ওয়ার্কফ্লো। শুধু টেক্সটের রান এতে প্রভাবিত হয় না।

আপনার প্রোজেক্টের `.env` ফাইল অথবা GitHub Actions-এর অনুবাদ ধাপে `env` নিচের বিকল্পগুলোর একটি বেছে নিন।

| প্রদানকারী | সেট করুন `CO_OP_TRANSLATOR_VISION_PROVIDER` হিসেবে | যা যাচাই করবেন |
| --- | --- | --- |
| [Azure OpenAI-তে GPT-6.1 Terra](#translate-images-with-azure-openai) | `azure_openai` (ডিফল্ট) | আপনার Terra ডিপ্লয়মেন্ট কনফিগার করুন। আলাদা OCR কী বা এন্ডপয়েন্টের প্রয়োজন নেই। |
| [Document Intelligence Read](#configure-separate-image-ocr) | `azure_document_intelligence` | আপনার টেক্সট মডেলটি রাখুন। নিশ্চিত করুন যে `AZURE_AI_SERVICE_ENDPOINT` -এর পেছনের রিসোর্সটি Read সমর্থন করে এবং কী-টি সেই রিসোর্সেরই। |


Microsoft-এর [OCR স্থানান্তর নির্দেশিকা](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options) বিকল্প হিসেবে Document Intelligence-এর কথা উল্লেখ করেছে। পুরো ওয়ার্কফ্লো বদলানোর আগে নতুন প্রদানকারীটি একটি নতুন ছবি দিয়ে পরীক্ষা করুন। বিদ্যমান অনুবাদগুলো ক্যাশ থেকে পুনরায় ব্যবহার করা যেতে পারে।

## পূর্বশর্ত

- একটি Azure সাবস্ক্রিপশন।
- Azure AI রিসোর্স ও মডেল ডিপ্লয়মেন্ট তৈরি বা ব্যবহার করার অনুমতি।
- আপনার নির্বাচিত প্রদানকারীর জন্য প্রয়োজনীয় Azure রিসোর্সে অ্যাক্সেস।

## একটি Azure AI Project তৈরি করুন

1. খুলুন [Azure AI Foundry](https://ai.azure.com).
2. একটি প্রোজেক্ট তৈরি করুন বা নির্বাচন করুন।
3. প্রোজেক্টের জন্য একটি AI hub তৈরি করুন বা নির্বাচন করুন।
4. তৈরি করার পর প্রোজেক্টের ওভারভিউ খুলুন।

## একটি Azure OpenAI মডেল ডিপ্লয় করুন

1. প্রোজেক্টে খুলুন **Models + endpoints**.
2. নির্বাচন করুন **Deploy model**.
3. বেছে নিন `gpt-6.1-terra` ডিফল্ট ছবি ওয়ার্কফ্লোর জন্য, অথবা টেক্সটের জন্য আপনার পছন্দের মডেলটি।
4. মডেলটি ডিপ্লয় করুন।
5. এন্ডপয়েন্ট, ডিপ্লয়মেন্টের নাম, মডেলের নাম, API কী এবং API সংস্করণ লিখে রাখুন।

!!! note
    Azure OpenAI API সংস্করণটি Azure AI Foundry-তে দেখানো মডেল সংস্করণ থেকে আলাদা। আপনার ডিপ্লয়মেন্টের জন্য সমর্থিত API সংস্করণ বেছে নিন।

## Azure OpenAI দিয়ে ছবি অনুবাদ করুন

যখন `AZURE_OPENAI_MODEL_NAME=gpt-6.1-terra`ব্যবহার করা হয়, তখন ছবির জন্য আপনার chat ডিপ্লয়মেন্ট ব্যবহৃত হয়। অন্য কোনো টেক্সট মডেল ব্যবহার করলে, ছবির জন্য ডিফল্টভাবে একই Azure রিসোর্সে নামযুক্ত ডিপ্লয়মেন্টটি ব্যবহৃত হয় `gpt-6.1-terra` সেট করুন `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` যেকোনো একটি নাম বদলাতে। নম্বরযুক্ত শংসাপত্র সেটের ক্ষেত্রে, যেমন, মিল থাকা প্রত্যয় ব্যবহার করুন `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME_1`। এই সেটিং টেক্সট অনুবাদে কখনোই পরিবর্তন আনে না। Co-op Translator স্বয়ংক্রিয়ভাবে ডিপ্লয়মেন্ট তৈরি করে না বা প্রদানকারী বদলায় না।

Azure OpenAI v1 Chat Completions endpoint-এ এমন একটি ডিপ্লয়মেন্ট ব্যবহার করুন যা ছবির ইনপুট, JSON object প্রতিক্রিয়া এবং কম reasoning effort সমর্থন করে। নিচের উদাহরণে GPT-6.1 Terra ব্যবহার করা হয়েছে। Foundry-তে আপনার বেছে নেওয়া নাম দিয়ে ডিপ্লয়মেন্টের নামটি প্রতিস্থাপন করুন।

```bash
# Default image provider, no selector required
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

চালান `translate -l ko -img --root-dir ./sample-images --concurrency 1` নতুন ছবি থাকা একটি ছোট ফোল্ডারে। উৎস অনুযায়ী বিদ্যমান অনুবাদগুলো ক্যাশ করা হয়, তাই শুধু প্রদানকারী বদলালে সেগুলো নতুন করে তৈরি হয় না।

- এই মোডে প্রথম ফ্রেমের পুরোটা আপনার কনফিগার করা Azure OpenAI ডিপ্লয়মেন্টে পাঠানো হয়। আপনি আলাদা OCR সেটআপ এড়িয়ে যেতে পারেন এবং `AZURE_AI_SERVICE_*`বাদ দিতে পারেন। স্ট্যান্ডার্ড Azure OpenAI কনফিগারেশন ও হেলথ চেকের জন্য API সংস্করণটি রেখে দিন।
- স্টার্টআপ যাচাইয়ের পর—যার মধ্যে একটি ছোট ছবি পরীক্ষা অন্তর্ভুক্ত—প্রতি ছবি ও লক্ষ্য ভাষার জন্য একটি অনুরোধে উৎসের টেক্সট, অনুবাদ এবং আয়তক্ষেত্র ফেরত আসে। নম্বরযুক্ত শংসাপত্র সেটে ফলব্যাক করলে অতিরিক্ত অনুরোধ হতে পারে। প্রতিটি ডিপ্লয়মেন্টকে একই সক্ষমতাগুলো সমর্থন করতে হবে।
- রেন্ডারার অপরিবর্তিত টেক্সট আগের জায়গাতেই রাখে। অনুপস্থিত, অবৈধ বা সংকুচিত আয়তক্ষেত্র এবং অসম্পূর্ণ প্রতিক্রিয়ার ক্ষেত্রে ছবি সংরক্ষণের আগেই ব্যর্থ হয়। স্পষ্টভাবে খালি তালিকা দিলে মূল ছবিটিই রাখা হয়।
- প্রকাশের আগে ফলাফল পরীক্ষা করুন। শব্দগুলো ঠিক থাকলেও ছোট লেবেল, ঘোরানো টেক্সট, একাধিক লাইনে মোড়ানো বাক্য এবং কাছাকাছি আইকন ভুল জায়গায় বসতে পারে।

## আলাদা ছবি OCR কনফিগার করুন

ছবি অনুবাদে টেক্সট ও পিক্সেল পলিগন বের করা হয়, টেক্সট অনুবাদ করা হয়, তারপর অনূদিত লাইনগুলো উৎস ছবিতে পুনরায় রেন্ডার করা হয়। এতে পুরো ছবিটি নতুন করে তৈরি করা হয় না।

ঐচ্ছিক আলাদা OCR-এর জন্য ব্যবহার করুন **Document Intelligence Read** API সংস্করণ `2024-11-30`সহ। Document Intelligence রিসোর্স অথবা Foundry/এই API সমর্থন করে এমন Azure AI Services রিসোর্স ব্যবহার করুন। এটি নির্বাচন করুন `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`। OCR শংসাপত্রের জন্য নিচের একই `AZURE_AI_SERVICE_*` ভেরিয়েবলগুলো ব্যবহার হয়, যার মধ্যে নম্বরযুক্ত ফলব্যাক সেটও রয়েছে।

উৎস PNG, JPEG এবং WebP ছবি OCR-এর জন্য PNG-তে স্বাভাবিকীকরণ করা হয়, তবে রেন্ডারারের পিক্সেল গ্রিড বদলানো হয় না। বিদ্যমান রেন্ডারারের মতোই, অ্যানিমেটেড ছবির শুধু প্রথম ফ্রেম অনুবাদ করা হয়।

Document Intelligence নির্বাচন করলে সরাসরি Read-এর সঙ্গে সংযোগ যাচাই করা হয়।

আপনার Azure AI প্রোজেক্টে Azure AI Services কী ও এন্ডপয়েন্ট খুঁজে বের করুন।

![Azure AI Service-এর তথ্য খুঁজুন](../../../docs/assets/find-azure-ai-info.png)

লিখে রাখুন:

- Azure AI Service এন্ডপয়েন্ট
- Azure AI Service API কী

## পরিবেশ ভেরিয়েবল

আপনার `.env` ফাইল বা CI secrets-এ শংসাপত্রগুলো যোগ করুন।

```bash
# Separate OCR with Document Intelligence Read
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"

# Example text provider for translating extracted lines
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

টেক্সট মডেল কনফিগার করা যায়: Terra একটি উদাহরণ, নির্দিষ্টভাবে বাধ্যতামূলক নয়। Luna ব্যবহার করতে, মডেল ও ডিপ্লয়মেন্ট ভেরিয়েবলগুলো আপনার উপলভ্য Luna ডিপ্লয়মেন্ট অনুযায়ী সেট করুন। নির্বাচিত ডিপ্লয়মেন্টকে কাঠামোবদ্ধ অনুবাদ আউটপুট সমর্থন করতে হবে এবং প্রতি OCR লাইনের জন্য একটি করে আউটপুট অক্ষুণ্ণ রাখতে হবে।

আপনি চাইলে `azure_openai` নির্বাচিত রেখেও একই `AZURE_AI_SERVICE_*` শংসাপত্রগুলো ফলব্যাক হিসেবে কনফিগার করতে পারেন। Azure OpenAI অবৈধ বা কাটা-ছাঁটা ছবির প্রতিক্রিয়া দিলে, Co-op Translator শুধু সেই ছবি ও ভাষার জন্য পুনরায় চেষ্টা করে—Document Intelligence Read ব্যবহার করে এবং বের করা লাইনগুলো ছোট ছোট ব্যাচে অনুবাদ করে। OCR শংসাপত্র না থাকলে, মূল প্রতিক্রিয়ার ত্রুটি জানানো হয়।

প্রথমে শুধু ছবি অনুবাদের একটি ছোট পরীক্ষা চালান:

```bash
translate -l ko -img --root-dir ./sample-images --concurrency 1
```

ব্যর্থ ছবিগুলো ব্যর্থতা হিসেবে জানানো হয় এবং আংশিক ব্যর্থতার জন্য CLI থেকে শূন্য নয় এমন exit code ফেরত আসে। সেগুলোর বদলে আসল ছবির সফল বলে মনে হওয়া কপি দেওয়া হয় না; পরবর্তী রানেই আবার চেষ্টা করা হয়। সফল ছবিতে কোনো টেক্সট শনাক্ত না হলেও মূল ছবি রাখা যেতে পারে। স্পষ্ট সাফল্যের অবস্থা রেকর্ড করার আগে তৈরি করা ছবির মেটাডেটা একবার পুনরায় প্রক্রিয়া করা হয়, কারণ পুরোনো মেটাডেটায় মূল ছবি দিয়ে ব্যর্থ ফলব্যাকের তথ্য থাকতে পারে।

Co-op Translator ঐচ্ছিক ফলব্যাক শংসাপত্র সেটও সমর্থন করে। সম্পূর্ণ একটি প্রদানকারী সেটের অনুলিপি তৈরি করুন, যেমন প্রত্যয় ব্যবহার করে `_1` অথবা `_2`; ফলব্যাক সেটের সব ভেরিয়েবলে একই প্রত্যয় থাকতে হবে।

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"
```

## পরবর্তী ধাপ

- ফিরে যান [কনফিগারেশন](configuration.md) স্থানীয় বা CI পরিবেশ ভেরিয়েবল সেট আপ করতে।
- ব্যবহার করুন [CLI রেফারেন্স](cli.md) অনুবাদ কমান্ডের জন্য।
- ব্যবহার করুন [GitHub Actions](github-actions.md) অনুবাদের pull request স্বয়ংক্রিয় করতে।