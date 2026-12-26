# Sử dụng Co-op Translator với tác tử AI

Dịch tài liệu trong kho lưu trữ, rồi giữ cho chúng luôn cập nhật khi mã nguồn thay đổi.
Kỹ năng Co-op Translator cung cấp cho tác tử các bước để kiểm tra phạm vi, xem trước
công việc, dịch và kiểm tra kết quả.

## Khi nào nên sử dụng

| Yêu cầu | Sử dụng Co-op Translator? |
| --- | --- |
| Dịch các bài học Markdown được liên kết sang nhiều ngôn ngữ | Có: giữ nguyên bố cục kho lưu trữ và rà soát kết quả. |
| Cập nhật các bản dịch hiện có sau khi hợp nhất | Có: phát hiện các tệp còn thiếu hoặc đã cũ và bỏ qua những bản dịch không thay đổi. |
| Dịch sổ tay mà vẫn giữ nguyên các ô mã và đầu ra | Có: sử dụng API nội dung có hỗ trợ của tác tử hoặc nhà cung cấp đã cấu hình. |
| Kiểm tra độ mới của bản dịch mà không gọi mô hình | Có: chạy quy trình rà soát xác định. |
| Dịch một câu ngắn trong cuộc trò chuyện | Thông thường không cần công cụ. |
| Bản địa hóa chuỗi giao diện người dùng của ứng dụng trong các gói tài nguyên | Hãy sử dụng quy trình dành cho định dạng tài nguyên đó. |

Không có ngưỡng cố định về kích thước tài liệu. Những dấu hiệu hữu ích là có nhiều
tệp hoặc ngôn ngữ, có liên kết và mã cần được giữ nguyên khi dịch, cũng như có các bản
cập nhật lặp lại. Một kho lưu trữ nhỏ vẫn có thể hưởng lợi từ việc đồng bộ hóa.

## Cài đặt kỹ năng

Gói này nằm trong
[`plugins/co-op-translator`](https://github.com/Azure/co-op-translator/tree/main/plugins/co-op-translator).
Gói này chứa một tệp kê khai plugin có thể dùng ở nhiều nơi và một kỹ năng. Gói cần một tác tử có quyền
truy cập tệp cục bộ và chạy lệnh. Gói không bao gồm Python, thông tin xác thực mô hình hoặc
máy chủ MCP.

### Plugin Codex

Từ một bản checkout có chứa plugin, hãy đăng ký marketplace và cài đặt:

```bash
codex plugin marketplace add .
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Sau khi gói có trên nhánh mặc định của upstream, bạn có thể cài đặt từ xa
bằng lệnh:

```bash
codex plugin marketplace add Azure/co-op-translator --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
```

Các đường dẫn sparse giới hạn bản checkout chỉ gồm các tệp marketplace và plugin. Thêm
`--ref <branch-or-tag>` khi kiểm thử một gói trước khi gói đó có trên nhánh mặc định
của nhánh.

Mở một phiên tác tử mới sau khi cài đặt. Trong ứng dụng máy tính để bàn được hỗ trợ,
marketplace của kho lưu trữ cũng hiển thị plugin trong trình duyệt plugin.
Nếu các thay đổi không xuất hiện, hãy tải lại ứng dụng như mô tả trong tài liệu plugin của ứng dụng.

### Các ứng dụng khác hỗ trợ Agent Skills

Sao chép toàn bộ `plugins/co-op-translator/skills/co-op-translator` thư mục
vào vị trí lưu kỹ năng được ứng dụng của bạn hỗ trợ. Giữ `references/` cùng với
`SKILL.md`. Làm theo hướng dẫn cài đặt của ứng dụng; đặt một kỹ năng
ở đâu đó trong kho lưu trữ không đảm bảo ứng dụng sẽ tải kỹ năng đó.

Đối với các ứng dụng sử dụng MCP, [máy chủ MCP hiện có](mcp.md) cung cấp cùng các
API dịch. Hãy cấu hình riêng nếu bạn muốn gọi công cụ thay vì sử dụng
các lệnh Python cục bộ.

## Yêu cầu tác tử dịch

Để sử dụng lần đầu rõ ràng với plugin Codex:

```text
Use $co-op-translator:co-op-translator to translate this repository's Markdown
docs into Korean and Japanese. Preview the work, run the translation, and check
the results.
```

Codex dùng tên đủ điều kiện cho các kỹ năng plugin là `plugin-name:skill-name`. Nếu bạn đã sao chép
riêng kỹ năng đó, tên của nó là `co-op-translator`. Hãy dùng tên hiển thị trong
bộ chọn kỹ năng của ứng dụng.

Sau đó, hãy thử yêu cầu mà không nêu tên sản phẩm:

```text
The English docs changed after the merge. Sync the existing Korean and Japanese
translations and show any remaining issues.
```

Kỹ năng cho phép gọi ngầm. Việc kỹ năng có được chọn hay không phụ thuộc vào
ứng dụng chủ, yêu cầu và các kỹ năng khác hiện có. Cài đặt giúp kỹ năng
sẵn sàng sử dụng; nhưng không đảm bảo kỹ năng sẽ được chọn cho mọi yêu cầu dịch.

## Chọn bên thực hiện các lệnh gọi mô hình

| Chế độ | Điều gì sẽ xảy ra | Thông tin xác thực |
| --- | --- | --- |
| Xử lý hàng loạt trong kho lưu trữ | Co-op Translator tìm các tệp, gọi nhà cung cấp, ghi bản dịch và siêu dữ liệu về trạng thái cập nhật. | [Azure OpenAI, OpenAI hoặc Anthropic](configuration.md) |
| Nội dung có hỗ trợ của tác tử | Tác tử chủ dịch các phần Markdown hoặc sổ tay đã chuẩn bị; Co-op Translator tái tạo nội dung. | Không cần khóa LLM riêng cho Co-op Translator |
| Rà soát hoặc chạy thử | Co-op Translator kiểm tra các tệp cục bộ hoặc ước tính khối lượng công việc. | Không cần thông tin xác thực của nhà cung cấp |

Gói đăng ký tác tử không cung cấp thông tin xác thực của nhà cung cấp cho các tác vụ xử lý hàng loạt trong
kho lưu trữ. Nội dung có hỗ trợ của tác tử không tạo siêu dữ liệu đồng bộ hóa kho lưu trữ.
Bản dịch có hỗ trợ của tác tử vẫn tiêu tốn hạn mức sử dụng mô hình của tác tử chủ.
Các tác vụ hàng loạt trong kho lưu trữ sử dụng hạn mức và được tính phí theo nhà cung cấp đã cấu hình. Việc rà soát và
chạy thử không gọi mô hình dịch, dù yêu cầu tác tử thực hiện các thao tác đó
vẫn tiêu tốn hạn mức của tác tử.
Việc dịch văn bản trong ảnh sử dụng [nhà cung cấp hình ảnh đã cấu hình](configuration.md#azure-ai-vision). Xem [API](api.md) và [các ví dụ MCP](mcp.md) để biết các hợp đồng chính xác.

Đồng bộ hóa thông thường sẽ dịch lại các tệp đã cũ và có thể ghi đè
cách diễn đạt đã được con người chấp thuận. Hãy xem xét các khác biệt. Các tích hợp có thể giữ nguyên những chỉnh sửa đã chấp thuận
có thể sử dụng tùy chọn [nhà cung cấp trạng thái bản dịch](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Hiển thị quy trình làm việc trong kho lưu trữ sử dụng

Nếu kho lưu trữ của bạn đã sử dụng Co-op Translator, hãy thêm một chỉ dẫn ngắn vào
hướng dẫn dành cho tác tử mà ứng dụng của bạn thực sự đọc. Ví dụ:

```text
For repository documentation translation or synchronization, use the
co-op-translator skill when available. Keep our existing source root, language
selection, and output layout. Preview the work, run the authorized translation,
then review freshness and run our documentation checks.
```

Đây là gợi ý định tuyến dành cho kho lưu trữ đó. Nó không cài đặt gói hoặc
đăng ký kỹ năng trên toàn cục.

## Khám phá trước khi cài đặt

Đây là các bước riêng biệt:

1. **Tìm dự án.** Tài liệu có thể tìm kiếm, siêu dữ liệu gói, liên kết từ
   các kho lưu trữ sử dụng và danh sách thư mục đã xuất bản giúp tác tử có cách
   tìm thấy Co-op Translator.
2. **Cài đặt hoặc bật tích hợp.** Người dùng hoặc tác tử tải kỹ năng thông qua
   một phương thức cài đặt được hỗ trợ.
3. **Chọn kỹ năng cho một tác vụ.** Ứng dụng chủ xem mô tả và có thể chọn kỹ năng đó cho
   một yêu cầu phù hợp.

Chỉ thay đổi README không thể giúp mọi tác tử tự khám phá và cài đặt một công cụ. Marketplace của
kho lưu trữ là một kênh phân phối, không phải danh sách thư mục công khai.
Việc đưa vào danh sách thư mục công khai cần có quy trình gửi và rà soát riêng. Xem
[bảo trì plugin](agent-plugin-maintenance.md) để biết thông tin về đóng gói và xác thực.