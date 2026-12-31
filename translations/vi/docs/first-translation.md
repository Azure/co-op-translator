# Dịch, chỉnh sửa và rà soát một dự án nhỏ

Bắt đầu với hai tệp Markdown ngắn và một ngôn ngữ đích. Bạn sẽ thấy bản dịch được ghi ở đâu, điều gì xảy ra khi văn bản nguồn thay đổi và cách kiểm tra kết quả.

## Kết quả ghi nhận

Ví dụ được chạy vào ngày 19 tháng 9 năm 2026 với Co-op Translator 0.21.0 và Azure OpenAI (`gpt-5-mini`). Các lệnh CLI nguyên trạng được gọi thông qua Click's `CliRunner` bằng cách sử dụng wheel đã build và các phần phụ thuộc Python hiện có.

| Bước | Kết quả |
| --- | --- |
| Xem trước | Thoát với mã 0; không yêu cầu dịch bằng mô hình |
| Bản dịch ban đầu | Thoát với mã 0; 27,36 giây |
| Rà soát ban đầu | Thoát với mã 0 |
| Chỉnh sửa README và rà soát | Thoát với mã 1; phát hiện bản dịch đã lỗi thời |
| Cập nhật bản dịch | Thoát với mã 0; 22,17 giây |
| Rà soát sau khi cập nhật | Thoát với mã 0; không có lỗi hoặc cảnh báo |
| Hướng dẫn không thay đổi | Số byte giống hệt nhau trước và sau khi cập nhật README |
| Chạy lại | Thoát với mã 0; mã băm của tất cả tệp bản dịch đều giống hệt nhau |

Đây là số đo của từng lần chạy, không phải cam kết về hiệu năng. Không tính thời gian thiết lập; chi phí tính theo mức sử dụng của nhà cung cấp chưa được đo. Một lần chạy không có thay đổi vẫn có thể thực hiện kiểm tra tình trạng của nhà cung cấp.

Xem [bản dịch ban đầu](../../../docs/assets/demo/before.txt), [bản dịch đã cập nhật](../../../docs/assets/demo/after.txt), [bản diff bản dịch đầy đủ](../../../docs/assets/demo/update.diff), [lần rà soát khi bản dịch đã lỗi thời](../../../docs/assets/demo/review-stale.txt), [lần rà soát cuối cùng](../../../docs/assets/demo/review-after.txt), và [chi tiết lần chạy](../../../docs/assets/demo/results.json). Bản dịch toàn bộ tệp có thể làm thay đổi cách diễn đạt ở những chỗ khác, như bản diff được ghi lại cho thấy. Cả hai hiện vật văn bản đều giữ nguyên tuyên bố miễn trừ trách nhiệm được tạo tự động.

Việc con người rà soát vẫn rất quan trọng: bản cập nhật được ghi lại sử dụng `[사용 가이드](guide.md)을`; tiểu từ tiếng Hàn nên là `[사용 가이드](guide.md)를`. Các hiện vật văn bản giữ nguyên đầu ra này thay vì trình bày bản dịch đã chỉnh sửa như thể đó là đầu ra của mô hình. Rà soát cấu trúc vẫn đạt dù có vấn đề về cách dùng từ này.

## 1. Chuẩn bị một thư mục nhỏ

Sử dụng Python 3.11–3.14 và [thiết lập môi trường ảo](configuration.md#local-runtime-setup). Phiên bản được ghim bên dưới tái tạo ví dụ 0.21.0 đã ghi nhận; đây không phải phiên bản được khuyến nghị cho một dự án mới. Để thiết lập mới, hãy làm theo hướng dẫn cấu hình. [Quy trình làm việc với agent](agents.md) yêu cầu phiên bản 0.22.0 trở lên.

Để tái tạo ví dụ này, hãy cài đặt phiên bản đã ghi nhận:

```bash
python -m pip install co-op-translator==0.21.0
mkdir translation-demo
cd translation-demo
git init
```

Tải xuống [README.txt](../../../docs/assets/demo/README.txt) và [guide.txt](../../../docs/assets/demo/guide.txt) vào thư mục này, lưu chúng với tên `README.md` và `guide.md`. Đây là các tài liệu dự án hư cấu, dung lượng nhỏ; không cần cài đặt ứng dụng.

README có một khối mã và một liên kết đến `guide.md`. Câu cuối cùng là:

```text
Notes are saved locally.
```

Chỉ giữ hai tài liệu nguồn này trong thư mục. Tất cả các lệnh sau đây đều chạy bên trong `translation-demo` và hoạt động trong Bash lẫn PowerShell.

## 2. Xem trước mà không cần thông tin xác thực

```bash
translate -l "ko" -md --dry-run
```

Bản xem trước ước tính khối lượng công việc dịch mà không gọi mô hình hay ghi bản dịch. Ước tính token không phải là báo giá chi phí. Lần chạy đầu tiên sẽ xác định cả hai tệp Markdown là công việc mới.

## 3. Chọn nhà cung cấp và dịch

Cấu hình một nhà cung cấp theo [hướng dẫn cấu hình](configuration.md): Azure OpenAI, OpenAI hoặc Anthropic. Dịch văn bản bằng OpenAI và Anthropic không yêu cầu tài khoản Azure. Ví dụ này không cần dịch vụ hình ảnh.

Nếu bạn dùng một tệp `.env` cục bộ, hãy thêm `.env` vào `.gitignore`của thư mục này. Các lệnh gọi dịch sử dụng tài khoản nhà cung cấp của bạn và có thể phát sinh phí.

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Mở `translations/ko/README.md` và `translations/ko/guide.md`. Kiểm tra cách diễn đạt tiếng Hàn, khối mã và liên kết từ README đã dịch đến hướng dẫn đã dịch. Cách diễn đạt đầu ra khác nhau tùy theo mô hình.

`co-op-review` kiểm tra tính cập nhật, cấu trúc và các liên kết cục bộ. Kết quả đạt không chứng nhận độ chính xác về ngôn ngữ. Hãy xử lý mọi lỗi được báo cáo trước khi tiếp tục.

Ghi nhận trạng thái cơ sở thành công bằng Git (nếu cần, trước tiên hãy cấu hình danh tính Git của bạn):

```bash
git add README.md guide.md translations
git commit -m "Record initial Korean translation"
```

## 4. Thay đổi văn bản nguồn

Trong `README.md`, thay `Notes are saved locally.` bằng:

```text
Notes are saved locally as Markdown files.
```

Để nguyên `guide.md` không thay đổi. Sau đó chạy:

```bash
co-op-review -l "ko"
translate -l "ko" -md --dry-run
```

Kết quả rà soát sẽ báo bản dịch README đã lỗi thời và thoát không thành công. Đây là trạng thái trung gian được mong đợi. Bản xem trước sẽ xác định công việc cần làm đối với README đã thay đổi.

## 5. Cập nhật và xem bản diff

```bash
translate -l "ko" -md
git diff -- README.md translations/ko/README.md
git diff -- translations/ko/guide.md
co-op-review -l "ko"
```

Xem bản diff thực tế: CLI mặc định dịch lại tệp đã thay đổi, vì vậy mô hình cũng có thể sửa đổi cách diễn đạt ở những chỗ khác trong tệp đó. Hướng dẫn không thay đổi sẽ không có bản diff. Lần rà soát sẽ không còn báo README lỗi thời; hãy tìm hiểu mọi phát hiện khác thay vì bỏ qua chúng.

Việc bảo toàn các chỉnh sửa Markdown thủ công ở cấp khối yêu cầu một nhà cung cấp trạng thái dịch tùy chọn trong [Python API](api.md). Các lệnh CLI này không bật tính năng đó.

## 6. Chạy lại khi không có thay đổi

Commit văn bản nguồn và bản dịch đã cập nhật:

```bash
git add README.md translations
git commit -m "Update Korean translation after source edit"
translate -l "ko" -md
git diff --exit-code -- translations
```

Khi bản dịch hiện tại và cấu hình không thay đổi, trình dịch sẽ bỏ qua các tệp. Lệnh Git cuối cùng sẽ không tạo bản diff và thoát thành công.

## Các bước tiếp theo

- [Chỉ dịch README rồi mở pull request](github-actions.md#your-first-readme-translation-pr).
- [Chọn CLI, Python API hoặc MCP](workflows.md).
- [Báo cáo sự cố dịch mà không cần lập trình](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml).