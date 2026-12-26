# Co-op Translator

আপনার সোর্স পরিবর্তনের সঙ্গে GitHub-এর বহুভাষিক ডকুমেন্টেশন হালনাগাদ রাখুন।

Co-op Translator সোর্সের পরিবর্তিত বিষয়বস্তু শনাক্ত করে, পুরোনো অনুবাদ হালনাগাদ করে এবং Markdown, Jupyter notebook ও ছবির লিংক ও কাঠামো অক্ষুণ্ণ রাখে।

**AI এজেন্ট ব্যবহার?** ইনস্টল করুন [Co-op Translator skill](./docs/agents.md) রিপোজিটরির ডকুমেন্টেশন অনুবাদ করতে, পরিবর্তিত ফাইল সিঙ্ক করতে এবং ফলাফল পর্যালোচনা করতে। একাধিক ভাষা, লিংকযুক্ত নথি বা নিয়মিত হালনাগাদের জন্য পুনর্ব্যবহারযোগ্য কর্মপ্রবাহ দরকার হলে এটি ব্যবহার করুন।

Markdown ও notebook অনুবাদ করুন **Azure OpenAI, OpenAI বা Anthropic দিয়ে**. ছবি অনুবাদের ডিফল্ট হলো **Azure OpenAI-তে GPT-6.1 Terra**. এটি একবারের অনুরোধে ছবির লেখা পড়ে অনুবাদ করে, তারপর বিদ্যমান রেন্ডারার অনূদিত লেখা মূল ছবিতে বসায়। [Terra কনফিগার করুন অথবা Document Intelligence Read বেছে নিন](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Document Intelligence-এর ক্রেডেনশিয়াল কনফিগার করা থাকলে, Azure OpenAI থেকে ছবির অবৈধ প্রতিক্রিয়া এলে সেই ছবি ও ভাষার জন্য আলাদা OCR এবং লেখা অনুবাদ ব্যবহার করে আবার চেষ্টা করা হয়।

> [!WARNING]
> **0.24.x থেকে আপগ্রেড** — কোনো ছবি প্রদানকারী নির্বাচন না করা থাকলে, এখন ছবি অনুবাদের কাজগুলো সম্পূর্ণ ছবি Azure OpenAI-তে পাঠায়। আপগ্রেডের আগে আপনার Terra deployment কনফিগার করুন, অথবা সেট করুন `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` আলাদা OCR-এর জন্য। আগের প্রদানকারী সাময়িকভাবে রাখতে, স্পষ্টভাবে সেট করুন `azure_computer_vision` মাইক্রোসফট [২০২৮ সালের ২৫ সেপ্টেম্বর Image Analysis 4.0 বন্ধ করে দেবে](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options)। শুধু লেখার কাজ এতে প্রভাবিত হবে না।

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![Python প্যাকেজ](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![কনটেইনার: GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![লাইসেন্স: MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![মাসিক ডাউনলোড](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[শুরু করুন](#get-started)** · **[বাস্তব রিপোজিটরি দেখুন](#see-co-op-translator-in-real-repositories)** · **[ডকুমেন্টেশন পড়ুন](https://azure.github.io/co-op-translator/)**

## ফলাফল দেখুন, তারপর চেষ্টা করে দেখুন

Co-op Translator ব্যবহৃত হচ্ছে দেখুন **AI Agents for Beginners-এ**: একই README অংশের ইংরেজি ও কোরীয় সংস্করণ।

| ইংরেজি | কোরীয় |
| --- | --- |
| [![ইংরেজি README: শুরু করা](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![কোরীয় README: শুরু করা](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[ইংরেজি সোর্স](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [কোরীয় অনুবাদ](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[ছোট অনুবাদ উদাহরণটি চেষ্টা করুন](./docs/first-translation.md)**: ক্রেডেনশিয়াল ছাড়াই দুটি Markdown ফাইলের প্রিভিউ দেখুন, সেগুলো অনুবাদ করুন, সোর্স সম্পাদনা করুন এবং অনুবাদের পার্থক্য ও পর্যালোচনার ফলাফল দেখুন।

CLI পরিবর্তিত ফাইল হালনাগাদ করে এবং অপরিবর্তিত অনুবাদ এড়িয়ে যায়।

**অনুবাদ নিজে সম্পাদনা করা?** সোর্স পরিবর্তিত হলে, ডিফল্ট CLI ও Actions কর্মপ্রবাহগুলো প্রভাবিত সম্পূর্ণ ফাইলটি আবার অনুবাদ করে এবং আপনার লেখা ওভাররাইট করতে পারে। মার্জ করার আগে প্রতিটি হালনাগাদ পর্যালোচনা করুন। Markdown ব্লক পর্যায়ে গৃহীত মানব-সম্পাদনা সংরক্ষণ করতে ঐচ্ছিক [Python API অনুবাদ অবস্থা প্রদানকারী](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

Python ইন্টিগ্রেশনগুলো আলাদা একটি বেছে নিতে পারে [Markdown পুনরুদ্ধারের জন্য Azure deployment](./docs/api.md#configure-markdown-recovery-models).

## কেন Co-op Translator?

মডেল লেখা ফেরত দিলেই অনুবাদ সম্পূর্ণ হয় না। রিপোজিটরি-পর্যায়ের ডকুমেন্টেশন প্রতিটি সোর্স পরিবর্তনের পরও সম্পূর্ণ, সহজে নেভিগেটযোগ্য এবং সিঙ্ক্রোনাইজড থাকা দরকার।

| সমস্যা | Co-op Translator যেভাবে সহায়তা করে |
| --- | --- |
| সোর্সের বিষয়বস্তু ক্রমাগত বদলায় | সোর্স হ্যাশ এবং ভাষা-নির্দিষ্ট মেটাডেটা পুরোনো ফাইল শনাক্ত করে এবং অপরিবর্তিত অনুবাদ এড়িয়ে যায়। |
| দীর্ঘ নথি নির্ভরযোগ্য একটি মডেল প্রতিক্রিয়ায় ধরে না | Markdown-কে ব্যবস্থাপনাযোগ্য খণ্ডে ভাগ করা হয়; ব্যর্থ অংশগুলোর জন্য আবার চেষ্টা ও পুনরায় খণ্ডবিভাজন করা হয়। |
| মডেল Markdown কাঠামো বা গন্তব্য পরিবর্তন করতে পারে | কাঠামো যাচাই এবং পার্সার-ভিত্তিক সুরক্ষা Markdown URL, কোড ও কাঠামো অক্ষুণ্ণ রাখে। |
| লিংকগুলোকে অনূদিত রিপোজিটরি ট্রি অনুসরণ করতে হবে | Markdown, notebook, ছবি ও README ফাইলের আপেক্ষিক লিংকগুলো নতুন করে লেখা হয় `translations/<lang>/...`. |
| একটি রিপোজিটরিতে শুধু গদ্যই থাকে না | একটি কর্মপ্রবাহ Markdown, Jupyter notebook, ছবির লেখা এবং রিপোজিটরি-পর্যায়ের পর্যালোচনা সামলাতে পারে। |

## বাস্তব রিপোজিটরিতে Co-op Translator দেখুন

Co-op Translator এমন Microsoft ওপেন-সোর্স শিক্ষামূলক রিপোজিটরিতে ব্যবহৃত হয়েছে, যেখানে পাঠ, কোডের নমুনা, লিংক, notebook এবং সহায়ক সম্পদ একসঙ্গে রয়েছে।

| রিপোজিটরি | অনুবাদ |
| --- | --- |
| [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) | [অনুবাদগুলো দেখুন](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) | [অনুবাদগুলো দেখুন](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [MCP for Beginners](https://github.com/microsoft/mcp-for-beginners) | [অনুবাদগুলো দেখুন](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>Microsoft-এর আরও বহুভাষিক শিক্ষামূলক রিপোজিটরি দেখুন</summary>

- [LangChain4j for Beginners](https://github.com/microsoft/LangChain4j-for-Beginners)
- [AZD for Beginners](https://github.com/microsoft/AZD-for-beginners)
- [Edge AI for Beginners](https://github.com/microsoft/edgeai-for-beginners)
- [Building AI Agents from Zero to Production](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)
- [MCP Server and PostgreSQL Sample - Retail Sales Analysis](https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail)
- [Generative AI for Beginners using .NET](https://github.com/microsoft/Generative-AI-for-beginners-dotnet)
- [Generative AI for Beginners using Java](https://github.com/microsoft/generative-ai-for-beginners-java)
- [ML for Beginners](https://aka.ms/ml-beginners)
- [Data Science for Beginners](https://aka.ms/datascience-beginners)
- [AI for Beginners](https://aka.ms/ai-beginners)
- [Cybersecurity for Beginners](https://github.com/microsoft/Security-101)
- [Web Dev for Beginners](https://aka.ms/webdev-beginners)
- [IoT for Beginners](https://aka.ms/iot-beginners)
- [PhiCookBook](https://github.com/microsoft/PhiCookBook)

</details>

## শুরু করুন

Co-op Translator ইনস্টল করুন এবং প্রদানকারীর ক্রেডেনশিয়াল কনফিগার না করেই কাজের প্রিভিউ দেখুন:

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

কনফিগার করুন [Azure OpenAI, OpenAI বা Anthropic-এর ক্রেডেনশিয়াল](./docs/configuration.md)তারপর অনুবাদ এবং নির্ধারিত পর্যালোচনা চালান:

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

প্রথমবার চালানোর জন্য শুরু করুন [আপনার কর্মপ্রবাহ বেছে নিন](./docs/workflows.md)। এতে স্থানীয় অনুবাদ, Python অটোমেশন, GitHub Actions, কনটেইনার এবং এজেন্ট বা এডিটর ইন্টিগ্রেশনের তুলনা করা হয়েছে।

কাস্টম অনুবাদ ফোল্ডারসহ ডকুমেন্টেশন সাইটের জন্য ব্যবহার করুন
`translate -r docs --translations-dir i18n -l "ko" -md` যেখানে লিখতে হবে
`docs/i18n/ko/`। দেখুন [CLI রেফারেন্স](./docs/cli.md#common-examples) পাথের নিয়ম জানতে।

বড় আকারের লেখা একসঙ্গে অনুবাদের জন্য ব্যবহার করুন `translate -l "ko ja" -md --concurrency 4` একসঙ্গে সর্বোচ্চ চারটি ফাইলের/ভাষাভিত্তিক অনুবাদ প্রক্রিয়া করতে। ডিফল্ট হলো একটি। দেখুন [লেখার সমসাময়িকতা](./docs/cli.md#text-concurrency) পরিধি ও ব্যবহার সম্পর্কে জানতে।

আগে অনুবাদের pull request চান? অনুসরণ করুন [আপনার প্রথম README অনুবাদ PR](./docs/github-actions.md#your-first-readme-translation-pr): একটি ভাষা বেছে নিয়ে কাজের প্রিভিউ দেখুন, তারপর মার্জ করার আগে README অনুবাদ তৈরি করে পর্যালোচনা করুন। ছবি-সংক্রান্ত কোনো পরিষেবা সেটআপ দরকার নেই।

## যেভাবে কাজ করে

1. **পরিকল্পনা:** রিপোজিটরি স্ক্যান করুন, ভাষার কোড স্বাভাবিকীকরণ করুন এবং নতুন বা পুরোনো সোর্স বিষয়বস্তু শনাক্ত করুন।
2. **অনুবাদ:** কনফিগার করা প্রদানকারী ব্যবহার করে Markdown, notebook সেল এবং ছবির লেখা প্রক্রিয়া করুন। MCP হোস্ট এজেন্ট Markdown ও notebook-এর খণ্ড অনুবাদ করতে পারে।
3. **কাঠামো অক্ষুণ্ণ রাখুন:** কোড ও URL-এর গন্তব্য সুরক্ষিত রাখুন, তারপর অনূদিত রিপোজিটরি ট্রির জন্য আপেক্ষিক পাথ নতুন করে লিখুন।
4. **ট্র্যাক ও পর্যালোচনা:** ভাষা-নির্দিষ্ট মেটাডেটা সংরক্ষণ করুন, যাতে পরবর্তীবার অপরিবর্তিত ফাইল এড়িয়ে যাওয়া যায় এবং অনুপস্থিত, পুরোনো বা কাঠামোগতভাবে অসম্পূর্ণ অনুবাদ জানানো যায়।

অনূদিত বিষয়বস্তু রিপোজিটরিতেই থাকে, যেখানে তা পর্যালোচনা, সংস্করণ নিয়ন্ত্রণ এবং সোর্সের সঙ্গে হালনাগাদ করা যায়।

সোর্স ফাইল ও notebook সেল এখন SHA-256 ব্যবহার করে। আপগ্রেডের সময় পুরোনো MD5 মেটাডেটা একবারের জন্য অনুবাদগুলোকে পুরোনো হিসেবে চিহ্নিত করে। চালানোর আগে প্রভাবিত ফাইলের প্রিভিউ দেখুন `translate -l "ko" -md --dry-run` অর্থপ্রদত্ত অনুবাদের ব্যাচ চালানোর আগে।

ভাষা-নির্দিষ্ট মেটাডেটা অনুবাদের হালনাগাদ অবস্থা ট্র্যাক করে; আরও পড়ুন [সংস্করণযুক্ত সফটওয়্যার সম্পদ হিসেবে অনুবাদ পরিচালনা সম্পর্কে](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## আপনার ইন্টারফেস বেছে নিন

| ইন্টারফেস | যাদের জন্য উপযুক্ত | নির্দেশিকা |
| --- | --- | --- |
| CLI | স্থানীয় রিপোজিটরির কাজ ও স্ক্রিপ্ট | [CLI রেফারেন্স](./docs/cli.md) |
| Python API | অ্যাপ্লিকেশন ও কাস্টম অটোমেশন | [Python API](./docs/api.md) |
| MCP server | এজেন্ট ও এডিটর কর্মপ্রবাহ; এর মধ্যে হোস্ট-এজেন্টের মাধ্যমে Markdown ও notebook-এর খণ্ড অনুবাদও রয়েছে | [MCP server](./docs/mcp.md) |
| GitHub Actions | CI-তে রিপোজিটরি অনুবাদ | [GitHub Actions](./docs/github-actions.md) |
| কনটেইনার | বিচ্ছিন্ন বা পুনরাবৃত্তিযোগ্য CLI চালনা | [দ্রুত চালানোর নির্দেশনা](#container) |

### কনটেইনার

Bash বা Zsh দিয়ে কনটেইনার দ্রুত চালানোর নির্দেশনা:

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

PowerShell দিয়ে কনটেইনার দ্রুত চালানোর নির্দেশনা:

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## Microsoft-এর বিশেষ উল্লেখ

- **Microsoft-এর The Future of AI সিরিজ:** [Co-op Translator দিয়ে বিশ্বব্যাপী সহযোগিতার সুযোগ তৈরি করুন: Azure AI Foundry ব্যবহার করে Markdown ও ছবির অনুবাদ স্বয়ংক্রিয় করুন](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **Microsoft-এ দেখুন:** [Co-op Translator দিয়ে বহুভাষিক প্রবেশগম্যতা নিশ্চিত করা: Phi-3 Cookbook-এ একটি কেস স্টাডি](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [বহুভাষিক দক্ষতার দ্বার উন্মোচন: Azure-সহ Co-op Translator সম্পর্কে জানুন](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![Microsoft-এ দেখুন: Co-op Translator ও Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## কেস স্টাডি ও প্রকৌশলবিষয়ক বিশদ আলোচনা

### কেস স্টাডি

- [Co-op Translator দিয়ে Markdown ও ছবির অনুবাদ স্বয়ংক্রিয় করুন: Phi-3 Cookbook কেস স্টাডি](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [এক দিনেরও কম সময়ে AI ও ML for Beginners-এর পাঠ্যক্রম অনুবাদ](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### প্রকৌশলবিষয়ক বিশদ আলোচনা

- [ডকুমেন্টেশন অনুবাদ নিয়ে নতুন ভাবনা: অনুবাদকে সংস্করণযুক্ত সফটওয়্যার সম্পদ হিসেবে বিবেচনা](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [AI অনুবাদে ভাঙা Markdown ঠিক করা: উৎপাদন-পর্যায়ের পাইপলাইনকে আরও মজবুত করা](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## ডকুমেন্টেশন

- [ডকুমেন্টেশন সাইট](https://azure.github.io/co-op-translator/)
- [আপনার কর্মপ্রবাহ বেছে নিন](./docs/workflows.md)
- [কনফিগারেশন](./docs/configuration.md)
- [Azure AI সেটআপ](./docs/azure-ai-setup.md)
- [CLI রেফারেন্স](./docs/cli.md)
- [Python API](./docs/api.md)
- [MCP server](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [README ভাষার টেমপ্লেট](./docs/readme-languages-template.md)
- [সমর্থিত ভাষা](./docs/supported-languages.md)
- [সমস্যা সমাধান](./docs/troubleshooting.md)

### Microsoft-নির্দিষ্ট নির্দেশিকা

> [!NOTE]
> শুধু Microsoft-এর “For Beginners” রিপোজিটরিগুলোর রক্ষণাবেক্ষণকারীদের জন্য।

- [“অন্যান্য কোর্স” তালিকা হালনাগাদ করা](./docs/microsoft-beginners.md)

## সমর্থিত ভাষা ও ক্লোন করা

Co-op Translator ৫০টিরও বেশি ভাষা ও লোকেল কোড সমর্থন করে। অনূদিত README ফাইল দেখতে এবং অনুবাদের সম্পদ ছাড়া রিপোজিটরি কীভাবে ক্লোন করতে হয় জানতে এই অংশটি খুলুন।

<details>
<summary>সমর্থিত ভাষা ও sparse-checkout নির্দেশনা দেখুন</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[আরবি](../ar/README.md) | [বাংলা](./README.md) | [বুলগেরীয়](../bg/README.md) | [বার্মিজ (মিয়ানমার)](../my/README.md) | [চীনা (সরলীকৃত)](../zh-CN/README.md) | [চীনা (ঐতিহ্যবাহী, হংকং)](../zh-HK/README.md) | [চীনা (ঐতিহ্যবাহী, ম্যাকাও)](../zh-MO/README.md) | [চীনা (ঐতিহ্যবাহী, তাইওয়ান)](../zh-TW/README.md) | [ক্রোয়েশীয়](../hr/README.md) | [চেক](../cs/README.md) | [ড্যানিশ](../da/README.md) | [ডাচ](../nl/README.md) | [এস্তোনীয়](../et/README.md) | [ফিনিশ](../fi/README.md) | [ফরাসি](../fr/README.md) | [জার্মান](../de/README.md) | [গ্রিক](../el/README.md) | [হিব্রু](../he/README.md) | [হিন্দি](../hi/README.md) | [হাঙ্গেরীয়](../hu/README.md) | [ইন্দোনেশীয়](../id/README.md) | [ইতালীয়](../it/README.md) | [জাপানি](../ja/README.md) | [কন্নড়](../kn/README.md) | [খমের](../km/README.md) | [কোরীয়](../ko/README.md) | [লিথুয়ানীয়](../lt/README.md) | [মালয়](../ms/README.md) | [মালয়ালম](../ml/README.md) | [মারাঠি](../mr/README.md) | [নেপালি](../ne/README.md) | [নাইজেরীয় পিজিন](../pcm/README.md) | [নরওয়েজীয়](../no/README.md) | [ফারসি (ফারসি)](../fa/README.md) | [পোলিশ](../pl/README.md) | [পর্তুগিজ (ব্রাজিল)](../pt-BR/README.md) | [পর্তুগিজ (পর্তুগাল)](../pt-PT/README.md) | [পাঞ্জাবি (গুরুমুখী)](../pa/README.md) | [রোমানীয়](../ro/README.md) | [রুশ](../ru/README.md) | [সার্বীয় (সিরিলিক)](../sr/README.md) | [স্লোভাক](../sk/README.md) | [স্লোভেনীয়](../sl/README.md) | [স্প্যানিশ](../es/README.md) | [সোয়াহিলি](../sw/README.md) | [সুইডিশ](../sv/README.md) | [তাগালগ (ফিলিপিনো)](../tl/README.md) | [তামিল](../ta/README.md) | [তেলুগু](../te/README.md) | [থাই](../th/README.md) | [তুর্কি](../tr/README.md) | [ইউক্রেনীয়](../uk/README.md) | [উর্দু](../ur/README.md) | [ভিয়েতনামি](../vi/README.md)

> **স্থানীয়ভাবে ক্লোন করতে চান??**
>
> এই রিপোজিটরিতে ৫০টিরও বেশি ভাষার অনুবাদ রয়েছে, যা ডাউনলোডের আকার উল্লেখযোগ্যভাবে বাড়িয়ে দেয়। অনুবাদ ছাড়া ক্লোন করতে sparse checkout ব্যবহার করুন:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/Azure/co-op-translator.git
> cd co-op-translator
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/Azure/co-op-translator.git
> cd co-op-translator
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> এতে অনেক দ্রুত ডাউনলোডের মাধ্যমে কোর্সটি সম্পন্ন করার জন্য প্রয়োজনীয় সবকিছু পেয়ে যাবেন।
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## অবদান রাখুন

কোনো ভাষা জানেন এবং অনুবাদে সমস্যা খুঁজে পেয়েছেন? [কোডিং ছাড়াই আপনার প্রথম অবদান রাখুন](./CONTRIBUTING.md#your-first-contribution-no-coding-required) উদাহরণ শেয়ার করে অথবা প্রস্তাবিত সংশোধন পর্যালোচনা করে।

দেখুন [CONTRIBUTING.md](./CONTRIBUTING.md) ডেভেলপমেন্ট সেটআপ, কোডিং রীতি এবং পুল রিকোয়েস্টের নির্দেশনার জন্য।

[![co-op-translator-এর অবদানকারীরা](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## আচরণবিধি

এই প্রকল্পে গ্রহণ করা হয়েছে [Microsoft-এর ওপেন সোর্স আচরণবিধি](https://opensource.microsoft.com/codeofconduct/).
আরও তথ্যের জন্য দেখুন [আচরণবিধি সম্পর্কিত প্রায়শই জিজ্ঞাসিত প্রশ্নাবলি](https://opensource.microsoft.com/codeofconduct/faq/) অথবা যোগাযোগ করুন [opencode@microsoft.com](mailto:opencode@microsoft.com) অতিরিক্ত প্রশ্ন বা মন্তব্য থাকলে।

## দায়িত্বশীল AI

Microsoft আমাদের গ্রাহকদের AI পণ্য দায়িত্বশীলভাবে ব্যবহার করতে সাহায্য করতে, আমাদের অর্জিত জ্ঞান ভাগ করে নিতে এবং Transparency Notes ও Impact Assessments-এর মতো সরঞ্জামের মাধ্যমে আস্থাভিত্তিক অংশীদারিত্ব গড়ে তুলতে প্রতিশ্রুতিবদ্ধ। এসব সংস্থানের অনেকগুলো পাওয়া যাবে [https://aka.ms/RAI](https://aka.ms/RAI).
দায়িত্বশীল AI বিষয়ে Microsoft-এর দৃষ্টিভঙ্গি ন্যায্যতা, নির্ভরযোগ্যতা ও নিরাপত্তা, গোপনীয়তা ও সুরক্ষা, অন্তর্ভুক্তি, স্বচ্ছতা এবং জবাবদিহিতা—এই AI নীতিগুলোর ওপর ভিত্তি করে গড়ে উঠেছে।

এই নমুনায় ব্যবহৃত বৃহৎ-পরিসরের প্রাকৃতিক ভাষা, ছবি ও বক্তৃতার মডেলগুলো সম্ভাব্যভাবে অন্যায্য, অবিশ্বস্ত বা আপত্তিকর আচরণ করতে পারে, যার ফলে ক্ষতি হতে পারে। অনুগ্রহ করে পরামর্শ নিন [Azure OpenAI পরিষেবার স্বচ্ছতা-সংক্রান্ত নোট](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) ঝুঁকি ও সীমাবদ্ধতা সম্পর্কে অবগত হতে।

এই ঝুঁকিগুলো কমানোর সুপারিশকৃত উপায় হলো আপনার আর্কিটেকচারে এমন একটি নিরাপত্তা ব্যবস্থা অন্তর্ভুক্ত করা, যা ক্ষতিকর আচরণ শনাক্ত ও প্রতিরোধ করতে পারে। [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) অ্যাপ্লিকেশন ও পরিষেবায় ব্যবহারকারী-উৎপাদিত এবং AI-উৎপাদিত ক্ষতিকর কনটেন্ট শনাক্ত করতে সক্ষম একটি স্বতন্ত্র সুরক্ষা স্তর প্রদান করে। Azure AI Content Safety-তে টেক্সট ও ছবির API রয়েছে, যেগুলোর সাহায্যে ক্ষতিকর উপাদান শনাক্ত করা যায়। এ ছাড়া আমাদের একটি ইন্টার‌্যাক্টিভ Content Safety Studio রয়েছে, যেখানে বিভিন্ন মাধ্যমে ক্ষতিকর কনটেন্ট শনাক্ত করার নমুনা কোড দেখা, খতিয়ে দেখা এবং পরীক্ষা করে দেখা যায়। নিচের [দ্রুত শুরু করার নির্দেশিকা](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) পরিষেবাটিতে কীভাবে অনুরোধ পাঠাতে হয় তা ধাপে ধাপে দেখায়।

বিবেচনায় রাখার আরেকটি দিক হলো সামগ্রিক অ্যাপ্লিকেশন কর্মক্ষমতা। মাল্টিমোডাল ও মাল্টি-মডেল অ্যাপ্লিকেশনের ক্ষেত্রে, কর্মক্ষমতা বলতে আমরা বুঝি সিস্টেমটি আপনার এবং আপনার ব্যবহারকারীদের প্রত্যাশা অনুযায়ী কাজ করছে—যার মধ্যে ক্ষতিকর আউটপুট তৈরি না করাও অন্তর্ভুক্ত। আপনার সামগ্রিক অ্যাপ্লিকেশনের কর্মক্ষমতা মূল্যায়ন করা গুরুত্বপূর্ণ, এর মাধ্যমে [জেনারেশনের গুণমান, ঝুঁকি ও নিরাপত্তার মেট্রিক](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

আপনি আপনার ডেভেলপমেন্ট পরিবেশে AI অ্যাপ্লিকেশন মূল্যায়ন করতে পারেন [prompt flow SDK](https://microsoft.github.io/promptflow/index.html)ব্যবহার করে। একটি পরীক্ষামূলক ডেটাসেট বা লক্ষ্য নির্দিষ্ট করলে, বিল্ট-ইন ইভ্যালুয়েটর অথবা আপনার পছন্দের কাস্টম ইভ্যালুয়েটরের মাধ্যমে আপনার জেনারেটিভ AI অ্যাপ্লিকেশনের আউটপুটের পরিমাণগত পরিমাপ করা হয়। আপনার সিস্টেম মূল্যায়নের জন্য prompt flow sdk দিয়ে শুরু করতে অনুসরণ করতে পারেন [দ্রুত শুরুর নির্দেশিকা](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk)। মূল্যায়ন চালানোর পর আপনি [Azure AI Studio-তে ফলাফল দৃশ্যায়ন করতে পারবেন](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## ট্রেডমার্ক

এই প্রকল্পে প্রকল্প, পণ্য বা পরিষেবার ট্রেডমার্ক বা লোগো থাকতে পারে। Microsoft-এর ট্রেডমার্ক
বা লোগোর অনুমোদিত ব্যবহার অবশ্যই মেনে চলতে হবে
[Microsoft-এর ট্রেডমার্ক ও ব্র্যান্ড নির্দেশিকা](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
এই প্রকল্পের পরিবর্তিত সংস্করণে Microsoft-এর ট্রেডমার্ক বা লোগো এমনভাবে ব্যবহার করা যাবে না, যাতে বিভ্রান্তি তৈরি হয় বা Microsoft-এর পৃষ্ঠপোষকতার ইঙ্গিত পাওয়া যায়।
তৃতীয় পক্ষের ট্রেডমার্ক বা লোগোর যেকোনো ব্যবহার সংশ্লিষ্ট তৃতীয় পক্ষের নীতির অধীন।

## সহায়তা নিন

প্রকল্প-সংক্রান্ত সমস্যা জানাতে খুলুন [GitHub issue](https://github.com/Azure/co-op-translator/issues)। AI অ্যাপ্লিকেশন তৈরি-সংক্রান্ত প্রশ্নের জন্য Microsoft Foundry কমিউনিটি চ্যানেলগুলো ব্যবহার করুন:

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Microsoft Foundry Developer Forum](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)