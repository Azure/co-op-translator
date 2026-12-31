# Chọn quy trình làm việc

Co-op Translator có thể được sử dụng theo ba cách: CLI, Python API và máy chủ MCP. Các cách này có cùng khả năng dịch, nhưng mỗi cách phù hợp với một quy trình làm việc khác nhau.

Hãy dùng trang này khi bạn đang cân nhắc nên bắt đầu từ đâu.

**Nếu bạn chỉnh sửa bản dịch thủ công:** theo mặc định, các quy trình làm việc CLI và Actions sẽ dịch lại toàn bộ những tệp nguồn đã thay đổi, vì vậy nội dung bạn viết trong các tệp đó có thể bị ghi đè. Hãy xem lại phần diff trước khi chấp nhận bản cập nhật. Để giữ nguyên các chỉnh sửa đã chấp nhận ở cấp khối Markdown, hãy sử dụng tùy chọn [nhà cung cấp trạng thái dịch của Python API](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Quyết định nhanh

| Nếu bạn muốn... | Hãy dùng | Bắt đầu tại đây |
| --- | --- | --- |
| Dịch hoặc rà soát một kho lưu trữ từ terminal | CLI | [Tài liệu tham khảo CLI](cli.md) |
| Thêm tính năng dịch vào tập lệnh Python, dịch vụ, notebook hoặc tác vụ CI | Python API | [Python API](api.md) |
| Để một tác tử AI dịch hoặc đồng bộ tài liệu trong kho lưu trữ | kỹ năng cho tác tử | [quy trình làm việc với tác tử AI](agents.md) |
| Để trình soạn thảo hoặc ứng dụng tương thích MCP gọi các công cụ dịch | Máy chủ MCP | [Máy chủ MCP](mcp.md) |
| Dịch một tài liệu Markdown, notebook hoặc hình ảnh mà ứng dụng của bạn đã tải | Python API hoặc máy chủ MCP | [Python API](api.md) hoặc [Máy chủ MCP](mcp.md) |
| Dịch toàn bộ kho lưu trữ với các thư mục đầu ra và siêu dữ liệu tiêu chuẩn | CLI hoặc `run_translation` | [Tài liệu tham khảo CLI](cli.md) hoặc [Python API](api.md) |

## Dùng CLI khi

Chọn CLI khi một người hoặc tác vụ CI điều khiển việc dịch kho lưu trữ từ shell.

CLI là cách trực tiếp nhất khi bạn muốn Co-op Translator tìm các tệp dự án, tạo đầu ra đã dịch, giữ nguyên bố cục dự án, cập nhật siêu dữ liệu và chạy các lệnh rà soát.

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -md -nb
co-op-review -l "ko"
migrate-links -l "ko" --dry-run
```

Ví dụ này dịch Markdown và notebook. Thêm `-img` chỉ sau khi cấu hình [nhà cung cấp hình ảnh](configuration.md#azure-ai-vision). Để chạy lần đầu chỉ với Markdown, hãy làm theo [Bản dịch đầu tiên của bạn](first-translation.md).

Phù hợp khi:

- Bạn đang dịch một kho lưu trữ từ terminal.
- Bạn muốn có một lệnh có thể chạy lặp lại cho quy trình CI hoặc phát hành.
- Bạn muốn có sẵn các chức năng tìm tệp dự án, xác định đường dẫn đầu ra, quản lý siêu dữ liệu, dọn dẹp và rà soát.
- Bạn thích giao diện dòng lệnh hơn là viết mã Python.

## Dùng Python API khi

Chọn Python API khi bạn muốn mã của mình kiểm soát quy trình làm việc.

API hữu ích cho ứng dụng, tập lệnh tự động hóa, notebook, dịch vụ và quy trình tùy chỉnh. API cho phép bạn gọi các API dịch nội dung cấp thấp cho từng tệp hoặc chạy cùng quy trình điều phối ở cấp kho lưu trữ như CLI.

Dịch một tài liệu Markdown và tự chọn nơi lưu tài liệu đó:

```python
import asyncio
from pathlib import Path

from co_op_translator.api import rewrite_markdown_paths, translate_markdown_content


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
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten, encoding="utf-8")


asyncio.run(main())
```

Chạy quy trình dịch kho lưu trữ từ Python:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    notebook=True,
    images=False,
    dry_run=True,
)
```

Phù hợp khi:

- Ứng dụng của bạn đã đọc tệp, bộ đệm, notebook hoặc byte hình ảnh.
- Bạn cần quy trình xác thực, lưu trữ, ghi nhật ký, thử lại hoặc phê duyệt tùy chỉnh.
- Bạn muốn dịch một tài liệu, notebook hoặc hình ảnh mà không xử lý toàn bộ kho lưu trữ.
- Bạn muốn dịch kho lưu trữ nhưng bằng tự động hóa Python thay vì lệnh shell.

## Dùng máy chủ MCP khi

Chọn máy chủ MCP khi một tác tử, trình soạn thảo hoặc ứng dụng tương thích MCP cần gọi các công cụ của Co-op Translator.

Trong thiết lập cục bộ thông thường, người dùng không cần tự duy trì máy chủ đang chạy. Ứng dụng MCP sẽ khởi chạy `co-op-translator-mcp` qua `stdio` khi cần dùng các công cụ.

Ví dụ về yêu cầu của người dùng mà tác tử có thể xử lý:

- "Dịch tệp Markdown này sang tiếng Hàn và giữ nguyên các liên kết."
- "Dịch tệp Markdown này sang tiếng Hàn bằng quy trình MCP có hỗ trợ tác tử, dùng mô hình của riêng bạn cho các đoạn cần dịch."
- "Dịch notebook này sang tiếng Hàn, giữ nguyên các ô mã và dùng Co-op Translator MCP để tái tạo notebook."
- "Dịch văn bản trong hình ảnh này sang tiếng Nhật và lưu kết quả."
- "Chạy thử việc dịch kho lưu trữ sang tiếng Tây Ban Nha và cho tôi biết những gì sẽ thay đổi."
- "Kiểm tra xem đầu ra bản dịch tiếng Hàn đã được cập nhật chưa."

Với Markdown và notebook, MCP có thể hoạt động ở hai chế độ:

| Chế độ | Dùng khi | Công cụ chính |
| --- | --- | --- |
| Có hỗ trợ tác tử | Tác tử trên máy chủ MCP cần dịch các đoạn bằng mô hình riêng mà không cần thông tin xác thực của nhà cung cấp LLM Co-op Translator. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Dùng nhà cung cấp | Co-op Translator cần gọi trực tiếp Azure OpenAI, OpenAI hoặc Anthropic. | `translate_markdown_content`, `translate_notebook_content` |

Dạng lệnh gọi công cụ Markdown của MCP dùng nhà cung cấp:

```json
{
  "tool": "translate_markdown_content",
  "arguments": {
    "document": "# Setup\n\nInstall Co-op Translator first.",
    "language_code": "ko",
    "options": {
      "source_path": "docs/setup.md"
    }
  }
}
```

Dạng lệnh gọi công cụ hình ảnh của MCP:

```json
{
  "tool": "translate_image_content",
  "arguments": {
    "image_path": "assets/architecture.png",
    "language_code": "ko",
    "output_path": "translated_images/ko/assets/architecture.png"
  }
}
```

Theo mặc định, việc dịch kho lưu trữ qua MCP sẽ chạy thử:

```json
{
  "tool": "run_translation",
  "arguments": {
    "language_codes": ["ko"],
    "translate_markdown": true,
    "translate_notebooks": true,
    "translate_images": false,
    "dry_run": true
  }
}
```

Phù hợp khi:

- Bạn muốn có quy trình dịch bằng ngôn ngữ tự nhiên trong tác tử hoặc trình soạn thảo.
- Bạn muốn dịch Markdown hoặc notebook trong đó mô hình của tác tử chủ dịch các đoạn đã chuẩn bị.
- Bạn muốn tác tử dịch nội dung được chọn thay vì toàn bộ kho lưu trữ.
- Bạn muốn có bước phê duyệt trước khi ghi thay đổi trên toàn kho lưu trữ.
- Bạn muốn có một giao diện cung cấp các công cụ Markdown, notebook, hình ảnh, rà soát và viết lại đường dẫn.

## Cách kết hợp các lựa chọn

CLI là lựa chọn mặc định tốt nhất cho người dùng muốn dịch kho lưu trữ. Python API phù hợp nhất khi mã của bạn kiểm soát quy trình làm việc. Máy chủ MCP phù hợp nhất khi tác tử hoặc trình soạn thảo kiểm soát quy trình làm việc.

Cả ba cách đều sử dụng cùng API Co-op Translator công khai, vì vậy bạn có thể bắt đầu với CLI, sau đó tự động hóa bằng Python và khi cần quy trình làm việc do tác tử điều khiển, cung cấp các khả năng tương tự cho ứng dụng MCP.