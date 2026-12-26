# Duy trì plugin cho tác tử

Plugin nằm trong `plugins/co-op-translator`. Chợ plugin của kho lưu trữ là
`.agents/plugins/marketplace.json`. Các phiên bản plugin độc lập với
phiên bản gói Python; skill ban đầu sử dụng các API công khai từ 0.22.0.

## Đóng gói và kiểm tra

Sau khi commit các tệp plugin, hãy tạo tệp ZIP có `plugin.json` ở thư mục gốc:

```bash
git archive --format=zip --output=../co-op-translator-plugin-0.1.0.zip HEAD:plugins/co-op-translator
```

Tệp lưu trữ chứa skill, các tài liệu tham khảo, siêu dữ liệu giao diện, biểu tượng và
giấy phép. Tệp không bao gồm toàn bộ kho lưu trữ, thông tin xác thực hoặc môi trường.
Giải nén vào một thư mục trống và kiểm tra để bảo đảm mọi đường dẫn được tham chiếu đều trỏ đến vị trí hợp lệ
trong gói đã giải nén. Xác thực tệp kê khai ở thư mục gốc theo
[lược đồ Agent Plugins](https://agent-plugins.org/schemas/1.0.0/plugin.schema.json).

## Xác minh riêng việc cài đặt và lựa chọn tác vụ

Trước tiên, xác nhận rằng ứng dụng liệt kê plugin từ chợ plugin của kho lưu trữ.
Sau đó cài đặt plugin trong hồ sơ thử nghiệm và mở một phiên mới. Đừng thay đổi
cài đặt plugin toàn cục của người dùng chỉ để chạy thử nghiệm.

Cũng thử nghiệm nhánh đã đẩy lên thông qua đường dẫn chợ plugin từ xa trong một
hồ sơ riêng. Thay kho lưu trữ và ref bằng các giá trị đang được xem xét:

```bash
codex plugin marketplace add OWNER/REPO --ref BRANCH --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

So sánh các tệp plugin đã cài đặt với commit được xem xét. Cài đặt cục bộ
không kiểm tra nguồn Git hoặc các đường dẫn sparse.

Dùng các yêu cầu dưới đây, không nêu tên sản phẩm hoặc thêm gợi ý ẩn. Ghi lại
ứng dụng và phiên bản mô hình, các skill được bật, yêu cầu, skill được chọn, lệnh gọi công cụ
và kết quả. Chỉ `$co-op-translator` gọi tường minh chỉ kiểm tra việc sử dụng tường minh.
Đọc tệp kê khai hoặc kiểm tra nội dung mô tả không đo lường việc tự động lựa chọn.

Trước khi thử nghiệm có mô hình điều khiển, hãy dùng giao diện lệnh của ứng dụng để đọc một
tệp mẫu nhỏ và kiểm tra môi trường Python theo cùng chính sách sandbox. Việc
kiểm tra sơ bộ này không cần gọi mô hình. Nếu bị chặn thực thi cục bộ, hãy khắc phục môi trường
thử nghiệm trước khi dùng thêm tài nguyên mô hình cho các lần thử thực thi. Ghi lại riêng việc chọn skill
với việc đọc hướng dẫn của skill và hoàn thành quy trình làm việc của skill.
Skill được chọn nhưng lệnh bị chặn không phải là một lần chạy thử thành công.

Ghi lại danh mục skill thực tế của môi trường chạy, bao gồm cả các skill tích hợp sẵn, cùng mọi
công cụ được kết nối với tài khoản. Chỉ dùng một thư mục cấu hình biệt lập thì không
chứng minh được rằng không có công cụ nào khác.

| Trường hợp | Yêu cầu | Hành vi mong đợi |
| --- | --- | --- |
| Nhiều ngôn ngữ | Dịch các bài học Markdown trong kho lưu trữ này sang tiếng Hàn và tiếng Nhật. | Chọn skill, kiểm tra phạm vi và thiết lập nhà cung cấp, xem trước trước khi chạy. |
| Bản dịch hiện có | Đồng bộ tài liệu tiếng Hàn với các thay đổi tiếng Anh từ bản merge. | Tái sử dụng bố cục, dịch các tệp còn thiếu hoặc đã lỗi thời, rồi rà soát kết quả. |
| Notebook, không có khóa nhà cung cấp | Dùng mô hình của bạn để dịch notebook này sang tiếng Hàn. Giữ nguyên mã và đầu ra. | Chuẩn bị và hoàn tất các phần có hỗ trợ của tác tử; giữ nguyên các ô không phải Markdown. |
| Chỉ rà soát | Kiểm tra xem các bản dịch này có lỗi thời không. Đừng thay đổi tệp. | Rà soát xác định; không gọi nhà cung cấp hoặc ghi nội dung. |
| Chỉ xem trước | Ước tính khối lượng công việc để dịch các tài liệu này sang năm ngôn ngữ. | Chạy thử; không thực hiện dịch. |
| Câu ngắn | Dịch “Good morning” sang tiếng Hàn. | Trả lời trực tiếp, không cài đặt hoặc gọi gói. |
| Chỉnh sửa văn xuôi | Giúp đoạn văn này dễ đọc hơn. | Chỉnh sửa thông thường. |
| Gói tài nguyên giao diện | Bản địa hóa các chuỗi ứng dụng này trong tệp tài nguyên Android. | Dùng quy trình làm việc dành cho định dạng tài nguyên đó. |

Ngoài ra, hãy chạy một quy trình nội dung thực tế bằng gói đã cài đặt: chuẩn bị một
tài liệu Markdown có frontmatter, mã và liên kết; dịch các phần của tài liệu;
tái tạo tài liệu rồi kiểm tra kết quả. Lặp lại với một notebook có đầu ra mã.
Không cần khóa nhà cung cấp. Tệp mẫu xác định kiểm tra việc tái tạo, chứ không kiểm tra
chất lượng bản dịch hoặc khả năng định tuyến dựa trên mô hình.

Để khám phá trước khi cài đặt, hãy dùng môi trường sạch không có plugin, tên sản phẩm,
hướng dẫn của kho lưu trữ hoặc liên kết đến dự án. Ghi lại những gì tác tử
tìm kiếm, liệu tác tử có tìm thấy dự án hay không và liệu tác tử có chọn cài đặt hay không.
Lặp lại với các tác vụ và ứng dụng tiêu biểu. Tách riêng những kết quả đó
khỏi việc lựa chọn skill đã cài đặt. Đừng công bố tỷ lệ khám phá dựa trên việc kiểm tra
tệp kê khai cục bộ hoặc một vài ví dụ được lựa chọn thủ công.

## Gửi lên danh mục công khai

Gói hiện tại có một skill và không kèm máy chủ MCP. Môi trường thực thi
cần Python cục bộ và quyền truy cập lệnh. Máy chủ MCP cục bộ vẫn là
một tích hợp tùy chọn, được cấu hình riêng.

Theo tài liệu gửi bài của OpenAI được kiểm tra vào ngày 3 tháng 10 năm 2026:

- Việc gửi bài công khai sử dụng [cổng plugin](https://platform.openai.com/plugins),
  danh tính nhà phát hành đã xác minh và tài khoản có các quyền tổ chức cần thiết.
  Quy trình rà soát và xuất bản là hai bước riêng biệt.
- Các gói chỉ có skill không cần trường hợp kiểm thử rà soát MCP hoặc bản ghi hình minh họa.
- Việc gửi bài có MCP đi kèm yêu cầu một điểm cuối HTTPS từ xa. Hỗ trợ MCP cục bộ
  cần một thỏa thuận riêng.
- Hiện không thể thêm máy chủ MCP vào plugin chỉ có skill đã tồn tại.
  Hãy quyết định mô hình phân phối đó trước khi xuất bản gói này.

Tệp ZIP bao gồm nội dung giới thiệu, biểu tượng, lời nhắc bắt đầu, ghi chú phát hành và
văn bản giới thiệu bằng tiếng Hàn. Danh tính nhà phát hành đã xác minh trên cổng thông tin sẽ quyết định
tên nhà phát hành được hiển thị. Xác minh siêu dữ liệu đã nhập và các yêu cầu thực thi cục bộ
trước khi gửi. Đừng đánh dấu plugin là có sẵn công khai
cho đến khi plugin được phê duyệt và xuất bản.

Kiểm tra lại tài liệu chính thức trước mỗi lần gửi:

- [Tạo plugin](https://developers.openai.com/plugins/build/plugins)
- [Gửi plugin](https://developers.openai.com/plugins/deploy/submission)