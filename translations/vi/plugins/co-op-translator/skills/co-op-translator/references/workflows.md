# Lệnh quy trình làm việc

Chạy lệnh bằng môi trường Python của dự án và từ thư mục gốc mã nguồn,
trừ khi chỉ định rõ thư mục gốc. Thay các ngôn ngữ ví dụ bằng
lựa chọn của người dùng.

## Dịch thuật và đồng bộ hóa kho lưu trữ

Đối với Markdown và notebook trong `translations/<lang>/` bố cục mặc định:

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

Chỉ sử dụng `-md` khi notebook nằm ngoài phạm vi. Nếu không có cờ loại nội dung,
quá trình dịch bao gồm hình ảnh và yêu cầu cấu hình Vision.
CLI đánh giá kiểm tra Markdown và notebook cùng nhau; dùng `run_review` với
các loại được chỉ định rõ khi cần phạm vi đánh giá hẹp hơn. Việc đánh giá trả về mã thoát khác 0
hoặc phát sinh `RuntimeError` qua Python khi phát hiện lỗi. Kiểm tra
các vấn đề được báo cáo trước khi xem đây là lỗi thực thi.

Lệnh thứ hai thực hiện lời gọi đến nhà cung cấp và ghi tệp. Điều phối thông thường
cũng có thể cập nhật bảng ngôn ngữ trong README, di chuyển các thư mục ngôn ngữ cũ và
dọn dẹp các bản dịch mồ côi. Kiểm tra diff cuối cùng. `-y` loại bỏ
lời nhắc tương tác; nó không mở rộng phạm vi ủy quyền của người dùng.

Tiến trình có cấu trúc sử dụng `co-op.translation.event.v1`. Đọc `type`, `stage_key`,
`language`, `current_path`, `completed`, và `total` khi có. Số lượng được
tính riêng theo từng giai đoạn. Kiểm tra lỗi và kết quả đánh giá cuối cùng, không chỉ sự kiện cuối.
`--dry-run` không ghi tệp sự kiện.

Với bố cục tùy chỉnh, hãy sử dụng API công khai. Cách này không phụ thuộc vào các cờ thư mục đầu ra CLI
mới hơn:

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

Hãy đánh giá cẩn thận các bố cục tùy chỉnh: nếu một chẩn đoán xem các bản dịch được tạo
là tệp nguồn, hãy kiểm tra quy trình phát hiện và loại trừ trước khi diễn giải số lượng.
Đừng xóa bản dịch hoặc tắt toàn bộ một nhóm cảnh báo chỉ để đánh giá thành công.

Với MCP hiện có, hãy gọi `run_translation` với cùng các cài đặt và
`dry_run=true`Để thực thi công việc đã được ủy quyền, hãy đặt `dry_run=false` và
`confirm_write=true`Kiểm tra `ok`, `error`, và `events`Hãy sử dụng `run_review`
sau đó. Tên công cụ có thể có không gian tên riêng theo máy chủ.

## Markdown có hỗ trợ tác tử

API Python công khai và MCP sử dụng cùng quy ước prepare/finish. Với Python,
hãy lưu công việc và các đoạn đã dịch dưới dạng JSON UTF-8 bên ngoài phạm vi quét mã nguồn nếu
các lệnh riêng biệt cần dùng chung trạng thái. Không chỉ lưu trạng thái công việc trong bộ nhớ
giữa các tiến trình shell.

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

`source_text` và `completed_translations` ở trên là nguồn và bản
dịch thực tế do tác tử máy chủ cung cấp. Chúng không phải là một vòng lặp nhà cung cấp tự động.
Nếu đích đến làm thay đổi đường dẫn tương đối, hãy gọi `rewrite_markdown_paths`
trước khi lưu và kiểm tra các ví dụ mã đã được viết lại:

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

Với MCP, hãy gửi toàn bộ nội dung gốc `job` và các đoạn đã dịch đến
`finish_markdown_agent_translation`, sau đó ghi nội dung `content`.

## Notebook có hỗ trợ tác tử

Hãy sử dụng `start_notebook_agent_translation(notebook, language_code, source_path)` và
`finish_notebook_agent_translation(job, translated_chunks)` thay thế. Dịch
các đoạn ô Markdown được trả về. Giữ nguyên ID ô, mã, đầu ra, số lần thực thi
và siêu dữ liệu notebook. Hãy sử dụng `rewrite_notebook_paths` cho các đường dẫn đã thay đổi.
Kết quả finish lưu chuỗi JSON trong `result["notebook"]`; Markdown
sử dụng `result["content"]`. Kiểm tra `result["warnings"]`, phân tích cú pháp
JSON của notebook và so sánh các ô không phải Markdown với nguồn.

## Cấu hình và tài liệu tham khảo hiện tại

Sử dụng cấu hình hiện có. Các đợt xử lý kho lưu trữ cần thông tin xác thực Azure OpenAI, OpenAI hoặc
Anthropic; văn bản trong hình ảnh cũng cần Azure AI Vision. Chế độ tác tử máy chủ
được nêu ở trên không sử dụng thông tin xác thực của các nhà cung cấp đó.

- [Cấu hình nhà cung cấp](https://azure.github.io/co-op-translator/configuration/)
- [API Python](https://azure.github.io/co-op-translator/api/)
- [Thiết lập và công cụ MCP](https://azure.github.io/co-op-translator/mcp/)
- [Tài liệu tham khảo CLI](https://azure.github.io/co-op-translator/cli/)

Tham khảo trợ giúp của phiên bản đã cài đặt và các tài liệu này nếu hành vi có khác biệt.