# GitHub Actions

Sử dụng GitHub Actions khi bạn muốn tự động dịch tài liệu đã thay đổi trong một kho lưu trữ và mở pull request chứa các bản dịch được tạo.

Bắt đầu với cấu hình `GITHUB_TOKEN` tiêu chuẩn, kể cả với kho lưu trữ của tổ chức nếu chính sách cho phép. Xem [Thiết lập GitHub App](#github-app-setup) nếu tổ chức của bạn yêu cầu danh tính App hoặc bạn cần tự động chạy các quy trình làm việc tiếp theo.

**Chỉnh sửa thủ công:** các quy trình làm việc này dịch lại toàn bộ tệp nguồn đã thay đổi và có thể ghi đè nội dung đã chỉnh sửa trong bản dịch. Hãy xem xét từng PR trước khi hợp nhất. Để bảo toàn các chỉnh sửa đã được chấp nhận ở cấp khối Markdown, cần tích hợp tùy chỉnh với [trình cung cấp trạng thái dịch của Python API](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## PR dịch README đầu tiên của bạn

Bắt đầu với một tệp `README.md` ở thư mục gốc và một ngôn ngữ đích. Quy trình làm việc này chỉ dịch Markdown, vì vậy không cần Azure AI Vision.

1. Sao chép [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([xem mẫu trên GitHub](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) vào `.github/workflows/translate-readme.yml` kho lưu trữ bạn muốn dịch, rồi commit vào nhánh mặc định của kho lưu trữ đó. Mẫu sử dụng Action gốc trong `Azure/co-op-translator@main`, nơi cài đặt CLI từ cùng một nguồn ref. Ghim vào một commit đã được xem xét để có thể chạy lại nhất quán.
2. Mở **Actions > Dịch README > Chạy quy trình làm việc**, chọn một ngôn ngữ và để **Chỉ xem trước** được chọn. Xem ước tính token trong bước xem trước. Bản xem trước không gọi nhà cung cấp mô hình, ghi bản dịch hay tạo PR.
3. Thêm các secret cho một [nhà cung cấp dịch văn bản](#prerequisites)và bật tùy chọn **Cho phép GitHub Actions tạo và phê duyệt pull request** trong **Cài đặt > Actions > Chung**. Mẫu yêu cầu `contents: write` và `pull-requests: write` cho tác vụ của nó; bạn không cần thay đổi quyền mặc định cho mọi quy trình làm việc. Nếu chính sách của tổ chức chặn các quyền này hoặc cài đặt này, hãy hỏi quản trị viên về một [GitHub App](#github-app-setup).
4. Chạy lại quy trình làm việc với **Chỉ xem trước** bỏ chọn. Quy trình sẽ xem trước, dịch, chạy `co-op-review --readme-only`và chỉ tạo hoặc cập nhật PR bản dịch sau khi dịch và xem xét thành công. Bản tóm tắt quy trình làm việc có liên kết đến PR.
5. Xem xét cách diễn đạt và các thay đổi tệp trong PR, rồi hợp nhất khi sẵn sàng. Quy trình làm việc không tự động hợp nhất.

PR chỉ chứa `translations/<language>/README.md` và tệp siêu dữ liệu ngôn ngữ của nó. README nguồn không thay đổi và các liên kết đến tài liệu khác vẫn trỏ đến tài liệu nguồn. Nội dung PR liệt kê các tệp đã thay đổi và kết quả xem xét cấu trúc. Nếu dịch hoặc xem xét thất bại, hãy kiểm tra bản tóm tắt quy trình làm việc và nhật ký của bước bị lỗi; PR sẽ không được tạo. Nếu không có thay đổi, không cần tạo PR mới.

**Lưu ý về tổ chức và CI:** GitHub App là tùy chọn, không phải yêu cầu khi sở hữu kho lưu trữ của tổ chức. Với `GITHUB_TOKEN`, các quy trình làm việc pull request dùng để mở, cập nhật hoặc mở lại PR yêu cầu người dùng có quyền ghi chọn **Phê duyệt để chạy quy trình làm việc**. Token này không kích hoạt các quy trình làm việc khi push. Để chạy CI tiếp theo mà không cần giám sát, xem [Thiết lập GitHub App](#github-app-setup) và [các quy tắc kích hoạt quy trình làm việc của GitHub](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## Điều kiện tiên quyết

Trước khi tạo quy trình làm việc, hãy cấu hình các secret của dịch vụ AI cần thiết cho lần chạy dịch.

Dịch văn bản cần một nhà cung cấp mô hình ngôn ngữ:

- Azure OpenAI: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI: `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`, cùng các mục tùy chọn `OPENAI_ORG_ID` và `OPENAI_BASE_URL`
- Anthropic: `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`, cùng các mục tùy chọn `ANTHROPIC_BASE_URL`

Theo mặc định, dịch hình ảnh sử dụng GPT-6.1 Terra. [Xem các bước di chuyển](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) trước khi nâng cấp những quy trình làm việc không có `CO_OP_TRANSLATOR_VISION_PROVIDER`. Đặt nhà cung cấp trong bước dịch `env` để ghi đè lựa chọn đó.

- `azure_document_intelligence` sử dụng `AZURE_AI_SERVICE_API_KEY` và `AZURE_AI_SERVICE_ENDPOINT` các secret cùng với nhà cung cấp dịch văn bản của bạn.
- `azure_openai` (mặc định) sử dụng các secret Azure OpenAI ở trên. Đặt `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` cho một bản triển khai Terra tùy chỉnh, tách biệt với mô hình chat.
- `azure_computer_vision` đã lỗi thời. Image Analysis 4.0 sẽ ngừng hoạt động vào ngày 25 tháng 9 năm 2028.

Xem [Cấu hình](configuration.md) và [Thiết lập Azure AI](azure-ai-setup.md) để biết chi tiết cấu hình cục bộ.

## Thiết lập tiêu chuẩn

Sau khi thử quy trình làm việc README, hãy dùng thiết lập này để dịch các tệp Markdown trong kho lưu trữ sang nhiều ngôn ngữ. Quy trình sẽ chạy bước xem xét Markdown trước khi mở PR và không yêu cầu Azure AI Vision.

### Bước 1: Thêm secret cho kho lưu trữ

Trong kho lưu trữ đích, mở **Cài đặt** > **Secret và biến** > **Actions**, rồi thêm các secret của nhà cung cấp mà quy trình làm việc sẽ sử dụng.

![Chọn Actions secrets](../../../docs/assets/github-actions/select-setting-action.png)

### Bước 2: Bật quyền quy trình làm việc

Mở **Cài đặt** > **Actions** > **Chung**.

Trong mục **Quyền quy trình làm việc**:

1. Bật **Cho phép GitHub Actions tạo và phê duyệt pull request**.
2. Lưu cài đặt.

Tác vụ dưới đây yêu cầu rõ ràng `contents: write` và `pull-requests: write` . Giữ nguyên quyền quy trình làm việc mặc định của kho lưu trữ. Nếu chính sách của tổ chức chặn việc tạo PR, hãy hỏi quản trị viên về một [GitHub App](#github-app-setup).

### Bước 3: Thêm quy trình làm việc

Tạo `.github/workflows/co-op-translator.yml`:

```yaml
name: Co-op Translator

on:
  push:
    branches:
      - main

jobs:
  co-op-translator:
    runs-on: ubuntu-latest
    env:
      TARGET_LANGUAGES: "es fr de"

    permissions:
      contents: write
      pull-requests: write

    steps:
      - name: Checkout repository
        uses: actions/checkout@v4
        with:
          fetch-depth: 0

      - name: Set up Python
        uses: actions/setup-python@v7
        with:
          python-version: "3.11"

      - name: Install Co-op Translator
        run: |
          python -m pip install --upgrade pip
          pip install co-op-translator

      - name: Run Co-op Translator
        env:
          PYTHONIOENCODING: utf-8
          AZURE_OPENAI_API_KEY: ${{ secrets.AZURE_OPENAI_API_KEY }}
          AZURE_OPENAI_ENDPOINT: ${{ secrets.AZURE_OPENAI_ENDPOINT }}
          AZURE_OPENAI_MODEL_NAME: ${{ secrets.AZURE_OPENAI_MODEL_NAME }}
          AZURE_OPENAI_CHAT_DEPLOYMENT_NAME: ${{ secrets.AZURE_OPENAI_CHAT_DEPLOYMENT_NAME }}
          AZURE_OPENAI_API_VERSION: ${{ secrets.AZURE_OPENAI_API_VERSION }}
          OPENAI_API_KEY: ${{ secrets.OPENAI_API_KEY }}
          OPENAI_ORG_ID: ${{ secrets.OPENAI_ORG_ID }}
          OPENAI_CHAT_MODEL_ID: ${{ secrets.OPENAI_CHAT_MODEL_ID }}
          OPENAI_BASE_URL: ${{ secrets.OPENAI_BASE_URL }}
          ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
          ANTHROPIC_MODEL: ${{ secrets.ANTHROPIC_MODEL }}
          ANTHROPIC_BASE_URL: ${{ secrets.ANTHROPIC_BASE_URL }}
        run: |
          translate -l "$TARGET_LANGUAGES" -md -y

      - name: Review Markdown translations
        run: |
          python - <<'PY'
          import os
          from co_op_translator.api import run_review

          run_review(
              language_codes=os.environ["TARGET_LANGUAGES"].split(),
              markdown=True,
              notebook=False,
              output_format="github",
          )
          PY

      - name: Create Pull Request with translations
        uses: peter-evans/create-pull-request@v5
        with:
          token: ${{ secrets.GITHUB_TOKEN }}
          commit-message: "Update translations via Co-op Translator"
          title: "Update translations via Co-op Translator"
          body: |
            This PR updates translations for recent changes to the main branch.
            Markdown structure, freshness, and local links were reviewed.
            Review translation wording before merging.

            Generated by Co-op Translator.
          branch: update-translations
          base: main
          labels: translation, automated-pr
          delete-branch: true
          add-paths: |
            translations/
```

Thay đổi `TARGET_LANGUAGES` thành các ngôn ngữ mà dự án của bạn cần. Bước xem xét dùng Python API để chỉ kiểm tra Markdown, tương ứng với bước dịch. Lỗi dịch hoặc xem xét sẽ dừng tác vụ trước khi tạo PR. Quy trình làm việc không tự động hợp nhất PR. Với kho lưu trữ lớn, hãy thêm bộ lọc `paths:` trong `on.push` để quy trình làm việc chỉ chạy khi tài liệu thay đổi.

### Tùy chọn: sổ tay và hình ảnh

Với sổ tay, thêm `-nb` vào lệnh dịch và đặt `notebook=True` trong bước xem xét. Với văn bản trong hình ảnh, truyền [bộ chọn nhà cung cấp và các secret bắt buộc](#prerequisites) trong bước dịch `env`, thêm `-img` vào lệnh và thêm `translated_images/` vào bước PR `add-paths`. Hãy xem xét trực quan các hình ảnh đã dịch; bước xem xét xác định không chứng nhận văn bản trong hình ảnh hoặc độ chính xác ngôn ngữ.

## Thiết lập GitHub App

Sử dụng GitHub App đã được phê duyệt khi tổ chức của bạn yêu cầu danh tính App, hoặc khi PR được tạo cần kích hoạt CI tiếp theo mà không cần bước `GITHUB_TOKEN` . App không bỏ qua chính sách của tổ chức; quản trị viên vẫn kiểm soát việc cài đặt và quyền của App.

### Bước 1: Tạo hoặc cài đặt GitHub App

Khi có thể, hãy dùng App hiện có do tổ chức cung cấp, hoặc tạo một App với quyền đọc/và ghi đối với **Nội dung** và **Pull request**. Cài đặt App trên kho lưu trữ đích và xin mọi phê duyệt cần thiết của tổ chức.

Ghi lại:

- App ID
- nội dung khóa riêng tư

Lưu chúng dưới dạng secret của kho lưu trữ:

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### Bước 2: Tạo token App

Thêm bước này ngay trước bước pull request hiện có. Với mẫu README, hãy dùng cùng điều kiện thành công để không yêu cầu token App khi xem trước hoặc khi dịch thất bại:

```yaml
      - name: Authenticate GitHub App
        id: generate_token
        if: ${{ !inputs.preview && steps.translate.outcome == 'success' && steps.review.outcome == 'success' }}
        uses: actions/create-github-app-token@v2
        with:
          app-id: ${{ secrets.GH_APP_ID }}
          private-key: ${{ secrets.GH_APP_PRIVATE_KEY }}
          permission-contents: write
          permission-pull-requests: write
```

Sau đó chỉ thay đổi đầu vào `token` của bước pull request hiện có thành `${{ steps.generate_token.outputs.token }}`. Giữ nguyên điều kiện thành công, nhánh, nội dung PR và `add-paths` . Theo mặc định, token chỉ được giới hạn trong kho lưu trữ hiện tại. Khi điều chỉnh thiết lập tiêu chuẩn thay vì mẫu README, hãy bỏ phần `if` ở trên: quy trình làm việc đó sử dụng điều kiện thành công mặc định, nên việc tạo token và tạo PR chỉ chạy sau khi dịch và xem xét thành công.

Xem [Action create-github-app-token chính thức](https://github.com/actions/create-github-app-token/tree/v2) để biết về cài đặt và quyền của token.

## Giới hạn của runner

Runner do GitHub lưu trữ có thời lượng tác vụ tối đa. Kho lưu trữ lớn hoặc nhiều ngôn ngữ đích có thể vượt quá giới hạn đó.

Đối với khối lượng dịch lớn:

- Dịch ít ngôn ngữ hơn trong mỗi lần chạy.
- Dùng các cờ nội dung như `-md`, `-nb`, hoặc `-img`.
- Dùng runner tự lưu trữ khi kích thước kho lưu trữ hoặc độ trễ mô hình khiến runner lưu trữ không đáng tin cậy.

## Xem xét trong CI

Dùng `co-op-review` khi pull request cần xác thực các bản dịch được tạo mà không gọi nhà cung cấp LLM hoặc Vision.

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` là lệnh xem xét xác định ở giai đoạn beta. Các bước kiểm tra và lược đồ đầu ra có thể thay đổi, nhưng lệnh được thiết kế an toàn cho CI vì không ghi tệp hoặc gọi nhà cung cấp mô hình.