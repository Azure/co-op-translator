# Tài liệu tham khảo CLI

Co-op Translator cài đặt các điểm vào dòng lệnh sau:

- `translate`
- `evaluate`
- `migrate-links`
- `co-op-review`
- `co-op-translator-mcp`

Các lệnh `translate`, `evaluate`, `migrate-links`, và `co-op-review` được điều phối thông qua `co_op_translator.__main__`, thành phần chọn cách triển khai lệnh dựa trên tên tập lệnh được gọi. Máy chủ MCP sử dụng `co_op_translator.mcp.server` trực tiếp.

Nếu bạn đang cân nhắc giữa CLI, Python API và MCP, hãy bắt đầu với [Chọn quy trình làm việc](workflows.md).

## Đầu ra trên bảng điều khiển

Các thiết bị đầu cuối tương tác sử dụng định dạng Rich cho tiêu đề lệnh, tiến trình và phần tóm tắt. Trong CI và đầu ra không tương tác, hệ thống tự động chuyển về văn bản thuần.

Đặt `CO_OP_TRANSLATOR_OUTPUT_STYLE=plain` để buộc sử dụng đầu ra thuần, hoặc `CO_OP_TRANSLATOR_OUTPUT_STYLE=rich` để buộc sử dụng đầu ra Rich. Đặt `CO_OP_TRANSLATOR_NO_PROGRESS=1` để giữ phần tóm tắt nhưng ẩn các thanh tiến trình trực tiếp.

Sử dụng `translate --json-events progress.ndjson` khi một hệ thống khác cần
tiến trình có thể đọc bằng máy. CLI vẫn hiển thị đầu ra dành cho người dùng, trong khi
tệp NDJSON nhận các sự kiện có phiên bản `co-op.translation.event.v1` với
các trường ổn định như `type`, `stage_key`, `completed`, `total`, và
`current_path`.

## Quy trình CLI lần đầu

Bắt đầu tại đây nếu bạn đang sử dụng Co-op Translator từ thiết bị đầu cuối:

1. Cấu hình nhà cung cấp LLM như mô tả trong [Cấu hình](configuration.md).
2. Chọn loại nội dung bạn muốn dịch.
3. Trước tiên hãy chạy một lệnh có phạm vi hẹp, chẳng hạn như chỉ dịch Markdown.
4. Sử dụng `--dry-run` trước khi thực hiện các thay đổi lớn trong kho mã.
5. Sử dụng `co-op-review` sau khi dịch để kiểm tra cấu trúc và tính cập nhật.

| Mục tiêu | Lệnh nên bắt đầu |
| --- | --- |
| Dịch tài liệu Markdown | `translate -l "ko" -md` |
| Dịch notebook | `translate -l "ko" -nb` |
| Dịch văn bản trong ảnh | `translate -l "ko" -img` |
| Xem trước thay đổi mà không ghi tệp | `translate -l "ko" -md --dry-run` |
| Kiểm tra các bản dịch hiện có | `co-op-review -l "ko"` |
| Cập nhật liên kết trong notebook và Markdown | `migrate-links -l "ko" --dry-run` |
| Hiển thị công cụ cho ứng dụng MCP | Cấu hình [Máy chủ MCP](mcp.md) thay vì chạy trực tiếp các lệnh CLI. |

## dịch

Dịch tệp Markdown, notebook và văn bản trong ảnh sang một hoặc nhiều ngôn ngữ đích.

```bash
translate -l "ko ja fr"
```

### Ví dụ thường dùng

Chỉ dịch Markdown:

```bash
translate -l "de" -md
```

Chỉ dịch notebook:

```bash
translate -l "zh-CN" -nb
```

Ghi bản dịch tài liệu vào `docs/i18n/<lang>/`:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md
```

`--source` là bí danh của `--root-dir`, và `--output` là bí danh của
`--translations-dir`. Đường dẫn đầu ra đã nằm bên trong nguồn, chẳng hạn như
`--source docs --output docs/i18n`, sẽ được phân giải chính xác và tự động
loại khỏi quá trình dò tìm nguồn. Cùng mô hình đường dẫn này được dùng cho dịch thuật,
kiểm tra và di chuyển liên kết. Đầu ra hình ảnh nằm trong
`<source>/translated_images/`. Nếu không có `--output`, đầu ra văn bản mặc định là
`<source>/translations/`.

Giới hạn phạm vi tìm kiếm và cung cấp thuật ngữ của dự án từ tệp ngữ cảnh UTF-8:

```bash
translate --source docs --output docs/i18n -l "ko" -md \
  --include "guides/**/*.md" --exclude "archive/**" \
  --context-file translation-context.md --non-interactive
```

Ngữ cảnh được chèn sau các quy tắc bảo vệ Markdown bắt buộc của Co-op Translator,
vì vậy không thể vô hiệu hóa việc giữ nguyên mã hoặc đích liên kết.

Dịch Markdown và hình ảnh:

```bash
translate -l "pt-BR" -md -img
```

Cập nhật các bản dịch hiện có bằng cách xóa rồi tạo lại:

```bash
translate -l "ko" -u
```

Chạy mà không có lời nhắc tương tác:

```bash
translate -l "ko ja" -md -y
```

Lưu nhật ký:

```bash
translate -l "ko" -s
```

Ghi các sự kiện tiến trình có cấu trúc:

```bash
translate -l "ko ja" -md --json-events progress.ndjson
```

Tạo kế hoạch trước khi chạy quy mô lớn:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md \
  --include "**/*.md" --dry-run --plan-json plan.json
```

Trong quá trình `--dry-run`, `--plan-json` chỉ có tệp đầu ra được yêu cầu mới được
ghi. Không cần thông tin xác thực của nhà cung cấp.

### Mức độ đồng thời của văn bản

Sử dụng `--concurrency` để xử lý nhiều cặp tệp văn bản/ngôn ngữ cùng lúc:

```bash
translate -l "ko ja fr" -md -nb --concurrency 4
```

Giá trị mặc định là `1`, giữ nguyên việc thực thi tuần tự. Giá trị phải là số nguyên
dương. Giới hạn được áp dụng trong từng giai đoạn văn bản cho các bản dịch Markdown
và notebook mới hoặc đã lỗi thời, các lần thử lại định dạng, `--fix`, và các ngôn ngữ chỉ áp dụng cho README.
Các đoạn và ô notebook trong một tệp vẫn giữ thứ tự xử lý hiện có.
Mức độ đồng thời khi dịch hình ảnh không thay đổi.

Hãy chọn giá trị phù hợp với hạn mức yêu cầu và token của nhà cung cấp; giảm giá trị nếu
nhà cung cấp giới hạn tốc độ yêu cầu. Cài đặt này giới hạn số tác vụ tệp/ngôn ngữ đang hoạt động,
không phải số yêu cầu mỗi phút. `--dry-run` vẫn chỉ là ước tính cục bộ và không khởi chạy
tiến trình dịch.

### Tùy chọn

| Tùy chọn | Bắt buộc | Mô tả |
| --- | --- | --- |
| `-l`, `--language-codes` | Có | Mã ngôn ngữ cách nhau bằng dấu cách, chẳng hạn như `"es fr de"`, hoặc `"all"`. |
| `-r`, `--root-dir`, `--source` | Không | Thư mục gốc nguồn. Mặc định là thư mục hiện tại. |
| `--translations-dir`, `--output` | Không | Thư mục đầu ra Markdown và notebook. Đường dẫn tương đối được phân giải bên trong nguồn, trừ khi chúng đã bao gồm tiền tố nguồn; mặc định là `translations`. |
| `--include` | Không | Bao gồm các đường dẫn nguồn khớp với glob này. Lặp lại tùy chọn để dùng nhiều mẫu. |
| `--exclude` | Không | Loại trừ các đường dẫn nguồn khớp với glob này. Lặp lại tùy chọn để dùng nhiều mẫu. |
| `--context-file` | Không | Hướng dẫn về thuật ngữ và văn phong UTF-8, được áp dụng sau các quy tắc bắt buộc về giữ nguyên cú pháp. |
| `--concurrency` | Không | Số bản dịch tệp văn bản tối đa được chạy đồng thời/ngôn ngữ. Số nguyên dương; mặc định là `1`. |
| `-u`, `--update` | Không | Xóa các bản dịch hiện có cho những ngôn ngữ được chọn rồi tạo lại. |
| `-img`, `--images` | Không | Chỉ dịch các tệp hình ảnh. |
| `-md`, `--markdown` | Không | Chỉ dịch các tệp Markdown. |
| `-nb`, `--notebook` | Không | Chỉ dịch các tệp notebook Jupyter. |
| `-d`, `--debug` | Không | Bật ghi nhật ký gỡ lỗi trên bảng điều khiển. |
| `-s`, `--save-logs` | Không | Lưu nhật ký mức DEBUG trong `<root-dir>/logs/`. |
| `--json-events` | Không | Ghi các sự kiện tiến trình dịch có thể đọc bằng máy dưới dạng NDJSON. |
| `--plan-json` | Không | Ghi kế hoạch dịch JSON có phiên bản. Tùy chọn này vẫn bật khi chạy `--dry-run`. |
| `-x`, `--fix` | Không | Dịch lại các tệp Markdown có độ tin cậy thấp dựa trên kết quả đánh giá trước đó. |
| `-c`, `--min-confidence` | Không | Ngưỡng độ tin cậy cho `--fix`. Mặc định là `0.7`. |
| `--add-disclaimer`, `--no-disclaimer` | Không | Thêm hoặc ẩn tuyên bố về dịch máy. Mặc định được bật trong CLI. |
| `-f`, `--fast` | Không | Chế độ hình ảnh nhanh đã lỗi thời. |
| `-y`, `--yes`, `--non-interactive` | Không | Tự động xác nhận lời nhắc, hữu ích trong CI và các lần chạy của tác nhân. |
| `--repo-url` | Không | URL kho mã được dùng trong thông báo sparse-checkout của bảng ngôn ngữ README. |
| `--migrate-language-folders` | Không | Đổi tên các thư mục bí danh cũ, chẳng hạn như `cn` hoặc `tw`, thành các thư mục BCP 47 chuẩn. |
| `--dry-run` | Không | Xem trước việc di chuyển thư mục ngôn ngữ và ước tính bản dịch mà không ghi tệp. |

Nếu không cung cấp cờ loại, `translate` sẽ xử lý Markdown, notebook và hình ảnh. Mặc định, hình ảnh được xử lý bằng GPT-6.1 Terra trên Azure OpenAI. [Cấu hình Terra hoặc chọn OCR riêng](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

## đánh giá

Đánh giá chất lượng Markdown đã dịch cho một ngôn ngữ.

!!! cảnh báo "Thử nghiệm"
    `evaluate` đang ở giai đoạn thử nghiệm. Lệnh này có thể sử dụng các bước kiểm tra dựa trên quy tắc và LLM, ghi kết quả đánh giá vào siêu dữ liệu bản dịch; mô hình chấm điểm và cách xử lý siêu dữ liệu có thể thay đổi.

```bash
evaluate -l "ko"
```

### Ví dụ thường dùng

Dùng ngưỡng nghiêm ngặt hơn cho độ tin cậy thấp:

```bash
evaluate -l "es" -c 0.8
```

Chỉ chạy kiểm tra dựa trên quy tắc:

```bash
evaluate -l "fr" -f
```

Chỉ chạy kiểm tra dựa trên LLM:

```bash
evaluate -l "ja" -D
```

### Tùy chọn

| Tùy chọn | Bắt buộc | Mô tả |
| --- | --- | --- |
| `-l`, `--language-code` | Có | Mã ngôn ngữ cần đánh giá. Các mã bí danh sẽ được chuẩn hóa. |
| `-r`, `--root-dir` | Không | Thư mục gốc dự án. Mặc định là thư mục hiện tại. |
| `-c`, `--min-confidence` | Không | Ngưỡng dùng khi liệt kê các bản dịch có độ tin cậy thấp. Mặc định là `0.7`. |
| `-d`, `--debug` | Không | Bật ghi nhật ký gỡ lỗi. |
| `-s`, `--save-logs` | Không | Lưu nhật ký mức DEBUG trong `<root-dir>/logs/`. |
| `-f`, `--fast` | Không | Chỉ đánh giá dựa trên quy tắc. |
| `-D`, `--deep` | Không | Chỉ đánh giá dựa trên LLM. |

Theo mặc định, `evaluate` sử dụng cả đánh giá dựa trên quy tắc và LLM. Kết quả được ghi vào siêu dữ liệu bản dịch và tóm tắt trên bảng điều khiển.

## co-op-review

Chạy các bước kiểm tra bảo trì bản dịch mang tính xác định mà không cần thông tin xác thực API.

!!! ghi chú "Beta"
    `co-op-review` là lệnh kiểm tra xác định đang ở giai đoạn beta. Lệnh này không gọi nhà cung cấp mô hình hay ghi tệp, nhưng các bước kiểm tra và lược đồ đầu ra vấn đề có thể thay đổi.

```bash
co-op-review -l "ko"
```

### Ví dụ thường dùng

Kiểm tra các bản dịch tiếng Hàn và tiếng Nhật từ thư mục hiện tại:

```bash
co-op-review -l "ko ja"
```

Kiểm tra một thư mục gốc dự án cụ thể:

```bash
co-op-review -l "fr" -r ./my-course
```

Chỉ kiểm tra README sau khi chỉ dịch README:

```bash
translate -l "ko" --readme-only -y
co-op-review -l "ko" --readme-only --format github
```

`--readme-only` bỏ qua các tài liệu khác và README trong thư mục con. Lệnh sẽ thất bại nếu thiếu
`README.md` . Khi kết hợp với `--changed-from`, lệnh chỉ kiểm tra README
nếu tệp nguồn đó đã thay đổi. Việc chỉ dịch README không làm thay đổi README nguồn,
bao gồm cả các dấu đánh dấu phần dùng chung.

Chỉ kiểm tra các tệp nguồn đã thay đổi so với ref cơ sở:

```bash
co-op-review -l "ko" --changed-from origin/main
```

In đầu ra Markdown theo định dạng GitHub để dùng trong phần tóm tắt CI:

```bash
co-op-review -l "ko ja" --changed-from origin/main --format github
```

Xuất báo cáo xác minh JSON có phiên bản:

```bash
co-op-review --source docs --output docs/i18n -l "ko" --format json
```

### Tùy chọn

| Tùy chọn | Bắt buộc | Mô tả |
| --- | --- | --- |
| `-l`, `--language-code` | Không | Mã ngôn ngữ cần kiểm tra. Có thể truyền nhiều lần hoặc dưới dạng giá trị cách nhau bằng dấu cách. Mặc định là tất cả ngôn ngữ bản dịch được phát hiện. |
| `-r`, `--root-dir`, `--source` | Không | Thư mục gốc nguồn. Mặc định là thư mục hiện tại. |
| `--translations-dir`, `--output` | Không | Thư mục đầu ra bản dịch. Mặc định là `translations` nằm bên trong nguồn. |
| `--include` | Không | Bao gồm các đường dẫn nguồn khớp với glob này. Lặp lại tùy chọn để dùng nhiều mẫu. |
| `--exclude` | Không | Loại trừ các đường dẫn nguồn khớp với glob này. Lặp lại tùy chọn để dùng nhiều mẫu. |
| `--changed-from` | Không | Git ref dùng để giới hạn việc kiểm tra vào các tệp nguồn đã thay đổi. |
| `--readme-only` | Không | Chỉ kiểm tra bản dịch `README.md` ở thư mục gốc. |
| `--format` | Không | Định dạng đầu ra: `text`, `github`, hoặc `json`. Mặc định là `text`. |

`co-op-review` kiểm tra các bản dịch bị thiếu hoặc lỗi thời, cấu trúc Markdown và notebook,
các chuỗi mã được bảo vệ, liên kết cục bộ, các khối văn bản bị thiếu hoặc trùng lặp,
và văn bản tiếng Anh đáng ngờ chưa được thay đổi. Các bước kiểm tra tính đầy đủ và
văn bản chưa dịch là những phương pháp phỏng đoán xác định; chúng phát hiện đầu ra
đáng ngờ nhưng không chứng minh được chất lượng ngôn ngữ. Liên kết bị thiếu và văn bản đáng ngờ
mặc định là cảnh báo; lỗi cấu trúc, tính cập nhật, khối bị thiếu và chuỗi được bảo vệ
sẽ khiến lệnh thất bại.

## co-op-translator-mcp

Chạy máy chủ MCP của Co-op Translator cho tác nhân, trình soạn thảo và ứng dụng tương thích MCP.

```bash
co-op-translator-mcp
```

Phương thức truyền tải mặc định là `stdio`. Xem hướng dẫn [Máy chủ MCP](mcp.md) để biết cách cấu hình ứng dụng khách, công cụ, tài nguyên và lưu ý an toàn.

### Tùy chọn

| Tùy chọn | Bắt buộc | Mô tả |
| --- | --- | --- |
| `--transport` | Không | Phương thức truyền tải MCP: `stdio`, `streamable-http`, hoặc `sse`. Mặc định là `stdio`. |

## migrate-links

Xử lý lại các tệp Markdown đã dịch và cập nhật liên kết trong notebook để trỏ đến notebook đã dịch khi có.

```bash
migrate-links -l "ko ja"
```

### Ví dụ thường gặp

Xem trước các cập nhật liên kết:

```bash
migrate-links -l "ko" --dry-run
```

Xử lý tất cả ngôn ngữ được hỗ trợ mà không cần xác nhận:

```bash
migrate-links -l "all" -y
```

Chỉ viết lại liên kết khi có notebook đã dịch:

```bash
migrate-links -l "ko" --no-fallback-to-original
```

### Tùy chọn

| Tùy chọn | Bắt buộc | Mô tả |
| --- | --- | --- |
| `-l`, `--language-codes` | Có | Mã ngôn ngữ, cách nhau bằng dấu cách, hoặc `"all"`. |
| `-r`, `--root-dir`, `--source` | Không | Thư mục gốc nguồn. Mặc định là thư mục hiện tại. |
| `--translations-dir`, `--output` | Không | Thư mục đầu ra bản dịch. Mặc định là `translations` bên trong thư mục nguồn. |
| `--include` | Không | Bao gồm các đường dẫn nguồn khớp với glob này. Lặp lại để dùng nhiều mẫu. |
| `--exclude` | Không | Loại trừ các đường dẫn nguồn khớp với glob này. Lặp lại để dùng nhiều mẫu. |
| `--image-dir` | Không | Thư mục hình ảnh đã dịch, tính tương đối từ thư mục gốc. Mặc định là `translated_images`. |
| `--dry-run` | Không | Hiển thị các tệp sẽ thay đổi mà không ghi các bản cập nhật. |
| `--fallback-to-original`, `--no-fallback-to-original` | Không | Dùng liên kết notebook gốc khi thiếu notebook đã dịch. Được bật theo mặc định. |
| `-d`, `--debug` | Không | Bật ghi nhật ký gỡ lỗi. |
| `-s`, `--save-logs` | Không | Lưu nhật ký cấp DEBUG trong `<root-dir>/logs/`. |
| `-y`, `--yes`, `--non-interactive` | Không | Tự động xác nhận lời nhắc khi xử lý tất cả ngôn ngữ. |

## Lược đồ có thể đọc bằng máy

Tất cả tên lược đồ đều được đánh phiên bản. Có thể bổ sung các trường trong một
phiên bản; bên sử dụng nên bỏ qua những trường mà họ không nhận biết.

- `co-op.translation.plan.v1` chứa `source`, `output`, `include`,
  `exclude`, `languages`, `new_files`, `outdated_files`, `current_files`,
  `estimated_words`, `estimated_tokens`, và `api_required`. Mỗi mục tệp
  có `file` và `language`. Các kế hoạch API nhiều thư mục gốc bọc từng kế hoạch riêng lẻ trong
  `plans`.
- `co-op.translation.event.v1` là một đối tượng JSON trên mỗi dòng NDJSON. Mỗi sự kiện
  có `schema`, `type`, `run_id`, và `timestamp`. Tùy thuộc vào `type`, sự kiện
  có thể bao gồm `file`, `language`, `block`, `attempt`tiến độ giai đoạn, số lượng token
  và ước tính số từ, hoặc các `translated` và `failed` cuối cùng. Sự kiện không bao giờ
  bao gồm thông tin xác thực, bí mật của nhà cung cấp, lời nhắc hoặc nội dung tài liệu
  đã dịch.
- `co-op.translation.verification.v1` chứa thư mục gốc đã phân giải, các tệp nguồn,
  ngôn ngữ, trạng thái, số lượng vấn đề, các giá trị boolean xác minh và bản ghi vấn đề.
  Các giá trị boolean xác minh bao quát tính mới của nguồn, cấu trúc Markdown,
  heuristic về mức độ đầy đủ, chuỗi ký tự được bảo vệ và liên kết.

## Mã thoát

Các lệnh hướng đến tự động hóa sử dụng những mã thoát tiến trình sau:

| Mã | Ý nghĩa |
| ---: | --- |
| `0` | Thành công. |
| `1` | Có phát hiện trong quá trình xác thực, bao gồm báo cáo xác minh không đạt. |
| `2` | Một phần bản dịch thất bại sau khi các tệp khác đã hoàn tất. |
| `3` | Cấu hình hoặc đường dẫn không hợp lệ, hoặc thiếu cấu hình bắt buộc cho nhà cung cấp. |
| `4` | Lỗi thực thi nghiêm trọng. |

Các tệp không thay đổi đã xử lý thành công sẽ được bỏ qua dựa trên mã băm nguồn, vì vậy
lần chạy bị gián đoạn sẽ tiếp tục ở cấp độ tệp. Các tệp thất bại sẽ được thử lại trong
lần chạy tiếp theo. Hiện chưa có khả năng lưu trạng thái tiếp tục ở cấp độ khối.

Quá trình dịch Markdown bảo vệ mã trong khối được rào, mã thụt lề và mã nội dòng trước khi gọi mô hình. Quá trình này cũng bảo vệ URL
HTTP(S) URL, đích phân mảnh GitHub, đích liên kết Markdown
và hình ảnh, cùng với `href`/`src` thuộc tính HTML. Nhãn và văn xuôi dễ đọc
vẫn có thể được dịch. Giữ nguyên tên biến môi trường,
lệnh, đường dẫn, tên sản phẩm và mã định danh lập trình trong các đoạn mã
hoặc thêm quy tắc bảo toàn rõ ràng bằng `--context-file`.

## Môi trường

Khi một lệnh yêu cầu thông tin xác thực của nhà cung cấp, hãy cấu hình một trong các bộ nhà cung cấp sau. `translate --dry-run` và `co-op-review` không yêu cầu thông tin xác thực của nhà cung cấp:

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

Hình ảnh mặc định dùng [GPT-6.1 Terra trên Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Để sử dụng OCR riêng biệt, hãy cấu hình Document Intelligence Read như sau.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

## Bố cục đầu ra

Bản dịch văn bản được ghi vào:

```text
translations/<language-code>/<original-path>
```

Đầu ra hình ảnh đã dịch được ghi vào:

```text
translated_images/<language-code>/<original-path>
```

Ví dụ: dịch `README.md` và `docs/setup.md` sang tiếng Hàn sẽ tạo ra:

```text
translations/ko/README.md
translations/ko/docs/setup.md
```

## Ví dụ CLI sao chép-dán

Dịch Markdown sang ba ngôn ngữ:

```bash
translate -l "ko ja fr" -md
```

Chỉ dịch notebook:

```bash
translate -l "zh-CN" -nb
```

Chỉ dịch hình ảnh:

```bash
translate -l "pt-BR" -img
```

Xem trước bản dịch Markdown mà không ghi tệp:

```bash
translate -l "de es" -md --dry-run
```

Sửa các bản dịch Markdown có độ tin cậy thấp:

```bash
evaluate -l "ko" -c 0.8
translate -l "ko" --fix -c 0.8 -md
```

Chạy bản dịch Markdown thân thiện với CI:

```bash
translate -l "ko ja" -md -y -s
```

Đánh giá đầu ra đã dịch:

```bash
co-op-review -l "ko ja"
```

Xem trước quá trình di chuyển liên kết:

```bash
migrate-links -l "ko" --dry-run
```