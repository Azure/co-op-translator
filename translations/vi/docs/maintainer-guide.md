# Hướng dẫn dành cho người bảo trì

Trang này tóm tắt cách API, CLI và trang web tài liệu được kết nối với nhau.

## Ranh giới API công khai

API Python ổn định được xuất từ:

```python
co_op_translator.api
```

API công khai được tổ chức thành các hàm trợ giúp dịch nội dung, hàm trợ giúp viết lại đường dẫn, điều phối dự án và rà soát:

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

`TranslationStateProvider` là ranh giới lưu trữ dành cho các tích hợp được lưu trữ.
Nó phải giữ các bản dịch ứng viên đã tạo tách biệt với các bản chuẩn được chấp nhận để
bản dịch chưa được hợp nhất không thể trở thành nguồn thông tin chuẩn.

Khi thêm API công khai mới, hãy cập nhật:

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- các bài kiểm thử API liên quan trong `tests/co_op_translator/`, chẳng hạn như `test_api.py` hoặc `test_review_api.py`

Tránh tài liệu hóa các `core` mô-đun cấp thấp hơn thành API ổn định, trừ khi dự án dự định hỗ trợ trực tiếp chúng.

## Các điểm vào CLI

Gói định nghĩa các script Poetry sau:

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` điều phối theo tên script:

- `translate` gọi `co_op_translator.cli.translate.translate_command`
- `evaluate` gọi `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` gọi `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` gọi `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` bỏ qua `__main__.py` và gọi `co_op_translator.mcp.server:main` trực tiếp.

Khi thêm hoặc thay đổi tùy chọn CLI, hãy cập nhật:

- tệp `src/co_op_translator/cli/*.py` liên quan
- `docs/cli.md`
- các bài kiểm thử liên quan đến CLI, nếu hành vi thay đổi

## Máy chủ MCP

Máy chủ MCP được triển khai trong:

```python
co_op_translator.mcp.server
```

Máy chủ cố ý bao bọc API Python công khai thay vì gọi các `core` mô-đun cấp thấp hơn. Hãy giữ nguyên ranh giới này để các ứng dụng MCP, trình gọi Python và CLI có cùng hành vi.

Khi thêm hoặc thay đổi công cụ MCP, hãy cập nhật:

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` nếu bề mặt API công khai thay đổi

Các công cụ dịch trong kho mã có thể được gọi bởi mô hình thông qua MCP và có thể ghi vào nhiều tệp. Hãy giữ `dry_run=True` làm mặc định và yêu cầu `confirm_write=True` trước khi dịch dự án mà không chạy thử.

## Luồng dịch

Luồng dịch dự án cấp cao là:

1. Phân tích đối số CLI hoặc tham số API.
2. Xác thực cấu hình LLM bằng `LLMConfig`.
3. Xác thực nhà cung cấp hình ảnh đã cấu hình khi chọn dịch hình ảnh.
4. Chuẩn hóa mã ngôn ngữ.
5. Phát hiện các bí danh thư mục ngôn ngữ cũ.
6. Ước tính khối lượng dịch.
7. Cập nhật các phần ngôn ngữ trong README/và các phần khóa học khi phù hợp.
8. Ủy quyền việc dịch dự án cho `ProjectTranslator`.
9. `ProjectTranslator` ủy quyền xử lý tệp cho `TranslationManager`.

`TranslationManager` được cấu thành từ các mixin chuyên biệt theo loại tệp:

- `ProjectMarkdownTranslationMixin` xử lý việc đọc tệp Markdown, dịch nội dung, viết lại đường dẫn, siêu dữ liệu, tuyên bố miễn trừ trách nhiệm và ghi tệp.
- `ProjectNotebookTranslationMixin` xử lý việc đọc tệp notebook, dịch các ô Markdown, viết lại đường dẫn, siêu dữ liệu, tuyên bố miễn trừ trách nhiệm và ghi tệp.
- `ProjectImageTranslationMixin` xử lý việc tìm hình ảnh, trích xuất văn bản/dịch, ghi hình ảnh đã kết xuất và siêu dữ liệu.

Các API nội dung cấp thấp hơn bỏ qua quy trình dự án:

1. `translate_markdown_content` và `translate_notebook_content` chỉ dịch nội dung trong bộ nhớ.
2. `translate_image_content` dịch văn bản trong một hình ảnh duy nhất và trả về đối tượng hình ảnh đã kết xuất.
3. `rewrite_markdown_paths` và `rewrite_notebook_paths` là các hàm trợ giúp hậu xử lý tường minh. Chúng không thực hiện dịch hay ghi dữ liệu dự án.

## Quy trình rà soát

Quy trình rà soát xác định là:

1. Phân tích đối số CLI hoặc tham số API.
2. Chuẩn hóa mã ngôn ngữ được yêu cầu.
3. Tạo một hoặc nhiều mục tiêu rà soát từ `root_dir`, `root_dirs`, hoặc `groups`.
4. Tùy chọn giới hạn các tệp nguồn bằng `--changed-from`.
5. Chạy các kiểm tra xác định về cấu trúc, độ mới của bản dịch, tính toàn vẹn của Markdown và đường dẫn liên kết/đến hình ảnh cục bộ.
6. In kết quả dưới dạng văn bản hoặc Markdown theo kiểu GitHub.
7. Thoát với trạng thái thất bại khi phát hiện lỗi rà soát.

Quy trình rà soát không yêu cầu khóa API và vẫn khả dụng cho các lần kiểm tra cục bộ hoặc CI tùy chọn của bên sử dụng. Kho lưu trữ này không chạy `co-op-review` tự động trên mọi yêu cầu kéo.

## Cập nhật các phần phụ thuộc được ghim phiên bản

Sau khi thay đổi một phần phụ thuộc trong `pyproject.toml`, hãy chạy `poetry lock` và tạo lại cả hai bản xuất bằng `poetry-plugin-export`. Giữ nguyên các giá trị băm SHA-256.

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

Giữ lại `az-ai-healthcheck[vision]` và `pyjwt[crypto]` trong `requirements.txt` nếu trình xuất bỏ qua các tên bổ sung. Chạy `python -m pytest tests/test_dependency_manifests.py` để kiểm tra phiên bản, giá trị băm và các phần bổ sung so với tệp khóa.

Các môi trường bootstrap của bản dựng, tài liệu và Poetry có các tệp `requirements-*.in` riêng. Để làm mới một môi trường, hãy chạy lệnh trong phần `.txt` tiêu đề tương ứng với `--upgrade`. Tác vụ fuzz sử dụng wheel Linux x86-64 dành cho Python 3.12 trong `requirements-fuzz.txt`.

## Trang web tài liệu

Trang web tài liệu được cấu hình bởi:

```text
mkdocs.yml
requirements-docs.txt
docs/
```

Thư mục `docs/` là nguồn tài liệu chuẩn. Không thêm hướng dẫn mới dành cho người dùng cuối bên ngoài thư mục này, trừ khi dự án chủ ý tạo thêm một bề mặt tài liệu được xuất bản khác.

Tạo bản dựng cục bộ:

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

Xem trước cục bộ:

```bash
python -m mkdocs serve
```

Trang web được tạo sẽ được ghi vào `site/`, thư mục này bị git bỏ qua.

## Quy trình GitHub Pages

`.github/workflows/docs.yml` tạo bản dựng trang web trên các yêu cầu kéo và triển khai khi đẩy lên `main`.

Quy trình cài đặt:

```bash
pip install --require-hashes -r requirements-docs.txt
```

Quy trình tài liệu chỉ cài đặt bộ công cụ tài liệu. `mkdocs.yml` trỏ `mkdocstrings` đến `src/` để có thể kết xuất các trang API từ cây mã nguồn mà không cần cài đặt toàn bộ nhóm phần phụ thuộc lúc chạy. Nếu tài liệu API trong tương lai yêu cầu nhập các nhà cung cấp tùy chọn lúc chạy trong quá trình tạo bản dựng, hãy cập nhật cả `.github/workflows/docs.yml` và hướng dẫn này cùng lúc.

## Tiêu chuẩn chất lượng tài liệu

Trước khi hợp nhất các thay đổi tài liệu, hãy chạy:

```bash
python -m mkdocs build --strict
git diff --check
```

Sử dụng bản dựng ở chế độ nghiêm ngặt để các liên kết hỏng, mục điều hướng không hợp lệ và vấn đề kết xuất API được phát hiện sớm.