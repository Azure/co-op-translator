# เซิร์ฟเวอร์ MCP

Co-op Translator มีเซิร์ฟเวอร์ Model Context Protocol สำหรับเอเจนต์ โปรแกรมแก้ไข และไคลเอ็นต์ที่เข้ากันได้กับ MCP

สำหรับการตั้งค่าในเครื่องแบบค่าเริ่มต้น ผู้ใช้ไม่ต้องเปิดเซิร์ฟเวอร์แยกต่างหากด้วยตนเอง แต่จะกำหนดค่าไคลเอ็นต์ MCP แล้วไคลเอ็นต์จะเริ่ม `co-op-translator-mcp` โดยอัตโนมัติผ่าน `stdio` เมื่อจำเป็นต้องใช้เครื่องมือของ Co-op Translator

หากกำลังตัดสินใจเลือกระหว่าง CLI, Python API และ MCP ให้เริ่มจาก [เลือกเวิร์กโฟลว์ของคุณ](workflows.md).

ใช้ MCP เมื่อคุณต้องการให้เอเจนต์หรือโปรแกรมแก้ไขเรียกใช้ Co-op Translator โดยตรง:

| เป้าหมายของผู้ใช้ | เครื่องมือ MCP |
| --- | --- |
| แปลเอกสาร Markdown, โน้ตบุ๊ก หรือรูปภาพหนึ่งรายการ | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| แปลเนื้อหา Markdown หรือโน้ตบุ๊กด้วยโมเดลเอเจนต์ของโฮสต์ | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| เขียนลิงก์ใน Markdown หรือโน้ตบุ๊กที่แปลแล้วใหม่หลังจากเลือกเส้นทางเอาต์พุต | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| แปลทั้งคลังโปรเจกต์เหมือนกับ CLI | `run_translation`, `translate_project` |
| ตรวจทานเอาต์พุตที่แปลแล้วโดยไม่ต้องใช้ข้อมูลรับรอง LLM | `run_review` |
| ตรวจสอบความสามารถและสถานะสภาพแวดล้อม | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

เซิร์ฟเวอร์ MCP ครอบ API สาธารณะของ Python เดียวกันกับที่ระบุไว้ใน [Python API](api.md)เครื่องมือที่ใช้ผู้ให้บริการจะใช้ผู้ให้บริการที่กำหนดค่าไว้ชุดเดียวกับ CLI และ Python API ส่วนเครื่องมือที่ใช้เอเจนต์ช่วยจะเตรียมชังก์ให้เอเจนต์โฮสต์แปล แล้วใช้ Co-op Translator ประกอบ Markdown หรือโน้ตบุ๊กฉบับสุดท้ายขึ้นใหม่

## ขั้นตอนที่ 1: ติดตั้งและกำหนดค่า Co-op Translator

ติดตั้ง Co-op Translator ในสภาพแวดล้อม Python ที่ไคลเอ็นต์ MCP ของคุณจะใช้:

```bash
pip install co-op-translator
```

หากกำลังพัฒนาภายในเครื่องจากคลังนี้ ให้ติดตั้งแพ็กเกจในโหมดแก้ไขได้:

```bash
pip install -e .
```

เลือกโหมดการแปลที่ไคลเอ็นต์ MCP ของคุณจะใช้:

| โหมด | ใช้สำหรับ | ข้อมูลรับรอง |
| --- | --- | --- |
| ใช้ผู้ให้บริการ | Co-op Translator เป็นผู้เรียกใช้ `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`หรือ `run_translation`. | การแปลต้องใช้ Azure OpenAI, OpenAI หรือ Anthropic ส่วนการแปลรูปภาพยังต้องใช้ผู้ให้บริการรูปภาพด้วย |
| ใช้เอเจนต์ช่วย | เอเจนต์โฮสต์ MCP แปลชังก์ที่ส่งกลับมาจาก `start_markdown_agent_translation` หรือ `start_notebook_agent_translation`. | ไม่จำเป็นต้องใช้ข้อมูลรับรองผู้ให้บริการ LLM ของ Co-op Translator สำหรับชังก์ Markdown หรือโน้ตบุ๊ก ขณะนี้ยังไม่รองรับการแปลรูปภาพในโหมดใช้เอเจนต์ช่วย |

หากคุณเพิ่งเริ่มแปล Markdown หรือโน้ตบุ๊กภายในเอเจนต์ เช่น Codex หรือ Claude Code ให้เริ่มด้วยโหมดใช้เอเจนต์ช่วย ใช้โหมดใช้ผู้ให้บริการเมื่อคุณต้องการให้ Co-op Translator เรียกใช้ผู้ให้บริการที่กำหนดค่าไว้เอง เมื่อต้องการแปลรูปภาพ หรือเมื่อต้องการแปลระดับคลังโปรเจกต์เหมือนกับ CLI

กำหนดค่าผู้ให้บริการหนึ่งรายสำหรับเวิร์กโฟลว์ที่ใช้ผู้ให้บริการ:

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

ค่าเริ่มต้นของรูปภาพคือ [GPT-6.1 Terra บน Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai)หากต้องการใช้ OCR แยกต่างหาก ให้กำหนดค่า Document Intelligence Read ดังต่อไปนี้

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! หมายเหตุ
    ขณะนี้โหมดใช้เอเจนต์ช่วยรองรับ Markdown และเซลล์ Markdown ในโน้ตบุ๊ก การแปลรูปภาพยังคงใช้ไปป์ไลน์รูปภาพที่ใช้ผู้ให้บริการ โดยใช้ผู้ให้บริการรูปภาพที่เลือกไว้

## ขั้นตอนที่ 2: กำหนดค่าไคลเอ็นต์ MCP

สำหรับการตั้งค่าในเครื่องตามปกติ `stdio` ให้เพิ่ม Co-op Translator ลงในการกำหนดค่าไคลเอ็นต์ MCP ของคุณ ไคลเอ็นต์จะเริ่มและหยุดโปรเซสโดยอัตโนมัติ

การกำหนดค่าสำหรับแพ็กเกจที่ติดตั้งแล้ว:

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

การกำหนดค่าสำหรับสำเนาซอร์สโค้ดบน Windows:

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

การกำหนดค่าสำหรับสำเนาซอร์สโค้ดบน macOS หรือ Linux:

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

หลังจากเปลี่ยนการกำหนดค่าไคลเอ็นต์ MCP ให้เริ่มหรือโหลดไคลเอ็นต์ใหม่เพื่อให้ค้นพบเซิร์ฟเวอร์ใหม่ได้

## ขั้นตอนที่ 3: ตรวจสอบเซิร์ฟเวอร์ในไคลเอ็นต์

ขอให้ไคลเอ็นต์ MCP แสดงรายการเครื่องมือที่มี หรือเรียกใช้ตัวช่วยแบบอ่านอย่างเดียวรายการใดรายการหนึ่งก่อน:

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

การตรวจสอบเบื้องต้นที่มีประโยชน์:

| เครื่องมือ | สิ่งที่ควรตรวจสอบ |
| --- | --- |
| `get_api_overview` | ยืนยันว่าเข้าถึงเซิร์ฟเวอร์ได้และแสดงเวิร์กโฟลว์ที่มี |
| `list_supported_languages` | ยืนยันว่าโหลดข้อมูลภาษาที่รวมมาในแพ็กเกจได้ |
| `get_configuration_status` | ยืนยันความพร้อมใช้งานของผู้ให้บริการ LLM และ Vision โดยไม่เปิดเผยค่าลับ |

## ขั้นตอนที่ 4: เลือกเวิร์กโฟลว์

### แปลไฟล์หรือเอกสารแต่ละรายการ

ใช้เครื่องมือเนื้อหาที่ใช้ผู้ให้บริการเมื่อไคลเอ็นต์ MCP มีเนื้อหาเอกสารหรือเส้นทางรูปภาพอยู่แล้ว และต้องการให้ Co-op Translator เรียกใช้ผู้ให้บริการแปลที่กำหนดค่าไว้

สำหรับ Markdown:

1. เรียกใช้ `translate_markdown_content` พร้อมกับ `document`, `language_code`และเลือกใช้ `source_path`.
2. หากผลลัพธ์ที่แปลแล้วจะถูกเขียนลงในโครงสร้างเอาต์พุตของ Co-op Translator ให้เรียกใช้ `rewrite_markdown_paths`.
3. ให้ไคลเอ็นต์เขียนหรือส่งคืน `content`.

สำหรับโน้ตบุ๊ก:

1. เรียกใช้ `translate_notebook_content` พร้อมกับ JSON ของโน้ตบุ๊กและ `language_code`.
2. เรียกใช้ `rewrite_notebook_paths` หากจำเป็นต้องปรับลิงก์ในโน้ตบุ๊กที่แปลแล้วให้ตรงกับเส้นทางเป้าหมาย
3. เขียนหรือส่งคืน JSON ของโน้ตบุ๊กฉบับสุดท้าย

สำหรับรูปภาพ:

1. เรียกใช้ `translate_image_content` พร้อมกับ `image_path`, `language_code`และเลือกใช้ `root_dir` หรือ `fast_mode`.
2. อ่านค่าที่ส่งกลับมา `data_base64` และ `mime_type`.
3. หากระบุ `output_path` รูปภาพที่แปลแล้วจะถูกบันทึกไว้ในเส้นทางนั้นด้วย

เครื่องมือเนื้อหาไม่ได้ค้นหาโปรเจกต์ อัปเดตข้อมูลเมตา เพิ่มข้อจำกัดความรับผิดชอบ หรือเขียนเส้นทางใหม่โดยอัตโนมัติ หากต้องการให้เอเจนต์โฮสต์แปลชังก์ Markdown หรือโน้ตบุ๊กโดยไม่ใช้ข้อมูลรับรองผู้ให้บริการ LLM ของ Co-op Translator ให้ใช้เวิร์กโฟลว์ที่ใช้เอเจนต์ช่วยด้านล่าง

### แปลด้วยโมเดลของเอเจนต์โฮสต์

ใช้เครื่องมือที่ใช้เอเจนต์ช่วยเมื่อคุณต้องการให้เอเจนต์โฮสต์ MCP เช่น ผู้ช่วยเขียนโค้ด สร้างข้อความแปล แทนการกำหนดค่าผู้ให้บริการ LLM ให้ Co-op Translator

ในไคลเอ็นต์ MCP แบบแชต โดยปกติคุณไม่จำเป็นต้องเขียน JSON ของเครื่องมือเอง ขอให้เอเจนต์ใช้เวิร์กโฟลว์ที่ใช้เอเจนต์ช่วย:

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

สำหรับโน้ตบุ๊ก ให้ใช้รูปแบบเดียวกัน:

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

หากไคลเอ็นต์ MCP ของคุณรองรับพรอมป์ต์ของเซิร์ฟเวอร์ ให้ใช้ `agent_assisted_markdown_translation_prompt` เพื่อให้ไคลเอ็นต์โหลดคำแนะนำเวิร์กโฟลว์ชุดเดียวกัน

สำหรับ Markdown:

1. เรียกใช้ `start_markdown_agent_translation` พร้อมกับ `document`, `language_code`และเลือกใช้ `source_path`.
2. แปลชังก์แต่ละรายการในเอเจนต์โฮสต์ โดยทำตามชังก์ `prompt`.
3. เรียกใช้ `finish_markdown_agent_translation` พร้อมกับ `job` และชังก์ที่แปลแล้ว โดยใช้ `chunk_id` และ `translated_text`.
4. หากจะเขียนเนื้อหาไปยังเส้นทางเป้าหมายที่แปลแล้ว ให้เรียกใช้ `rewrite_markdown_paths`.

สำหรับโน้ตบุ๊ก:

1. เรียกใช้ `start_notebook_agent_translation` พร้อมกับ JSON ของโน้ตบุ๊กและ `language_code`.
2. แปลชังก์แต่ละรายการในเอเจนต์โฮสต์
3. เรียกใช้ `finish_notebook_agent_translation` พร้อมกับ `job` และชังก์ที่แปลแล้ว
4. เรียกใช้ `rewrite_notebook_paths` หากจำเป็นต้องปรับลิงก์ในโน้ตบุ๊กที่แปลแล้วให้ตรงกับเส้นทางเป้าหมาย

เครื่องมือที่ใช้เอเจนต์ช่วยจะไม่เรียกใช้ผู้ให้บริการ LLM ที่กำหนดค่าไว้จาก Co-op Translator เอเจนต์โฮสต์มีหน้าที่แปลชังก์ที่ส่งกลับมา ส่วน Co-op Translator จะจัดการแบ่ง Markdown เป็นชังก์ รักษาตัวยึดตำแหน่ง ประกอบ frontmatter ขึ้นใหม่ แทนที่เซลล์ในโน้ตบุ๊ก และปรับรูปแบบหลังการแปลให้เป็นมาตรฐาน

### แปลทั้งคลังโปรเจกต์

ใช้ `run_translation` เมื่อผู้ใช้ต้องการให้ Co-op Translator ทำงานเหมือน `translate` CLI

การแปลคลังโปรเจกต์จะใช้ค่าเริ่มต้นเป็น `dry_run=true` เพื่อให้เอเจนต์ตรวจสอบขอบเขตก่อนแก้ไขไฟล์:

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

ผลลัพธ์ `run_translation` ประกอบด้วยอาร์เรย์ `events` ที่มีเหตุการณ์ความคืบหน้าพร้อมเวอร์ชัน ไคลเอ็นต์ MCP ควรใช้ฟิลด์ เช่น
`co-op.translation.event.v1` ความคืบหน้า
และ `type`, `stage_key`, `completed`, `total`แทนการ `current_path` แยกวิเคราะห์ข้อความคอนโซลที่บันทึกไว้ ส่ง
เพื่อเขียนเหตุการณ์เหล่านั้น `json_events_path` ลงในไฟล์ NDJSON ด้วย
หากต้องการอนุญาตให้เขียนไฟล์ ผู้เรียกต้องกำหนดค่าทั้ง

และ `dry_run=false` มีให้ใช้เป็นชื่อแทนเพื่อความเข้ากันได้สำหรับ `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` ตรวจทานเอาต์พุตที่แปลแล้ว `run_translation`.

### ใช้

สำหรับการตรวจสอบที่ให้ผลแน่นอนและไม่ต้องใช้ข้อมูลรับรอง LLM หรือ Vision: `run_review` หมายเหตุ "เบต้า"

!!! MCP เปิดให้ใช้ API เบต้า
    ปลอดภัยสำหรับเวิร์กโฟลว์การตรวจทานแบบอ่านอย่างเดียว แต่การตรวจสอบและสคีมาของปัญหาอาจมีการเปลี่ยนแปลง `run_review` ผลลัพธ์ประกอบด้วยข้อความเอาต์พุตที่บันทึกไว้และสรุปการตรวจทานแบบมีโครงสร้างเมื่อมีข้อมูล

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

การเรียกใช้เซิร์ฟเวอร์ด้วยตนเอง

## การเรียกใช้ด้วยตนเองมีไว้เพื่อการดีบักเป็นหลัก หรือใช้กับการขนส่งข้อมูลที่ทำงานเหมือนเซิร์ฟเวอร์ระยะยาว

ดีบักเซิร์ฟเวอร์ stdio ตามค่าเริ่มต้น:

เรียกใช้จากสำเนาซอร์สโค้ด:

```bash
co-op-translator-mcp
```

เรียกใช้เซิร์ฟเวอร์ HTTP หรือ SSE ที่ทำงานต่อเนื่อง:

```bash
python -m co_op_translator.mcp.server
```

สำหรับการผสานการทำงานกับโปรแกรมแก้ไขและเอเจนต์ในเครื่อง แนะนำให้ใช้การกำหนดค่า

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

ที่ไคลเอ็นต์จัดการในขั้นตอนที่ 2 `stdio` เครื่องมือ

## เครื่องมือ

| วัตถุประสงค์ | เขียนไฟล์ | แปลสตริง Markdown |
| --- | --- | --- |
| `translate_markdown_content` | ไม่ | แปลเซลล์ Markdown ใน JSON ของโน้ตบุ๊ก |
| `translate_notebook_content` | ไม่ | แปลข้อความในรูปภาพหนึ่งภาพและส่งคืนข้อมูลรูปภาพแบบ base64 |
| `translate_image_content` | เลือกใช้ เฉพาะเมื่อ | มีการระบุ `output_path` เตรียมชังก์ Markdown ให้เอเจนต์โฮสต์แปลโดยไม่ใช้ข้อมูลรับรอง LLM ของ Co-op Translator |
| `start_markdown_agent_translation` | ไม่ | ประกอบ Markdown ขึ้นใหม่จากชังก์ที่เอเจนต์โฮสต์แปลแล้ว |
| `finish_markdown_agent_translation` | ไม่ | เตรียมชังก์เซลล์ Markdown ในโน้ตบุ๊กให้เอเจนต์โฮสต์แปล |
| `start_notebook_agent_translation` | ไม่ | ประกอบ JSON ของโน้ตบุ๊กขึ้นใหม่จากชังก์ที่เอเจนต์โฮสต์แปลแล้ว |
| `finish_notebook_agent_translation` | ไม่ | เขียนเส้นทางในเนื้อหา Markdown และ frontmatter ใหม่ให้ตรงกับเป้าหมายที่แปลแล้ว |
| `rewrite_markdown_paths` | ไม่ | เขียนเส้นทางภายในเซลล์ Markdown ของโน้ตบุ๊กใหม่ |
| `rewrite_notebook_paths` | ไม่ | เรียกใช้การแปลระดับโปรเจกต์เหมือนกับ CLI |
| `run_translation` | ใช่ เมื่อ | และ `dry_run=false` ชื่อแทนเพื่อความเข้ากันได้สำหรับ `confirm_write=true` |
| `translate_project` | ใช่ เมื่อ `run_translation`. | และ `dry_run=false` เรียกใช้การตรวจทานที่ให้ผลแน่นอน `confirm_write=true` |
| `run_review` | ไม่ | รายงานผู้ให้บริการ LLM และ Vision ที่กำหนดค่าไว้โดยไม่เปิดเผยข้อมูลลับ |
| `get_configuration_status` | ไม่ | แสดงรายการรหัสภาษาเป้าหมายที่รองรับ |
| `list_supported_languages` | ไม่ | อธิบายเวิร์กโฟลว์และเครื่องมือ MCP ที่มี |
| `get_api_overview` | ไม่ | ทรัพยากร |

## URI ของทรัพยากร

| วัตถุประสงค์ | ภาพรวมเวิร์กโฟลว์และเครื่องมือในรูปแบบ JSON |
| --- | --- |
| `co-op://api` | รายการรหัสภาษาที่รองรับในรูปแบบ JSON |
| `co-op://supported-languages` | สรุปความพร้อมใช้งานของผู้ให้บริการในรูปแบบ JSON โดยไม่มีข้อมูลลับ |
| `co-op://configuration` | พรอมป์ต์ |

## พรอมป์ต์

| วัตถุประสงค์ | แนะนำไคลเอ็นต์ MCP ในการแปลเนื้อหาและเลือกเขียนเส้นทางใหม่ |
| --- | --- |
| `translate_markdown_document_prompt` | แนะนำไคลเอ็นต์ MCP ในการแปล Markdown ด้วยเอเจนต์โฮสต์โดยไม่ใช้ข้อมูลรับรองผู้ให้บริการ LLM ของ Co-op Translator |
| `agent_assisted_markdown_translation_prompt` | แนะนำไคลเอ็นต์ MCP ในการแปลคลังโปรเจกต์โดยเริ่มจากการทดลองแบบไม่เขียนไฟล์ |
| `translate_repository_prompt` | ตัวอย่างสำหรับคัดลอกและวาง |

## แปลเนื้อหา Markdown:

เขียนลิงก์ Markdown ที่แปลแล้วใหม่:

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

แปล Markdown ด้วยโมเดลเอเจนต์โฮสต์:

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

หลังจากเอเจนต์โฮสต์แปลแต่ละชังก์ที่ส่งกลับมาแล้ว ให้ทำงานให้เสร็จด้วยออบเจ็กต์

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

ทั้งหมดที่ส่งกลับมาโดย `job` ดูตัวอย่างการแปลคลังโปรเจกต์: `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

การแก้ไขปัญหา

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

## ปัญหา

| สิ่งที่ควรลอง | ไคลเอ็นต์ MCP ค้นหาไม่พบ |
| --- | --- |
| ใช้เส้นทางแบบสัมบูรณ์ของไฟล์ปฏิบัติการ Python และการกำหนดค่า `co-op-translator-mcp`. | สำหรับสำเนาซอร์สโค้ด `["-m", "co_op_translator.mcp.server"]` มีรายชื่อเซิร์ฟเวอร์แล้ว แต่การแปลล้มเหลว |
| เรียกใช้ | และยืนยันว่ามีผู้ให้บริการ LLM พร้อมใช้งาน `get_configuration_status` คุณต้องการแปล Markdown หรือโน้ตบุ๊กโดยไม่ใช้ข้อมูลรับรองผู้ให้บริการ |
| ใช้ | หรือส่วนที่เทียบเท่าสำหรับโน้ตบุ๊ก เพื่อให้เอเจนต์โฮสต์แปลชังก์ `start_markdown_agent_translation` / `finish_markdown_agent_translation` การแปลรูปภาพล้มเหลว |
| ตรวจสอบข้อมูลรับรองของผู้ให้บริการรูปภาพที่เลือก แล้วเรียกใช้ | การแปลคลังโปรเจกต์ไม่เขียนไฟล์ `get_configuration_status`. |
| กำหนดค่า | และ `dry_run=false` หลังจากได้รับอนุมัติอย่างชัดเจนจากผู้ใช้เท่านั้น `confirm_write=true` การเปลี่ยนแปลงการกำหนดค่าไคลเอ็นต์ไม่ปรากฏ |
| เริ่มหรือโหลดไคลเอ็นต์ MCP ใหม่ | หมายเหตุด้านความปลอดภัย |

## แอปพลิเคชันโฮสต์เป็นผู้ควบคุมการเรียกใช้เครื่องมือ MCP ด้วยโมเดล ดังนั้นการแปลคลังโปรเจกต์จึงใช้โหมดทดลองโดยไม่เขียนไฟล์เป็นค่าเริ่มต้น

- MCP tool calls are model-controlled by the host application, so repository translation is dry-run by default.
- การแปลทั้ง repository อาจสร้าง อัปเดต หรือลบไฟล์จำนวนมาก ต้องได้รับการอนุมัติอย่างชัดเจนจากผู้ใช้ก่อนตั้งค่า `confirm_write=true`.
- เครื่องมือตรวจสอบสถานะการกำหนดค่าจะไม่ส่งคืนคีย์ API, endpoint หรือค่าลับอื่น ๆ
- การแปลรูปภาพจะส่งคืนข้อมูลรูปภาพแบบ base64 รูปภาพขนาดใหญ่อาจทำให้การตอบกลับของเครื่องมือมีขนาดใหญ่
- เครื่องมือที่มีเอเจนต์ช่วยจะส่งชิ้นส่วนต้นฉบับและพรอมป์ต์ไปยังโฮสต์ MCP ใช้เครื่องมือเหล่านี้เฉพาะกับเนื้อหาที่ผู้ใช้ยินดีส่งไปยังโมเดลเอเจนต์ของโฮสต์นั้น