# Python API

Python API สาธารณะที่เสถียรส่งออกจาก `co_op_translator.api`โดยส่วนใหญ่การผสานการทำงานจะใช้เวิร์กโฟลว์ใดเวิร์กโฟลว์หนึ่งต่อไปนี้:

| สถานการณ์ | ใช้เมื่อ | API หลัก |
| --- | --- | --- |
| แปลไฟล์หรือเอกสารแต่ละรายการ | แอปพลิเคชันของคุณอ่านเนื้อหาต้นฉบับ เรียกใช้ Co-op Translator เพื่อแปล และกำหนดตำแหน่งบันทึกผลลัพธ์เอง | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| เตรียมเนื้อหาสำหรับการแปลโดยเอเจนต์ของโฮสต์ | โฮสต์ MCP หรือโมเดลแอปพลิเคชันของคุณจะแปลส่วนเนื้อหา ส่วน Co-op Translator จะจัดการแบ่งส่วนและประกอบกลับ | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| แปลที่เก็บทั้งชุด | คุณต้องการให้ Python API ทำงานเหมือน CLI และจัดการการค้นหา เส้นทางเอาต์พุต ข้อมูลเมตา การล้างข้อมูล และการเขียนไฟล์ | `run_translation` |

โมดูลระดับล่างส่วนใหญ่ใน `core`, `config`, `review`และ `utils` เป็นรายละเอียดการใช้งานภายในที่จุดเข้าใช้งาน API เหล่านี้ใช้

ไคลเอ็นต์ MCP ใช้ API สาธารณะเดียวกันผ่าน [เซิร์ฟเวอร์ MCP](mcp.md). ใช้หน้านี้เมื่อเรียกใช้ Python โดยตรง และใช้คู่มือ MCP เมื่อต้องการให้เอเจนต์หรือเครื่องมือแก้ไขเข้าถึง Co-op Translator หากกำลังเลือกระหว่าง CLI, Python API และ MCP ให้เริ่มจาก [เลือกเวิร์กโฟลว์ของคุณ](workflows.md).

## ขั้นตอนการใช้ API ครั้งแรก

เริ่มที่นี่หากคุณเรียกใช้ Co-op Translator จากโค้ด Python:

1. กำหนดค่าผู้ให้บริการ LLM ตามที่อธิบายไว้ใน [การกำหนดค่า](configuration.md)เว้นแต่คุณจะเตรียมเฉพาะส่วนของ Markdown หรือโน้ตบุ๊กสำหรับการแปลโดยเอเจนต์ของโฮสต์
2. ตัดสินใจว่าแอปพลิเคชันของคุณเป็นผู้จัดการไฟล์ I/O
3. ใช้ API สำหรับเนื้อหาเมื่อแอปพลิเคชันของคุณอ่านและเขียนไฟล์แต่ละรายการ
4. ใช้ `run_translation` เมื่อ Co-op Translator ควรประมวลผลที่เก็บเหมือน CLI
5. ใช้ `run_review` หลังการแปล หากต้องการตรวจสอบแบบกำหนดแน่นอนในระบบอัตโนมัติ

| เป้าหมาย | API ที่ควรเริ่มใช้ |
| --- | --- |
| แปลสตริงหรือไฟล์ Markdown หนึ่งรายการ | `translate_markdown_content` |
| แปลข้อมูลโน้ตบุ๊กหนึ่งชุด | `translate_notebook_content` |
| แปลภาพหนึ่งภาพ | `translate_image_content` |
| ให้เอเจนต์ของโฮสต์แปลส่วนของ Markdown หรือโน้ตบุ๊ก | `start_markdown_agent_translation` หรือ `start_notebook_agent_translation` |
| เขียนลิงก์ที่แปลแล้วใหม่หลังเลือกเส้นทางเอาต์พุต | `rewrite_markdown_paths` หรือ `rewrite_notebook_paths` |
| แปลที่เก็บทั้งหมด | `run_translation` |
| ตรวจทานเอาต์พุตที่แปลแล้ว | `run_review` |

## สถานการณ์ที่ 1: แปลไฟล์หรือเอกสารแต่ละรายการ

ใช้เวิร์กโฟลว์นี้เมื่อคุณมีไฟล์ บัฟเฟอร์ในเครื่องมือแก้ไข ข้อมูลโน้ตบุ๊ก คำขอ MCP หรืออินพุตจากไปป์ไลน์ที่กำหนดเองอยู่แล้ว โค้ดของคุณเป็นผู้จัดการไฟล์ I/O:

1. อ่านเนื้อหาต้นฉบับ
2. เรียกใช้ API สำหรับแปลเนื้อหา
3. เลือกเรียกใช้ API สำหรับเขียนเส้นทางใหม่ หากจะบันทึกเนื้อหาที่แปลแล้วลงในโฟลเดอร์คำแปลของโปรเจ็กต์
4. บันทึกหรือส่งคืนผลลัพธ์จากแอปพลิเคชันของคุณ

API สำหรับแปลเนื้อหาไม่ค้นหาโปรเจ็กต์ ไม่เขียนข้อมูลเมตา ไม่ต่อท้ายข้อจำกัดความรับผิด และไม่เขียนลิงก์ใหม่โดยอัตโนมัติ

### ไฟล์ Markdown

```python
import asyncio
from pathlib import Path

from co_op_translator.api import (
    rewrite_markdown_paths,
    translate_markdown_content,
)


async def main() -> None:
    source_path = Path("docs/guide.md")
    target_path = Path("translations/ko/docs/guide.md")

    translated = await translate_markdown_content(
        source_path.read_text(encoding="utf-8"),
        "ko",
        {"source_path": source_path},
    )

    rewritten = rewrite_markdown_paths(
        translated,
        source_path=source_path,
        target_path=target_path,
        policy={
            "language_code": "ko",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["markdown", "images"],
        },
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten, encoding="utf-8")


asyncio.run(main())
```

หากไฟล์ Markdown ที่แปลแล้วจะไม่ได้อยู่ในโครงสร้างโปรเจ็กต์ของ Co-op Translator ให้ข้าม `rewrite_markdown_paths` แล้วบันทึกสตริงที่แปลแล้วโดยตรง

### ไฟล์โน้ตบุ๊ก

```python
import asyncio
from pathlib import Path

from co_op_translator.api import (
    rewrite_notebook_paths,
    translate_notebook_content,
)


async def main() -> None:
    source_path = Path("docs/tutorial.ipynb")
    target_path = Path("translations/ja/docs/tutorial.ipynb")

    translated_json = await translate_notebook_content(
        source_path.read_text(encoding="utf-8"),
        "ja",
        {"source_path": source_path},
    )

    rewritten_json = rewrite_notebook_paths(
        translated_json,
        source_path=source_path,
        target_path=target_path,
        policy={
            "language_code": "ja",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["notebook", "images"],
        },
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten_json, encoding="utf-8")


asyncio.run(main())
```

`translate_notebook_content` แปลเซลล์ Markdown และคงเซลล์ที่ไม่ใช่ Markdown ไว้ การเขียนเส้นทางใหม่จะใช้กับเซลล์ Markdown เท่านั้น

### ไฟล์ภาพ

```python
from pathlib import Path

from co_op_translator.api import translate_image_content

source_path = Path("docs/images/hero.png")
target_path = Path("translated_images/fr/hero.png")

translated_image = translate_image_content(
    source_path,
    "fr",
    {
        "root_dir": ".",
        "fast_mode": False,
    },
)

target_path.parent.mkdir(parents=True, exist_ok=True)
translated_image.save(target_path)
```

`translate_image_content` อ่านภาพต้นฉบับและส่งคืนภาพที่แสดงผลเป็น `PIL.Image.Image`โดยจะไม่เขียนข้อมูลเมตาของภาพที่แปลแล้ว

## สถานการณ์ที่ 2: แปลที่เก็บทั้งชุด

ใช้เวิร์กโฟลว์นี้เมื่อคุณต้องการให้ Python API ทำงานเหมือน `translate` CLI `run_translation` ค้นหาไฟล์ที่รองรับ แปลประเภทเนื้อหาที่เลือก เขียนเส้นทางใหม่ เขียนไฟล์เอาต์พุต อัปเดตข้อมูลเมตา และทำงานบำรุงรักษาการแปล เช่น การล้างข้อมูล

`run_translation` เป็นจุดเข้าใช้งานหลักที่แนะนำสำหรับการประสานงานโปรเจ็กต์ `translate_project` ส่งออกเป็นชื่อแทนเพื่อความเข้ากันได้ โดยมีพฤติกรรมเหมือนกัน

แปลไฟล์ Markdown ในที่เก็บปัจจุบันเป็นภาษาเกาหลีและภาษาญี่ปุ่น:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

แปลเฉพาะโน้ตบุ๊กจากรูทโปรเจ็กต์ที่ระบุ:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

ดูตัวอย่างปริมาณการแปลโดยไม่เขียนไฟล์:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

กำหนดแหล่งที่มา เอาต์พุต การค้นหา และการตั้งค่าบริบทอย่างชัดเจนสำหรับการทำงานของเอเจนต์:

```python
run_translation(
    language_codes="ko ja",
    source="docs",
    output="docs/i18n",
    include=["guides/**/*.md"],
    exclude=["archive/**"],
    markdown=True,
    context_file="translation-context.md",
    dry_run=True,
    plan_json_path="artifacts/translation-plan.json",
)
```

`source` และ `output` เป็นชื่อแทนของ `root_dir` และ `translations_dir`.
ตัวแก้ไขเส้นทางที่ใช้ร่วมกันจะยกเว้นไดเรกทอรีเอาต์พุตที่ซ้อนอยู่โดยอัตโนมัติ
ภายในแหล่งที่มา สตริงบริบทหรือไฟล์บริบท UTF-8 จะถูกแทรกหลัง
กฎบังคับสำหรับการคงรูปแบบไวยากรณ์ และก่อนเนื้อหาต้นฉบับ

แปลไฟล์ข้อความพร้อมกันในแต่ละขั้นตอนการแปล:

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` ต้องเป็นจำนวนเต็มบวก และค่าเริ่มต้นคือ `1`. ค่านี้กำหนดจำนวนงานที่กำลังทำงานอยู่
ไฟล์//งานภาษา รวมถึงคำแปลที่ล้าสมัยและภาษาที่มีเฉพาะ README
ภาพยังคงใช้การทำงานพร้อมกันแบบเดิม ส่วนรูทและกลุ่มยังคงทำงาน
ตามลำดับ เลือกขีดจำกัดที่เหมาะกับโควตาของผู้ให้บริการ นี่ไม่ใช่ตัวจำกัด
อัตราคำขอต่อนาที ผลลัพธ์ยังคงเชื่อมโยงกับคู่
ไฟล์/และภาษาเดิม แม้งานจะเสร็จไม่เรียงตามลำดับ

บันทึกเหตุการณ์ความคืบหน้าแบบมีโครงสร้างสำหรับการผสานการทำงาน:

```python
from co_op_translator.api import TranslationEvent, run_translation


def on_event(event: TranslationEvent) -> None:
    payload = event.to_dict()
    # Store payload in your job-event table or stream it to your UI.


run_translation(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    progress_callback=on_event,
)
```

เหตุการณ์ใช้สคีมาแบบกำหนดเวอร์ชัน `co-op.translation.event.v1`. การผสานการทำงานควร
อาศัยฟิลด์ที่เสถียร เช่น `type` และ `stage_key`ไม่ใช่ข้อความ
บนคอนโซลที่แสดงต่อผู้ใช้ หรือ `stage_label`. ทุกเหตุการณ์มี `schema`, `type`,
`run_id`และ `timestamp`ส่วนฟิลด์เฉพาะประเภทจะประกอบด้วยไฟล์และภาษา
บล็อกที่ลองใหม่และจำนวนครั้งที่พยายาม ความคืบหน้าของขั้นตอน ค่าประมาณ และจำนวนรายการที่แปลแล้วและ
ล้มเหลว เหตุการณ์ไม่มีข้อมูลรับรองของผู้ให้บริการ พรอมต์ หรือ
เนื้อหาเอกสารที่แปลแล้ว

เมื่อกำหนด `plan_json_path` แผนจะใช้
`co-op.translation.plan.v1`. โดยจะบันทึกเส้นทางที่แก้ไขแล้ว รูปแบบ include และ exclude
ภาษา คู่ไฟล์-ภาษาใหม่/ที่ล้าสมัย/และปัจจุบัน ค่าประมาณ และ
ว่าจำเป็นต้องเข้าถึงผู้ให้บริการหรือไม่ แผนสำหรับหลายรูทจะมี `plans`
อาร์เรย์ของระเบียนแยกตามรูท

แปลรูทเนื้อหาหลายรายการในการเรียกครั้งเดียว:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

เขียนคำแปลลงในกลุ่มเอาต์พุตที่ระบุอย่างชัดเจน:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ja",
    markdown=True,
    groups=[
        ("./course-a", "./localized/course-a"),
        ("./course-b", "./localized/course-b"),
    ],
)
```

ใช้ตัวแทนแยกตามภาษา หากแต่ละภาษาควรมีไดเรกทอรีย่อยซ้อนอยู่:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    groups=[
        ("./course", "./translations/<lang>/course"),
    ],
)
```

หากไม่ได้กำหนด `markdown`, `notebook`, หรือ `images` API จะแปลประเภทที่รองรับทั้งหมด ได้แก่ Markdown โน้ตบุ๊ก และภาพ

<a id="configure-markdown-recovery-models"></a>

**กำหนดค่าโมเดลสำรองสำหรับ Markdown**

ส่งชื่อ deployment จากทรัพยากร Azure OpenAI ที่กำหนดค่าไว้รายการแรก เพื่อเลือก
โมเดลหลักและโมเดลสำรองสำหรับการแปลด้วย Python

```python
from co_op_translator.api import MarkdownModelOptions, run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    markdown_models=MarkdownModelOptions(
        primary_deployment="markdown-primary",
        recovery_deployment="markdown-recovery",
        max_recovery_calls=20,
    ),
)
```

เมื่อ deployment หลักไม่ผ่านการตรวจสอบเอาต์พุตของส่วนเนื้อหาสองครั้ง Co-op
Translator จะใช้ deployment สำรองกับส่วนนั้นหนึ่งครั้ง หากตัวแปล
ตรวจสอบตอนต้นของส่วนเนื้อหาแล้ว ก็จะส่งเฉพาะส่วนที่ขาด งบประมาณนี้
ครอบคลุมทุกไฟล์และทุกกลุ่มในการทำงานครั้งนี้ หากขอหลายภาษา
งบประมาณจะถูกแบ่งเท่า ๆ กัน โดยจัดสรรการเรียกเพิ่มเติมตามลำดับ
ของคำขอ หากจำนวนภาษาเกินงบประมาณ แต่ละภาษา
จะใช้ได้หนึ่งครั้งในขณะที่ยังมีงบประมาณเหลือในการทำงาน

เมื่อการตรวจสอบตำแหน่งลิงก์หรือโค้ดล้มเหลว การลองใหม่จะแปลส่วนข้อความที่แก้ไขได้
ประกอบกลับใน Markdown ต้นฉบับ และตรวจสอบผลลัพธ์
เมื่อกำหนดเส้นทางโมเดล Markdown ไว้อย่างชัดเจน การตรวจสอบจะคง
ลำดับเดิมของตัวทำเครื่องหมายลิงก์และโค้ดที่ได้รับการป้องกันในแต่ละบรรทัด และปฏิเสธ
โค้ด Markdown ใหม่ที่เพิ่มนอกตัวทำเครื่องหมายเหล่านั้น

### คงการแก้ไขที่มนุษย์ยอมรับแล้วด้วยผู้ให้บริการสถานะการแปล

โดยค่าเริ่มต้น Co-op Translator จะทำงานต่อในระดับไฟล์ ไฟล์ที่เสร็จแล้วและมี
แฮชต้นฉบับตรงกันจะถูกข้าม ส่วนไฟล์ที่ล้มเหลวจะลองใหม่ในการ
ทำงานครั้งถัดไป เมื่อไฟล์ Markdown ต้นฉบับล้าสมัย ระบบจะสร้างไฟล์ที่แปลแล้วใหม่ทั้งหมด
ขณะนี้ยังไม่รองรับการบันทึกสถานะเพื่อทำงานต่อในระดับบล็อก การผสานการทำงานแบบโฮสต์
สามารถส่ง `TranslationStateProvider` เพื่อคงการแก้ไขของมนุษย์
ในบล็อกต้นฉบับที่ไม่มีการเปลี่ยนแปลงได้

ผู้ให้บริการจะจัดหาคู่ต้นฉบับ/และเป้าหมายที่ยอมรับล่าสุด และบันทึก
ตัวเลือกใหม่ การยอมรับยังคงเป็นความรับผิดชอบของการผสานการทำงาน เช่น
หลังจากรวมคำขอดึงการแปลแล้ว:

```python
from pathlib import Path

from co_op_translator.api import (
    TranslationBaseline,
    TranslationUpdate,
    run_translation,
)


class DatabaseTranslationState:
    def load_baseline(
        self,
        *,
        source_path: Path,
        translation_path: Path,
        language_code: str,
    ) -> TranslationBaseline | None:
        row = load_accepted_translation(
            source_path=source_path,
            translation_path=translation_path,
            language_code=language_code,
        )
        if row is None:
            return None
        return TranslationBaseline(
            source_text=row.source_text,
            target_text=row.target_text,
            revision=row.accepted_revision,
        )

    def record_candidate(
        self,
        *,
        source_path: Path,
        translation_path: Path,
        language_code: str,
        source_text: str,
        target_text: str,
        update: TranslationUpdate,
    ) -> None:
        save_translation_candidate(
            source_path=source_path,
            translation_path=translation_path,
            language_code=language_code,
            source_text=source_text,
            target_text=target_text,
            mode=update.mode,
            fallback_reason=update.fallback_reason,
        )


run_translation(
    language_codes="ko",
    root_dir="./course",
    markdown=True,
    translation_state_provider=DatabaseTranslationState(),
)
```

สำหรับไฟล์ Markdown ที่มีข้อมูลพื้นฐานที่ยอมรับแล้วและถูกต้อง Co-op Translator จะจัดแนว
บล็อก Markdown ระดับบนสุด บล็อกต้นฉบับที่ไม่เปลี่ยนแปลงจะใช้บล็อกคำแปลปัจจุบันซ้ำ
รวมถึงการแก้ไขโดยผู้ใช้ ส่วนบล็อกต้นฉบับที่เปลี่ยนแปลงหรือเพิ่มเข้ามาจะถูกส่ง
ไปแปล และบล็อกต้นฉบับที่ลบออกจะถูกนำออก หากจัดแนวได้ไม่ชัดเจน
โครงสร้างเป้าหมายเปลี่ยนไป การแปลบล็อกไม่ถูกต้อง หรือไม่มีข้อมูลพื้นฐาน
Co-op Translator จะย้อนกลับไปใช้เส้นทางการแปลทั้งไฟล์ที่มีอยู่
อย่างปลอดภัย

API นี้จัดเก็บสถานะการแปลเอกสาร ไม่ใช่หน่วยความจำการแปลวลีหรือ
ส่วนข้อความข้ามเอกสาร ปัจจุบันใช้กับการแปลโปรเจ็กต์ Markdown
พฤติกรรมของโน้ตบุ๊กและภาพไม่เปลี่ยนแปลง การส่ง `update=True`
ยังคงเป็นการร้องขอให้สร้างใหม่ทั้งไฟล์

หากแปลไฟล์ไม่ได้ตั้งแต่หนึ่งไฟล์ขึ้นไป `run_translation` จะแสดงข้อผิดพลาด
`PartialTranslationError` หลังจากเวิร์กโฟลว์โปรเจ็กต์เสร็จสิ้น แทนที่จะ
รายงานว่าทำงานสำเร็จทั้งที่เอาต์พุตขาดหายไป ฟิลด์ `translated`, `failed`,
และ `errors` จะอธิบายผลลัพธ์บางส่วน การผสานการทำงานควรเก็บ
สถานะการแปลที่ยอมรับก่อนหน้าของไฟล์ที่ล้มเหลวไว้

## ตรวจทานเอาต์พุตที่แปลแล้ว

`run_review` เรียกใช้การตรวจสอบการแปลแบบกำหนดแน่นอนโดยไม่ต้องใช้ข้อมูลรับรอง LLM หรือ Vision

!!! หมายเหตุ "เบตา"
    `run_review` เป็น API ตรวจทานแบบกำหนดแน่นอนรุ่นเบตา โดยจะไม่เรียกผู้ให้บริการโมเดลหรือเขียนไฟล์ แต่สคีมาของการตรวจสอบและปัญหาอาจมีการเปลี่ยนแปลง

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

หลังจากแปลเฉพาะ README ให้ใช้ขอบเขตเดียวกันในการตรวจทาน:

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` ตรวจทานเฉพาะ `README.md` ภายใต้รูทแหล่งที่มาที่กำหนดแต่ละแห่ง
รวมถึง `groups` และไดเรกทอรีเอาต์พุตที่กำหนดเอง ไม่รวมเอกสารอื่นและ
README ที่ซ้อนอยู่ หากไม่มี README ต้นฉบับ จะแสดงข้อผิดพลาด `ValueError`; การตรวจสอบการแปลที่ล้มเหลวจะแสดงข้อผิดพลาด
ขึ้น `RuntimeError`.

ตรวจทานเฉพาะไฟล์ที่เปลี่ยนแปลงจาก ref ฐาน และพิมพ์ผลลัพธ์รูปแบบ GitHub-flavored:

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    changed_from="origin/main",
    output_format="github",
)
```

## ตัวอย่าง API ที่คัดลอกไปวางได้

แปลเนื้อหา Markdown โดยไม่เขียนไฟล์:

```python
import asyncio

from co_op_translator.api import translate_markdown_content


async def main() -> None:
    translated = await translate_markdown_content(
        "# Hello\n\nWelcome to the course.",
        "ko",
    )
    print(translated)


asyncio.run(main())
```

การแปล Markdown จะป้องกันโค้ดใน fenced block, indented block และ inline, HTTP(S) URL,
ปลายทาง fragment ของ GitHub, ปลายทางลิงก์และภาพใน Markdown และ
`href`/`src` แอตทริบิวต์ HTML ก่อนส่งข้อความไปยังโมเดล ป้ายกำกับลิงก์ที่มองเห็นได้
ข้อความ HTML และร้อยแก้วโดยรอบยังคงแปลได้ ควรใส่ชื่อตัวแปรสภาพแวดล้อม
คำสั่งเชลล์ เส้นทางไฟล์ และตัวระบุการเขียนโปรแกรมไว้ในช่วงโค้ด
หรือระบุแนวทางการคงข้อความไว้อย่างชัดเจนผ่าน `context` หรือ
`context_file`.

แปลและเขียนลิงก์ Markdown ใหม่:

```python
import asyncio

from co_op_translator.api import rewrite_markdown_paths, translate_markdown_content


async def main() -> None:
    translated = await translate_markdown_content(
        "[Setup](../setup.md)\n\n![Hero](images/hero.png)",
        "ko",
        {"source_path": "docs/guide.md"},
    )
    rewritten = rewrite_markdown_paths(
        translated,
        source_path="docs/guide.md",
        target_path="translations/ko/docs/guide.md",
        policy={
            "language_code": "ko",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["markdown", "images"],
        },
    )
    print(rewritten)


asyncio.run(main())
```

แปลที่เก็บจาก Python:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

แปลหลายรูท:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=[
        "./docs",
        "./labs",
    ],
)
```

คงคำศัพท์จากอภิธานศัพท์:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    markdown=True,
    glossaries=[
        "Co-op Translator",
        "Azure AI Foundry",
        "GitHub Actions",
    ],
)
```

## จุดเข้าใช้งานสาธารณะ

```python
from co_op_translator.api import (
    ImageTranslationOptions,
    MarkdownTranslationOptions,
    NotebookTranslationOptions,
    TranslationBaseline,
    TranslationStateProvider,
    TranslationUpdate,
    finish_markdown_agent_translation,
    finish_notebook_agent_translation,
    run_review,
    run_translation,
    rewrite_markdown_paths,
    rewrite_notebook_paths,
    start_markdown_agent_translation,
    start_notebook_agent_translation,
    translate_image_content,
    translate_markdown_content,
    translate_notebook_content,
    translate_project,
)
```

::: co_op_translator.api.translate_markdown_content

::: co_op_translator.api.translate_notebook_content

::: co_op_translator.api.translate_image_content

::: co_op_translator.api.start_markdown_agent_translation

::: co_op_translator.api.finish_markdown_agent_translation

::: co_op_translator.api.start_notebook_agent_translation

::: co_op_translator.api.finish_notebook_agent_translation

::: co_op_translator.api.rewrite_markdown_paths

::: co_op_translator.api.rewrite_notebook_paths

::: co_op_translator.api.MarkdownTranslationOptions

::: co_op_translator.api.NotebookTranslationOptions

::: co_op_translator.api.ImageTranslationOptions

::: co_op_translator.api.TranslationBaseline

::: co_op_translator.api.TranslationStateProvider

::: co_op_translator.api.TranslationUpdate

::: co_op_translator.api.run_translation

::: co_op_translator.api.translate_project

::: co_op_translator.api.run_review

## API สำหรับแปลเนื้อหา

API สำหรับแปลเนื้อหามีไว้สำหรับการผสานการทำงานที่มีเนื้อหาอยู่ในหน่วยความจำแล้ว เช่น ส่วนขยายเครื่องมือแก้ไข เครื่องมือ MCP ตัวประมวลผลโน้ตบุ๊ก หรือไปป์ไลน์ที่กำหนดเอง

| ฟังก์ชัน | อินพุต | เอาต์พุต | ไฟล์ I/O | หมายเหตุ |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | ไม่ | ทำงานแบบอะซิงโครนัส แปลเฉพาะเนื้อหา Markdown ไม่เขียนลิงก์ใหม่ ไม่เขียนข้อมูลเมตา และไม่ต่อท้ายข้อจำกัดความรับผิด |
| `translate_notebook_content` | JSON ของโน้ตบุ๊ก `str` หรือ `dict` | JSON ของโน้ตบุ๊ก `str` | ไม่ | ทำงานแบบอะซิงโครนัส แปลเซลล์ Markdown และคงเซลล์ที่ไม่ใช่ Markdown ไว้ ไม่เขียนลิงก์ใหม่ ไม่เขียนข้อมูลเมตา และไม่ต่อท้ายข้อจำกัดความรับผิด |
| `translate_image_content` | พาธรูปภาพ | `PIL.Image.Image` | อ่านเฉพาะภาพต้นฉบับ | ทำงานแบบซิงโครนัส แยกและแปลข้อความในภาพ จากนั้นส่งคืนภาพที่เรนเดอร์แล้ว โดยจะไม่บันทึกข้อมูลเมตาของภาพที่แปลแล้ว |

`translate_markdown_content` และ `translate_notebook_content` ยอมรับ `source_path` ซึ่งเป็นค่าไม่บังคับผ่านตัวเลือกของฟังก์ชันเหล่านั้น โดยจะส่งพาธไปเป็นบริบทให้ตัวแปล ส่วนผู้เรียกยังคงต้องรับผิดชอบการปรับพาธตามความต้องการเฉพาะของโปรเจกต์หลังการแปล

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

สามารถส่งตัวเลือกเดียวกันเป็นพจนานุกรมได้เช่นกัน:

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## API การแปลโดยมีเอเจนต์ช่วย

API ที่มีเอเจนต์ช่วยไม่ได้เรียกใช้ผู้ให้บริการ LLM ที่กำหนดค่าไว้จาก Co-op Translator แต่จะเตรียมส่วนย่อยของ Markdown หรือโน้ตบุ๊กให้เอเจนต์ของโฮสต์แปล แล้วประกอบเนื้อหาสุดท้ายขึ้นใหม่จากส่วนย่อยที่แปลแล้ว

| ฟังก์ชัน | วัตถุประสงค์ |
| --- | --- |
| `start_markdown_agent_translation` | ส่งคืนงาน Markdown แบบครบในตัว ซึ่งมีส่วนย่อย พรอมป์ต์ และสถานะสำหรับการประกอบกลับ |
| `finish_markdown_agent_translation` | ประกอบ Markdown กลับจากงานและส่วนย่อยที่เอเจนต์ของโฮสต์แปลแล้ว |
| `start_notebook_agent_translation` | ส่งคืนงานโน้ตบุ๊กที่มีส่วนย่อยของเซลล์ Markdown สำหรับให้เอเจนต์ของโฮสต์แปล |
| `finish_notebook_agent_translation` | ประกอบ JSON ของโน้ตบุ๊กกลับ โดยคงเซลล์โค้ด ผลลัพธ์ และข้อมูลเมตาไว้ |

เวิร์กโฟลว์นี้มีไว้สำหรับโฮสต์ MCP เป็นหลัก หากต้องการแปลรีโพซิทอรีสำหรับใช้งานจริงโดยให้ Co-op Translator จัดการการเรียกผู้ให้บริการ ให้ใช้ `translate_markdown_content`, `translate_notebook_content`หรือ `run_translation`.

## API การปรับพาธ

API การปรับพาธไม่ได้ทำการแปล แต่จะอัปเดตลิงก์และพาธใน frontmatter หลังจากผู้เรียกทราบพาธต้นทาง พาธเป้าหมายที่แปลแล้ว และโครงสร้างโปรเจกต์

| ฟังก์ชัน | ขอบเขต | หมายเหตุ |
| --- | --- | --- |
| `rewrite_markdown_paths` | เนื้อหา Markdown และ frontmatter | ปรับลิงก์ Markdown และฟิลด์พาธใน frontmatter ที่รองรับให้เป็นพาธเป้าหมายที่แปลแล้ว |
| `rewrite_notebook_paths` | เซลล์ Markdown ใน JSON ของโน้ตบุ๊ก | ปรับพาธใน Markdown ของแต่ละเซลล์ และคงเซลล์ที่ไม่ใช่ Markdown ไว้โดยไม่มีการเปลี่ยนแปลง |

อาร์กิวเมนต์ `policy` อาจเป็นพจนานุกรมที่มีฟิลด์ต่อไปนี้:

| ฟิลด์ | จำเป็น | วัตถุประสงค์ |
| --- | --- | --- |
| `language_code` | ใช่ | รหัสภาษาปลายทาง เช่น `"ko"` หรือ `"pt-BR"`. |
| `root_dir` | ไม่ | รูทของโปรเจกต์ต้นทาง ค่าเริ่มต้นคือ `"."`. |
| `translations_dir` | ไม่ | ไดเรกทอรีเอาต์พุตสำหรับข้อความที่แปลแล้ว ค่าเริ่มต้นคือ `translations` ภายใต้ `root_dir`. |
| `translated_images_dir` | ไม่ | ไดเรกทอรีเอาต์พุตสำหรับภาพที่แปลแล้ว ค่าเริ่มต้นคือ `translated_images` ภายใต้ `root_dir`. |
| `translation_types` | ไม่ | ประเภทการแปลที่เปิดใช้งาน ค่าเริ่มต้นคือ Markdown โน้ตบุ๊ก และภาพ |
| `lang_subdir` | ไม่ | ไดเรกทอรีย่อยที่ไม่บังคับภายในโฟลเดอร์ของแต่ละภาษา |

## พารามิเตอร์การแปลโปรเจกต์

| พารามิเตอร์ | ประเภท | ค่าเริ่มต้น | วัตถุประสงค์ |
| --- | --- | --- | --- |
| `language_codes` | `str` | จำเป็น | รหัสภาษาปลายทางคั่นด้วยช่องว่าง เช่น `"ko ja fr"`หรือ `"all"`รหัสนามแฝงจะถูกปรับให้อยู่ในรูปแบบ BCP 47 มาตรฐาน |
| `root_dir` | `str` | `"."` | รูทโปรเจกต์สำหรับเป้าหมายการแปลเดียว จะไม่สนใจค่านี้เมื่อกำหนด `root_dirs` หรือ `groups` ไว้ |
| `source` | `str \| Path \| None` | `None` | นามแฝงของ `root_dir` สำหรับเป้าหมายการแปลเดียว |
| `update` | `bool` | `False` | ลบและสร้างคำแปลที่มีอยู่แล้วของภาษาที่เลือกขึ้นใหม่ |
| `images` | `bool` | `False` | รวมการแปลภาพด้วย [ผู้ให้บริการที่กำหนดค่าไว้](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | รวมการแปล Markdown |
| `notebook` | `bool` | `False` | รวมการแปลโน้ตบุ๊ก Jupyter |
| `debug` | `bool` | `False` | เปิดใช้การบันทึกล็อกเพื่อดีบัก |
| `save_logs` | `bool` | `False` | บันทึกไฟล์ล็อกระดับ DEBUG ไว้ใต้ไดเรกทอรีรูท `logs/` ไดเรกทอรี |
| `yes` | `bool` | `True` | ยืนยันพรอมป์ต์โดยอัตโนมัติสำหรับการใช้งานแบบโปรแกรมและ CI |
| `add_disclaimer` | `bool` | `False` | เพิ่มข้อจำกัดความรับผิดชอบเกี่ยวกับการแปลด้วยเครื่องลงใน Markdown และโน้ตบุ๊กที่แปลแล้ว |
| `translations_dir` | `str \| None` | `None` | ไดเรกทอรีเอาต์พุตข้อความที่กำหนดเอง พาธสัมพัทธ์จะอ้างอิงจากรูทแต่ละรายการ |
| `output` | `str \| Path \| None` | `None` | นามแฝงของ `translations_dir`. |
| `image_dir` | `str \| None` | `None` | ไดเรกทอรีเอาต์พุตภาพที่แปลแล้วแบบกำหนดเอง พาธสัมพัทธ์จะอ้างอิงจากรูทแต่ละรายการ |
| `root_dirs` | `Iterable[str] \| None` | `None` | รูทหลายรายการที่ใช้การตั้งค่าเอาต์พุตเดียวกัน |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | คู่ `(root_dir, translations_dir)` ที่ระบุอย่างชัดเจน จะมีลำดับความสำคัญเหนือกว่า `root_dirs`. |
| `repo_url` | `str \| None` | `None` | URL ของรีโพซิทอรีที่ใช้เมื่อเรนเดอร์คำแนะนำในตารางภาษาของ README |
| `glossaries` | `Iterable[str] \| None` | `None` | คำศัพท์ในอภิธานศัพท์ที่ต้องคงไว้ระหว่างการแปล ระบบจะปรับรายการซ้ำและคำว่างให้เป็นมาตรฐาน |
| `dry_run` | `bool` | `False` | ประเมินปริมาณการแปลและดูตัวอย่างพฤติกรรมการย้ายข้อมูลโดยไม่เขียนไฟล์ |
| `concurrency` | `int` | `1` | จำนวนสูงสุดของไฟล์ข้อความที่ประมวลผลพร้อมกัน/การแปลภาษาในแต่ละขั้น ต้องเป็นจำนวนเต็มบวก และไม่มีผลต่อการทำงานพร้อมกันของภาพ |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | ชื่อดีพลอยเมนต์ Azure ที่ไม่บังคับ และงบประมาณรวมสำหรับการกู้คืนส่วนย่อยของ Markdown |
| `include` | `Iterable[str] \| None` | `None` | รวมพาธต้นทางที่ตรงกับ glob ที่ระบุไว้รายการใดรายการหนึ่ง |
| `exclude` | `Iterable[str] \| None` | `None` | ยกเว้นพาธต้นทางที่ตรงกับ glob ที่ระบุไว้รายการใดรายการหนึ่ง โดยจะยกเว้นโครงสร้างเอาต์พุตที่แก้ไขพาธแล้วเสมอเมื่ออยู่ภายในโฟลเดอร์ต้นทาง |
| `context` | `str \| None` | `None` | แนวทางด้านคำศัพท์และรูปแบบการเขียนที่จะใช้หลังจากใช้กฎไวยากรณ์ที่จำเป็นแล้ว |
| `context_file` | `str \| Path \| None` | `None` | ไฟล์ UTF-8 ที่มีบริบทสำหรับการแปล เมื่อกำหนด `context` ไว้ด้วย เนื้อหาในไฟล์จะถูกเพิ่มต่อท้าย |
| `progress_callback` | `Callable \| None` | `None` | รับ `co-op.translation.event.v1` ออบเจ็กต์ |
| `json_events_path` | `str \| Path \| None` | `None` | เขียนเหตุการณ์ความคืบหน้าในรูปแบบ NDJSON โดยปิดใช้งานระหว่างการทดลองแบบไม่เขียนไฟล์ |
| `plan_json_path` | `str \| Path \| None` | `None` | เขียน `co-op.translation.plan.v1` แผน รวมถึงระหว่างการทดลองแบบไม่เขียนไฟล์ |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | อะแดปเตอร์สำหรับบันทึกข้อมูลฐานที่ยอมรับและข้อมูลผู้สมัคร ซึ่งเป็นตัวเลือกเสริมสำหรับการอัปเดต Markdown แบบเพิ่มทีละส่วน หากไม่ระบุ ระบบจะใช้พฤติกรรมเดิมที่ประมวลผลทั้งไฟล์ |

## พารามิเตอร์การตรวจทาน

`run_review` ตั้งใจให้สอดคล้องกับ `run_translation` ซิกเนเจอร์ให้มากที่สุดเมื่อทำได้ เพื่อให้ระบบอัตโนมัติสลับระหว่างเวิร์กโฟลว์การแปลและการตรวจทานได้โดยมีเงื่อนไขแยกแขนงน้อยที่สุด

| พารามิเตอร์ | ประเภท | ค่าเริ่มต้น | วัตถุประสงค์ |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | โฟลเดอร์ภาษาเป้าหมายที่จะตรวจทาน ยอมรับทั้งสตริงที่คั่นด้วยช่องว่างและ iterable `"all"` จะตรวจทานทุกภาษาของคำแปลที่ค้นพบ |
| `root_dir` | `str` | `"."` | รูทโปรเจกต์สำหรับเป้าหมายการตรวจทานเดียว จะไม่สนใจค่านี้เมื่อกำหนด `root_dirs` หรือ `groups` ไว้ |
| `markdown` | `bool` | `False` | รวมไฟล์ต้นทาง Markdown และ MDX |
| `notebook` | `bool` | `False` | รวมไฟล์ต้นทางโน้ตบุ๊ก Jupyter |
| `images` | `bool` | `False` | สงวนไว้เพื่อให้สอดคล้องกับตัวเลือกการแปล โดยจะตรวจสอบการอ้างอิงลิงก์ไปยังภาพจาก Markdown |
| `translations_dir` | `str \| None` | `None` | ไดเรกทอรีเอาต์พุตข้อความที่กำหนดเอง พาธสัมพัทธ์จะอ้างอิงจากรูทแต่ละรายการ |
| `include` | `Iterable[str] \| None` | `None` | รวมพาธต้นทางที่ตรงกับ glob ที่ระบุไว้รายการใดรายการหนึ่ง |
| `exclude` | `Iterable[str] \| None` | `None` | ยกเว้นพาธต้นทางที่ตรงกับ glob ที่ระบุไว้รายการใดรายการหนึ่ง โดยจะยกเว้นโครงสร้างเอาต์พุตที่ซ้อนอยู่โดยอัตโนมัติ |
| `root_dirs` | `Iterable[str] \| None` | `None` | รูทหลายรายการที่ใช้การตั้งค่าเอาต์พุตเดียวกัน |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | คู่ `(root_dir, translations_dir)` ที่ระบุอย่างชัดเจน จะมีลำดับความสำคัญเหนือกว่า `root_dirs`. |
| `changed_from` | `str \| None` | `None` | Git ref ที่ใช้จำกัดการตรวจทานให้เหลือเฉพาะไฟล์ต้นทางที่มีการเปลี่ยนแปลง |
| `readme_only` | `bool` | `False` | ตรวจทานเฉพาะ `README.md` ภายใต้รูทต้นทางแต่ละรายการ หากไม่มี README ต้นทาง ระบบจะแสดง `ValueError`. |
| `output_format` | `str` | `"text"` | รูปแบบเอาต์พุตการตรวจทาน ค่าที่รองรับ ได้แก่ `"text"`, `"github"`และ `"json"`. |
| `fail_on_warnings` | `bool` | `False` | ถือว่าคำเตือนเป็นความล้มเหลวเช่นเดียวกับข้อผิดพลาด |
| `debug` | `bool` | `False` | เปิดใช้การบันทึกล็อกเพื่อดีบัก |
| `save_logs` | `bool` | `False` | บันทึกไฟล์ล็อกระดับ DEBUG ไว้ใต้ไดเรกทอรีรูท `logs/` ไดเรกทอรี |

หากไม่ได้กำหนด `markdown`, `notebook`หรือ `images` API จะตรวจทาน Markdown โน้ตบุ๊ก และการอ้างอิงลิงก์รูปภาพในกรณีที่เกี่ยวข้อง การตรวจทานจะไม่เรียกผู้ให้บริการ LLM และไม่จำเป็นต้องใช้คีย์ API

เอาต์พุต JSON ของการตรวจทานใช้ `co-op.translation.verification.v1`โดยรายงาน
ไฟล์ต้นทางและภาษาที่แก้ไขพาธแล้ว จำนวนสถานะและปัญหา รวมถึงค่าบูลีนสำหรับ
ความใหม่ของแหล่งข้อมูล โครงสร้าง Markdown ความครบถ้วนโดยประมาณ
ข้อความตามตัวอักษรที่ต้องคงไว้ และลิงก์ ตามด้วยระเบียนปัญหาแบบมีโครงสร้าง การตรวจจับบล็อกที่ขาดหายไป
บล็อกซ้ำ และข้อความร้อยแก้วที่น่าสงสัยว่าไม่ได้แปล ใช้ฮิวริสติกแบบกำหนดแน่นอน
การตรวจสอบเหล่านี้แจ้งความเสียหายหรือการตกหล่นที่อาจเกิดขึ้น แต่ไม่ได้วัด
ความถูกต้องทางภาษา หรือคุณภาพด้านรูปแบบการเขียน

## ข้อกำหนดการกำหนดค่า

API การแปลที่ใช้ผู้ให้บริการจำเป็นต้องกำหนดค่าผู้ให้บริการก่อนแปล:

- การแปล Markdown และโน้ตบุ๊กต้องใช้ผู้ให้บริการ LLM ให้กำหนดค่า Azure OpenAI, OpenAI หรือ Anthropic
- การแปลภาพใช้ [ผู้ให้บริการภาพที่กำหนดค่าไว้](configuration.md#azure-ai-vision).
- `run_translation` ดำเนินการตรวจสอบการเชื่อมต่อแบบเบาก่อนเริ่มแปลโปรเจกต์
- แบบมีเอเจนต์ช่วย `start_*_agent_translation` และ `finish_*_agent_translation` API ไม่เรียกใช้ผู้ให้บริการ LLM ของ Co-op Translator แอปพลิเคชันโฮสต์หรือเอเจนต์ MCP จะเป็นผู้แปลส่วนย่อยที่เตรียมไว้
- `rewrite_markdown_paths`, `rewrite_notebook_paths`และ `run_review` เป็นการทำงานแบบกำหนดแน่นอนและไม่ต้องใช้ข้อมูลรับรองของผู้ให้บริการ

ตัวแปร Azure OpenAI ที่จำเป็น:

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

ตัวแปร OpenAI ที่จำเป็น:

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

ตัวแปร Anthropic ที่จำเป็น:

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` และ `ANTHROPIC_MAX_TOKENS` เป็นตัวเลือกเสริม Microsoft Agent Framework เป็นไคลเอนต์โมเดลเริ่มต้นสำหรับผู้ให้บริการทั้งหมด ตั้งแต่ Co-op Translator 0.22.0 เป็นต้นไป ทั้งนี้ยังสามารถเลือกใช้ Semantic Kernel ชั่วคราวได้ด้วย `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`แต่การทำเช่นนั้นจะแสดงคำเตือนการเลิกใช้งาน โปรดดู [การกำหนดค่า](configuration.md#model-client-backend) สำหรับแผนการนำออกเป็นระยะ

ภาพใช้ค่าเริ่มต้นเป็น [GPT-6.1 Terra บน Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai)หากต้องการใช้ OCR แยกต่างหาก ให้กำหนดค่า Document Intelligence Read ดังนี้

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` เป็นแบบกำหนดแน่นอนและไม่ต้องตั้งค่า LLM หรือ Azure AI Vision

## หมายเหตุเกี่ยวกับลักษณะการทำงาน

- API การแปลเนื้อหาจะแยกการแปลออกจากการเขียนเส้นทางโปรเจกต์ใหม่ เรียก `rewrite_markdown_paths` หรือ `rewrite_notebook_paths` อย่างชัดเจนเมื่อเนื้อหาที่แปลต้องปรับลิงก์ที่สัมพันธ์กับโปรเจกต์ให้ตรงกับตำแหน่งเป้าหมาย
- API สำหรับประสานงานโปรเจกต์จะเพิ่มการทำงานระดับโปรเจกต์ให้กับการแปลเนื้อหา ซึ่งรวมถึงการค้นหาไฟล์ การเขียนไฟล์ การเขียนเส้นทางใหม่ เมทาดาทา การล้างข้อมูล และข้อความปฏิเสธความรับผิดชอบที่เลือกใส่ได้
- `run_translation` แสดงความคืบหน้าและสรุปการประมาณการผ่านตัวรายงานที่ใช้ Rich ตัวเดียวกับ CLI หากไม่ใช่เอาต์พุตแบบอินเทอร์แอกทีฟ จะแสดงเป็นข้อความธรรมดาแทน
- `dry_run=True` คำนวณการประมาณการโดยใช้การอัปเดต README เสมือน แต่จะไม่เขียน README หรือไฟล์คำแปล
- `groups` จะประมวลผลตามลำดับ โดยจะแสดงการประมาณการรวมเพียงครั้งเดียวก่อนเริ่มดำเนินการ
- เมื่อเลือกการแปลภาพ หากไม่มีการตั้งค่า Vision จะเกิดข้อผิดพลาดก่อนเริ่มการแปล
- ระบบจะตรวจพบโฟลเดอร์ภาษาที่มีชื่อแทนอยู่แล้ว และสามารถย้ายไปใช้ชื่อโฟลเดอร์ภาษามาตรฐานระหว่างการทำงานได้
- `run_review` จะล้มเหลวเมื่อไม่มีไฟล์ที่แปลแล้ว ไม่มีเมทาดาทาการแปลหรือเมทาดาทาล้าสมัย หรือมีส่วนหัว frontmatter ของ Markdown ที่รูปแบบไม่ถูกต้อง/มี code fence ที่รูปแบบไม่ถูกต้อง หรือ JSON ของโน้ตบุ๊กที่แปลแล้วไม่ถูกต้อง
- `run_review` รายงานเป้าหมายลิงก์ Markdown และรูปภาพในเครื่องที่ไม่มีอยู่เป็นคำเตือนตามค่าเริ่มต้น

## เส้นทางการเรียกภายใน

API มอบหมายงานให้การใช้งานหลักชุดเดียวกับที่ CLI ใช้:

การแปล:

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`หรือ `translate_image_content` สำหรับการแปลในหน่วยความจำ
2. `co_op_translator.api.translation.rewrite_markdown_paths` หรือ `rewrite_notebook_paths` สำหรับการประมวลผลเส้นทางภายหลังโดยระบุอย่างชัดเจน
3. `co_op_translator.api.translation.run_translation` สำหรับการประสานงานโปรเจกต์เต็มรูปแบบ
4. `co_op_translator.config.Config`, `LLMConfig`และ `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. มิกซ์อินการแปลโปรเจกต์เฉพาะด้านสำหรับ Markdown โน้ตบุ๊ก และรูปภาพ
8. ตัวแปล Markdown โน้ตบุ๊ก ข้อความ และรูปภาพภายใต้ `co_op_translator.core`.

การตรวจทาน:

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. การตรวจสอบแบบกำหนดแน่นอนภายใต้ `co_op_translator.review.checks`

คลาสต่อไปนี้มีประโยชน์สำหรับผู้ดูแล แต่ไม่ได้ส่งออกเป็น API เสถียรระดับแพ็กเกจ

| คลาส | โมดูล | หน้าที่ |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | ประสานงานการแปลระดับโปรเจกต์ การจัดการไดเรกทอรี การปรับรูปแบบเมทาดาทาของแต่ละภาษาให้เป็นมาตรฐาน และการมอบหมายงานให้ตัวแปล Markdown โน้ตบุ๊ก และรูปภาพ |
| `TranslationManager` | `co_op_translator.core.project.translation` | ดำเนินงานประมวลผลไฟล์แบบ async สำหรับ Markdown โน้ตบุ๊ก รูปภาพ การตรวจจับเนื้อหาที่ล้าสมัย และการอัปเดตเมทาดาทาการแปล |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | ประสานงานการอ่านไฟล์ Markdown การแปลเนื้อหา การเขียนเส้นทางใหม่ เมทาดาทา ข้อความปฏิเสธความรับผิดชอบ และการเขียนไฟล์ |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | ประสานงานการอ่านไฟล์โน้ตบุ๊ก การแปลเซลล์ Markdown การเขียนเส้นทางใหม่ เมทาดาทา ข้อความปฏิเสธความรับผิดชอบ และการเขียนไฟล์ |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | ประสานงานการค้นหารูปภาพต้นฉบับ การแปลรูปภาพ เส้นทางเอาต์พุต เมทาดาทา และการเขียนไฟล์ |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | ค้นหาคู่ไฟล์ Markdown ที่แปลแล้ว ประเมินคุณภาพการแปล และอ่านเมทาดาทาความเชื่อมั่นสำหรับเวิร์กโฟลว์การแก้ไขรายการที่มีความเชื่อมั่นต่ำ |
| `ReviewRunner` | `co_op_translator.review.runner` | ประสานงานการตรวจสอบแบบกำหนดแน่นอนระหว่างไฟล์ต้นฉบับ ภาษาเป้าหมาย และรากการแปลที่กำหนดค่าไว้ |
| `ReviewTarget` | `co_op_translator.review.targets` | อธิบายรากของแหล่งที่มาและไดเรกทอรีเอาต์พุตคำแปลที่ตรวจทานสำหรับรากนั้น |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | ตรวจจับโฟลเดอร์ภาษาที่ใช้ชื่อแทนแบบเก่า และจัดเตรียมแผนย้ายไปยังโฟลเดอร์มาตรฐาน BCP 47 |
| `Config` | `co_op_translator.config.base_config` | โหลด `.env` ไฟล์และตรวจสอบว่ามีการกำหนดค่าผู้ให้บริการ LLM ที่จำเป็นและผู้ให้บริการ Vision ซึ่งเป็นตัวเลือกหรือไม่ |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | ตรวจหา Azure OpenAI, OpenAI หรือ Anthropic โดยอัตโนมัติ ตรวจสอบตัวแปรสภาพแวดล้อมที่จำเป็น และทดสอบการเชื่อมต่อกับผู้ให้บริการ |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | ตรวจหาผู้ให้บริการรูปภาพที่เลือกและทดสอบการเชื่อมต่อสำหรับการแปลรูปภาพ |