# GitHub Actions

পরিবর্তিত ডকুমেন্টেশন স্বয়ংক্রিয়ভাবে অনুবাদ করে তৈরি করা আউটপুটসহ একটি pull request খুলতে চাইলে GitHub Actions ব্যবহার করুন।

স্ট্যান্ডার্ড `GITHUB_TOKEN` সেটআপ দিয়ে শুরু করুন; নীতিমালা অনুমতি দিলে প্রতিষ্ঠানের রিপোজিটরির ক্ষেত্রেও এটি ব্যবহার করতে পারেন। দেখুন [GitHub App সেটআপ](#github-app-setup) যখন আপনার প্রতিষ্ঠানে App পরিচয় প্রয়োজন হয় অথবা স্বয়ংক্রিয় downstream workflow রান দরকার হয়।

**মানুষের করা সম্পাদনা:** এই workflow-গুলো পরিবর্তিত সোর্স ফাইল সম্পূর্ণ নতুন করে অনুবাদ করে এবং অনুবাদে সম্পাদিত শব্দচয়ন মুছে ফেলতে পারে। মার্জ করার আগে প্রতিটি PR পর্যালোচনা করুন। গৃহীত সম্পাদনা Markdown-এর ব্লক-স্তরে সংরক্ষণ করতে হলে এর সঙ্গে কাস্টম ইন্টিগ্রেশন প্রয়োজন [Python API অনুবাদ-অবস্থা প্রদানকারী](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## আপনার প্রথম README অনুবাদ PR

একটি মূল `README.md` এবং একটি লক্ষ্য ভাষা দিয়ে শুরু করুন। এই workflow শুধু Markdown অনুবাদ করে, তাই Azure AI Vision-এর প্রয়োজন নেই।

1. কপি করুন [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([GitHub-এ টেমপ্লেটটি দেখুন](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) থেকে `.github/workflows/translate-readme.yml` যে রিপোজিটরিটি অনুবাদ করতে চান, সেখানে; তারপর সেটি ওই রিপোজিটরির ডিফল্ট ব্রাঞ্চে কমিট করুন। টেমপ্লেটটি `Azure/co-op-translator@main`-এর মূল Action ব্যবহার করে, যা একই সোর্স ref থেকে CLI ইনস্টল করে। পুনরুৎপাদনযোগ্য রান নিশ্চিত করতে পর্যালোচিত একটি কমিট পিন করুন।
2. খুলুন **Actions > README অনুবাদ করুন > Workflow চালান**, একটি ভাষা বেছে নিন, এবং **শুধু প্রিভিউ** নির্বাচিত রাখুন। প্রিভিউ ধাপে টোকেনের আনুমানিক হিসাব পর্যালোচনা করুন। প্রিভিউ মডেল-প্রদানকারীকে কল করে না, অনুবাদ লেখে না বা PR তৈরি করে না।
3. একটি [টেক্সট প্রদানকারী](#prerequisites)এর জন্য সিক্রেট যোগ করুন, এবং চালু করুন **GitHub Actions-কে pull request তৈরি ও অনুমোদন করতে দিন** এর অধীনে **সেটিংস > Actions > সাধারণ**. টেমপ্লেটটি তার job-এর জন্য `contents: write` এবং `pull-requests: write` অনুমতি চায়; প্রতিটি workflow-এর ডিফল্ট অনুমতি পরিবর্তন করার দরকার নেই। প্রতিষ্ঠানের নীতিমালা যদি এই অনুমতিগুলো বা এই সেটিং বাধা দেয়, তাহলে অনুমোদিত [GitHub App](#github-app-setup).
4. workflow-টি আবার চালান, তবে **শুধু প্রিভিউ** নির্বাচনমুক্ত রাখুন। এটি প্রিভিউ করে, অনুবাদ করে, `co-op-review --readme-only`চালায় এবং অনুবাদ ও পর্যালোচনা সফল হলেই কেবল অনুবাদের PR তৈরি বা হালনাগাদ করে। Workflow-এর সারাংশে PR-এর লিংক থাকে।
5. PR-এ শব্দচয়ন ও ফাইলের পরিবর্তন পর্যালোচনা করুন, তারপর প্রস্তুত হলে মার্জ করুন। Workflow স্বয়ংক্রিয়ভাবে মার্জ করে না।

PR-এ শুধু `translations/<language>/README.md` এবং এর ভাষা-সংক্রান্ত মেটাডেটা ফাইল থাকে। সোর্স README অপরিবর্তিত থাকে, আর অন্যান্য নথির লিংক সোর্স নথিতেই নির্দেশ করে। PR-এর বিবরণে পরিবর্তিত ফাইল ও কাঠামোগত পর্যালোচনার ফল থাকে। অনুবাদ বা পর্যালোচনা ব্যর্থ হলে workflow-এর সারাংশ ও ব্যর্থ ধাপের লগ দেখুন; কোনো PR তৈরি হয় না। কোনো পরিবর্তন না থাকলে নতুন PR-এর প্রয়োজন নেই।

**প্রতিষ্ঠান ও CI-সংক্রান্ত নোট:** GitHub App ঐচ্ছিক; প্রতিষ্ঠানের মালিকানার কারণে এটি বাধ্যতামূলক নয়। `GITHUB_TOKEN`ব্যবহার করলে, PR খোলা, হালনাগাদ বা পুনরায় খোলার pull-request workflow চালাতে write access-সহ কোনো ব্যবহারকারীকে নির্বাচন করতে হবে **Workflow চালানোর অনুমোদন দিন**. এই টোকেন দিয়ে push workflow চালু হয় না। তত্ত্বাবধানহীন downstream CI-এর জন্য দেখুন [GitHub App সেটআপ](#github-app-setup) এবং GitHub-এর [workflow চালুর নিয়মাবলি](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## পূর্বশর্ত

Workflow তৈরি করার আগে, অনুবাদ চালানোর জন্য প্রয়োজনীয় AI পরিষেবার সিক্রেট কনফিগার করুন।

টেক্সট অনুবাদের জন্য একটি ভাষা মডেল প্রদানকারী প্রয়োজন:

- Azure OpenAI: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI: `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`এর পাশাপাশি ঐচ্ছিক `OPENAI_ORG_ID` এবং `OPENAI_BASE_URL`
- Anthropic: `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`এর পাশাপাশি ঐচ্ছিক `ANTHROPIC_BASE_URL`

ছবির অনুবাদের জন্য ডিফল্টভাবে GPT-6.1 Terra ব্যবহার করা হয়। [মাইগ্রেশনের ধাপগুলো দেখুন](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) যেসব workflow-তে `CO_OP_TRANSLATOR_VISION_PROVIDER`বাদ দেওয়া হয়েছে, সেগুলো আপগ্রেড করার আগে। অনুবাদের ধাপে প্রদানকারী নির্দিষ্ট করুন `env` এটি পরিবর্তন করতে।

- `azure_document_intelligence` ব্যবহার করে `AZURE_AI_SERVICE_API_KEY` এবং `AZURE_AI_SERVICE_ENDPOINT` আপনার টেক্সট প্রদানকারীর পাশাপাশি সিক্রেটগুলো।
- `azure_openai` (ডিফল্ট) উপরের Azure OpenAI সিক্রেটগুলো ব্যবহার করে। চ্যাট মডেল থেকে আলাদা কোনো কাস্টম Terra ডিপ্লয়মেন্ট নির্দিষ্ট করুন `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` এর জন্য।
- `azure_computer_vision` অপ্রচলিত। Image Analysis 4.0-এর পরিষেবা ২৫ সেপ্টেম্বর, ২০২৮-এ বন্ধ হবে।

দেখুন [কনফিগারেশন](configuration.md) এবং [Azure AI সেটআপ](azure-ai-setup.md) স্থানীয় কনফিগারেশনের বিস্তারিত জানতে।

## স্ট্যান্ডার্ড সেটআপ

README workflow ব্যবহার করে দেখার পর, কোনো রিপোজিটরির Markdown ফাইলগুলোকে একাধিক ভাষায় অনুবাদ করতে এই সেটআপ ব্যবহার করুন। এটি PR খোলার আগে Markdown পর্যালোচনা চালায় এবং Azure AI Vision-এর প্রয়োজন হয় না।

### ধাপ ১: রিপোজিটরির সিক্রেট যোগ করুন

লক্ষ্য রিপোজিটরিতে খুলুন **সেটিংস** > **সিক্রেট ও ভেরিয়েবল** > **Actions**, তারপর workflow-তে ব্যবহৃত হবে এমন প্রদানকারীর সিক্রেটগুলো যোগ করুন।

![Actions secrets নির্বাচন করুন](../../../docs/assets/github-actions/select-setting-action.png)

### ধাপ ২: Workflow-এর অনুমতি চালু করুন

খুলুন **সেটিংস** > **Actions** > **সাধারণ**.

এর অধীনে **Workflow-এর অনুমতি**:

1. চালু করুন **GitHub Actions-কে pull request তৈরি ও অনুমোদন করতে দিন**.
2. সেটিংটি সংরক্ষণ করুন।

নিচের job-টি স্পষ্টভাবে `contents: write` এবং `pull-requests: write` অনুমতি চায়। রিপোজিটরির ডিফল্ট workflow অনুমতি অপরিবর্তিত রাখুন। প্রতিষ্ঠানের নীতিমালা PR তৈরি করতে বাধা দিলে, প্রশাসকের কাছে অনুমোদিত [GitHub App](#github-app-setup).

### ধাপ ৩: Workflow যোগ করুন

তৈরি করুন `.github/workflows/co-op-translator.yml`:

```yaml
name: Co-op Translator

on:
  push:
    branches:
      - main

jobs:
  co-op-translator:
    runs-on: ubuntu-latest
    env:
      TARGET_LANGUAGES: "es fr de"

    permissions:
      contents: write
      pull-requests: write

    steps:
      - name: Checkout repository
        uses: actions/checkout@v4
        with:
          fetch-depth: 0

      - name: Set up Python
        uses: actions/setup-python@v7
        with:
          python-version: "3.11"

      - name: Install Co-op Translator
        run: |
          python -m pip install --upgrade pip
          pip install co-op-translator

      - name: Run Co-op Translator
        env:
          PYTHONIOENCODING: utf-8
          AZURE_OPENAI_API_KEY: ${{ secrets.AZURE_OPENAI_API_KEY }}
          AZURE_OPENAI_ENDPOINT: ${{ secrets.AZURE_OPENAI_ENDPOINT }}
          AZURE_OPENAI_MODEL_NAME: ${{ secrets.AZURE_OPENAI_MODEL_NAME }}
          AZURE_OPENAI_CHAT_DEPLOYMENT_NAME: ${{ secrets.AZURE_OPENAI_CHAT_DEPLOYMENT_NAME }}
          AZURE_OPENAI_API_VERSION: ${{ secrets.AZURE_OPENAI_API_VERSION }}
          OPENAI_API_KEY: ${{ secrets.OPENAI_API_KEY }}
          OPENAI_ORG_ID: ${{ secrets.OPENAI_ORG_ID }}
          OPENAI_CHAT_MODEL_ID: ${{ secrets.OPENAI_CHAT_MODEL_ID }}
          OPENAI_BASE_URL: ${{ secrets.OPENAI_BASE_URL }}
          ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
          ANTHROPIC_MODEL: ${{ secrets.ANTHROPIC_MODEL }}
          ANTHROPIC_BASE_URL: ${{ secrets.ANTHROPIC_BASE_URL }}
        run: |
          translate -l "$TARGET_LANGUAGES" -md -y

      - name: Review Markdown translations
        run: |
          python - <<'PY'
          import os
          from co_op_translator.api import run_review

          run_review(
              language_codes=os.environ["TARGET_LANGUAGES"].split(),
              markdown=True,
              notebook=False,
              output_format="github",
          )
          PY

      - name: Create Pull Request with translations
        uses: peter-evans/create-pull-request@v5
        with:
          token: ${{ secrets.GITHUB_TOKEN }}
          commit-message: "Update translations via Co-op Translator"
          title: "Update translations via Co-op Translator"
          body: |
            This PR updates translations for recent changes to the main branch.
            Markdown structure, freshness, and local links were reviewed.
            Review translation wording before merging.

            Generated by Co-op Translator.
          branch: update-translations
          base: main
          labels: translation, automated-pr
          delete-branch: true
          add-paths: |
            translations/
```

পরিবর্তন করুন `TARGET_LANGUAGES` আপনার প্রকল্পের প্রয়োজনীয় ভাষাগুলোতে। পর্যালোচনায় Python API ব্যবহার করে শুধু Markdown পরীক্ষা করা হয়, যা অনুবাদ ধাপের সঙ্গে মেলে। অনুবাদ বা পর্যালোচনায় ত্রুটি হলে PR তৈরির আগেই job থেমে যায়। Workflow স্বয়ংক্রিয়ভাবে PR মার্জ করে না। বড় রিপোজিটরির জন্য একটি `paths:` ফিল্টার যোগ করুন `on.push` যাতে workflow শুধু ডকুমেন্টেশন পরিবর্তিত হলেই চলে।

### ঐচ্ছিক: নোটবুক ও ছবি

নোটবুকের জন্য যোগ করুন `-nb` অনুবাদ কমান্ডে এবং নির্দিষ্ট করুন `notebook=True` পর্যালোচনা ধাপে। ছবির টেক্সটের জন্য, [প্রদানকারী নির্বাচক ও প্রয়োজনীয় সিক্রেটগুলো](#prerequisites) অনুবাদের ধাপে দিন `env`, কমান্ডে যোগ করুন `-img` এবং PR ধাপে যোগ করুন `translated_images/` এর জন্য `add-paths`। অনূদিত ছবিগুলো দেখে পর্যালোচনা করুন; নির্ধারিত পর্যালোচনা ছবির টেক্সট বা ভাষাগত নির্ভুলতার নিশ্চয়তা দেয় না।

## GitHub App সেটআপ

আপনার প্রতিষ্ঠানে App পরিচয় আবশ্যক হলে, অথবা তৈরি করা PR থেকে downstream CI চালানোর জন্য `GITHUB_TOKEN` অনুমোদন ধাপের দরকার না হলে অনুমোদিত GitHub App ব্যবহার করুন। App প্রতিষ্ঠানের নীতিমালা এড়িয়ে যেতে পারে না; প্রশাসকেরাই এর ইনস্টলেশন ও অনুমতি নিয়ন্ত্রণ করেন।

### ধাপ ১: GitHub App তৈরি বা ইনস্টল করুন

সম্ভব হলে প্রতিষ্ঠানের দেওয়া বিদ্যমান App ব্যবহার করুন, অথবা এমন অনুমতি দিয়ে একটি তৈরি করুন যাতে/লেখার অনুমতি আছে **বিষয়বস্তু** এবং **Pull request**. । প্রয়োজনীয় প্রতিষ্ঠানের অনুমোদন নিয়ে লক্ষ্য রিপোজিটরিতে এটি ইনস্টল করুন।

নথিভুক্ত করুন:

- App ID
- প্রাইভেট কী-এর বিষয়বস্তু

এগুলো রিপোজিটরির সিক্রেট হিসেবে সংরক্ষণ করুন:

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### ধাপ ২: App টোকেন তৈরি করুন

বিদ্যমান pull request ধাপের ঠিক আগে এই ধাপটি যোগ করুন। README টেমপ্লেটের জন্য একই success condition ব্যবহার করুন, যাতে প্রিভিউ বা ব্যর্থ অনুবাদের ক্ষেত্রে App টোকেনের অনুরোধ না করা হয়:

```yaml
      - name: Authenticate GitHub App
        id: generate_token
        if: ${{ !inputs.preview && steps.translate.outcome == 'success' && steps.review.outcome == 'success' }}
        uses: actions/create-github-app-token@v2
        with:
          app-id: ${{ secrets.GH_APP_ID }}
          private-key: ${{ secrets.GH_APP_PRIVATE_KEY }}
          permission-contents: write
          permission-pull-requests: write
```

এরপর বিদ্যমান pull request ধাপের শুধু `token` ইনপুটটি পরিবর্তন করে `${{ steps.generate_token.outputs.token }}`করুন। এর success condition, ব্রাঞ্চ, PR-এর বিবরণ এবং `add-paths` অপরিবর্তিত রাখুন। ডিফল্টভাবে টোকেনটি বর্তমান রিপোজিটরির মধ্যেই সীমাবদ্ধ থাকে। README টেমপ্লেটের বদলে স্ট্যান্ডার্ড সেটআপে এটি ব্যবহার করলে, ওপরের `if` বাদ দিন: ওই workflow ডিফল্ট success condition ব্যবহার করে, তাই অনুবাদ ও পর্যালোচনা সফল হলেই কেবল টোকেন তৈরি এবং PR তৈরি হয়।

দেখুন [অফিশিয়াল create-github-app-token Action](https://github.com/actions/create-github-app-token/tree/v2) ইনস্টলেশন ও টোকেনের অনুমতি সম্পর্কে জানতে।

## রানারের সীমাবদ্ধতা

GitHub-hosted রানারের job চালানোর সর্বোচ্চ সময়সীমা আছে। বড় রিপোজিটরি বা অনেক লক্ষ্য ভাষার ক্ষেত্রে এই সীমা পেরিয়ে যেতে পারে।

বড় অনুবাদ কাজের জন্য:

- প্রতি রানে কম ভাষা অনুবাদ করুন।
- এর মতো কনটেন্ট ফ্ল্যাগ ব্যবহার করুন `-md`, `-nb`অথবা `-img`.
- রিপোজিটরির আকার বা মডেলের প্রতিক্রিয়া-সময়ের কারণে hosted runner অবিশ্বস্ত হলে self-hosted runner ব্যবহার করুন।

## CI-তে পর্যালোচনা

ব্যবহার করুন `co-op-review` যখন pull request-এ LLM বা Vision প্রদানকারীকে কল না করেই তৈরি করা অনুবাদ যাচাই করা দরকার।

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` একটি বিটা পর্যায়ের নির্ধারিত পর্যালোচনা কমান্ড। এর পরীক্ষা ও আউটপুট স্কিমা পরিবর্তিত হতে পারে, তবে CI-তে নিরাপদভাবে ব্যবহারের জন্য এটি তৈরি করা হয়েছে, কারণ এটি কোনো ফাইল লেখে না বা মডেল প্রদানকারীকে কল করে না।