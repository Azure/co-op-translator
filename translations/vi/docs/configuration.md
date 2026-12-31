# Cấu hình

Co-op Translator cần một nhà cung cấp mô hình ngôn ngữ. Việc dịch hình ảnh cũng cần một [nhà cung cấp hình ảnh](#azure-ai-vision).

Cấu hình được đọc từ các biến môi trường. Với các dự án cục bộ, hãy đặt chúng trong một `.env` tệp ở thư mục gốc của dự án.

Để biết cách thiết lập tài nguyên Azure, hãy xem [Thiết lập Azure AI](azure-ai-setup.md).

## Thiết lập môi trường chạy cục bộ

Hãy sử dụng môi trường ảo trước khi chạy CLI cục bộ. Co-op Translator hỗ trợ Python từ phiên bản 3.11 đến 3.14.

Để sử dụng CLI thông thường, hãy cài đặt gói đã phát hành trong môi trường ảo:

### Windows (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install co-op-translator
translate --help
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install co-op-translator
translate --help
```

### Phát triển kho mã nguồn

Để phát triển kho mã nguồn, hãy cài đặt các phần phụ thuộc từ thư mục gốc của dự án:

```bash
poetry install
poetry run translate --help
```

Sau khi có thể sử dụng CLI, hãy cấu hình một nhà cung cấp mô hình ngôn ngữ trong `.env`.

## Chọn nhà cung cấp

Công cụ tự động phát hiện các nhà cung cấp theo thứ tự sau:

1. Azure OpenAI
2. OpenAI
3. Anthropic

Bản dịch cần thông tin xác thực của nhà cung cấp, ngoại trừ các bản xem trước như `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`, và `run_review` là các thao tác bảo trì có tính xác định, không cần thông tin xác thực của nhà cung cấp.

## Backend máy khách mô hình

Kể từ Co-op Translator 0.22.0, Azure OpenAI, OpenAI và Anthropic mặc định sử dụng Microsoft Agent Framework. Không cần thiết lập backend cho cách sử dụng thông thường.

Semantic Kernel vẫn tạm thời khả dụng để đảm bảo tương thích. Để chọn rõ ràng, hãy đặt:

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

Việc sử dụng Semantic Kernel sẽ phát ra cảnh báo ngừng hỗ trợ. Dự kiến chuyển Semantic Kernel thành phần phụ thuộc tùy chọn trong phiên bản 0.23.0 và gỡ bỏ tích hợp trong phiên bản 0.24.0, tùy theo kết quả tương thích và phản hồi của người dùng. Anthropic yêu cầu `agent-framework`; việc chọn rõ ràng `semantic-kernel` với Anthropic sẽ gây lỗi cấu hình. Các giá trị không hợp lệ sẽ gây lỗi trong quá trình khởi tạo trình dịch dùng nhà cung cấp, thay vì âm thầm chuyển sang phương án dự phòng. Hãy theo dõi quá trình triển khai và báo cáo trở ngại trong [vấn đề trên GitHub #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

Hãy dùng Azure OpenAI khi mô hình của bạn được triển khai trong Azure AI Foundry hoặc Azure OpenAI Service.

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Trước khi bắt đầu dịch, bước kiểm tra kết nối sẽ sử dụng endpoint, khóa API, phiên bản API và tên deployment.

## OpenAI

Hãy dùng OpenAI khi gọi trực tiếp API OpenAI.

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` là bắt buộc vì trình dịch cần một mô hình trò chuyện cụ thể để gọi API.

Để trống `OPENAI_ORG_ID` và `OPENAI_BASE_URL` để sử dụng cấu hình mặc định. Chỉ thêm ID tổ chức nếu tài khoản của bạn cần, hoặc URL cơ sở nếu dùng endpoint tùy chỉnh. Đừng sao chép các giá trị giữ chỗ cho những thiết lập tùy chọn.

## Anthropic Claude

Hãy dùng Anthropic khi gọi trực tiếp API Claude. Tạo một [khóa API Anthropic](https://platform.claude.com/docs/en/get-started) và chọn một [ID mô hình Claude được hỗ trợ](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` và `ANTHROPIC_MODEL` là bắt buộc. Bạn không cần đặt `CO_OP_TRANSLATOR_MODEL_CLIENT`; Agent Framework là backend mặc định.

Để trống `ANTHROPIC_BASE_URL` khi dùng API Anthropic. Chỉ đặt giá trị này khi sử dụng endpoint tùy chỉnh.

`ANTHROPIC_MAX_TOKENS` mặc định là `8192`, nhờ đó có chỗ cho các tập lệnh chứa nhiều token như Meitei Mayek. Hãy giảm giá trị này nếu mô hình hoặc endpoint tương thích với Anthropic của bạn giới hạn đầu ra ở mức thấp hơn.

## Azure AI Vision

Theo mặc định, tính năng dịch hình ảnh sử dụng [GPT-6.1 Terra trên Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Tính năng này sử dụng deployment trò chuyện Terra hoặc, nếu dùng một mô hình văn bản khác, deployment có tên `gpt-6.1-terra`. Đặt `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` nếu dùng deployment tùy chỉnh. Các khóa OCR riêng không làm thay đổi giá trị mặc định.

Để dùng OCR riêng, hãy cấu hình Document Intelligence Read cùng với nhà cung cấp văn bản hiện có của bạn (Azure OpenAI, OpenAI hoặc Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

Nhà cung cấp cũ yêu cầu `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`. Microsoft sẽ ngừng Image Analysis 4.0 vào ngày **25 tháng 9 năm 2028**. [Xem lại các bước di chuyển](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Nếu chọn dịch hình ảnh cùng với `-img`, `images=True`, hoặc không có bộ lọc loại nội dung, công cụ sẽ xác thực cấu hình Vision trước khi bắt đầu dịch.

## Nhiều bộ thông tin xác thực

Lớp cấu hình hỗ trợ nhiều bộ thông tin xác thực bằng cách thêm cùng một chỉ số vào hậu tố của các biến:

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"

AZURE_OPENAI_API_KEY_2="..."
AZURE_OPENAI_ENDPOINT_2="https://<resource-2>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_2="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_2="<deployment-2>"
AZURE_OPENAI_API_VERSION_2="2024-12-01-preview"
```

Mỗi bộ phải đầy đủ. Kiểm tra tình trạng sẽ chọn một bộ hoạt động được trước khi tiếp tục dịch.

OpenAI và Anthropic hỗ trợ cùng quy ước hậu tố. Hãy giữ mọi biến trong một bộ thông tin xác thực có cùng hậu tố, bao gồm cả các giá trị tùy chọn như `OPENAI_BASE_URL_1` hoặc `ANTHROPIC_BASE_URL_1`.

## Yêu cầu theo lệnh

| Lệnh hoặc API | Cần LLM | Cần Vision | Ghi chú |
| --- | --- | --- | --- |
| `translate -md` | Có | Không | Chỉ dịch Markdown. |
| `translate -nb` | Có | Không | Chỉ dịch notebook. |
| `translate -img` | Có | Có | Chỉ dịch hình ảnh. |
| `translate` không có cờ loại | Có | Có | Chế độ mặc định bao gồm Markdown, notebook và hình ảnh. |
| `evaluate` | Có | Không | Sử dụng đánh giá bằng LLM trừ khi `--fast` được chọn. |
| `migrate-links` | Không | Không | Thực hiện di chuyển liên kết cục bộ mà không gọi nhà cung cấp. |
| `co-op-review` | Không | Không | Chạy các bước kiểm tra có tính xác định về cấu trúc bản dịch, độ mới, Markdown, notebook và liên kết cục bộ. |
| `run_translation(markdown=True)` | Có | Không | Dịch Markdown theo lập trình. |
| `run_translation(images=True)` | Có | Có | Dịch hình ảnh theo lập trình. |
| `run_review(...)` | Không | Không | Đánh giá có tính xác định theo lập trình. |

## Thư mục đầu ra

Đầu ra bản dịch văn bản mặc định:

```text
translations/<language-code>/<source-relative-path>
```

Đầu ra hình ảnh đã dịch mặc định:

```text
translated_images/<language-code>/<source-relative-path>
```

API Python có thể ghi đè các thư mục này bằng `translations_dir` và `image_dir`.