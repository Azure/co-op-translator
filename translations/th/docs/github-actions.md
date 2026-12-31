# GitHub Actions

ใช้ GitHub Actions เมื่อคุณต้องการให้ repository แปลเอกสารที่มีการเปลี่ยนแปลงโดยอัตโนมัติ และเปิด pull request พร้อมไฟล์ผลลัพธ์ที่สร้างขึ้น

เริ่มต้นด้วย `GITHUB_TOKEN` การตั้งค่ามาตรฐาน รวมถึง repository ขององค์กรที่นโยบายอนุญาต ดู [การตั้งค่า GitHub App](#github-app-setup) หากองค์กรของคุณกำหนดให้ใช้ข้อมูลระบุตัวตนของ App หรือต้องการให้เวิร์กโฟลว์ปลายทางทำงานโดยอัตโนมัติ

**การแก้ไขโดยมนุษย์:** เวิร์กโฟลว์เหล่านี้จะแปลไฟล์ต้นฉบับที่เปลี่ยนแปลงใหม่ทั้งหมด และอาจเขียนทับถ้อยคำที่แก้ไขไว้ในคำแปล ตรวจสอบ PR แต่ละรายการก่อนรวมเข้ากับสาขาหลัก การคงการแก้ไขที่ยอมรับแล้วในระดับบล็อกของ Markdown ต้องผสานการทำงานแบบกำหนดเองเข้ากับ [ตัวให้บริการสถานะการแปลของ Python API](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## PR คำแปล README แรกของคุณ

เริ่มจากไฟล์ `README.md` ที่รูทหนึ่งไฟล์และภาษาเป้าหมายหนึ่งภาษา เวิร์กโฟลว์นี้แปลเฉพาะ Markdown จึงไม่จำเป็นต้องใช้ Azure AI Vision

1. คัดลอก [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([ดูเทมเพลตบน GitHub](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) ไปยัง `.github/workflows/translate-readme.yml` ใน repository ที่คุณต้องการแปล แล้ว commit ไฟล์ดังกล่าวไปยังสาขาเริ่มต้นของ repository นั้น เทมเพลตนี้ใช้ Action หลักใน `Azure/co-op-translator@main`, ซึ่งติดตั้ง CLI จาก source ref เดียวกัน ระบุ commit ที่ผ่านการตรวจสอบแล้วเพื่อให้การทำงานทำซ้ำได้
2. เปิด **การดำเนินการ > แปล README > เรียกใช้เวิร์กโฟลว์**, เลือกภาษา แล้วปล่อยให้ **แสดงตัวอย่างเท่านั้น** ถูกเลือกไว้ ตรวจสอบค่าประมาณโทเค็นในขั้นตอนแสดงตัวอย่าง การแสดงตัวอย่างจะไม่เรียกใช้ผู้ให้บริการโมเดล ไม่เขียนคำแปล และไม่สร้าง PR
3. เพิ่มข้อมูลลับสำหรับผู้ให้บริการ [ข้อความ](#prerequisites)และเปิดใช้ **อนุญาตให้ GitHub Actions สร้างและอนุมัติ pull request** ใน **การตั้งค่า > การดำเนินการ > ทั่วไป**. เทมเพลตนี้ร้องขอ `contents: write` และ `pull-requests: write` สำหรับงานนี้ คุณไม่จำเป็นต้องเปลี่ยนสิทธิ์เริ่มต้นของทุกเวิร์กโฟลว์ หากนโยบายขององค์กรปิดกั้นสิทธิ์เหล่านี้หรือการตั้งค่านี้ ให้สอบถามผู้ดูแลระบบเกี่ยวกับ [GitHub App ที่ได้รับอนุมัติ](#github-app-setup).
4. เรียกใช้เวิร์กโฟลว์อีกครั้งโดยให้ **แสดงตัวอย่างเท่านั้น** ไม่ถูกเลือก เวิร์กโฟลว์จะแสดงตัวอย่าง แปล เรียกใช้ `co-op-review --readme-only`และสร้างหรืออัปเดต PR คำแปลก็ต่อเมื่อการแปลและการตรวจสอบสำเร็จแล้วเท่านั้น สรุปเวิร์กโฟลว์มีลิงก์ไปยัง PR
5. ตรวจสอบถ้อยคำและการเปลี่ยนแปลงไฟล์ใน PR แล้วจึงรวมเข้ากับสาขาหลักเมื่อพร้อม เวิร์กโฟลว์จะไม่รวมให้อัตโนมัติ

PR มีเพียง `translations/<language>/README.md` และไฟล์ข้อมูลเมตาของภาษา ไฟล์ README ต้นฉบับจะไม่เปลี่ยนแปลง และลิงก์ไปยังเอกสารอื่นยังคงชี้ไปยังเอกสารต้นฉบับ เนื้อหา PR จะแสดงรายการไฟล์ที่เปลี่ยนแปลงและผลการตรวจสอบโครงสร้าง หากการแปลหรือการตรวจสอบล้มเหลว ให้ตรวจสอบสรุปเวิร์กโฟลว์และบันทึกของขั้นตอนที่ล้มเหลว โดยจะไม่มีการสร้าง PR หากไม่มีการเปลี่ยนแปลง ก็ไม่จำเป็นต้องสร้าง PR ใหม่

**หมายเหตุเกี่ยวกับองค์กรและ CI:** GitHub App เป็นตัวเลือก ไม่ใช่ข้อกำหนดสำหรับการเป็นเจ้าของโดยองค์กร เมื่อใช้ `GITHUB_TOKEN`เวิร์กโฟลว์ pull request สำหรับการเปิด อัปเดต หรือเปิด PR อีกครั้ง ต้องให้ผู้ใช้ที่มีสิทธิ์เขียนเลือก **อนุมัติให้เวิร์กโฟลว์ทำงาน**. โทเค็นนี้จะไม่เรียกใช้เวิร์กโฟลว์ที่เริ่มจากการ push หากต้องการ CI ปลายทางแบบไม่ต้องดูแล ให้ดู [การตั้งค่า GitHub App](#github-app-setup) และ [กฎการเรียกใช้เวิร์กโฟลว์ของ GitHub](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## ข้อกำหนดเบื้องต้น

ก่อนสร้างเวิร์กโฟลว์ ให้กำหนดค่าข้อมูลลับของบริการ AI ที่การแปลของคุณต้องใช้

การแปลข้อความต้องใช้ผู้ให้บริการโมเดลภาษาอย่างน้อยหนึ่งราย:

- Azure OpenAI: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI: `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`, รวมถึง `OPENAI_ORG_ID` และ `OPENAI_BASE_URL`
- Anthropic: `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`, รวมถึง `ANTHROPIC_BASE_URL`

การแปลรูปภาพจะใช้ GPT-6.1 Terra เป็นค่าเริ่มต้น [ตรวจสอบขั้นตอนการย้ายระบบ](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) ก่อนอัปเกรดเวิร์กโฟลว์ที่ไม่ได้ระบุ `CO_OP_TRANSLATOR_VISION_PROVIDER`กำหนดผู้ให้บริการใน `env` ของขั้นตอนการแปลเพื่อแทนที่ค่าเริ่มต้น

- `azure_document_intelligence` ใช้ `AZURE_AI_SERVICE_API_KEY` และ `AZURE_AI_SERVICE_ENDPOINT` ข้อมูลลับควบคู่กับผู้ให้บริการข้อความของคุณ
- `azure_openai` (ค่าเริ่มต้น) ใช้ข้อมูลลับของ Azure OpenAI ด้านบน ตั้งค่า `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` สำหรับการนำ Terra ไปใช้งานแบบกำหนดเอง ซึ่งแยกจากโมเดลแชต
- `azure_computer_vision` เลิกใช้งานแล้ว Image Analysis 4.0 จะยุติการให้บริการในวันที่ 25 กันยายน 2028

ดู [การกำหนดค่า](configuration.md) และ [การตั้งค่า Azure AI](azure-ai-setup.md) สำหรับรายละเอียดการกำหนดค่าในเครื่อง

## การตั้งค่ามาตรฐาน

หลังจากทดลองใช้เวิร์กโฟลว์ README แล้ว ให้ใช้การตั้งค่านี้เพื่อแปลไฟล์ Markdown ของ repository เป็นหลายภาษา ระบบจะตรวจสอบ Markdown ก่อนเปิด PR และไม่จำเป็นต้องใช้ Azure AI Vision

### ขั้นตอนที่ 1: เพิ่มข้อมูลลับของ Repository

ใน repository เป้าหมาย ให้เปิด **การตั้งค่า** > **ข้อมูลลับและตัวแปร** > **การดำเนินการ**, จากนั้นเพิ่มข้อมูลลับของผู้ให้บริการที่เวิร์กโฟลว์จะใช้

![เลือกข้อมูลลับของ Actions](../../../docs/assets/github-actions/select-setting-action.png)

### ขั้นตอนที่ 2: เปิดใช้สิทธิ์ของเวิร์กโฟลว์

เปิด **การตั้งค่า** > **การดำเนินการ** > **ทั่วไป**.

ในส่วน **สิทธิ์ของเวิร์กโฟลว์**:

1. เปิดใช้ **อนุญาตให้ GitHub Actions สร้างและอนุมัติ pull request**.
2. บันทึกการตั้งค่า

งานด้านล่างร้องขอ `contents: write` และ `pull-requests: write` อย่างชัดเจน คงสิทธิ์เริ่มต้นของเวิร์กโฟลว์ใน repository ไว้ตามเดิม หากนโยบายขององค์กรปิดกั้นการสร้าง PR ให้สอบถามผู้ดูแลระบบเกี่ยวกับ [GitHub App ที่ได้รับอนุมัติ](#github-app-setup).

### ขั้นตอนที่ 3: เพิ่มเวิร์กโฟลว์

สร้าง `.github/workflows/co-op-translator.yml`:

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

เปลี่ยน `TARGET_LANGUAGES` เป็นภาษาที่โครงการของคุณต้องการ การตรวจสอบใช้ Python API เพื่อตรวจสอบเฉพาะ Markdown ให้สอดคล้องกับขั้นตอนการแปล หากการแปลหรือการตรวจสอบเกิดข้อผิดพลาด งานจะหยุดก่อนสร้าง PR เวิร์กโฟลว์จะไม่รวม PR ให้อัตโนมัติ สำหรับ repository ขนาดใหญ่ ให้เพิ่มตัวกรอง `paths:` ใน `on.push` เพื่อให้เวิร์กโฟลว์ทำงานเฉพาะเมื่อเอกสารมีการเปลี่ยนแปลง

### ตัวเลือกเพิ่มเติม: โน้ตบุ๊กและรูปภาพ

สำหรับโน้ตบุ๊ก ให้เพิ่ม `-nb` ในคำสั่งแปล และตั้งค่า `notebook=True` ในขั้นตอนการตรวจสอบ สำหรับข้อความในรูปภาพ ให้ส่ง [ตัวเลือกผู้ให้บริการและข้อมูลลับที่จำเป็น](#prerequisites) ใน `env`ของขั้นตอนการแปล เพิ่ม `-img` ในคำสั่ง และเพิ่ม `translated_images/` ใน `add-paths`ของขั้นตอน PR ตรวจสอบรูปภาพที่แปลด้วยสายตา การตรวจสอบแบบกำหนดแน่นอนนี้ไม่ได้รับรองข้อความในรูปภาพหรือความถูกต้องทางภาษา

## การตั้งค่า GitHub App

ใช้ GitHub App ที่ได้รับอนุมัติเมื่อองค์กรของคุณกำหนดให้ใช้ข้อมูลระบุตัวตนของ App หรือเมื่อ PR ที่สร้างขึ้นต้องเรียกใช้ CI ปลายทางโดยไม่ต้องผ่านขั้นตอน `GITHUB_TOKEN` การอนุมัติ App ไม่ได้ข้ามนโยบายขององค์กร ผู้ดูแลระบบยังคงควบคุมการติดตั้งและสิทธิ์ของ App

### ขั้นตอนที่ 1: สร้างหรือติดตั้ง GitHub App

ใช้ App ที่องค์กรจัดเตรียมไว้ให้ หากมี หรือสร้าง App ที่มีสิทธิ์อ่าน/และเขียนสำหรับ **เนื้อหา** และ **Pull requests**. ติดตั้ง App ใน repository เป้าหมาย โดยขอการอนุมัติจากองค์กรตามที่จำเป็น

บันทึกข้อมูลต่อไปนี้:

- App ID
- เนื้อหาคีย์ส่วนตัว

จัดเก็บข้อมูลเหล่านี้เป็นข้อมูลลับของ repository:

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### ขั้นตอนที่ 2: สร้างโทเค็นของ App

เพิ่มขั้นตอนนี้ทันทีหน้าขั้นตอน pull request ที่มีอยู่ สำหรับเทมเพลต README ให้ใช้เงื่อนไขความสำเร็จเดียวกัน เพื่อไม่ให้มีการร้องขอโทเค็น App ในกรณีแสดงตัวอย่างหรือการแปลล้มเหลว:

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

จากนั้นเปลี่ยนเฉพาะ `token` อินพุตของขั้นตอน pull request ที่มีอยู่ให้เป็น `${{ steps.generate_token.outputs.token }}`คงเงื่อนไขความสำเร็จ สาขา เนื้อหา PR และ `add-paths` ไว้ตามเดิม โดยค่าเริ่มต้น โทเค็นจะจำกัดขอบเขตไว้ที่ repository ปัจจุบัน เมื่อปรับใช้การตั้งค่ามาตรฐานแทนเทมเพลต README ให้ละ `if` ด้านบน: เวิร์กโฟลว์ดังกล่าวใช้เงื่อนไขความสำเร็จเริ่มต้น ดังนั้นการสร้างโทเค็นและ PR จะทำงานก็ต่อเมื่อการแปลและการตรวจสอบสำเร็จแล้วเท่านั้น

ดู [Action create-github-app-token อย่างเป็นทางการ](https://github.com/actions/create-github-app-token/tree/v2) สำหรับรายละเอียดการติดตั้งและสิทธิ์ของโทเค็น

## ข้อจำกัดของ Runner

Runner ที่โฮสต์โดย GitHub มีระยะเวลาทำงานสูงสุดของงาน Repository ขนาดใหญ่หรือภาษาเป้าหมายจำนวนมากอาจใช้เวลาเกินขีดจำกัดดังกล่าว

สำหรับงานแปลขนาดใหญ่:

- แปลภาษาให้น้อยลงในแต่ละครั้ง
- ใช้แฟล็กเนื้อหา เช่น `-md`, `-nb`, หรือ `-img`.
- ใช้ runner ที่โฮสต์เอง เมื่อขนาด repository หรือความหน่วงของโมเดลทำให้ runner ที่โฮสต์ไม่น่าเชื่อถือ

## ตรวจสอบใน CI

ใช้ `co-op-review` เมื่อ pull request ควรตรวจสอบคำแปลที่สร้างขึ้นโดยไม่เรียกใช้ผู้ให้บริการ LLM หรือ Vision

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` เป็นคำสั่งตรวจสอบแบบกำหนดแน่นอนรุ่นเบต้า การตรวจสอบและสคีมาผลลัพธ์อาจมีการเปลี่ยนแปลง แต่ได้รับการออกแบบให้ปลอดภัยสำหรับ CI เพราะไม่เขียนไฟล์หรือเรียกใช้ผู้ให้บริการโมเดล