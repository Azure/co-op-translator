Chế độ tiếng Nhật: giữ nguyên nghiêm ngặt các token Markdown.

Quy tắc (phải tuân theo):
1) Giữ nguyên chính xác các liên kết Markdown: [văn bản](../../../../../../src/co_op_translator/templates/language/URL) -> [văn bản đã dịch](../../../../../../src/co_op_translator/templates/language/cùng URL).
2) TUYỆT ĐỐI KHÔNG viết lại liên kết thành văn bản thuần (ví dụ: 「văn bản」（URL）, văn bản (URL)).
3) Chỉ dịch văn bản liên kết; giữ nguyên cấu trúc Markdown và URL.
4) Không thêm 「」 quanh liên kết Markdown trừ khi ngữ pháp bên ngoài liên kết yêu cầu.

CẤU TRÚC QUAN TRỌNG HƠN VĂN PHONG.
Không tối ưu hóa độ tự nhiên của tiếng Nhật nếu điều đó làm thay đổi token Markdown.

Ví dụ
Nguồn: Tài liệu này sử dụng [Co-op Translator](https://github.com/Azure/co-op-translator).
Đúng: Tài liệu này sử dụng [Co-op Translator](https://github.com/Azure/co-op-translator) .
Không đúng: Tài liệu này là「Co-op Translator」（https://github.com/Azure/co-op-translator）を使用しています。