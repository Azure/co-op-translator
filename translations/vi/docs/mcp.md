# Máy chủ MCP

Co-op Translator bao gồm một máy chủ Model Context Protocol dành cho tác tử, trình soạn thảo và các ứng dụng khách tương thích với MCP.

Với thiết lập cục bộ mặc định, người dùng không cần tự duy trì một máy chủ riêng. Họ cấu hình ứng dụng khách MCP, rồi ứng dụng khách sẽ khởi chạy `co-op-translator-mcp` tự động thông qua `stdio` khi cần các công cụ của Co-op Translator.

Nếu bạn đang cân nhắc giữa CLI, Python API và MCP, hãy bắt đầu với [Chọn quy trình làm việc](workflows.md).

Dùng MCP khi bạn muốn một tác tử hoặc trình soạn thảo gọi trực tiếp Co-op Translator:

| Mục tiêu của người dùng | Công cụ MCP |
| --- | --- |
| Dịch một tài liệu Markdown, sổ tay hoặc hình ảnh | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| Dịch nội dung Markdown hoặc sổ tay bằng mô hình tác tử của máy chủ | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Viết lại các liên kết trong Markdown hoặc sổ tay đã dịch sau khi chọn đường dẫn đầu ra | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Dịch toàn bộ kho lưu trữ như CLI | `run_translation`, `translate_project` |
| Xem lại đầu ra đã dịch mà không cần thông tin xác thực LLM | `run_review` |
| Kiểm tra các khả năng và trạng thái môi trường | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

Máy chủ MCP bao bọc cùng Python API công khai được tài liệu hóa trong [Python API](api.md). Các công cụ sử dụng nhà cung cấp gọi cùng những nhà cung cấp đã cấu hình như CLI và Python API. Các công cụ có tác tử hỗ trợ chuẩn bị các đoạn để tác tử máy chủ MCP dịch, sau đó dùng Co-op Translator để dựng lại Markdown hoặc sổ tay hoàn chỉnh.

## Bước 1: Cài đặt và cấu hình Co-op Translator

Cài đặt Co-op Translator trong môi trường Python mà ứng dụng khách MCP của bạn sẽ sử dụng:

```bash
pip install co-op-translator
```

Để phát triển cục bộ từ kho lưu trữ này, hãy cài đặt gói ở chế độ có thể chỉnh sửa:

```bash
pip install -e .
```

Chọn chế độ dịch mà ứng dụng khách MCP của bạn sẽ sử dụng:

| Chế độ | Dùng cho | Thông tin xác thực |
| --- | --- | --- |
| Dựa trên nhà cung cấp | Co-op Translator thực hiện lệnh gọi `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`hoặc `run_translation`. | Để dịch cần có Azure OpenAI, OpenAI hoặc Anthropic. Dịch hình ảnh cũng cần một nhà cung cấp hình ảnh. |
| Có tác tử hỗ trợ | Tác tử máy chủ MCP dịch các đoạn do `start_markdown_agent_translation` hoặc `start_notebook_agent_translation`. | Không cần thông tin xác thực nhà cung cấp LLM của Co-op Translator cho các đoạn Markdown hoặc sổ tay. Chế độ có tác tử hỗ trợ hiện chưa hỗ trợ dịch hình ảnh. |

Nếu bạn bắt đầu dịch Markdown hoặc sổ tay trong một tác tử như Codex hoặc Claude Code, hãy bắt đầu với chế độ có tác tử hỗ trợ. Dùng chế độ dựa trên nhà cung cấp khi bạn muốn Co-op Translator tự gọi các nhà cung cấp đã cấu hình, khi dịch hình ảnh hoặc khi dịch ở cấp kho lưu trữ như CLI.

Cấu hình một nhà cung cấp cho quy trình làm việc dựa trên nhà cung cấp:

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

Theo mặc định, hình ảnh sử dụng [GPT-6.1 Terra trên Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Để dùng dịch vụ OCR riêng, hãy cấu hình Document Intelligence Read như sau.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! lưu ý
    Chế độ có tác tử hỗ trợ hiện bao gồm Markdown và các ô Markdown trong sổ tay. Dịch hình ảnh vẫn sử dụng quy trình xử lý hình ảnh dựa trên nhà cung cấp với nhà cung cấp hình ảnh đã chọn.

## Bước 2: Cấu hình ứng dụng khách MCP

Với thiết lập cục bộ thông thường `stdio` , hãy thêm Co-op Translator vào cấu hình ứng dụng khách MCP. Ứng dụng khách sẽ tự động khởi chạy và dừng tiến trình.

Cấu hình gói đã cài đặt:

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

Cấu hình bản sao mã nguồn trên Windows:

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

Cấu hình bản sao mã nguồn trên macOS hoặc Linux:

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

Sau khi thay đổi cấu hình ứng dụng khách MCP, hãy khởi động lại hoặc tải lại ứng dụng khách để ứng dụng nhận diện máy chủ mới.

## Bước 3: Xác minh máy chủ trong ứng dụng khách

Yêu cầu ứng dụng khách MCP liệt kê các công cụ hiện có hoặc gọi trước một trong các trợ giúp chỉ đọc:

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

Các bước kiểm tra ban đầu hữu ích:

| Công cụ | Điều cần kiểm tra |
| --- | --- |
| `get_api_overview` | Xác nhận máy chủ có thể truy cập và hiển thị các quy trình làm việc hiện có. |
| `list_supported_languages` | Xác nhận có thể tải dữ liệu ngôn ngữ đi kèm. |
| `get_configuration_status` | Xác nhận khả năng sử dụng nhà cung cấp LLM và Vision mà không làm lộ giá trị bí mật. |

## Bước 4: Chọn quy trình làm việc

### Dịch từng tệp hoặc tài liệu

Dùng các công cụ nội dung dựa trên nhà cung cấp khi ứng dụng khách MCP đã có nội dung tài liệu hoặc đường dẫn hình ảnh và Co-op Translator cần gọi các nhà cung cấp dịch đã cấu hình.

Đối với Markdown:

1. Gọi `translate_markdown_content` với `document`, `language_code`, và tùy chọn `source_path`.
2. Nếu kết quả đã dịch sẽ được ghi vào bố cục đầu ra của Co-op Translator, hãy gọi `rewrite_markdown_paths`.
3. Để ứng dụng khách ghi hoặc trả về `content`.

Đối với sổ tay:

1. Gọi `translate_notebook_content` với JSON của sổ tay và `language_code`.
2. Gọi `rewrite_notebook_paths` nếu cần điều chỉnh liên kết trong sổ tay đã dịch theo đường dẫn đích.
3. Ghi hoặc trả về JSON cuối cùng của sổ tay.

Đối với hình ảnh:

1. Gọi `translate_image_content` với `image_path`, `language_code`, và tùy chọn `root_dir` hoặc `fast_mode`.
2. Đọc `data_base64` được trả về và `mime_type`.
3. Nếu `output_path` được cung cấp, hình ảnh đã dịch cũng sẽ được lưu vào đường dẫn đó.

Các công cụ nội dung không thực hiện khám phá dự án, cập nhật siêu dữ liệu, thêm tuyên bố miễn trừ trách nhiệm hoặc tự động viết lại đường dẫn. Nếu bạn muốn tác tử máy chủ dịch các đoạn Markdown hoặc sổ tay mà không cần thông tin xác thực nhà cung cấp LLM của Co-op Translator, hãy dùng quy trình có tác tử hỗ trợ bên dưới.

### Dịch bằng mô hình tác tử máy chủ

Dùng các công cụ có tác tử hỗ trợ khi bạn muốn tác tử máy chủ MCP, chẳng hạn như trợ lý lập trình, tạo văn bản đã dịch thay vì cấu hình nhà cung cấp LLM cho Co-op Translator.

Trong ứng dụng khách MCP dạng trò chuyện, thông thường bạn không cần tự viết JSON cho công cụ. Hãy yêu cầu tác tử dùng quy trình có tác tử hỗ trợ:

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

Đối với sổ tay, hãy dùng cùng một mẫu:

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

Nếu ứng dụng khách MCP của bạn hỗ trợ lời nhắc máy chủ, hãy dùng `agent_assisted_markdown_translation_prompt` để ứng dụng khách tải cùng các hướng dẫn quy trình làm việc.

Đối với Markdown:

1. Gọi `start_markdown_agent_translation` với `document`, `language_code`, và tùy chọn `source_path`.
2. Dịch từng đoạn được trả về bằng tác tử máy chủ theo `prompt`.
3. Gọi `finish_markdown_agent_translation` với `job` gốc và các đoạn đã dịch bằng cách dùng `chunk_id` và `translated_text`.
4. Nếu nội dung sẽ được ghi vào đường dẫn đích đã dịch, hãy gọi `rewrite_markdown_paths`.

Đối với sổ tay:

1. Gọi `start_notebook_agent_translation` với JSON của sổ tay và `language_code`.
2. Dịch từng đoạn được trả về bằng tác tử máy chủ.
3. Gọi `finish_notebook_agent_translation` với `job` gốc và các đoạn đã dịch.
4. Gọi `rewrite_notebook_paths` nếu cần điều chỉnh liên kết trong sổ tay đã dịch theo đường dẫn đích.

Các công cụ có tác tử hỗ trợ không gọi nhà cung cấp LLM đã cấu hình từ Co-op Translator. Tác tử máy chủ chịu trách nhiệm dịch các đoạn được trả về. Co-op Translator xử lý việc chia đoạn Markdown, bảo toàn phần giữ chỗ, dựng lại frontmatter, thay thế ô trong sổ tay và chuẩn hóa sau dịch.

### Dịch toàn bộ kho lưu trữ

Dùng `run_translation` khi người dùng muốn Co-op Translator hoạt động như `translate` CLI.

Theo mặc định, việc dịch kho lưu trữ sẽ `dry_run=true` để tác tử có thể kiểm tra phạm vi trước khi thay đổi tệp:

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

Kết quả `run_translation` bao gồm một mảng `events` có phiên bản gồm các sự kiện
`co-op.translation.event.v1` . Ứng dụng khách MCP nên dùng các trường như
chẳng hạn như `type`, `stage_key`, `completed`, `total`và `current_path` thay vì
phân tích văn bản bảng điều khiển đã thu thập. Truyền `json_events_path` để đồng thời ghi các sự kiện đó
vào tệp NDJSON.

Để cho phép ghi, bên gọi phải đặt cả `dry_run=false` và `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` được cung cấp làm bí danh tương thích cho `run_translation`.

### Xem lại đầu ra đã dịch

Dùng `run_review` để thực hiện các bước kiểm tra xác định mà không cần thông tin xác thực LLM hoặc Vision:

!!! lưu ý "Beta"
    MCP cung cấp API `run_review` beta. API này an toàn cho quy trình xem xét chỉ đọc, nhưng các bước kiểm tra và lược đồ vấn đề có thể thay đổi.

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

Kết quả bao gồm đầu ra văn bản đã thu thập và bản tóm tắt đánh giá có cấu trúc nếu có.

## Chạy máy chủ thủ công

Chạy thủ công chủ yếu dành cho việc gỡ lỗi hoặc các phương thức truyền tải hoạt động như máy chủ chạy lâu dài.

Gỡ lỗi máy chủ stdio mặc định:

```bash
co-op-translator-mcp
```

Chạy từ bản sao mã nguồn:

```bash
python -m co_op_translator.mcp.server
```

Chạy máy chủ HTTP hoặc SSE chạy lâu dài:

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

Đối với tích hợp trình soạn thảo và tác tử cục bộ, hãy ưu tiên cấu hình `stdio` do ứng dụng khách quản lý ở Bước 2.

## Công cụ

| Công cụ | Mục đích | Ghi tệp |
| --- | --- | --- |
| `translate_markdown_content` | Dịch một chuỗi Markdown. | Không |
| `translate_notebook_content` | Dịch các ô Markdown trong JSON của sổ tay. | Không |
| `translate_image_content` | Dịch văn bản trong một hình ảnh và trả về dữ liệu hình ảnh dạng base64. | Tùy chọn, chỉ khi `output_path` được cung cấp |
| `start_markdown_agent_translation` | Chuẩn bị các đoạn Markdown để tác tử máy chủ dịch mà không cần thông tin xác thực LLM của Co-op Translator. | Không |
| `finish_markdown_agent_translation` | Dựng lại Markdown từ các đoạn đã được tác tử máy chủ dịch. | Không |
| `start_notebook_agent_translation` | Chuẩn bị các đoạn trong ô Markdown của sổ tay để tác tử máy chủ dịch. | Không |
| `finish_notebook_agent_translation` | Dựng lại JSON của sổ tay từ các đoạn đã được tác tử máy chủ dịch. | Không |
| `rewrite_markdown_paths` | Viết lại đường dẫn trong nội dung Markdown và frontmatter cho đích đã dịch. | Không |
| `rewrite_notebook_paths` | Viết lại đường dẫn bên trong các ô Markdown của sổ tay. | Không |
| `run_translation` | Chạy dịch ở cấp dự án như CLI. | Có, khi `dry_run=false` và `confirm_write=true` |
| `translate_project` | Bí danh tương thích cho `run_translation`. | Có, khi `dry_run=false` và `confirm_write=true` |
| `run_review` | Chạy các bước kiểm tra đánh giá xác định. | Không |
| `get_configuration_status` | Báo cáo các nhà cung cấp LLM và Vision đã cấu hình mà không làm lộ thông tin bí mật. | Không |
| `list_supported_languages` | Liệt kê mã ngôn ngữ đích được hỗ trợ. | Không |
| `get_api_overview` | Mô tả các quy trình làm việc và công cụ MCP hiện có. | Không |

## Tài nguyên

| URI tài nguyên | Mục đích |
| --- | --- |
| `co-op://api` | Tổng quan JSON về các quy trình làm việc và công cụ. |
| `co-op://supported-languages` | Danh sách JSON các mã ngôn ngữ được hỗ trợ. |
| `co-op://configuration` | Tóm tắt JSON về khả năng sử dụng nhà cung cấp, không kèm thông tin bí mật. |

## Lời nhắc

| Lời nhắc | Mục đích |
| --- | --- |
| `translate_markdown_document_prompt` | Hướng dẫn ứng dụng khách MCP thực hiện dịch nội dung cùng với tùy chọn viết lại đường dẫn. |
| `agent_assisted_markdown_translation_prompt` | Hướng dẫn ứng dụng khách MCP dịch Markdown bằng tác tử máy chủ mà không cần thông tin xác thực nhà cung cấp LLM của Co-op Translator. |
| `translate_repository_prompt` | Hướng dẫn ứng dụng khách MCP dịch kho lưu trữ theo cách ưu tiên chạy thử. |

## Ví dụ sao chép và dán

Dịch nội dung Markdown:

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

Viết lại các liên kết Markdown đã dịch:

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

Dịch Markdown bằng mô hình tác tử máy chủ:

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

Sau khi tác tử máy chủ dịch từng đoạn được trả về, hãy hoàn tất công việc bằng toàn bộ đối tượng `job` được trả về bởi `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

Xem trước bản dịch kho lưu trữ:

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

## Khắc phục sự cố

| Vấn đề | Cách xử lý |
| --- | --- |
| Ứng dụng khách MCP không tìm thấy `co-op-translator-mcp`. | Dùng đường dẫn tuyệt đối đến tệp thực thi Python và cấu hình `["-m", "co_op_translator.mcp.server"]` bản sao mã nguồn. |
| Máy chủ xuất hiện trong danh sách nhưng dịch không thành công. | Gọi `get_configuration_status` và xác nhận có nhà cung cấp LLM khả dụng. |
| Bạn muốn dịch Markdown hoặc sổ tay mà không cần thông tin xác thực nhà cung cấp. | Dùng `start_markdown_agent_translation` / `finish_markdown_agent_translation` hoặc các phiên bản tương ứng cho sổ tay để tác tử máy chủ dịch các đoạn. |
| Dịch hình ảnh không thành công. | Kiểm tra thông tin xác thực của nhà cung cấp hình ảnh đã chọn và gọi `get_configuration_status`. |
| Bản dịch kho lưu trữ không ghi tệp. | Đặt `dry_run=false` và `confirm_write=true` chỉ sau khi người dùng phê duyệt rõ ràng. |
| Các thay đổi cấu hình ứng dụng khách không xuất hiện. | Khởi động lại hoặc tải lại ứng dụng khách MCP. |

## Lưu ý về an toàn

- Các lệnh gọi công cụ MCP được ứng dụng máy chủ điều khiển bằng mô hình, vì vậy theo mặc định, việc dịch kho lưu trữ sẽ chỉ chạy thử.
- Bản dịch toàn bộ kho lưu trữ có thể tạo, cập nhật hoặc xóa nhiều tệp. Yêu cầu người dùng phê duyệt rõ ràng trước khi đặt `confirm_write=true`.
- Công cụ trạng thái cấu hình không bao giờ trả về khóa API, điểm cuối hoặc các giá trị bí mật khác.
- Tính năng dịch hình ảnh trả về dữ liệu hình ảnh được mã hóa base64. Hình ảnh lớn có thể tạo ra phản hồi công cụ lớn.
- Các công cụ có hỗ trợ của tác nhân gửi các đoạn mã nguồn và lời nhắc đến máy chủ MCP. Chỉ sử dụng chúng với nội dung mà người dùng thấy thoải mái khi gửi đến mô hình tác nhân trên máy chủ đó.