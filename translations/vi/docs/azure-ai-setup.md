# Thiết lập Azure AI

Dùng hướng dẫn này để cấu hình Azure OpenAI cho việc dịch văn bản và hình ảnh hoặc thêm một dịch vụ OCR riêng.

## Chuyển đổi từ Azure Vision Image Analysis

!!! warning "Azure Vision Image Analysis 4.0 sẽ ngừng hoạt động vào ngày 25 tháng 9 năm 2028"
    Microsoft đã [ngừng hỗ trợ Image Analysis 4.0](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview-image-analysis). Các yêu cầu sẽ thất bại sau khi dịch vụ ngừng hoạt động. Để tạm thời tiếp tục dùng nhà cung cấp này, hãy đặt rõ `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision` và giữ lại thông tin xác thực Azure AI Service.

Kể từ phiên bản 0.25.0, nếu không đặt nhà cung cấp hoặc để trống, hệ thống sẽ chọn **GPT-6.1 Terra trên Azure OpenAI**. Thao tác này gửi toàn bộ hình ảnh đến tài nguyên Azure OpenAI bạn đã cấu hình, ngay cả khi có khóa OCR riêng. Hãy kiểm tra các yêu cầu về xử lý dữ liệu và cấu hình triển khai trước khi nâng cấp. Điều này ảnh hưởng đến `translate -img`, các lần chạy không có cờ loại nội dung và quy trình API dịch hình ảnh. Các lần chạy chỉ có văn bản không bị ảnh hưởng.

Chọn một trong các tùy chọn sau trong tệp `.env` của dự án hoặc trong bước dịch `env` của GitHub Actions.

| Nhà cung cấp | Đặt `CO_OP_TRANSLATOR_VISION_PROVIDER` thành | Điều cần kiểm tra |
| --- | --- | --- |
| [GPT-6.1 Terra trên Azure OpenAI](#translate-images-with-azure-openai) | `azure_openai` (mặc định) | Cấu hình triển khai Terra của bạn. Không cần khóa OCR hoặc điểm cuối riêng. |
| [Document Intelligence Read](#configure-separate-image-ocr) | `azure_document_intelligence` | Giữ nguyên mô hình văn bản. Xác minh rằng tài nguyên đứng sau `AZURE_AI_SERVICE_ENDPOINT` hỗ trợ Read và khóa thuộc về tài nguyên đó. |


Hướng dẫn [di chuyển OCR](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options) của Microsoft liệt kê Document Intelligence là một lựa chọn thay thế. Hãy thử nhà cung cấp mới với một hình ảnh mới trước khi chuyển đổi toàn bộ quy trình. Có thể dùng lại các bản dịch hiện có từ bộ nhớ đệm.

## Điều kiện tiên quyết

- Một gói đăng ký Azure.
- Quyền tạo hoặc sử dụng tài nguyên Azure AI và triển khai mô hình.
- Quyền truy cập vào các tài nguyên Azure cần thiết cho nhà cung cấp bạn chọn.

## Tạo Azure AI Project

1. Mở [Azure AI Foundry](https://ai.azure.com).
2. Tạo hoặc chọn một dự án.
3. Tạo hoặc chọn một AI hub cho dự án.
4. Mở trang tổng quan dự án sau khi tạo.

## Triển khai mô hình Azure OpenAI

1. Trong dự án, mở **Models + endpoints**.
2. Chọn **Deploy model**.
3. Chọn `gpt-6.1-terra` cho quy trình hình ảnh mặc định, hoặc mô hình văn bản bạn muốn dùng.
4. Triển khai mô hình.
5. Ghi lại điểm cuối, tên triển khai, tên mô hình, khóa API và phiên bản API.

!!! note
    Phiên bản API Azure OpenAI khác với phiên bản mô hình hiển thị trong Azure AI Foundry. Hãy chọn phiên bản API được hỗ trợ cho triển khai của bạn.

## Dịch hình ảnh bằng Azure OpenAI

Khi `AZURE_OPENAI_MODEL_NAME=gpt-6.1-terra`, hình ảnh sẽ dùng triển khai chat của bạn. Với một mô hình văn bản khác, hình ảnh mặc định dùng triển khai có tên `gpt-6.1-terra` trên cùng tài nguyên Azure. Đặt `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` để ghi đè một trong hai tên. Với các bộ thông tin xác thực được đánh số, hãy dùng hậu tố tương ứng, chẳng hạn `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME_1`. Cài đặt này không bao giờ thay đổi việc dịch văn bản. Co-op Translator không tự tạo triển khai hay tự động chuyển đổi nhà cung cấp.

Hãy dùng triển khai hỗ trợ đầu vào hình ảnh, phản hồi đối tượng JSON và mức độ suy luận thấp trên điểm cuối Azure OpenAI v1 Chat Completions. Ví dụ sau dùng GPT-6.1 Terra. Thay tên triển khai bằng tên bạn đã chọn trong Foundry.

```bash
# Default image provider, no selector required
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Chạy `translate -l ko -img --root-dir ./sample-images --concurrency 1` trên một thư mục nhỏ chứa hình ảnh mới. Các bản dịch hiện có được lưu vào bộ nhớ đệm theo nguồn, vì vậy chỉ chuyển đổi nhà cung cấp sẽ không làm mới chúng.

- Chế độ này gửi toàn bộ khung hình đầu tiên đến triển khai Azure OpenAI bạn đã cấu hình. Bạn có thể bỏ qua bước thiết lập OCR riêng và không cần khai báo `AZURE_AI_SERVICE_*`. Giữ nguyên phiên bản API cho cấu hình và kiểm tra tình trạng chuẩn của Azure OpenAI.
- Sau các bước kiểm tra khi khởi động, bao gồm thử nghiệm với một hình ảnh nhỏ, mỗi yêu cầu cho từng hình ảnh và ngôn ngữ đích sẽ trả về văn bản nguồn, bản dịch và các hình chữ nhật. Chuyển dự phòng sang bộ thông tin xác thực được đánh số có thể làm phát sinh thêm yêu cầu. Mỗi triển khai phải hỗ trợ cùng các chức năng.
- Trình kết xuất giữ nguyên văn bản không thay đổi. Hình chữ nhật bị thiếu, không hợp lệ hoặc bị co sụp, cũng như phản hồi không đầy đủ, sẽ khiến hình ảnh bị lỗi trước khi lưu. Danh sách rỗng được chỉ định rõ sẽ giữ nguyên bản gốc.
- Hãy kiểm tra kết quả trước khi xuất bản. Nhãn nhỏ, văn bản xoay, câu bị xuống dòng và biểu tượng ở gần có thể được đặt sai vị trí ngay cả khi từ ngữ chính xác.

## Cấu hình OCR hình ảnh riêng

Quy trình dịch hình ảnh trích xuất văn bản và các đa giác theo tọa độ pixel, dịch văn bản, rồi kết xuất các dòng đã dịch trở lại hình ảnh nguồn. Quy trình này không tạo lại toàn bộ hình ảnh.

Để dùng OCR riêng không bắt buộc, hãy dùng **Document Intelligence Read** với phiên bản API `2024-11-30`. Hãy dùng tài nguyên Document Intelligence hoặc tài nguyên Foundry/Azure AI Services hỗ trợ API này. Chọn tài nguyên đó bằng `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`. Thông tin xác thực OCR dùng cùng các biến `AZURE_AI_SERVICE_*` bên dưới, bao gồm cả các bộ dự phòng được đánh số.

Ảnh nguồn PNG, JPEG và WebP được chuẩn hóa thành PNG cho OCR mà không làm thay đổi lưới pixel của trình kết xuất. Giống như trình kết xuất hiện có, chỉ khung hình đầu tiên của ảnh động được dịch.

Việc chọn Document Intelligence sẽ kiểm tra kết nối trực tiếp đến Read.

Trong dự án Azure AI của bạn, hãy tìm khóa và điểm cuối Azure AI Services.

![Tìm thông tin về Azure AI Service](../../../docs/assets/find-azure-ai-info.png)

Ghi lại:

- Điểm cuối Azure AI Service
- Khóa API Azure AI Service

## Biến môi trường

Thêm thông tin xác thực vào tệp `.env` hoặc bí mật CI của bạn.

```bash
# Separate OCR with Document Intelligence Read
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"

# Example text provider for translating extracted lines
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Mô hình văn bản vẫn có thể cấu hình: Terra chỉ là ví dụ, không phải yêu cầu cố định. Để dùng Luna, hãy đặt các biến mô hình và triển khai thành triển khai Luna hiện có của bạn. Triển khai được chọn phải hỗ trợ đầu ra bản dịch có cấu trúc và giữ nguyên một đầu ra cho mỗi dòng OCR.

Bạn cũng có thể tiếp tục dùng `azure_openai` đang được chọn và cấu hình cùng các thông tin xác thực `AZURE_AI_SERVICE_*` làm phương án dự phòng. Nếu Azure OpenAI trả về phản hồi hình ảnh không hợp lệ hoặc bị cắt cụt, Co-op Translator chỉ thử lại hình ảnh và ngôn ngữ đó bằng Document Intelligence Read, rồi dịch các dòng đã trích xuất theo từng nhóm nhỏ. Nếu không có thông tin xác thực OCR, lỗi phản hồi ban đầu sẽ được báo cáo.

Trước tiên, hãy chạy thử một lượt dịch chỉ có hình ảnh với quy mô nhỏ:

```bash
translate -l ko -img --root-dir ./sample-images --concurrency 1
```

Hình ảnh bị lỗi sẽ được báo cáo là thất bại và CLI sẽ thoát với mã khác không do lỗi một phần. Chúng không bị thay bằng các bản sao của ảnh gốc trông như thể đã xử lý thành công, và sẽ được thử lại ở lần chạy tiếp theo. Hình ảnh xử lý thành công nhưng không nhận diện được văn bản vẫn có thể giữ nguyên bản gốc. Siêu dữ liệu hình ảnh được tạo trước khi ghi nhận trạng thái thành công rõ ràng sẽ được xử lý lại một lần, vì siêu dữ liệu cũ có thể mô tả trường hợp dự phòng thất bại bằng ảnh gốc.

Co-op Translator cũng hỗ trợ các bộ thông tin xác thực dự phòng tùy chọn. Sao chép một bộ đầy đủ của nhà cung cấp và thêm hậu tố như `_1` hoặc `_2`; tất cả biến trong một bộ dự phòng phải dùng cùng hậu tố.

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"
```

## Các bước tiếp theo

- Quay lại [Cấu hình](configuration.md) để thiết lập biến môi trường cục bộ hoặc CI.
- Dùng [Tham khảo CLI](cli.md) để xem các lệnh dịch.
- Dùng [GitHub Actions](github-actions.md) để tự động hóa các yêu cầu kéo bản dịch.