# Khắc phục sự cố

Sử dụng trang này khi quá trình dịch hoàn tất ngoài dự kiến, gặp lỗi trong lúc cấu hình hoặc tạo ra kết quả cần được xem xét.

## Bắt đầu tại đây

1. Trước tiên, hãy chạy một lệnh tập trung, chẳng hạn như `translate -l "ko" -md`.
2. Thêm `-d` để ghi nhật ký gỡ lỗi ra bảng điều khiển.
3. Thêm `-s` để lưu nhật ký gỡ lỗi vào `<root-dir>/logs/`.
4. Chạy `co-op-review` sau khi dịch để kiểm tra tính cập nhật, cấu trúc và các liên kết nội bộ.

```bash
translate -l "ko" -md -d -s
co-op-review -l "ko"
```

## Lỗi cấu hình

### Không có nhà cung cấp mô hình ngôn ngữ

Lỗi:

```text
No language model configuration found.
```

Cách khắc phục:

- Cấu hình Azure OpenAI, OpenAI hoặc Anthropic.
- Xác minh các biến có trong môi trường chạy lệnh.
- Để sử dụng cục bộ, hãy đặt chúng trong `.env` ở thư mục gốc của dự án.

Xem [Cấu hình](configuration.md).

### Cảnh báo ngừng cung cấp tính năng phân tích hình ảnh

Cảnh báo này có nghĩa là quá trình dịch hình ảnh đang sử dụng Azure Vision Image Analysis 4.0. Microsoft sẽ ngừng cung cấp tính năng này vào ngày 25 tháng 9 năm 2028. Các lệnh gọi hiện tại vẫn có thể tiếp tục hoạt động cho đến thời điểm đó. [Chọn một giải pháp thay thế](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) trong môi trường cục bộ và quy trình CI của bạn.

### Thiếu thông tin xác thực của nhà cung cấp hình ảnh

- Đối với Document Intelligence Read, hãy đặt `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`, `AZURE_AI_SERVICE_API_KEY` và `AZURE_AI_SERVICE_ENDPOINT`.
- Đối với nhà cung cấp GPT-6.1 Terra mặc định, hãy kiểm tra thông tin xác thực và bản triển khai Azure OpenAI. Nếu thiếu bản triển khai, hãy xác minh `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` trên tài nguyên đã cấu hình.
- Để chỉ dịch văn bản, hãy dùng `-md`, `-nb` hoặc cả hai.

### Khóa hoặc điểm cuối không hợp lệ

Các triệu chứng có thể bao gồm `401`, lỗi quyền bị lược bỏ thông tin nhạy cảm hoặc lỗi truy cập điểm cuối.

Cách khắc phục:

- Xác nhận khóa thuộc cùng tài nguyên Azure với điểm cuối.
- Xác nhận tài nguyên hỗ trợ nhà cung cấp hình ảnh đã chọn khi sử dụng `-img`.
- Xác nhận tên bản triển khai Azure OpenAI và phiên bản API khớp với bản triển khai của bạn.
- Chạy với nhật ký gỡ lỗi: `translate -l "ko" -md -d -s`.

## Không có tệp nào được dịch

Các nguyên nhân thường gặp:

- Các cờ đã chọn không phù hợp với tệp của bạn.
- Các tệp đã dịch hiện có sẵn.
- Tệp nguồn nằm trong các thư mục bị loại trừ.
- Lệnh đang chạy từ sai thư mục gốc của dự án.

Kiểm tra:

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -nb --dry-run
translate -l "ko" -img --dry-run
```

Dùng `--root-dir` khi chạy lệnh bên ngoài thư mục gốc của dự án.

## Liên kết hoạt động không như mong đợi

Việc viết lại liên kết phụ thuộc vào các loại nội dung được chọn:

- `-nb` được bao gồm: liên kết trong notebook có thể trỏ đến các notebook đã dịch.
- `-nb` bị loại trừ: liên kết trong notebook có thể vẫn trỏ đến notebook nguồn.
- `-img` được bao gồm: liên kết hình ảnh có thể trỏ đến hình ảnh đã dịch.
- `-img` bị loại trừ: liên kết hình ảnh có thể vẫn trỏ đến hình ảnh nguồn.

Chạy bản dịch toàn bộ nội dung khi muốn mọi liên kết nội bộ ưu tiên trỏ đến đầu ra đã dịch:

```bash
translate -l "ko" -md -nb -img
```

Chạy bước rà soát liên kết sau khi dịch:

```bash
co-op-review -l "ko"
```

## Sự cố hiển thị Markdown

Nếu Markdown đã dịch hiển thị không chính xác:

- Kiểm tra xem frontmatter có bắt đầu và kết thúc bằng `---`.
- Kiểm tra số lượng dấu rào mã có khớp giữa tệp nguồn và tệp đã dịch hay không.
- Chạy `co-op-review` để phát hiện các vấn đề cấu trúc thường gặp.
- Dịch lại tệp cụ thể nếu đầu ra bị lỗi.

```bash
co-op-review -l "ko" --format github
```

## GitHub Action đã chạy nhưng không tạo Pull Request

Nếu `peter-evans/create-pull-request` báo rằng nhánh không có commit nào mới hơn nhánh cơ sở, quy trình làm việc đã không tìm thấy tệp nào để commit.

Các nguyên nhân có thể xảy ra:

- Lần chạy dịch không tạo ra thay đổi nào.
- `.gitignore` loại trừ `translations/`, `translated_images/`, hoặc các notebook đã dịch.
- `add-paths` không khớp với các thư mục đầu ra được tạo.
- Bước dịch kết thúc sớm.

Cách khắc phục:

1. Xác nhận các tệp được tạo có trong `translations/` hoặc `translated_images/`.
2. Xác nhận rằng `.gitignore` không bỏ qua các đầu ra được tạo.
3. Dùng các giá trị `add-paths`:

   ```yaml
   with:
     add-paths: |
       translations/
       translated_images/
   ```

4. khớp nhau.

   ```bash
   translate -l "ko" -md -d -s
   ```

5. Tạm thời thêm các cờ gỡ lỗi vào lệnh dịch:

   ```yaml
   permissions:
     contents: write
     pull-requests: write
   ```

## Xác nhận quyền của quy trình làm việc bao gồm:

Chất lượng bản dịch `evaluate` Bản dịch máy có thể cần người xem xét. Chỉ sử dụng

!!! cảnh báo "Thử nghiệm"
    `evaluate` có thể dùng các bước kiểm tra dựa trên quy tắc và LLM; mô hình chấm điểm và cách xử lý siêu dữ liệu có thể thay đổi. Không đưa tính năng này vào các cổng CI bắt buộc trừ khi quy trình làm việc của bạn đã sẵn sàng cho những thay đổi đó.

Để kiểm tra CI có tính xác định, hãy dùng `co-op-review` thay vào đó.