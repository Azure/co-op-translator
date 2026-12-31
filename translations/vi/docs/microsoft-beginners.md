# Kho lưu trữ Microsoft dành cho người mới bắt đầu

Trang này dành cho người duy trì các kho lưu trữ Microsoft "For Beginners" sử dụng phần README dùng chung "Other Courses".

Hầu hết người dùng Co-op Translator không cần đến trang này.

## Tự động đồng bộ phần Other Courses

Thêm các dấu đánh dấu này xung quanh phần "Other Courses" trong README của bạn:

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

Mỗi lần Co-op Translator chạy qua CLI hoặc GitHub Actions, nội dung nằm giữa các dấu đánh dấu sẽ được thay bằng mẫu được đóng gói.

## Cập nhật mẫu dùng chung

Mã nguồn của mẫu nằm tại:

```text
src/co_op_translator/templates/other_courses.md
```

Để cập nhật nội dung dùng chung:

1. Chỉnh sửa mẫu.
2. Mở một pull request gửi đến Co-op Translator.
3. Sau khi thay đổi được phát hành, hãy chạy Co-op Translator trong kho lưu trữ đích.

## Lưu ý về Sparse Checkout

Các kho lưu trữ khóa học lớn có thể tốn nhiều tài nguyên để sao chép khi bao gồm nhiều đầu ra đã dịch. Bạn có thể đưa lưu ý này vào các phần ngôn ngữ được tạo:

```markdown
> **Prefer to Clone Locally?**
>
> This repository includes many language translations, which can significantly increase download size. To clone without translations, use sparse checkout:
>
> ```bash
> git clone --filter=blob:none --sparse https://github.com/org/repo.git
> cd repo
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
```