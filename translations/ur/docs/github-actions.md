# GitHub Actions

GitHub Actions استعمال کریں جب آپ چاہتے ہوں کہ ریپوزٹری تبدیل شدہ دستاویزات کا خودکار ترجمہ کرے اور تیار شدہ نتائج کے ساتھ پل ریکویسٹ کھولے۔

معیاری `GITHUB_TOKEN` سیٹ اپ سے آغاز کریں، بشمول ایسی تنظیمی ریپوزٹریز کے جہاں پالیسی اس کی اجازت دیتی ہو۔ دیکھیں [GitHub App سیٹ اپ](#github-app-setup) جب آپ کی تنظیم کو App کی شناخت درکار ہو یا آپ کو خودکار طور پر بعد کے ورک فلو چلانے ہوں۔

**انسانی ترامیم:** یہ ورک فلو تبدیل شدہ ماخذ فائلوں کا مکمل دوبارہ ترجمہ کرتے ہیں اور ان کے ترجموں میں کی گئی ترامیم کو اووررائٹ کر سکتے ہیں۔ ہر PR کو ضم کرنے سے پہلے اس کا جائزہ لیں۔ Markdown میں قبول شدہ ترامیم کو بلاک کی سطح پر برقرار رکھنے کے لیے [Python API ترجمہ حالت فراہم کنندہ](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## آپ کی پہلی README ترجمہ PR

ایک روٹ `README.md` اور ایک ہدفی زبان سے آغاز کریں۔ یہ ورک فلو صرف Markdown کا ترجمہ کرتا ہے، لہٰذا Azure AI Vision درکار نہیں۔

1. کاپی کریں [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([GitHub پر ٹیمپلیٹ دیکھیں](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) اسے `.github/workflows/translate-readme.yml` اس ریپوزٹری میں رکھیں جس کا آپ ترجمہ کرنا چاہتے ہیں، اور اسے اس ریپوزٹری کی ڈیفالٹ برانچ میں کمٹ کریں۔ ٹیمپلیٹ روٹ Action کو استعمال کرتا ہے `Azure/co-op-translator@main`، جو اسی ماخذ ریف سے CLI انسٹال کرتا ہے۔ قابلِ تکرار رنز کے لیے نظرثانی شدہ کمٹ پن کریں۔
2. کھولیں **Actions > README کا ترجمہ کریں > ورک فلو چلائیں**, زبان منتخب کریں، اور **صرف پیش نظارہ** منتخب رہنے دیں۔ پیش نظارہ مرحلے میں ٹوکن کے تخمینے کا جائزہ لیں۔ پیش نظارہ ماڈل فراہم کنندگان کو کال نہیں کرتا، ترجمے نہیں لکھتا، اور PR نہیں بناتا۔
3. کسی ایک کے راز شامل کریں [متنی فراہم کنندہ](#prerequisites)، اور فعال کریں **GitHub Actions کو پل ریکویسٹ بنانے اور منظور کرنے کی اجازت دیں** کے تحت **ترتیبات > Actions > عمومی**. ٹیمپلیٹ اپنے جاب کے لیے `contents: write` اور `pull-requests: write` کی درخواست کرتا ہے؛ آپ کو ہر ورک فلو کی ڈیفالٹ اجازتیں تبدیل کرنے کی ضرورت نہیں۔ اگر تنظیمی پالیسی ان اجازتوں یا اس ترتیب کو روکتی ہے تو منتظم سے منظور شدہ کے بارے میں پوچھیں [GitHub App](#github-app-setup).
4. ورک فلو دوبارہ چلائیں، اس بار **صرف پیش نظارہ** غیر منتخب ہو۔ یہ پیش نظارہ کرتا، ترجمہ کرتا، `co-op-review --readme-only`چلاتا، اور ترجمہ اور جائزہ کامیاب ہونے کے بعد ہی ترجمے کی PR بناتا یا اپ ڈیٹ کرتا ہے۔ ورک فلو کا خلاصہ PR کا لنک دیتا ہے۔
5. PR میں عبارت اور فائل کی تبدیلیوں کا جائزہ لیں، پھر تیار ہونے پر ضم کریں۔ ورک فلو خودکار طور پر ضم نہیں کرتا۔

PR میں صرف `translations/<language>/README.md` اور اس کی زبان کی میٹا ڈیٹا فائل شامل ہے۔ ماخذ README میں تبدیلی نہیں ہوتی، اور دوسری دستاویزات کے لنکس ماخذ دستاویزات ہی کی طرف جاتے ہیں۔ PR کی تفصیل میں تبدیل شدہ فائلیں اور ساختی جائزے کے نتائج درج ہوتے ہیں۔ اگر ترجمہ یا جائزہ ناکام ہو تو ورک فلو کے خلاصے اور ناکام مرحلے کے لاگز دیکھیں؛ کوئی PR نہیں بنتی۔ اگر کوئی تبدیلی نہ ہو تو نئی PR کی ضرورت نہیں۔

**تنظیم اور CI سے متعلق نوٹ:** GitHub App اختیاری ہے، تنظیمی ملکیت کی شرط نہیں۔ `GITHUB_TOKEN`کے ساتھ، PR کھولنے، اپ ڈیٹ کرنے یا دوبارہ کھولنے والے ورک فلو کے لیے تحریری رسائی رکھنے والے صارف کو منتخب کرنا ہوگا **ورک فلو چلانے کی منظوری دیں**. اس ٹوکن سے پُش ورک فلو متحرک نہیں ہوتے۔ بغیر نگرانی کے بعد کے CI کے لیے دیکھیں [GitHub App سیٹ اپ](#github-app-setup) اور GitHub کے [ورک فلو ٹرگر کرنے کے قواعد](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## پیشگی تقاضے

ورک فلو بنانے سے پہلے، اپنے ترجمے کے رن کے لیے درکار AI سروس کے راز ترتیب دیں۔

متن کے ترجمے کے لیے ایک زبان کا ماڈل فراہم کنندہ درکار ہے:

- Azure OpenAI: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI: `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`، اور اختیاری `OPENAI_ORG_ID` اور `OPENAI_BASE_URL`
- Anthropic: `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`، اور اختیاری `ANTHROPIC_BASE_URL`

تصویر کا ترجمہ بطور ڈیفالٹ GPT-6.1 Terra استعمال کرتا ہے۔ [ورک فلو اپ گریڈ کرنے سے پہلے منتقلی کے مراحل](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) دیکھیں، اگر ان میں `CO_OP_TRANSLATOR_VISION_PROVIDER`شامل نہ ہو۔ فراہم کنندہ تبدیل کرنے کے لیے ترجمے کے مرحلے میں اسے مقرر کریں `env` ۔

- `azure_document_intelligence` استعمال کرتا ہے `AZURE_AI_SERVICE_API_KEY` اور `AZURE_AI_SERVICE_ENDPOINT` کے راز آپ کے متنی فراہم کنندہ کے ساتھ۔
- `azure_openai` (ڈیفالٹ) اوپر دیے گئے Azure OpenAI کے راز استعمال کرتا ہے۔ چیٹ ماڈل سے الگ حسبِ ضرورت Terra تعیناتی کے لیے مقرر کریں `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` ۔
- `azure_computer_vision` متروک ہے۔ Image Analysis 4.0، 25 ستمبر 2028 کو ریٹائر ہو رہا ہے۔

دیکھیں [ترتیب](configuration.md) اور [Azure AI سیٹ اپ](azure-ai-setup.md) مقامی ترتیب کی تفصیلات کے لیے۔

## معیاری سیٹ اپ

README ورک فلو آزمانے کے بعد، ریپوزٹری کی Markdown فائلوں کو متعدد زبانوں میں ترجمہ کرنے کے لیے یہ سیٹ اپ استعمال کریں۔ یہ PR کھولنے سے پہلے Markdown کا جائزہ چلاتا ہے اور اسے Azure AI Vision کی ضرورت نہیں۔

### مرحلہ 1: ریپوزٹری کے راز شامل کریں

اپنی ہدفی ریپوزٹری میں کھولیں **ترتیبات** > **راز اور متغیرات** > **Actions**, پھر وہ فراہم کنندہ راز شامل کریں جنہیں آپ کا ورک فلو استعمال کرے گا۔

![Actions کے راز منتخب کریں](../../../docs/assets/github-actions/select-setting-action.png)

### مرحلہ 2: ورک فلو کی اجازتیں فعال کریں

کھولیں **ترتیبات** > **Actions** > **عمومی**.

کے تحت **ورک فلو کی اجازتیں**:

1. فعال کریں **GitHub Actions کو پل ریکویسٹ بنانے اور منظور کرنے کی اجازت دیں**.
2. ترتیب محفوظ کریں۔

نیچے دیا گیا جاب درخواست کرتا ہے `contents: write` اور `pull-requests: write` کی واضح طور پر۔ ریپوزٹری کی ڈیفالٹ ورک فلو اجازتیں تبدیل نہ کریں۔ اگر تنظیمی پالیسی PR بنانے سے روکتی ہے تو منتظم سے منظور شدہ کے بارے میں پوچھیں [GitHub App](#github-app-setup).

### مرحلہ 3: ورک فلو شامل کریں

بنائیں `.github/workflows/co-op-translator.yml`:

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

تبدیل کریں `TARGET_LANGUAGES` اپنے پروجیکٹ کی مطلوبہ زبانوں کے مطابق۔ جائزہ Python API کے ذریعے صرف Markdown فائلیں جانچتا ہے، جو ترجمے کے مرحلے سے مطابقت رکھتا ہے۔ ترجمے یا جائزے کی خرابی PR بننے سے پہلے جاب روک دیتی ہے۔ ورک فلو PR کو خودکار طور پر ضم نہیں کرتا۔ بڑی ریپوزٹریز کے لیے، ایک `paths:` فلٹر شامل کریں `on.push` تاکہ ورک فلو صرف دستاویزات میں تبدیلی ہونے پر چلے۔

### اختیاری: نوٹ بکس اور تصاویر

نوٹ بکس کے لیے، ترجمے کی کمانڈ میں شامل کریں `-nb` اور جائزے کے مرحلے میں مقرر کریں `notebook=True` تصویر کے متن کے لیے، [فراہم کنندہ منتخب کرنے والا آپشن اور مطلوبہ راز](#prerequisites) ترجمے کے مرحلے میں دیں `env`، شامل کریں `-img` کمانڈ میں، اور شامل کریں `translated_images/` PR مرحلے کے `add-paths`میں۔ ترجمہ شدہ تصاویر کا بصری طور پر جائزہ لیں؛ قطعی جائزہ تصویر کے متن یا لسانی درستگی کی تصدیق نہیں کرتا۔

## GitHub App سیٹ اپ

منظور شدہ GitHub App استعمال کریں جب آپ کی تنظیم کو App کی شناخت درکار ہو، یا جب تیار کردہ PR کو بعد کے CI کو متحرک کرنا ہو، بغیر `GITHUB_TOKEN` منظوری کے مرحلے کے۔ App تنظیمی پالیسی سے بچنے کا راستہ نہیں؛ منتظمین اب بھی اس کی تنصیب اور اجازتوں کو کنٹرول کرتے ہیں۔

### مرحلہ 1: GitHub App بنائیں یا انسٹال کریں

اگر دستیاب ہو تو تنظیم کی فراہم کردہ موجودہ App استعمال کریں، یا ایسی App بنائیں جسے/پر پڑھنے اور **Contents** اور **Pull requests**. کی لکھنے کی رسائی حاصل ہو۔ مطلوبہ تنظیمی منظوری کے ساتھ اسے ہدفی ریپوزٹری پر انسٹال کریں۔

درج کریں:

- App ID
- نجی کلید کا مواد

انہیں ریپوزٹری کے رازوں کے طور پر محفوظ کریں:

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### مرحلہ 2: App ٹوکن بنائیں

یہ مرحلہ موجودہ پل ریکویسٹ مرحلے سے فوراً پہلے شامل کریں۔ README ٹیمپلیٹ کے لیے، کامیابی کی وہی شرط استعمال کریں تاکہ پیش نظارے اور ناکام ترجمے App ٹوکن کی درخواست نہ کریں:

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

پھر صرف موجودہ پل ریکویسٹ مرحلے کے `token` اِن پٹ کو تبدیل کرکے `${{ steps.generate_token.outputs.token }}`کریں۔ اس کی کامیابی کی شرط، برانچ، PR کی تفصیل، اور `add-paths` کو جوں کا توں رکھیں۔ بطور ڈیفالٹ ٹوکن صرف موجودہ ریپوزٹری تک محدود ہوتا ہے۔ README ٹیمپلیٹ کے بجائے معیاری سیٹ اپ میں تبدیلی کرتے وقت، اوپر والا `if` حذف کریں: یہ ورک فلو کامیابی کی ڈیفالٹ شرط استعمال کرتا ہے، اس لیے ٹوکن بنانا اور PR بنانا صرف ترجمہ اور جائزہ کامیاب ہونے کے بعد ہوتا ہے۔

سرکاری [create-github-app-token Action](https://github.com/actions/create-github-app-token/tree/v2) تنصیب اور ٹوکن کی اجازتوں کے لیے دیکھیں۔

## رنر کی حدود

GitHub کے میزبانی شدہ رنرز میں جاب کے دورانیے کی زیادہ سے زیادہ حد ہوتی ہے۔ بڑی ریپوزٹریز یا متعدد ہدفی زبانوں کے باعث یہ حد عبور ہو سکتی ہے۔

ترجمے کے بڑے کاموں کے لیے:

- ہر رن میں کم زبانوں کا ترجمہ کریں۔
- مواد کے ایسے فلیگ استعمال کریں جیسے `-md`, `-nb`، یا `-img`.
- جب ریپوزٹری کے حجم یا ماڈل کی تاخیر سے میزبانی شدہ رنرز ناقابلِ اعتماد ہو جائیں تو خود میزبانی والا رنر استعمال کریں۔

## CI میں جائزہ

استعمال کریں `co-op-review` جب پل ریکویسٹ میں LLM یا Vision فراہم کنندگان کو کال کیے بغیر تیار شدہ ترجموں کی توثیق کرنی ہو۔

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` بیٹا مرحلے کی قطعی جائزہ کمانڈ ہے۔ اس کی جانچیں اور آؤٹ پٹ اسکیما تبدیل ہو سکتے ہیں، تاہم اسے CI کے لیے محفوظ بنایا گیا ہے کیونکہ یہ فائلیں نہیں لکھتا اور ماڈل فراہم کنندگان کو کال نہیں کرتا۔