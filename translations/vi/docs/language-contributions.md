# Đóng góp cải thiện bản dịch

Kiến thức ngôn ngữ của bạn có thể giúp cải thiện Co-op Translator. Hãy bắt đầu bằng một ví dụ, một đề xuất chỉnh sửa và lời giải thích bằng cách sử dụng [biểu mẫu phản hồi bản dịch](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml). Bạn không cần viết mã hay trả phí cho một lần chạy mô hình.

## Từ báo cáo đến cải tiến chung

1. Người đóng góp cung cấp một đoạn trích từ văn bản nguồn, bản dịch và ngữ cảnh.
2. Người đánh giá ngôn ngữ kiểm tra ý nghĩa, độ tự nhiên và liệu đề xuất có phụ thuộc vào một ngôn ngữ địa phương hoặc khóa học cụ thể hay không.
3. Người duy trì quyết định liệu bản sửa có thuộc về khóa học nguồn, hướng dẫn ngôn ngữ dùng chung, cấu hình thuật ngữ hay mã dịch thuật.
4. Với một quy tắc dùng chung, người duy trì so sánh kết quả trước và sau thay đổi trên ví dụ được báo cáo và các ví dụ không liên quan. Người đóng góp có thể xem xét các kết quả này mà không cần tự chạy công cụ.
5. PR tạo ra sẽ liên kết đến báo cáo và ghi nhận những người đã cung cấp ví dụ cũng như đánh giá. Việc triển khai hoặc tạo lại bản dịch trong các kho lưu trữ sử dụng nội dung đó là một bước riêng.

Một báo cáo không tự động thay đổi lời nhắc hoặc tạo lại bản dịch khóa học. Các chỉnh sửa dành riêng cho khóa học nên tiếp tục gắn với kho lưu trữ của khóa học. Đừng cho rằng chỉnh sửa thủ công sẽ được giữ nguyên sau lần dịch lại tiếp theo; hãy xác nhận cách hoạt động trong quy trình đó.

## Ví dụ hiện có: liên kết Markdown tiếng Nhật

Tệp hướng dẫn tiếng [Nhật](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/templates/language/ja.md) chỉ dẫn mô hình dịch văn bản liên kết nhưng giữ nguyên cú pháp Markdown và đích liên kết. Ví dụ, một liên kết được viết là `[text](../../../docs/URL)` không được biến thành `「text」（URL）`.

Đây là ví dụ tập trung về một quy tắc ngôn ngữ được minh họa bằng kết quả đúng và sai. Điều này không chứng minh rằng chỉ dẫn trong lời nhắc tự chúng đảm bảo Markdown luôn chính xác.

Trình tạo lời nhắc [Markdown](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/utils/markdown/prompts.py) tải hướng dẫn `templates/language/<language_code>.md` bằng mã ngôn ngữ đã chuyển thành chữ thường và loại bỏ khoảng trắng ở hai đầu. Nếu không có tệp, trình tạo sẽ dùng các hướng dẫn chung. Mô tả này áp dụng cho luồng lời nhắc Markdown; đừng cho rằng mọi luồng dịch hình ảnh hoặc nội dung khác đều dùng cùng các hướng dẫn.

Các bài kiểm thử [lời nhắc](https://github.com/Azure/co-op-translator/blob/main/tests/co_op_translator/utils/markdown/test_prompts.py) xác nhận rằng các hướng dẫn tiếng Nhật được đưa vào. Điều đó kiểm tra việc lắp ráp lời nhắc, chứ không phải chất lượng bản dịch.

## Điều gì nên được đưa vào một quy tắc ngôn ngữ?

Đề xuất một chỉnh sửa có phạm vi hẹp và có thể lặp lại, kèm ví dụ nguồn, hành vi mong đợi và một phản ví dụ mà quy tắc không được áp dụng. Giữ nguyên ý nghĩa, phần giữ chỗ, mã, URL và cấu trúc tài liệu. Tránh biến sở thích về văn phong của một người hoặc thuật ngữ của một khóa học thành quy tắc phổ quát.

Phần triển khai [bảng thuật ngữ hiện tại](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/glossary.py) bảo vệ thuật ngữ để chúng không bị dịch. Đây không phải là từ điển thuật ngữ đối chiếu nguồn-đích. Hãy thảo luận về cách xử lý thuật ngữ mới trước khi hứa hẹn điều đó với người đóng góp.

## Ví dụ cộng đồng: báo cáo về tên sản phẩm tiếng Nhật

Trong [báo cáo #527](https://github.com/Azure/co-op-translator/issues/527), @hyoshioka0128 đã phát hiện một bản dịch tiếng Nhật làm thay đổi tên sản phẩm `Co-op Translator` thành `Co-op 翻訳`. Báo cáo có liên kết đến tài liệu bị ảnh hưởng và ảnh chụp màn hình, giúp dễ dàng xác định vấn đề.

Người đóng góp cũng liên kết đến một [PR khóa học liên quan](https://github.com/microsoft/AZD-for-beginners/pull/109). Trong phần thảo luận của issue, người duy trì đã ghi nhận báo cáo và đề xuất tìm hiểu lý do tên gọi bị thay đổi, bao gồm việc bảo vệ thuật ngữ, cách xử lý bảng thuật ngữ và luồng dịch thuật.

Điều này cho thấy một báo cáo nhỏ có thể hỗ trợ việc điều tra vượt ra ngoài một chỉnh sửa cách diễn đạt riêng lẻ. Đây không phải là kết quả đã được xác minh trước/sau thay đổi hay bằng chứng cho thấy các hướng dẫn về liên kết Markdown tiếng Nhật ở trên đã khắc phục vấn đề về tên sản phẩm này.

Bạn cũng có thể đóng góp theo cách tương tự: chia sẻ văn bản gốc, bản dịch hiện tại, chỉnh sửa đề xuất và lý do điều đó quan trọng. Khi hữu ích, hãy thêm liên kết đến tài liệu hoặc ảnh chụp màn hình. Bạn không cần chẩn đoán nguyên nhân hay viết lời nhắc trước khi báo cáo vấn đề.

## Xác thực trước khi áp dụng quy tắc

Dùng cùng các mẫu nguồn, phiên bản trình dịch, nhà cung cấp/mô hình và cài đặt tạo nội dung cho lượt chạy cơ sở và lượt chạy ứng viên; chỉ thay đổi chỉ dẫn được đề xuất. Ghi lại thay đổi thực tế của lời nhắc và các kết quả; khi cần, hãy chạy lại ví dụ để phân biệt tác động nhất quán với biến thiên của kết quả. Đưa vào lỗi đã báo cáo, các ngữ cảnh đối chiếu và những ví dụ vốn đã được dịch chính xác.

| Mẫu | Nguồn/ngữ cảnh | Kết quả cơ sở | Kết quả ứng viên | Đánh giá của người duyệt |
| --- | --- | --- | --- | --- |
| Lỗi được báo cáo | Cần thu thập | Chưa chạy | Chưa chạy | Đang chờ |
| Phản ví dụ | Cần thu thập | Chưa chạy | Chưa chạy | Đang chờ |
| Ví dụ không bị ảnh hưởng | Cần thu thập | Chưa chạy | Chưa chạy | Đang chờ |

Hãy kiểm tra riêng các bất biến về cấu trúc, không gộp chúng với đánh giá ngôn ngữ. Kiểm thử tải lời nhắc thành công không phải là đánh giá chất lượng, và một câu mong đợi chính xác duy nhất không phải là bản dịch hợp lệ duy nhất. Nếu còn thiếu ngữ cảnh, lượt chạy mô hình hoặc đánh giá ngôn ngữ, hãy để đề xuất ở trạng thái chờ thay vì khẳng định vấn đề đã được khắc phục.