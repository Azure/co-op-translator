# การกำหนดค่า

Co-op Translator ต้องใช้ผู้ให้บริการโมเดลภาษาอย่างน้อยหนึ่งราย การแปลภาพยังต้องใช้ [ผู้ให้บริการภาพ](#azure-ai-vision).

อ่านการกำหนดค่าจากตัวแปรสภาพแวดล้อม สำหรับโปรเจ็กต์ในเครื่อง ให้ใส่ไว้ใน `.env` ไฟล์ที่รูทของโปรเจ็กต์

ดูวิธีตั้งค่าทรัพยากร Azure ได้ที่ [การตั้งค่า Azure AI](azure-ai-setup.md).

## การตั้งค่าสภาพแวดล้อมรันไทม์ในเครื่อง

ใช้สภาพแวดล้อมเสมือนก่อนเรียกใช้ CLI ในเครื่อง Co-op Translator รองรับ Python เวอร์ชัน 3.11 ถึง 3.14

สำหรับการใช้งาน CLI ทั่วไป ให้ติดตั้งแพ็กเกจที่เผยแพร่แล้วภายในสภาพแวดล้อมเสมือน:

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

### การพัฒนาในที่เก็บโค้ด

สำหรับการพัฒนาในที่เก็บโค้ด ให้ติดตั้งการขึ้นต่อกันจากรูทของโปรเจ็กต์แทน:

```bash
poetry install
poetry run translate --help
```

หลังจากเรียกใช้ CLI ได้แล้ว ให้กำหนดค่าผู้ให้บริการโมเดลภาษาอย่างน้อยหนึ่งรายใน `.env`.

## การเลือกผู้ให้บริการ

เครื่องมือจะตรวจหาผู้ให้บริการโดยอัตโนมัติตามลำดับนี้:

1. Azure OpenAI
2. OpenAI
3. Anthropic

การแปลต้องใช้ข้อมูลรับรองของผู้ให้บริการ ยกเว้นการแสดงตัวอย่าง เช่น `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`และ `run_review` เป็นการดำเนินการบำรุงรักษาที่ให้ผลลัพธ์แน่นอนและไม่ต้องใช้ข้อมูลรับรองของผู้ให้บริการ

## แบ็กเอนด์ไคลเอ็นต์โมเดล

ตั้งแต่ Co-op Translator 0.22.0 เป็นต้นไป Azure OpenAI, OpenAI และ Anthropic จะใช้ Microsoft Agent Framework เป็นค่าเริ่มต้น โดยไม่ต้องตั้งค่าแบ็กเอนด์สำหรับการใช้งานทั่วไป

ยังคงมี Semantic Kernel ให้ใช้ชั่วคราวเพื่อความเข้ากันได้ หากต้องการเลือกใช้อย่างชัดเจน ให้กำหนดค่า:

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

การใช้ Semantic Kernel จะแสดงคำเตือนว่าเลิกใช้งานแล้ว มีแผนย้าย Semantic Kernel ไปเป็นการขึ้นต่อกันแบบเลือกได้ในแพ็กเกจเวอร์ชัน 0.23.0 และนำการผสานรวมออกในเวอร์ชัน 0.24.0 ทั้งนี้ขึ้นอยู่กับผลการตรวจสอบความเข้ากันได้และความคิดเห็นจากผู้ใช้ Anthropic ต้องใช้ `agent-framework`; การเลือกใช้ `semantic-kernel` กับ Anthropic อย่างชัดเจนจะทำให้เกิดข้อผิดพลาดในการกำหนดค่า ค่าที่ไม่ถูกต้องจะทำให้เกิดข้อผิดพลาดระหว่างการเริ่มต้นตัวแปลที่ใช้ผู้ให้บริการ แทนที่จะย้อนกลับไปใช้ค่าอื่นโดยไม่มีการแจ้งเตือน ติดตามการทยอยเปิดตัวและรายงานอุปสรรคได้ที่ [ปัญหาใน GitHub #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

ใช้ Azure OpenAI เมื่อโมเดลของคุณติดตั้งใช้งานอยู่ใน Azure AI Foundry หรือ Azure OpenAI Service

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

ระบบจะตรวจสอบการเชื่อมต่อโดยใช้ปลายทาง คีย์ API เวอร์ชัน API และชื่อการติดตั้งใช้งานก่อนเริ่มแปล

## OpenAI

ใช้ OpenAI เมื่อต้องการเรียกใช้ OpenAI API โดยตรง

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` จำเป็นต้องระบุ เพราะตัวแปลต้องใช้โมเดลแชตที่กำหนดไว้อย่างชัดเจนสำหรับการเรียก API

เว้น `OPENAI_ORG_ID` และ `OPENAI_BASE_URL` ไว้โดยไม่กำหนดสำหรับการตั้งค่าเริ่มต้น เพิ่มรหัสองค์กรเฉพาะเมื่อบัญชีของคุณจำเป็นต้องใช้ หรือระบุ URL ฐานเฉพาะเมื่อใช้ปลายทางที่กำหนดเอง อย่าคัดลอกค่าตัวอย่างสำหรับการตั้งค่าที่ไม่บังคับ

## Anthropic Claude

ใช้ Anthropic เมื่อต้องการเรียกใช้ Claude API โดยตรง สร้าง [คีย์ API ของ Anthropic](https://platform.claude.com/docs/en/get-started) และเลือกรหัสโมเดล [Claude ที่รองรับ](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` และ `ANTHROPIC_MODEL` เป็นค่าที่จำเป็น ไม่จำเป็นต้องกำหนดค่า `CO_OP_TRANSLATOR_MODEL_CLIENT`; Agent Framework เป็นแบ็กเนด์เริ่มต้น

เว้น `ANTHROPIC_BASE_URL` ไว้โดยไม่กำหนดสำหรับ Anthropic API กำหนดค่าเฉพาะเมื่อใช้ปลายทางที่กำหนดเอง

`ANTHROPIC_MAX_TOKENS` มีค่าเริ่มต้นเป็น `8192`ซึ่งเหลือพื้นที่ไว้สำหรับสคริปต์ที่ใช้โทเคนหนาแน่น เช่น Meitei Mayek ลดค่านี้หากโมเดลหรือปลายทางที่เข้ากันได้กับ Anthropic ของคุณจำกัดเอาต์พุตไว้ต่ำกว่าค่านี้

## Azure AI Vision

การแปลภาพจะใช้ค่าเริ่มต้นเป็น [GPT-6.1 Terra บน Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). โดยจะใช้การติดตั้งใช้งานแชต Terra หรือหากใช้โมเดลข้อความอื่น ก็จะใช้การติดตั้งใช้งานที่ชื่อ `gpt-6.1-terra`. กำหนดค่า `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` สำหรับการติดตั้งใช้งานที่กำหนดเอง คีย์ OCR แยกต่างหากจะไม่เปลี่ยนค่าเริ่มต้น

หากต้องการใช้ OCR แยกต่างหาก ให้กำหนดค่า Document Intelligence Read ควบคู่กับผู้ให้บริการข้อความที่มีอยู่ (Azure OpenAI, OpenAI หรือ Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

ผู้ให้บริการรุ่นเก่าต้องใช้ `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`. Microsoft จะยุติ Image Analysis 4.0 ในวันที่ **25 กันยายน 2028**. [ดูขั้นตอนการย้ายระบบ](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

หากเลือกการแปลภาพพร้อมกับ `-img`, `images=True`หรือไม่ได้กรองตามประเภทเนื้อหา เครื่องมือจะตรวจสอบการกำหนดค่า Vision ก่อนเริ่มแปล

## ชุดข้อมูลรับรองหลายชุด

ชั้นการกำหนดค่ารองรับชุดข้อมูลรับรองหลายชุด โดยเติมดัชนีเดียวกันต่อท้ายชื่อตัวแปร:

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

แต่ละชุดต้องมีข้อมูลครบถ้วน การตรวจสอบสถานะจะเลือกชุดที่ใช้งานได้ก่อนดำเนินการแปล

OpenAI และ Anthropic รองรับรูปแบบการเติมคำต่อท้ายแบบเดียวกัน ให้ใช้คำต่อท้ายเดียวกันกับตัวแปรทุกตัวในชุดข้อมูลรับรอง รวมถึงค่าที่ไม่บังคับ เช่น `OPENAI_BASE_URL_1` หรือ `ANTHROPIC_BASE_URL_1`.

## ข้อกำหนดของคำสั่ง

| คำสั่งหรือ API | ต้องใช้ LLM | ต้องใช้ Vision | หมายเหตุ |
| --- | --- | --- | --- |
| `translate -md` | ใช่ | ไม่ | แปลเฉพาะ Markdown |
| `translate -nb` | ใช่ | ไม่ | แปลเฉพาะโน้ตบุ๊ก |
| `translate -img` | ใช่ | ใช่ | แปลเฉพาะภาพ |
| `translate` โดยไม่มีแฟล็กประเภท | ใช่ | ใช่ | โหมดเริ่มต้นจะรวม Markdown โน้ตบุ๊ก และภาพ |
| `evaluate` | ใช่ | ไม่ | ใช้การประเมินด้วย LLM เว้นแต่จะเลือก `--fast` ถูกเลือก |
| `migrate-links` | ไม่ | ไม่ | ย้ายลิงก์ในเครื่องโดยไม่เรียกใช้ผู้ให้บริการ |
| `co-op-review` | ไม่ | ไม่ | เรียกใช้การตรวจสอบโครงสร้างการแปล ความใหม่ Markdown โน้ตบุ๊ก และลิงก์ในเครื่องแบบกำหนดผลลัพธ์แน่นอน |
| `run_translation(markdown=True)` | ใช่ | ไม่ | การแปล Markdown ผ่านโปรแกรม |
| `run_translation(images=True)` | ใช่ | ใช่ | การแปลภาพผ่านโปรแกรม |
| `run_review(...)` | ไม่ | ไม่ | การตรวจทานแบบกำหนดผลลัพธ์แน่นอนผ่านโปรแกรม |

## ไดเรกทอรีเอาต์พุต

เอาต์พุตการแปลข้อความเริ่มต้น:

```text
translations/<language-code>/<source-relative-path>
```

เอาต์พุตภาพที่แปลแล้วเริ่มต้น:

```text
translated_images/<language-code>/<source-relative-path>
```

Python API สามารถแทนที่ไดเรกทอรีเหล่านี้ได้ด้วย `translations_dir` และ `image_dir`.