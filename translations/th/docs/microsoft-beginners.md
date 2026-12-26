# คลังเก็บ Microsoft สำหรับผู้เริ่มต้น

หน้านี้มีไว้สำหรับผู้ดูแลคลังเก็บ Microsoft "For Beginners" ที่ใช้ส่วน README "Other Courses" ร่วมกัน

ผู้ใช้ Co-op Translator ส่วนใหญ่ไม่จำเป็นต้องใช้หน้านี้

## ซิงค์ส่วน Other Courses โดยอัตโนมัติ

เพิ่มเครื่องหมายเหล่านี้ไว้รอบส่วน "Other Courses" ใน README:

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

ทุกครั้งที่ Co-op Translator ทำงานผ่าน CLI หรือ GitHub Actions ระบบจะแทนที่เนื้อหาระหว่างเครื่องหมายด้วยเทมเพลตที่รวมมาให้

## อัปเดตเทมเพลตร่วม

แหล่งที่มาของเทมเพลตอยู่ที่:

```text
src/co_op_translator/templates/other_courses.md
```

วิธีอัปเดตเนื้อหาที่ใช้ร่วมกัน:

1. แก้ไขเทมเพลต
2. เปิด pull request ไปยัง Co-op Translator
3. หลังจากเผยแพร่การเปลี่ยนแปลงแล้ว ให้เรียกใช้ Co-op Translator ในคลังเก็บเป้าหมาย

## คำแนะนำเกี่ยวกับ Sparse Checkout

การโคลนคลังเก็บหลักสูตรขนาดใหญ่อาจมีค่าใช้จ่ายสูงเมื่อมีผลลัพธ์ที่แปลแล้วจำนวนมาก คุณสามารถใส่คำแนะนำนี้ในส่วนภาษาที่สร้างขึ้นได้:

```markdown
> **Prefer to Clone Locally?**
>
> This repository includes many language translations, which can significantly increase download size. To clone without translations, use sparse checkout:
>
> ```bash
> git clone --filter=blob:none --sparse https://github.com/org/repo.git
> cd repo
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
```