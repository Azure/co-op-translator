# Đóng góp cho Co-op Translator

## Đóng góp đầu tiên của bạn: không cần viết mã

Bạn biết một ngôn ngữ và nhận thấy vấn đề trong bản dịch? Bạn có thể giúp mà không cần cài đặt Python, cấu hình API hay viết prompt.

Mở [báo cáo phản hồi về bản dịch](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml) và chia sẻ:

1. Bạn đang xem xét ngôn ngữ nào?
2. Bạn tìm thấy vấn đề ở đâu? Hãy gửi kèm liên kết tài liệu và mục liên quan.
3. Văn bản gốc và bản dịch hiện tại ghi như thế nào?
4. Bạn sẽ sửa điều gì và tại sao? Nếu không chắc, hãy mô tả điều gì khiến bạn bối rối.

Bạn cũng có thể xem xét đề xuất của người khác: giải thích xem đề xuất đó có giữ nguyên ý nghĩa hay không, cung cấp ngữ cảnh và nêu các khác biệt về vùng miền hoặc thuật ngữ. Chỉ cần một ví dụ nhỏ để bắt đầu. Hãy dùng các trích đoạn công khai và không đưa thông tin xác thực hoặc tài liệu riêng tư vào.

Đối với chỉnh sửa câu chữ dành riêng cho một khóa học, hãy sử dụng quy trình đóng góp của khóa học đó. Với các vấn đề lặp lại về hành vi dịch, cấu trúc bị lỗi hoặc quy tắc ngôn ngữ có thể tái sử dụng, hãy báo cáo tại đây và liên kết mọi vấn đề liên quan của khóa học thay vì sao chép toàn bộ nội dung thảo luận. Nếu không chắc, hãy nói rõ; người bảo trì có thể giúp xác định phạm vi.

Xem [Đóng góp cải tiến ngôn ngữ](docs/language-contributions.md) để xem báo cáo của cộng đồng Nhật Bản và ví dụ về quy tắc ngôn ngữ hiện có. Báo cáo và xem xét ví dụ đều là những đóng góp có giá trị, ngay cả khi bạn không gửi thay đổi mã. Người bảo trì nên ghi nhận người báo cáo và người đánh giá khi mô tả các bản sửa lỗi tương ứng.

## Thỏa thuận pull request

Dự án này hoan nghênh các đóng góp và đề xuất. Hầu hết các đóng góp đều yêu cầu bạn đồng ý với
Thỏa thuận cấp phép cho người đóng góp (CLA) trong đó tuyên bố rằng bạn có quyền và thực sự cấp cho chúng tôi
quyền sử dụng đóng góp của bạn. Để biết chi tiết, hãy truy cập https://cla.opensource.microsoft.com.

Khi bạn gửi pull request, bot CLA sẽ tự động xác định xem bạn có cần cung cấp
CLA hay không và tự động thêm thông tin phù hợp vào PR (ví dụ: kiểm tra trạng thái, bình luận). Chỉ cần làm theo hướng dẫn
do bot cung cấp. Bạn chỉ cần thực hiện việc này một lần cho tất cả các kho lưu trữ sử dụng CLA của chúng tôi.

## Thiết lập môi trường phát triển

Để thiết lập môi trường phát triển cho dự án này, chúng tôi khuyên bạn nên dùng Poetry để quản lý các phần phụ thuộc. Chúng tôi sử dụng `pyproject.toml` để quản lý các phần phụ thuộc của dự án, vì vậy bạn nên dùng Poetry để cài đặt chúng.

### Tạo môi trường ảo

#### Dùng pip

```bash
python -m venv .venv
```

#### Dùng Poetry

Poetry tạo và quản lý môi trường ảo của dự án khi cài đặt các phần phụ thuộc:

```bash
poetry install
```

### Kích hoạt môi trường ảo

#### Dùng cho cả pip và Poetry

- Windows:

    ```bash
    .venv\Scripts\activate.bat
    ```

- Mac/Linux:

    ```bash
    source .venv/bin/activate
    ```

#### Dùng Poetry

```bash
poetry shell
```

### Cài đặt gói và các gói cần thiết

#### Dùng Poetry (từ pyproject.toml)

```bash
poetry install
```

### Kiểm thử thủ công

Trước khi gửi PR, điều quan trọng là phải kiểm thử chức năng dịch bằng tài liệu thực tế:

1. Tạo thư mục kiểm thử trong thư mục gốc:
    ```bash
    mkdir test_docs
    ```

2. Sao chép một số tài liệu Markdown và hình ảnh bạn muốn dịch vào thư mục kiểm thử. Ví dụ:
    ```bash
    cp /path/to/your/docs/*.md test_docs/
    cp /path/to/your/images/*.png test_docs/
    ```

3. Cài đặt gói cục bộ:
    ```bash
    pip install -e .
    ```

4. Chạy Co-op Translator trên các tài liệu kiểm thử của bạn:
    ```bash
    python -m co_op_translator --language-codes ko --root-dir test_docs
    ```

5. Kiểm tra các tệp đã dịch trong `test_docs/translations` và `test_docs/translated_images` để xác minh:
   - Chất lượng bản dịch
   - Các chú thích siêu dữ liệu có chính xác không
   - Cấu trúc Markdown gốc có được giữ nguyên không
   - Liên kết và hình ảnh có hoạt động bình thường không

Việc kiểm thử thủ công này giúp đảm bảo các thay đổi của bạn hoạt động tốt trong những tình huống thực tế.

### Biến môi trường

1. Tạo một tệp `.env` trong thư mục gốc bằng cách sao chép tệp được cung cấp `.env.template` đó.
1. Điền các biến môi trường theo hướng dẫn.

> [!TIP]
>
> ### Các tùy chọn môi trường phát triển bổ sung
>
> Ngoài việc chạy dự án cục bộ, bạn cũng có thể dùng GitHub Codespaces hoặc VS Code Dev Containers để thiết lập một môi trường phát triển thay thế.
>
> #### GitHub Codespaces
>
> Bạn có thể chạy các ví dụ này trên môi trường ảo bằng GitHub Codespaces mà không cần cấu hình hay thiết lập gì thêm.
>
> Nút này sẽ mở một phiên bản VS Code trên web trong trình duyệt của bạn:
>
> 1. Mở mẫu (quá trình này có thể mất vài phút):
>
>     [![Mở trong GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/azure/co-op-translator)
>
> #### Chạy cục bộ bằng VS Code Dev Containers
>
> ⚠️ Tùy chọn này chỉ hoạt động nếu Docker Desktop được cấp ít nhất 16 GB RAM. Nếu bạn có ít hơn 16 GB RAM, bạn có thể thử [tùy chọn GitHub Codespaces](#github-codespaces) hoặc [thiết lập cục bộ](#development-environment-setup).
>
> Một tùy chọn tương tự là VS Code Dev Containers, cho phép mở dự án trong VS Code cục bộ bằng [phần mở rộng Dev Containers](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers):
>
> 1. Khởi động Docker Desktop (cài đặt nếu bạn chưa cài)
> 2. Mở dự án:
>
>    [![Mở trong Dev Containers](https://img.shields.io/static/v1?style=for-the-badge&label=Dev%20Containers&message=Open&color=blue&logo=visualstudiocode)](https://vscode.dev/redirect?url=vscode://ms-vscode-remote.remote-containers/cloneInVolume?url=https://github.com/azure/co-op-translator)


### Quy cách mã

Chúng tôi sử dụng [Black](https://github.com/psf/black) làm công cụ định dạng mã Python để duy trì quy cách mã nhất quán trong toàn dự án. Black là một công cụ định dạng mã nghiêm ngặt, tự động định dạng lại mã Python theo quy cách mã Black.

Đối với các mô-đun tái xuất gói, chẳng hạn như `__init__.py`, hãy ưu tiên các câu lệnh nhập tường minh và danh sách `__all__` tường minh thay vì nhập ký tự đại diện.

#### Cấu hình

Cấu hình Black được chỉ định trong tệp `pyproject.toml`:

```toml
[tool.black]
line-length = 88
target-version = ['py311']
include = '\.pyi?$'
```

#### Cài đặt Black

Bạn có thể cài đặt Black bằng Poetry (được khuyến nghị) hoặc pip:

##### Dùng Poetry

Black được cài đặt tự động khi bạn thiết lập môi trường phát triển:
```bash
poetry install
```

##### Dùng pip

Nếu dùng pip, bạn có thể cài đặt Black trực tiếp:
```bash
pip install black
```

#### Sử dụng Black

##### Với Poetry

1. Định dạng tất cả các tệp Python trong dự án:
    ```bash
    poetry run black .
    ```

2. Định dạng một tệp hoặc thư mục cụ thể:
    ```bash
    poetry run black path/to/file_or_directory
    ```

##### Với pip

1. Định dạng tất cả các tệp Python trong dự án:
    ```bash
    black .
    ```

2. Định dạng một tệp hoặc thư mục cụ thể:
    ```bash
    black path/to/file_or_directory
    ```

> [!TIP]
> Chúng tôi khuyên bạn nên thiết lập trình soạn thảo để tự động định dạng mã bằng Black khi lưu. Hầu hết các trình soạn thảo hiện đại đều hỗ trợ tính năng này thông qua phần mở rộng hoặc plugin.

## Chạy Co-op Translator

Để chạy Co-op Translator bằng Poetry trong môi trường của bạn, hãy làm theo các bước sau:

1. Đi đến thư mục bạn muốn thực hiện các bài kiểm tra dịch hoặc tạo một thư mục tạm để kiểm thử.

2. Chạy lệnh sau. Thay `-l ko` bằng mã ngôn ngữ bạn muốn dịch sang. Cờ `-d` cho biết chế độ gỡ lỗi.

    ```bash
    poetry run co-op-translator translate -l ko -d
    ```

> [!NOTE]
> Đảm bảo môi trường Poetry của bạn đã được kích hoạt (poetry shell) trước khi chạy lệnh.

## Đóng góp ngôn ngữ mới

Chúng tôi hoan nghênh các đóng góp bổ sung hỗ trợ cho ngôn ngữ mới. Trước khi mở PR, vui lòng hoàn thành các bước dưới đây để quá trình đánh giá diễn ra suôn sẻ.

1. Thêm ngôn ngữ vào ánh xạ phông chữ
   - Chỉnh sửa `src/co_op_translator/fonts/font_language_mappings.yml`
   - Thêm một mục gồm:
     - `code`: mã ngôn ngữ tương tự ISO (ví dụ: `vi`)
     - `name`: tên hiển thị dễ hiểu
     - `font`: một phông chữ được đóng gói trong `src/co_op_translator/fonts/` có hỗ trợ hệ chữ đó
     - `rtl`: `true` nếu viết từ phải sang trái, nếu không thì `false`

2. Bao gồm các tệp phông chữ cần thiết (nếu cần)
   - Nếu cần phông chữ mới, hãy xác minh giấy phép tương thích với việc phân phối mã nguồn mở
   - Thêm tệp phông chữ vào `src/co_op_translator/fonts/`

3. Xác minh cục bộ
   - Chạy bản dịch cho một mẫu nhỏ (Markdown, hình ảnh và sổ tay nếu phù hợp)
   - Xác minh đầu ra hiển thị chính xác, bao gồm phông chữ và bố cục RTL nếu có

4. Cập nhật tài liệu
   - Đảm bảo ngôn ngữ xuất hiện trong `docs/supported-languages.md`
   - Không cần thay đổi `docs/readme-languages-template.md` ; tệp này được tạo từ danh sách ngôn ngữ được hỗ trợ

5. Mở PR
   - Mô tả ngôn ngữ được thêm và mọi vấn đề về phông chữ/liên quan đến giấy phép
   - Nếu có thể, hãy đính kèm ảnh chụp màn hình đầu ra đã hiển thị

Ví dụ về mục YAML:

```yaml
new_lang(code):
  name: "New Language"
  font: "NotoSans-Medium.ttf"
  rtl: false
```

### Kiểm thử ngôn ngữ mới

Bạn có thể kiểm thử ngôn ngữ mới bằng cách chạy lệnh sau:

```bash
# Create and activate a virtual environment
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
# Install the development package
pip install -e .
# Run the translation
translate -l "new_lang"
```

## Người bảo trì

### Thông điệp commit và chiến lược hợp nhất

Để đảm bảo lịch sử commit của dự án nhất quán và rõ ràng, chúng tôi tuân theo một định dạng thông điệp commit cụ thể **cho thông điệp commit cuối cùng** khi sử dụng chiến lược **Squash and Merge** .

Khi một pull request (PR) được hợp nhất, các commit riêng lẻ sẽ được gộp thành một commit duy nhất. Thông điệp commit cuối cùng cần tuân theo định dạng dưới đây để lịch sử luôn gọn gàng và nhất quán.

#### Định dạng thông điệp commit (cho squash and merge)

Chúng tôi sử dụng định dạng sau cho thông điệp commit:

```bash
<type>: <description> (#<PR number>)
```

- **loại**: Chỉ định danh mục của commit. Chúng tôi sử dụng các loại sau:
  - `Docs`: Dùng cho các cập nhật tài liệu.
  - `Build`: Dùng cho các thay đổi liên quan đến hệ thống build hoặc phần phụ thuộc, bao gồm cập nhật tệp cấu hình, quy trình CI hoặc Dockerfile.
  - `Core`: Dùng cho các sửa đổi đối với chức năng hoặc tính năng cốt lõi của dự án, đặc biệt là những thay đổi liên quan đến các tệp trong thư mục `src/co_op_translator/core` .

- **mô tả**: Tóm tắt ngắn gọn về thay đổi.
- **số PR**: Số của pull request liên quan đến commit.

**Ví dụ**:

- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

> [!NOTE]
> Hiện tại, các tiền tố **`Docs`**, **`Core`**, và **`Build`** được tự động thêm vào tiêu đề PR dựa trên nhãn áp dụng cho mã nguồn đã sửa đổi. Miễn là nhãn chính xác được áp dụng, thông thường bạn không cần cập nhật tiêu đề PR theo cách thủ công. Bạn chỉ cần xác minh mọi thứ đều chính xác và tiền tố được tạo phù hợp.

#### Chiến lược hợp nhất

Chúng tôi sử dụng chiến lược **Squash and Merge** làm chiến lược mặc định cho pull request. Chiến lược này đảm bảo thông điệp commit tuân theo định dạng của chúng tôi, ngay cả khi các commit riêng lẻ không tuân theo.

**Lý do**:

- Lịch sử dự án gọn gàng, tuyến tính.
- Thông điệp commit nhất quán.
- Giảm nhiễu do các commit nhỏ (ví dụ: "sửa lỗi chính tả").

Khi hợp nhất, hãy đảm bảo thông điệp commit cuối cùng tuân theo định dạng thông điệp commit được mô tả ở trên.

**Ví dụ về Squash and Merge**
Nếu một PR có các commit sau:

- `fix typo`
- `update README`
- `adjust formatting`

Chúng nên được gộp thành:
`Docs: Improve documentation clarity and formatting (#65)`

### Quy trình phát hành

Phần này mô tả cách đơn giản nhất để người bảo trì phát hành phiên bản mới của Co-op Translator.

#### 1. Tăng số phiên bản trong `pyproject.toml`

1. Quyết định số phiên bản tiếp theo (chúng tôi tuân theo quy tắc đánh số phiên bản ngữ nghĩa: `MAJOR.MINOR.PATCH`).
2. Chỉnh sửa `pyproject.toml` và cập nhật trường `version` trong mục `[tool.poetry]`.
3. Mở một pull request riêng chỉ thay đổi phiên bản (và mọi tệp khóa được tự động cập nhật/nếu có).
4. Sau khi được đánh giá, hãy dùng **Squash and Merge** và đảm bảo thông điệp commit cuối cùng tuân theo định dạng được mô tả ở trên.

#### 2. Tạo bản phát hành GitHub

Trước lần phát hành đáng tin cậy đầu tiên từ kho lưu trữ này, hãy cấu hình PyPI Trusted Publishing cho dự án để quy trình GitHub Actions có thể dùng danh tính OIDC của GitHub để tải gói lên PyPI. Cách này thay thế các API token giới hạn theo kho lưu trữ trong quy trình phát hành.

1. Truy cập trang kho lưu trữ GitHub và mở **Releases** → **Tạo bản phát hành mới**.
2. Tạo thẻ mới (ví dụ: `v0.13.0`) từ nhánh `main` .
3. Đặt tiêu đề bản phát hành trùng với phiên bản (ví dụ: `v0.13.0`).
4. Nhấp vào **Generate release notes** để tự động điền nhật ký thay đổi.
5. Bạn có thể chỉnh sửa nội dung (ví dụ: để nêu bật các ngôn ngữ mới được hỗ trợ hoặc những thay đổi quan trọng).
6. Phát hành.
7. Xác nhận quy trình phát hành lên PyPI chạy thành công và gói mới xuất hiện trên trang dự án.