# AGENTS.md

## Tổng quan dự án

Co‑op Translator là công cụ dòng lệnh Python và quy trình GitHub Actions dùng để dịch tệp Markdown, sổ tay Jupyter và văn bản trong hình ảnh sang nhiều ngôn ngữ. Công cụ sắp xếp đầu ra vào các thư mục riêng theo ngôn ngữ và giữ cho bản dịch đồng bộ với nội dung nguồn. Dự án được cấu trúc dưới dạng thư viện do Poetry quản lý, có các điểm truy cập CLI.

### Tổng quan kiến trúc

- Các điểm truy cập CLI (`translate`, `migrate-links`, `evaluate`) gọi một CLI thống nhất để điều phối các luồng dịch, chuyển đổi liên kết và đánh giá.
- Trình tải cấu hình đọc `.env` và tự động phát hiện nhà cung cấp LLM (Azure OpenAI hoặc OpenAI) và, nếu được yêu cầu, nhà cung cấp dịch hình ảnh đã cấu hình.
- Lõi dịch xử lý Markdown và sổ tay; quy trình thị giác trích xuất văn bản từ hình ảnh khi sử dụng `-img` .
- Đầu ra được sắp xếp vào `translations/<lang>/` cho văn bản và `translated_images/` cho hình ảnh, đồng thời giữ nguyên cấu trúc ban đầu.

### Các công nghệ và framework chính

- Python 3.11–3.14, Poetry để đóng gói
- CLI: `click`
- Mô hình ngôn ngữ lớn/SDK AI: Azure OpenAI, OpenAI, Semantic Kernel, Microsoft Agent Framework
- Thị giác máy tính: Azure AI Vision, Document Intelligence Read hoặc Azure OpenAI
- HTTP và dữ liệu: `httpx`, `pydantic`
- Xử lý hình ảnh: `pillow`, `opencv-python`, `matplotlib`
- Công cụ: `pytest`, `black`, `ruff`

## Lệnh thiết lập

### Điều kiện tiên quyết

- Python 3.11–3.14
- Gói đăng ký Azure (không bắt buộc, dành cho các dịch vụ Azure AI)
- Truy cập Internet cho LLM/API thị giác máy tính (ví dụ: Azure OpenAI/OpenAI, Azure AI Vision)

### Phương án A: Poetry (được khuyến nghị)

```bash
# From repository root
pip install poetry
poetry install

# Run any command via Poetry
poetry run translate --help
```

### Phương án B: pip/venv

```bash
# Create & activate virtual environment
python -m venv .venv
# Windows
.venv\\Scripts\\activate
# Linux/macOS
# source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# (Optional) Editable install for local development
pip install -e .
```

## Cách sử dụng cho người dùng cuối

### Docker (image đã phát hành)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

Lưu ý:
- Điểm truy cập mặc định là `translate`. Ghi đè bằng `--entrypoint migrate-links` để chuyển đổi liên kết.
- Đảm bảo gói GHCR được đặt ở chế độ hiển thị Công khai để có thể kéo xuống mà không cần xác thực.

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### Cấu hình môi trường

Tạo một `.env` tệp tại thư mục gốc của kho lưu trữ và cung cấp thông tin xác thực/các điểm cuối cho mô hình ngôn ngữ bạn chọn và (tùy chọn) dịch vụ thị giác. Xem hướng dẫn thiết lập riêng cho từng nhà cung cấp tại `docs/azure-ai-setup.md`.

### Các biến môi trường bắt buộc

Phải cấu hình ít nhất một nhà cung cấp LLM. Để dịch hình ảnh, hãy cấu hình một nhà cung cấp dịch vụ thị giác.

- Azure OpenAI (dịch văn bản):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (phương án thay thế để dịch văn bản):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (không bắt buộc)
  - `OPENAI_CHAT_MODEL_ID` (bắt buộc khi dùng nhà cung cấp OpenAI)
  - `OPENAI_BASE_URL` (không bắt buộc; mặc định là `https://api.openai.com/v1`)

- Chọn nhà cung cấp dịch hình ảnh khi sử dụng `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (mặc định) dùng GPT-6.1 Terra trên Azure OpenAI cho cả nhận dạng và dịch thuật. Chế độ này yêu cầu đầu vào hình ảnh, chế độ JSON và mức độ suy luận thấp. Ở chế độ này, không cần cung cấp thông tin xác thực OCR riêng.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` chọn Document Intelligence Read (`2024-11-30`). Chỉ định rõ `azure_computer_vision` sử dụng Image Analysis đã lỗi thời.
  - `AZURE_AI_SERVICE_API_KEY` (ưu tiên) hoặc phiên bản cũ `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

Ví dụ `.env` đoạn mã:

```bash
# Custom Terra deployment for image translation
AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME="<your-terra-deployment>"

# Azure OpenAI (primary option)
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<your-azure-openai>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"

# OpenAI (alternative option)
OPENAI_API_KEY="..."
OPENAI_ORG_ID="..."            # optional
OPENAI_CHAT_MODEL_ID="gpt-4o"   # required when using OpenAI
OPENAI_BASE_URL="https://api.openai.com/v1" # optional
```

Lưu ý:

- Công cụ tự động phát hiện nhà cung cấp LLM hiện có; hãy cấu hình Azure OpenAI hoặc OpenAI.
- OCR riêng cần cả `AZURE_AI_SERVICE_API_KEY` và `AZURE_AI_SERVICE_ENDPOINT`.
- CLI sẽ báo lỗi rõ ràng nếu thiếu các biến bắt buộc.

## Quy trình phát triển

- Mã nguồn nằm trong `src/co_op_translator`; kiểm thử nằm trong `tests/`.
- Các CLI chính (được cài đặt thông qua các điểm truy cập):

```bash
# Translate content to one or more languages (space‑separated codes)
translate -l "fr es de"

# Restrict by content type
translate -l "ja" -md            # only Markdown
translate -l "ko" -nb            # only notebooks
translate -l "zh" -md -img       # Markdown + images

# Update links in previously translated notebooks/Markdown
migrate-links -l "all" -y
```

Xem thêm tài liệu hướng dẫn sử dụng tại `docs/`.

## Hướng dẫn kiểm thử

Chạy kiểm thử từ thư mục gốc của kho lưu trữ. Một số kiểm thử có thể cần thông tin xác thực API; khi cần, hãy bỏ qua các kiểm thử đó.

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

Phạm vi kiểm thử tùy chọn (yêu cầu `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## Hướng dẫn về kiểu mã

- Trình định dạng: Black (được cấu hình trong `pyproject.toml`, độ dài dòng 88)
- Trình phân tích mã: Ruff (được cấu hình trong `pyproject.toml`, độ dài dòng 120)
- Kiểm tra kiểu: mypy (đã có cấu hình; bật lên nếu đã cài đặt)

Lệnh:

```bash
# Via Poetry
poetry run black .
poetry run ruff check .
poetry run ruff check . --fix   # safe auto‑fixes

# Or with global tools
black .
ruff check .
```

Sắp xếp mã nguồn Python trong `src/`, kiểm thử trong `tests/`và ưu tiên dùng các lệnh nhập tường minh trong không gian tên của gói (`co_op_translator.*`).

## Xây dựng và triển khai

Các tạo phẩm bản dựng được phát hành lên `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

Có hỗ trợ tự động hóa bằng GitHub Actions; xem:

- `docs/github-actions.md`

### Ảnh container (GHCR)

- Image chính thức: `ghcr.io/azure/co-op-translator:<tag>`
- Thẻ: `latest` (trên main), các thẻ ngữ nghĩa như `vX.Y.Z`và thẻ `sha` thẻ
- Đa kiến trúc: `linux/amd64, linux/arm64` được hỗ trợ thông qua Buildx
- Mẫu Dockerfile: xây dựng các wheel phụ thuộc trong giai đoạn builder (với `build-essential` và `python3-dev`) cài đặt từ kho wheel cục bộ trong giai đoạn runtime (`pip install --no-index --find-links=/wheels`)
- Quy trình: `.github/workflows/docker-publish.yml` xây dựng và đẩy image lên GHCR

## Các cân nhắc về bảo mật

- Lưu khóa API và điểm cuối trong `.env` hoặc kho lưu trữ bí mật CI của bạn; tuyệt đối không commit bí mật.
- Khi dịch hình ảnh, hãy dùng thông tin xác thực của nhà cung cấp dịch vụ thị giác đã chọn.
- Kiểm tra hạn mức của nhà cung cấp/giới hạn tốc độ khi chạy các lô dịch lớn.

## Hướng dẫn tạo pull request

### Trước khi gửi

1. **Kiểm thử các thay đổi:**
   - Chạy hoàn chỉnh các sổ tay bị ảnh hưởng
   - Xác minh tất cả ô đều chạy không lỗi
   - Kiểm tra đầu ra phù hợp

2. **Cập nhật tài liệu:**
   - Cập nhật `README.md` nếu bổ sung khái niệm mới
   - Thêm chú thích vào sổ tay cho đoạn mã phức tạp
   - Đảm bảo các ô Markdown giải thích mục đích

3. **Thay đổi tệp:**
   - Tránh commit các tệp `.env` tệp (dùng `.env.example`)
   - Không commit `venv/` hoặc `__pycache__/` thư mục
   - Giữ lại đầu ra của sổ tay khi chúng minh họa các khái niệm
   - Xóa các tệp tạm và sổ tay sao lưu (`*-backup.ipynb`)

4. **Kiểu mã và định dạng:**
   - Tuân theo các hướng dẫn về kiểu mã và định dạng
   - Chạy `poetry run black .` và `poetry run ruff check .` để kiểm tra các vấn đề về kiểu mã và định dạng

5. **Thêm/cập nhật kiểm thử và trợ giúp CLI:**
   - Thêm hoặc cập nhật kiểm thử khi thay đổi hành vi
   - Đảm bảo nội dung trợ giúp CLI nhất quán với các thay đổi


### Thông điệp commit và chiến lược gộp

Chúng tôi dùng Squash and Merge làm phương thức mặc định. Thông điệp commit squash cuối cùng phải theo định dạng sau:

```bash
<type>: <description> (#<PR number>)
```

Các loại được phép:
- `Docs` — cập nhật tài liệu
- `Build` — hệ thống xây dựng, các phần phụ thuộc, cấu hình/CI
- `Core` — chức năng và tính năng cốt lõi (ví dụ: `src/co_op_translator/core`)

Ví dụ:
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

Lưu ý:
- Tiêu đề PR thường được tự động thêm tiền tố dựa trên nhãn; hãy xác minh tiền tố được tạo là chính xác.

### Định dạng tiêu đề PR

Dùng tiêu đề rõ ràng, súc tích. Ưu tiên cấu trúc giống với commit squash cuối cùng:
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## Gỡ lỗi và khắc phục sự cố

- Các sự cố thường gặp và cách khắc phục: `docs/troubleshooting.md`
- Các ngôn ngữ được hỗ trợ và lưu ý (bao gồm cả phông chữ/các vấn đề đã biết): `docs/supported-languages.md`
- Để khắc phục sự cố liên kết trong sổ tay, hãy chạy lại: `migrate-links -l "all" -y`

## Lưu ý dành cho agent

- Ưu tiên dùng Poetry để tạo môi trường có thể tái lập; nếu không, hãy dùng `requirements.txt`.
- Khi gọi CLI trong CI, hãy cung cấp các bí mật cần thiết thông qua biến môi trường hoặc `.env` cơ chế chèn.
- Đối với người dùng trong monorepo, kho lưu trữ này hoạt động như một gói độc lập; không cần phối hợp giữa các gói con.

- Hướng dẫn đa kiến trúc: giữ `linux/arm64` khi người dùng ARM (Apple Silicon/máy chủ ARM) là đối tượng mục tiêu; nếu không thì `linux/amd64` là đủ để đơn giản hóa.
- Hướng người dùng đến Docker Quick Start tại `README.md` khi họ muốn dùng container; cung cấp cả biến thể Bash và PowerShell do khác biệt về cách đặt dấu nháy.