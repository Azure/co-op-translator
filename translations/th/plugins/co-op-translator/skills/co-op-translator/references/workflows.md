# คำสั่งเวิร์กโฟลว์

เรียกใช้คำสั่งด้วยสภาพแวดล้อม Python ของโปรเจ็กต์และจากรูทของซอร์ส
เว้นแต่จะระบุรูทไว้อย่างชัดเจน ให้แทนที่ภาษาตัวอย่างด้วยภาษาที่
ผู้ใช้เลือก

## การแปลและซิงโครไนซ์ที่เก็บโค้ด

สำหรับ Markdown และโน้ตบุ๊กในค่าเริ่มต้น `translations/<lang>/` เลย์เอาต์:

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

ใช้เฉพาะ `-md` เมื่อไม่รวมโน้ตบุ๊กไว้ในขอบเขตงาน หากไม่มีแฟล็กประเภทเนื้อหา
การแปลจะรวมรูปภาพและต้องมีการกำหนดค่า Vision
CLI สำหรับตรวจทานจะตรวจ Markdown และโน้ตบุ๊กพร้อมกัน ใช้ `run_review` ร่วมกับ
ประเภทที่ระบุอย่างชัดเจนเมื่อต้องการตรวจทานในขอบเขตที่แคบลง การตรวจทานจะแสดงสถานะออกที่ไม่ใช่ศูนย์
หรือส่งข้อยกเว้น `RuntimeError` ผ่าน Python เมื่อพบข้อผิดพลาด ตรวจสอบ
ปัญหาที่รายงานก่อนจะถือว่านี่เป็นความล้มเหลวในการดำเนินการ

คำสั่งที่สองจะเรียกใช้ผู้ให้บริการและเขียนไฟล์ การประสานงานตามปกติ
ยังสามารถอัปเดตตารางภาษาของ README ย้ายโฟลเดอร์ภาษารูปแบบเดิม และ
ล้างคำแปลที่ไม่มีต้นฉบับ ตรวจสอบ diff สุดท้าย `-y` ยกเลิก
พรอมป์ต์โต้ตอบ แต่ไม่ได้ขยายสิทธิ์ที่ผู้ใช้อนุญาต

ความคืบหน้าแบบมีโครงสร้างใช้ `co-op.translation.event.v1`อ่าน `type`, `stage_key`,
`language`, `current_path`, `completed`และ `total` เมื่อมีข้อมูล จำนวนต่าง ๆ จะ
จำเพาะต่อแต่ละขั้นตอน ตรวจสอบข้อผิดพลาดและผลการตรวจทานขั้นสุดท้าย ไม่ใช่ดูเฉพาะเหตุการณ์ล่าสุด
`--dry-run` จะไม่เขียนไฟล์เหตุการณ์

สำหรับเลย์เอาต์ที่กำหนดเอง ให้ใช้ API สาธารณะ วิธีนี้ใช้ได้โดยไม่ต้องพึ่งพาแฟล็ก CLI สำหรับระบุไดเรกทอรีเอาต์พุตรุ่นใหม่
กว่า:

```python
from co_op_translator.api import run_review, run_translation

settings = dict(
    language_codes="ko ja",
    root_dir="./docs",
    translations_dir="i18n",
    markdown=True,
)
run_translation(**settings, dry_run=True)
# After checking the preview, run these in the same environment:
run_translation(**settings, json_events_path="translation-events.ndjson")
run_translation(**settings, dry_run=True)
run_review(**settings)
```

ตรวจทานเลย์เอาต์ที่กำหนดเองอย่างรอบคอบ หากการวินิจฉัยมองคำแปลที่สร้างขึ้น
เป็นไฟล์ต้นฉบับ ให้ตรวจสอบการค้นหาไฟล์และรายการยกเว้นก่อนตีความจำนวน
อย่าลบคำแปลหรือปิดคำเตือนทั้งหมวดเพื่อให้การตรวจทานผ่าน

สำหรับ MCP ที่มีอยู่ ให้เรียกใช้ `run_translation` ด้วยการตั้งค่าเดียวกันและ
`dry_run=true`เมื่อต้องการดำเนินงานที่ได้รับอนุญาตแล้ว ให้ตั้งค่า `dry_run=false` และ
`confirm_write=true`ตรวจสอบ `ok`, `error`และ `events`ใช้ `run_review`
หลังจากนั้น ชื่อเครื่องมืออาจมีเนมสเปซเฉพาะของโฮสต์

## Markdown ที่มีเอเจนต์ช่วย

API Python สาธารณะและ MCP ใช้สัญญา prepare/finish เดียวกัน สำหรับ Python
ให้บันทึกงานและส่วนข้อความที่แปลแล้วเป็น JSON แบบ UTF-8 ไว้นอกขอบเขตการสแกนซอร์ส หาก
จำเป็นต้องใช้สถานะร่วมกันระหว่างคำสั่งแยกกัน อย่าเก็บสถานะงานไว้ในหน่วยความจำเพียงอย่างเดียว
ระหว่างโปรเซสเชลล์

```python
from co_op_translator.api import (
    start_markdown_agent_translation,
    finish_markdown_agent_translation,
)

job = start_markdown_agent_translation(
    document=source_text,
    language_code="ko",
    source_path="docs/guide.md",
)
# Read job["chunks"]. Translate each chunk["source"] using chunk["prompt"].
# Keep every placeholder exactly as returned. Use chunk["id"] as chunk_id.
translated_chunks = [
    {"chunk_id": chunk_id, "translated_text": translated_text}
    for chunk_id, translated_text in completed_translations
]
result = finish_markdown_agent_translation(job, translated_chunks)
# Inspect result["warnings"], then use result["content"].
```

`source_text` และ `completed_translations` ด้านบนคือข้อความต้นฉบับและคำแปลจริงที่
เอเจนต์โฮสต์ส่งมาให้ ไม่ใช่ลูปผู้ให้บริการอัตโนมัติ หากปลายทางเปลี่ยนพาธสัมพัทธ์ ให้เรียกใช้
ก่อนบันทึก แล้วตรวจสอบตัวอย่างโค้ดที่ถูกเขียนใหม่: `rewrite_markdown_paths`
ก่อนบันทึก แล้วตรวจสอบตัวอย่างโค้ดที่ถูกเขียนใหม่:

```python
from co_op_translator.api import rewrite_markdown_paths

content = rewrite_markdown_paths(
    result["content"],
    source_path="docs/guide.md",
    target_path="translations/ko/docs/guide.md",
    policy={
        "language_code": "ko",
        "root_dir": ".",
        "translations_dir": "translations",
        "translation_types": ["markdown"],
    },
)
```

เมื่อใช้ MCP ให้ส่ง `job` ต้นฉบับฉบับเต็มและส่วนข้อความที่แปลแล้วไปยัง
`finish_markdown_agent_translation`จากนั้นเขียน `content`.

## โน้ตบุ๊กที่มีเอเจนต์ช่วย

ใช้ `start_notebook_agent_translation(notebook, language_code, source_path)` และ
`finish_notebook_agent_translation(job, translated_chunks)` แทน แปล
ส่วนข้อความของเซลล์ Markdown ที่ส่งกลับมา คงรหัสเซลล์ โค้ด เอาต์พุต จำนวนการเรียกใช้
และข้อมูลเมตาของโน้ตบุ๊กไว้ ใช้ `rewrite_notebook_paths` สำหรับพาธที่เปลี่ยนแปลง
ผลลัพธ์ finish จะเก็บสตริง JSON ไว้ใน `result["notebook"]`ส่วน Markdown
ใช้ `result["content"]`ตรวจสอบ `result["warnings"]`แยกวิเคราะห์ JSON ของโน้ตบุ๊ก
แล้วเปรียบเทียบเซลล์ที่ไม่ใช่ Markdown กับต้นฉบับ

## การกำหนดค่าและเอกสารอ้างอิงปัจจุบัน

ใช้การกำหนดค่าที่มีอยู่ งานแบบแบตช์ของที่เก็บโค้ดต้องมีข้อมูลรับรอง Azure OpenAI, OpenAI หรือ
Anthropic ส่วนข้อความในรูปภาพต้องใช้ Azure AI Vision เพิ่มเติม โหมดเอเจนต์โฮสต์
ด้านบนไม่ใช้ข้อมูลรับรองของผู้ให้บริการเหล่านั้น

- [การกำหนดค่าผู้ให้บริการ](https://azure.github.io/co-op-translator/configuration/)
- [API Python](https://azure.github.io/co-op-translator/api/)
- [การตั้งค่าและเครื่องมือ MCP](https://azure.github.io/co-op-translator/mcp/)
- [เอกสารอ้างอิง CLI](https://azure.github.io/co-op-translator/cli/)

โปรดดูวิธีใช้ของเวอร์ชันที่ติดตั้งและเอกสารอ้างอิงเหล่านี้ หากลักษณะการทำงานแตกต่างออกไป