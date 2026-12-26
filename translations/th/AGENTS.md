# AGENTS.md

## ภาพรวมโปรเจกต์

Co‑op Translator เป็นเครื่องมือบรรทัดคำสั่ง Python และเวิร์กโฟลว์ GitHub Actions สำหรับแปลไฟล์ Markdown, Jupyter notebooks และข้อความในรูปภาพเป็นหลายภาษา โดยจัดระเบียบผลลัพธ์ไว้ในโฟลเดอร์ตามภาษาและซิงค์คำแปลให้สอดคล้องกับเนื้อหาต้นฉบับ โปรเจกต์นี้มีโครงสร้างเป็นไลบรารีที่จัดการด้วย Poetry พร้อมจุดเริ่มต้น CLI

### ภาพรวมสถาปัตยกรรม

- จุดเริ่มต้น CLI (`translate`, `migrate-links`, `evaluate`) เรียกใช้ CLI แบบรวมศูนย์ ซึ่งส่งต่อไปยังกระบวนการแปล การย้ายลิงก์ และการประเมินผล
- ตัวโหลดการกำหนดค่าอ่าน `.env` และตรวจหา LLM provider โดยอัตโนมัติ (Azure OpenAI หรือ OpenAI) และหากร้องขอ ก็จะใช้ provider สำหรับการแปลรูปภาพที่กำหนดค่าไว้
- แกนการแปลจัดการ Markdown และ notebooks; ไปป์ไลน์ด้านภาพจะดึงข้อความจากรูปภาพเมื่อใช้ `-img` แล้ว
- ผลลัพธ์จะจัดระเบียบไว้ใน `translations/<lang>/` สำหรับข้อความ และ `translated_images/` สำหรับรูปภาพ โดยคงโครงสร้างเดิมไว้

### เทคโนโลยีและเฟรมเวิร์กหลัก

- Python 3.11–3.14, Poetry สำหรับการจัดแพ็กเกจ
- CLI: `click`
- LLM/SDK สำหรับ AI: Azure OpenAI, OpenAI, Semantic Kernel, Microsoft Agent Framework
- การประมวลผลภาพ: Azure AI Vision, Document Intelligence Read หรือ Azure OpenAI
- HTTP และข้อมูล: `httpx`, `pydantic`
- การจัดการภาพ: `pillow`, `opencv-python`, `matplotlib`
- เครื่องมือ: `pytest`, `black`, `ruff`

## คำสั่งตั้งค่า

### ข้อกำหนดเบื้องต้น

- Python 3.11–3.14
- การสมัครใช้งาน Azure (ไม่บังคับ สำหรับบริการ Azure AI)
- การเข้าถึงอินเทอร์เน็ตสำหรับ LLM/API สำหรับการประมวลผลภาพ (เช่น Azure OpenAI/OpenAI, Azure AI Vision)

### ตัวเลือก A: Poetry (แนะนำ)

```bash
# From repository root
pip install poetry
poetry install

# Run any command via Poetry
poetry run translate --help
```

### ตัวเลือก B: pip/venv

```bash
# Create & activate virtual environment
python -m venv .venv
# Windows
.venv\\Scripts\\activate
# Linux/macOS
# source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# (Optional) Editable install for local development
pip install -e .
```

## การใช้งานสำหรับผู้ใช้ทั่วไป

### Docker (อิมเมจที่เผยแพร่แล้ว)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

หมายเหตุ:
- จุดเริ่มต้นเริ่มต้นคือ `translate`แทนที่ด้วย `--entrypoint migrate-links` สำหรับการย้ายลิงก์
- ตรวจสอบให้แน่ใจว่าการมองเห็นแพ็กเกจ GHCR ตั้งค่าเป็น Public เพื่อให้ดึงอิมเมจได้โดยไม่ระบุตัวตน

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### การกำหนดค่าสภาพแวดล้อม

สร้างไฟล์ `.env` ไว้ที่รากของ repository และระบุข้อมูลรับรอง/endpoint สำหรับโมเดลภาษาที่เลือก และ (เลือกได้) บริการประมวลผลภาพ โปรดดู `docs/azure-ai-setup.md`.

### ตัวแปรสภาพแวดล้อมที่จำเป็น

ต้องกำหนดค่า LLM provider อย่างน้อยหนึ่งรายการ หากต้องการแปลรูปภาพ ให้กำหนดค่า vision provider

- Azure OpenAI (การแปลข้อความ):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (ตัวเลือกอื่นสำหรับการแปลข้อความ):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (ไม่บังคับ)
  - `OPENAI_CHAT_MODEL_ID` (จำเป็นเมื่อใช้ OpenAI provider)
  - `OPENAI_BASE_URL` (ไม่บังคับ; ค่าเริ่มต้นคือ `https://api.openai.com/v1`)

- เลือก provider สำหรับการแปลรูปภาพเมื่อใช้ `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (ค่าเริ่มต้น) ใช้ GPT-6.1 Terra บน Azure OpenAI สำหรับทั้งการรู้จำและการแปล โดยต้องใช้อินพุตรูปภาพ, JSON mode และระดับการให้เหตุผลต่ำ ไม่ต้องระบุข้อมูลรับรอง OCR แยกต่างหากในโหมดนี้
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` เลือก Document Intelligence Read (`2024-11-30`)เฉพาะเมื่อระบุ `azure_computer_vision` จะใช้ Image Analysis ที่เลิกใช้แล้ว
  - `AZURE_AI_SERVICE_API_KEY` (แนะนำ) หรือแบบเดิม `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

ตัวอย่าง `.env` ส่วนโค้ด:

```bash
# Custom Terra deployment for image translation
AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME="<your-terra-deployment>"

# Azure OpenAI (primary option)
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<your-azure-openai>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"

# OpenAI (alternative option)
OPENAI_API_KEY="..."
OPENAI_ORG_ID="..."            # optional
OPENAI_CHAT_MODEL_ID="gpt-4o"   # required when using OpenAI
OPENAI_BASE_URL="https://api.openai.com/v1" # optional
```

หมายเหตุ:

- เครื่องมือจะตรวจหา LLM provider ที่พร้อมใช้งานโดยอัตโนมัติ ให้กำหนดค่า Azure OpenAI หรือ OpenAI อย่างใดอย่างหนึ่ง
- การทำ OCR แยกต่างหากต้องใช้ทั้ง `AZURE_AI_SERVICE_API_KEY` และ `AZURE_AI_SERVICE_ENDPOINT`.
- CLI จะแจ้งข้อผิดพลาดอย่างชัดเจนหากไม่มีตัวแปรที่จำเป็น

## เวิร์กโฟลว์การพัฒนา

- ซอร์สโค้ดอยู่ใน `src/co_op_translator`; การทดสอบอยู่ใน `tests/`.
- CLI หลัก (ติดตั้งผ่านจุดเริ่มต้น):

```bash
# Translate content to one or more languages (space‑separated codes)
translate -l "fr es de"

# Restrict by content type
translate -l "ja" -md            # only Markdown
translate -l "ko" -nb            # only notebooks
translate -l "zh" -md -img       # Markdown + images

# Update links in previously translated notebooks/Markdown
migrate-links -l "all" -y
```

ดูเอกสารการใช้งานเพิ่มเติมได้ที่ `docs/`.

## คำแนะนำในการทดสอบ

เรียกใช้การทดสอบจากรากของ repository การทดสอบบางรายการอาจต้องใช้ข้อมูลรับรอง API; ข้ามการทดสอบเหล่านั้นได้หากจำเป็น

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

ความครอบคลุมโค้ด (coverage) แบบไม่บังคับ (ต้องใช้ `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## แนวทางรูปแบบโค้ด

- ตัวจัดรูปแบบ: Black (กำหนดค่าไว้ใน `pyproject.toml`, ความยาวบรรทัด 88)
- ตัวตรวจสอบโค้ด: Ruff (กำหนดค่าไว้ใน `pyproject.toml`, ความยาวบรรทัด 120)
- ตรวจสอบชนิดข้อมูล: mypy (มีการกำหนดค่าไว้; เปิดใช้งานหากติดตั้งแล้ว)

คำสั่ง:

```bash
# Via Poetry
poetry run black .
poetry run ruff check .
poetry run ruff check . --fix   # safe auto‑fixes

# Or with global tools
black .
ruff check .
```

จัดระเบียบซอร์ส Python ไว้ใน `src/`, การทดสอบไว้ใน `tests/`และควรใช้การนำเข้าแบบชัดเจนภายใน namespace ของแพ็กเกจ (`co_op_translator.*`).

## การสร้างและการนำไปใช้งาน

อาร์ติแฟกต์สำหรับบิลด์เผยแพร่ไปยัง `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

รองรับการทำงานอัตโนมัติผ่าน GitHub Actions; ดูที่:

- `docs/github-actions.md`

### อิมเมจคอนเทนเนอร์ (GHCR)

- อิมเมจอย่างเป็นทางการ: `ghcr.io/azure/co-op-translator:<tag>`
- แท็ก: `latest` (บน main)แท็กเชิงความหมาย เช่น `vX.Y.Z`และแท็ก `sha` แท็ก
- รองรับหลายสถาปัตยกรรม: `linux/amd64, linux/arm64` รองรับผ่าน Buildx
- รูปแบบ Dockerfile: สร้าง dependency wheels ในขั้นตอน builder (ด้วย `build-essential` และ `python3-dev`) แล้วติดตั้งจาก wheelhouse ในเครื่องในขั้นตอน runtime (`pip install --no-index --find-links=/wheels`)
- เวิร์กโฟลว์: `.github/workflows/docker-publish.yml` สร้างและพุชไปยัง GHCR

## ข้อควรพิจารณาด้านความปลอดภัย

- เก็บ API keys และ endpoint ไว้ใน `.env` หรือที่เก็บ secrets ของ CI; ห้าม commit secrets เด็ดขาด
- สำหรับการแปลรูปภาพ ให้ใช้ข้อมูลรับรองของ vision provider ที่เลือก
- ตรวจสอบโควตาของ provider/และขีดจำกัดอัตราการเรียกใช้เมื่อเรียกใช้การแปลเป็นชุดขนาดใหญ่

## แนวทางการส่ง Pull Request

### ก่อนส่ง

1. **ทดสอบการเปลี่ยนแปลงของคุณ:**
   - เรียกใช้ notebooks ที่ได้รับผลกระทบทั้งหมดจนจบ
   - ตรวจสอบว่าเซลล์ทั้งหมดทำงานได้โดยไม่มีข้อผิดพลาด
   - ตรวจสอบว่าผลลัพธ์เหมาะสม

2. **การอัปเดตเอกสาร:**
   - อัปเดต `README.md` หากเพิ่มแนวคิดใหม่
   - เพิ่มความคิดเห็นใน notebooks สำหรับโค้ดที่ซับซ้อน
   - ตรวจสอบให้แน่ใจว่าเซลล์ Markdown อธิบายจุดประสงค์

3. **การเปลี่ยนแปลงไฟล์:**
   - หลีกเลี่ยงการ commit `.env` ไฟล์ (ใช้ `.env.example`)
   - อย่า commit `venv/` หรือ `__pycache__/` ไดเรกทอรี
   - เก็บผลลัพธ์ของ notebook ไว้เมื่อช่วยสาธิตแนวคิด
   - ลบไฟล์ชั่วคราวและ notebook สำรอง (`*-backup.ipynb`)

4. **รูปแบบและการจัดรูปแบบ:**
   - ปฏิบัติตามแนวทางรูปแบบและการจัดรูปแบบ
   - เรียกใช้ `poetry run black .` และ `poetry run ruff check .` เพื่อตรวจสอบปัญหาเกี่ยวกับรูปแบบและการจัดรูปแบบ

5. **เพิ่ม/อัปเดตการทดสอบและวิธีใช้ CLI:**
   - เพิ่มหรืออัปเดตการทดสอบเมื่อเปลี่ยนลักษณะการทำงาน
   - ปรับวิธีใช้ CLI ให้สอดคล้องกับการเปลี่ยนแปลง


### ข้อความ commit และกลยุทธ์การรวมโค้ด

เราใช้ Squash and Merge เป็นค่าเริ่มต้น ข้อความ commit หลัง squash ขั้นสุดท้ายควรเป็นไปตามรูปแบบนี้:

```bash
<type>: <description> (#<PR number>)
```

ประเภทที่อนุญาต:
- `Docs` — การอัปเดตเอกสาร
- `Build` — ระบบบิลด์, dependencies, การกำหนดค่า/CI
- `Core` — ฟังก์ชันการทำงานหลักและฟีเจอร์ (เช่น `src/co_op_translator/core`)

ตัวอย่าง:
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

หมายเหตุ:
- ชื่อ PR มักมีการเติมคำนำหน้าโดยอัตโนมัติตาม label; ตรวจสอบว่าคำนำหน้าที่สร้างขึ้นถูกต้อง

### รูปแบบชื่อ PR

ใช้ชื่อที่ชัดเจนและกระชับ ควรใช้โครงสร้างเดียวกับข้อความ commit หลัง squash ขั้นสุดท้าย:
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## การดีบักและการแก้ไขปัญหา

- ปัญหาที่พบบ่อยและวิธีแก้: `docs/troubleshooting.md`
- ภาษาที่รองรับและหมายเหตุ (รวมถึงฟอนต์/ปัญหาที่ทราบ): `docs/supported-languages.md`
- หากพบปัญหาเกี่ยวกับลิงก์ใน notebooks ให้เรียกใช้ซ้ำ: `migrate-links -l "all" -y`

## หมายเหตุสำหรับเอเจนต์

- ควรใช้ Poetry เพื่อให้สภาพแวดล้อมทำซ้ำได้; หากไม่ใช้ ให้ใช้ `requirements.txt`.
- เมื่อเรียกใช้ CLI ใน CI ให้ส่ง secrets ที่จำเป็นผ่านตัวแปรสภาพแวดล้อมหรือ `.env` การฉีดค่า
- สำหรับผู้ใช้ monorepo, repository นี้ทำหน้าที่เป็นแพ็กเกจแบบสแตนด์อโลน; ไม่จำเป็นต้องประสานงานกับแพ็กเกจย่อย

- แนวทางหลายสถาปัตยกรรม: คง `linux/arm64` ไว้เมื่อผู้ใช้ ARM (Apple Silicon/เซิร์ฟเวอร์ ARM) เป็นเป้าหมาย; มิฉะนั้น `linux/amd64` เพียงอย่างเดียวก็เพียงพอเพื่อความเรียบง่าย
- แนะนำผู้ใช้ไปยัง Docker Quick Start ใน `README.md` เมื่อผู้ใช้ต้องการใช้คอนเทนเนอร์; ให้มีตัวอย่างทั้ง Bash และ PowerShell เนื่องจากการใส่เครื่องหมายอัญประกาศแตกต่างกัน