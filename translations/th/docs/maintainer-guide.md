# คู่มือผู้ดูแล

หน้านี้สรุปวิธีเชื่อมโยง API, CLI และเว็บไซต์เอกสารเข้าด้วยกัน

## ขอบเขตของ Public API

API Python ที่เสถียรส่งออกจาก:

```python
co_op_translator.api
```

Public API จัดระเบียบเป็นตัวช่วยแปลเนื้อหา ตัวช่วยเขียนเส้นทางใหม่ การจัดการโปรเจกต์ และการตรวจทาน:

```python
from co_op_translator.api import (
    ImageTranslationOptions,
    MarkdownTranslationOptions,
    NotebookTranslationOptions,
    TranslationBaseline,
    TranslationStateProvider,
    TranslationUpdate,
    run_review,
    run_translation,
    rewrite_markdown_paths,
    rewrite_notebook_paths,
    translate_image_content,
    translate_markdown_content,
    translate_notebook_content,
    translate_project,
)
```

`TranslationStateProvider` เป็นขอบเขตการบันทึกข้อมูลสำหรับการเชื่อมต่อแบบโฮสต์
ต้องแยกตัวเลือกที่สร้างขึ้นออกจากข้อมูลฐานที่ยอมรับแล้ว เพื่อไม่ให้
คำแปลที่ยังไม่รวมเข้าด้วยกันกลายเป็นแหล่งข้อมูลอ้างอิงหลัก

เมื่อเพิ่ม Public API ใหม่ ให้อัปเดต:

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- การทดสอบ API ที่เกี่ยวข้องใน `tests/co_op_translator/`เช่น `test_api.py` หรือ `test_review_api.py`

หลีกเลี่ยงการระบุว่า `core` โมดูลเป็น API ที่เสถียร เว้นแต่โปรเจกต์ตั้งใจรองรับโมดูลเหล่านั้นโดยตรง

## จุดเริ่มต้น CLI

แพ็กเกจกำหนด Poetry scripts ต่อไปนี้:

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` เลือกทำงานตามชื่อสคริปต์:

- `translate` เรียกใช้ `co_op_translator.cli.translate.translate_command`
- `evaluate` เรียกใช้ `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` เรียกใช้ `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` เรียกใช้ `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` ข้าม `__main__.py` และเรียกใช้ `co_op_translator.mcp.server:main` โดยตรง

เมื่อเพิ่มหรือเปลี่ยนตัวเลือก CLI ให้อัปเดต:

- รายการที่เกี่ยวข้อง `src/co_op_translator/cli/*.py` คำสั่ง
- `docs/cli.md`
- การทดสอบที่เกี่ยวข้องกับ CLI หากมีการเปลี่ยนแปลงพฤติกรรม

## เซิร์ฟเวอร์ MCP

เซิร์ฟเวอร์ MCP อยู่ใน:

```python
co_op_translator.mcp.server
```

เซิร์ฟเวอร์นี้ตั้งใจให้ห่อหุ้ม Public API ของ Python แทนการเรียกใช้ `core` โมดูลระดับต่ำกว่าโดยตรง รักษาขอบเขตนี้ไว้เพื่อให้ไคลเอ็นต์ MCP ผู้เรียกใช้ Python และ CLI มีพฤติกรรมเหมือนกัน

เมื่อเพิ่มหรือเปลี่ยนเครื่องมือ MCP ให้อัปเดต:

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` หากมีการเปลี่ยนแปลงขอบเขตของ Public API

เครื่องมือแปลในที่เก็บสามารถเรียกใช้จากโมเดลผ่าน MCP และเขียนไฟล์ได้จำนวนมาก ให้คง `dry_run=True` ไว้เป็นค่าเริ่มต้น และกำหนดให้ต้องใช้ `confirm_write=True` ก่อนแปลโปรเจกต์โดยไม่ใช้โหมด dry-run

## ขั้นตอนการแปล

ขั้นตอนการแปลโปรเจกต์ระดับสูงมีดังนี้:

1. แยกวิเคราะห์อาร์กิวเมนต์ CLI หรือพารามิเตอร์ API
2. ตรวจสอบการกำหนดค่า LLM ด้วย `LLMConfig`.
3. ตรวจสอบผู้ให้บริการรูปภาพที่กำหนดค่าไว้เมื่อเลือกการแปลรูปภาพ
4. ปรับรูปแบบรหัสภาษาให้เป็นมาตรฐาน
5. ตรวจหา alias ของโฟลเดอร์ภาษารุ่นเก่า
6. ประเมินปริมาณการแปล
7. อัปเดตภาษาใน README/และส่วนหลักสูตรเมื่อเกี่ยวข้อง
8. มอบหมายการแปลโปรเจกต์ให้กับ `ProjectTranslator`.
9. `ProjectTranslator` มอบหมายการประมวลผลไฟล์ให้กับ `TranslationManager`.

`TranslationManager` ประกอบด้วย mixin สำหรับประเภทไฟล์เฉพาะด้าน:

- `ProjectMarkdownTranslationMixin` จัดการการอ่านไฟล์ Markdown การแปลเนื้อหา การเขียนเส้นทางใหม่ เมทาดาทา ข้อความปฏิเสธความรับผิด และการเขียนไฟล์
- `ProjectNotebookTranslationMixin` จัดการการอ่านไฟล์โน้ตบุ๊ก การแปลเซลล์ Markdown การเขียนเส้นทางใหม่ เมทาดาทา ข้อความปฏิเสธความรับผิด และการเขียนไฟล์
- `ProjectImageTranslationMixin` จัดการการค้นหารูปภาพ การดึงข้อความ/การแปล การเขียนรูปภาพที่เรนเดอร์แล้ว และเมทาดาทา

API เนื้อหาระดับต่ำกว่าจะข้ามเวิร์กโฟลว์ของโปรเจกต์:

1. `translate_markdown_content` และ `translate_notebook_content` แปลเฉพาะเนื้อหาที่อยู่ในหน่วยความจำ
2. `translate_image_content` แปลข้อความในรูปภาพเดียวและส่งคืนออบเจ็กต์รูปภาพที่เรนเดอร์แล้ว
3. `rewrite_markdown_paths` และ `rewrite_notebook_paths` เป็นตัวช่วยประมวลผลภายหลังโดยเฉพาะ โดยไม่ทำการแปลหรือเขียนข้อมูลลงโปรเจกต์

## ขั้นตอนการตรวจทาน

ขั้นตอนการตรวจทานแบบกำหนดแน่นอนมีดังนี้:

1. แยกวิเคราะห์อาร์กิวเมนต์ CLI หรือพารามิเตอร์ API
2. ปรับรูปแบบรหัสภาษาที่ร้องขอให้เป็นมาตรฐาน
3. สร้างเป้าหมายการตรวจทานอย่างน้อยหนึ่งรายการจาก `root_dir`, `root_dirs`หรือ `groups`.
4. จำกัดไฟล์ต้นทางได้ตามต้องการด้วย `--changed-from`.
5. เรียกใช้การตรวจสอบแบบกำหนดแน่นอนสำหรับโครงสร้าง ความใหม่ของคำแปล ความถูกต้องของ Markdown และเส้นทางลิงก์ในเครื่อง/และรูปภาพ
6. พิมพ์ผลลัพธ์เป็นข้อความหรือ Markdown รูปแบบ GitHub
7. ออกจากโปรแกรมโดยแสดงสถานะล้มเหลวเมื่อพบข้อผิดพลาดจากการตรวจทาน

ขั้นตอนการตรวจทานไม่ต้องใช้ API keys และยังพร้อมใช้งานสำหรับการตรวจสอบในเครื่องหรือ CI ของผู้ใช้ที่เลือกเปิดใช้ ที่เก็บนี้ไม่ได้เรียกใช้ `co-op-review` โดยอัตโนมัติในทุก pull request

## การอัปเดต dependencies ที่ตรึงเวอร์ชันไว้

หลังเปลี่ยน dependency ใน `pyproject.toml`ให้เรียกใช้ `poetry lock` แล้วสร้าง exports ทั้งสองชุดใหม่ด้วย `poetry-plugin-export`เก็บค่า SHA-256 hashes ไว้

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

คง `az-ai-healthcheck[vision]` และ `pyjwt[crypto]` ไว้ใน `requirements.txt` หาก exporter ไม่รวมชื่อเพิ่มเติมไว้ ให้เรียกใช้ `python -m pytest tests/test_dependency_manifests.py` เพื่อตรวจสอบเวอร์ชัน hashes และ extras เทียบกับไฟล์ lock

สภาพแวดล้อมสำหรับ build, docs และการเริ่มต้นใช้งาน Poetry มีไฟล์ `requirements-*.in` แยกกัน หากต้องการรีเฟรชรายการใด ให้เรียกใช้คำสั่งในส่วนหัวของ `.txt` ที่เกี่ยวข้อง พร้อมกับ `--upgrade`งาน fuzz ใช้ wheel สำหรับ Linux x86-64 และ Python 3.12 ใน `requirements-fuzz.txt`.

## เว็บไซต์เอกสาร

เว็บไซต์เอกสารกำหนดค่าด้วย:

```text
mkdocs.yml
requirements-docs.txt
docs/
```

ไดเรกทอรี `docs/` เป็นแหล่งเอกสารหลักที่เชื่อถือได้ อย่าเพิ่มคู่มือสำหรับผู้ใช้ปลายทางนอกไดเรกทอรีนี้ เว้นแต่โปรเจกต์ตั้งใจเพิ่มพื้นที่เผยแพร่เอกสารอีกแห่ง

สร้างในเครื่อง:

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

ดูตัวอย่างในเครื่อง:

```bash
python -m mkdocs serve
```

เว็บไซต์ที่สร้างขึ้นจะเขียนไว้ใน `site/`ซึ่ง git จะละเว้น

## เวิร์กโฟลว์ GitHub Pages

`.github/workflows/docs.yml` สร้างเว็บไซต์เมื่อมี pull request และเผยแพร่เมื่อมีการ push ไปยัง `main`.

เวิร์กโฟลว์นี้ติดตั้ง:

```bash
pip install --require-hashes -r requirements-docs.txt
```

เวิร์กโฟลว์ docs ติดตั้งเฉพาะชุดเครื่องมือสำหรับเอกสารเท่านั้น `mkdocs.yml` ชี้ `mkdocstrings` ไปที่ `src/` เพื่อให้เรนเดอร์หน้าของ Public API จาก source tree ได้โดยไม่ต้องติดตั้ง dependencies ระหว่างรันทั้งหมด หากในอนาคตเอกสาร API ต้องนำเข้าผู้ให้บริการระหว่างรันที่เป็นตัวเลือกในระหว่าง build ให้อัปเดตทั้ง `.github/workflows/docs.yml` และคู่มือนี้ไปพร้อมกัน

## เกณฑ์คุณภาพของเอกสาร

ก่อนรวมการเปลี่ยนแปลงเอกสาร ให้เรียกใช้:

```bash
python -m mkdocs build --strict
git diff --check
```

ใช้การ build แบบเข้มงวด เพื่อให้ตรวจพบลิงก์เสีย รายการนำทางที่ไม่ถูกต้อง และปัญหาการเรนเดอร์ API ได้ตั้งแต่เนิ่น ๆ