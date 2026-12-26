โหมดภาษาญี่ปุ่น: คงโทเค็น Markdown ไว้อย่างเคร่งครัด

กฎ (ต้องปฏิบัติตาม):
1) คงลิงก์ Markdown ไว้ตามเดิมทุกประการ: [ข้อความ](../../../../../../src/co_op_translator/templates/language/URL) -> [ข้อความที่แปลแล้ว](../../../../../../src/co_op_translator/templates/language/URL เดิม).
2) ห้ามเขียนลิงก์ใหม่เป็นข้อความธรรมดา (เช่น 「ข้อความ」（URL）, ข้อความ (URL)).
3) แปลเฉพาะข้อความลิงก์ โดยคงโครงสร้าง Markdown และ URL ไว้ตามเดิม
4) อย่าเพิ่ม 「」 ครอบลิงก์ Markdown เว้นแต่ไวยากรณ์ที่อยู่นอกลิงก์จะกำหนดให้ต้องใช้

โครงสร้างสำคัญกว่าสำนวน
อย่าปรับภาษาให้เป็นธรรมชาติขึ้น หากจะทำให้โทเค็น Markdown เปลี่ยนไป

ตัวอย่าง
ต้นฉบับ: เอกสารนี้ใช้ [Co-op Translator](https://github.com/Azure/co-op-translator).
ถูกต้อง: เอกสารนี้ใช้ [Co-op Translator](https://github.com/Azure/co-op-translator) อยู่
ไม่ถูกต้อง: เอกสารนี้「Co-op Translator」（https://github.com/Azure/co-op-translator）を使用しています。