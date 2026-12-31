# Co-op Translator

Luôn cập nhật tài liệu GitHub đa ngôn ngữ khi nội dung nguồn thay đổi.

Co-op Translator phát hiện nội dung nguồn đã thay đổi, cập nhật các bản dịch lỗi thời và giữ nguyên liên kết cùng cấu trúc của Markdown, sổ tay Jupyter và hình ảnh.

**Sử dụng tác tử AI?** Cài đặt [kỹ năng Co-op Translator](./docs/agents.md) để dịch tài liệu trong kho lưu trữ, đồng bộ các tệp đã thay đổi và xem lại kết quả. Hãy sử dụng công cụ này khi cần quy trình có thể lặp lại cho nhiều ngôn ngữ, tài liệu được liên kết hoặc các bản cập nhật định kỳ.

Dịch Markdown và sổ tay bằng **Azure OpenAI, OpenAI hoặc Anthropic**. Theo mặc định, tính năng dịch hình ảnh sử dụng **GPT-6.1 Terra trên Azure OpenAI**. Công cụ đọc và dịch văn bản trong một yêu cầu, sau đó trình kết xuất hiện có sẽ đặt văn bản lên hình ảnh gốc. [Cấu hình Terra hoặc chọn Document Intelligence Read](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Khi đã cấu hình thông tin xác thực của Document Intelligence, phản hồi hình ảnh không hợp lệ từ Azure OpenAI sẽ được thử lại cho hình ảnh và ngôn ngữ đó bằng OCR và dịch văn bản riêng biệt.

> [!WARNING]
> **Nâng cấp từ 0.24.x** — Khi chưa chọn nhà cung cấp hình ảnh, các lượt xử lý hình ảnh hiện gửi toàn bộ hình ảnh đến Azure OpenAI. Hãy cấu hình triển khai Terra trước khi nâng cấp hoặc đặt `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` để sử dụng OCR riêng. Để tạm thời tiếp tục dùng nhà cung cấp trước đó, hãy đặt `azure_computer_vision` một cách tường minh. Microsoft sẽ [ngừng cung cấp Image Analysis 4.0 vào ngày 25 tháng 9 năm 2028](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options). Các lượt chỉ xử lý văn bản không bị ảnh hưởng.

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![Gói Python](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![Container: GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![Giấy phép: MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![Lượt tải xuống hằng tháng](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[Bắt đầu](#get-started)** · **[Xem các kho lưu trữ thực tế](#see-co-op-translator-in-real-repositories)** · **[Đọc tài liệu](https://azure.github.io/co-op-translator/)**

## Xem kết quả, rồi dùng thử

Xem Co-op Translator được sử dụng trong **Tác tử AI dành cho người mới bắt đầu**: cùng một phần README bằng tiếng Anh và tiếng Hàn.

| Tiếng Anh | Tiếng Hàn |
| --- | --- |
| [![README tiếng Anh: Bắt đầu](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![README tiếng Hàn: Bắt đầu](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[Nội dung nguồn tiếng Anh](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [Bản dịch tiếng Hàn](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[Thử ví dụ dịch nhỏ](./docs/first-translation.md)**: xem trước hai tệp Markdown mà không cần thông tin xác thực, dịch chúng, chỉnh sửa nội dung nguồn, rồi xem khác biệt của bản dịch và kết quả đánh giá.

CLI cập nhật các tệp đã thay đổi và bỏ qua những bản dịch không thay đổi.

**Chỉnh sửa bản dịch thủ công?** Khi nội dung nguồn thay đổi, các quy trình CLI và Actions mặc định sẽ dịch lại toàn bộ tệp bị ảnh hưởng và có thể ghi đè cách diễn đạt của bạn. Hãy xem lại từng bản cập nhật trước khi hợp nhất. Để giữ lại các chỉnh sửa thủ công đã chấp thuận ở cấp khối Markdown, cần có một [nhà cung cấp trạng thái dịch thuật cho Python API tùy chọn](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

Các tích hợp Python có thể chọn một [triển khai Azure riêng cho việc khôi phục Markdown](./docs/api.md#configure-markdown-recovery-models).

## Tại sao chọn Co-op Translator?

Việc dịch chưa kết thúc khi mô hình trả về văn bản. Tài liệu ở quy mô kho lưu trữ cần luôn đầy đủ, dễ điều hướng và đồng bộ sau mỗi lần nội dung nguồn thay đổi.

| Vấn đề | Co-op Translator hỗ trợ như thế nào |
| --- | --- |
| Nội dung nguồn liên tục thay đổi | Giá trị băm nguồn và siêu dữ liệu theo từng ngôn ngữ giúp xác định tệp lỗi thời và bỏ qua các bản dịch không thay đổi. |
| Tài liệu dài không thể xử lý đáng tin cậy trong một phản hồi của mô hình | Markdown được chia thành các phần có kích thước phù hợp, đồng thời thử lại và chia nhỏ lại những phần xử lý thất bại. |
| Mô hình có thể làm thay đổi cấu trúc hoặc đích liên kết của Markdown | Việc kiểm tra cấu trúc và bảo vệ dựa trên trình phân tích cú pháp giúp giữ nguyên URL Markdown, mã và cấu trúc Markdown. |
| Liên kết phải tương ứng với cây thư mục của kho lưu trữ đã dịch | Các liên kết tương đối đến Markdown, sổ tay, hình ảnh và tệp README được viết lại cho `translations/<lang>/...`. |
| Kho lưu trữ không chỉ chứa văn xuôi | Một quy trình có thể xử lý Markdown, sổ tay Jupyter, văn bản trong hình ảnh và việc đánh giá ở cấp kho lưu trữ. |

## Xem Co-op Translator trong các kho lưu trữ thực tế

Co-op Translator đã được sử dụng trong các kho lưu trữ học tập mã nguồn mở của Microsoft, kết hợp bài học, mẫu mã, liên kết, sổ tay và tài nguyên hỗ trợ.

| Kho lưu trữ | Bản dịch |
| --- | --- |
| [Tác tử AI dành cho người mới bắt đầu](https://github.com/microsoft/ai-agents-for-beginners) | [Duyệt các bản dịch](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [AI tạo sinh dành cho người mới bắt đầu](https://github.com/microsoft/generative-ai-for-beginners) | [Duyệt các bản dịch](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [MCP dành cho người mới bắt đầu](https://github.com/microsoft/mcp-for-beginners) | [Duyệt các bản dịch](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>Khám phá thêm các kho lưu trữ học tập đa ngôn ngữ của Microsoft</summary>

- [LangChain4j dành cho người mới bắt đầu](https://github.com/microsoft/LangChain4j-for-Beginners)
- [AZD dành cho người mới bắt đầu](https://github.com/microsoft/AZD-for-beginners)
- [Edge AI dành cho người mới bắt đầu](https://github.com/microsoft/edgeai-for-beginners)
- [Xây dựng tác tử AI từ con số không đến môi trường sản xuất](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)
- [Mẫu máy chủ MCP và PostgreSQL - Phân tích doanh số bán lẻ](https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail)
- [AI tạo sinh dành cho người mới bắt đầu bằng .NET](https://github.com/microsoft/Generative-AI-for-beginners-dotnet)
- [AI tạo sinh dành cho người mới bắt đầu bằng Java](https://github.com/microsoft/generative-ai-for-beginners-java)
- [Học máy dành cho người mới bắt đầu](https://aka.ms/ml-beginners)
- [Khoa học dữ liệu dành cho người mới bắt đầu](https://aka.ms/datascience-beginners)
- [AI dành cho người mới bắt đầu](https://aka.ms/ai-beginners)
- [An ninh mạng dành cho người mới bắt đầu](https://github.com/microsoft/Security-101)
- [Phát triển web dành cho người mới bắt đầu](https://aka.ms/webdev-beginners)
- [IoT dành cho người mới bắt đầu](https://aka.ms/iot-beginners)
- [PhiCookBook](https://github.com/microsoft/PhiCookBook)

</details>

## Bắt đầu

Cài đặt Co-op Translator và xem trước nội dung mà không cần cấu hình thông tin xác thực của nhà cung cấp:

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

Cấu hình [thông tin xác thực Azure OpenAI, OpenAI hoặc Anthropic](./docs/configuration.md), sau đó chạy bản dịch và quy trình kiểm tra xác định:

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Đối với lần chạy đầu tiên, hãy bắt đầu với [Chọn quy trình làm việc của bạn](./docs/workflows.md). Tài liệu này so sánh dịch thuật cục bộ, tự động hóa Python, GitHub Actions, container và tích hợp với tác tử hoặc trình chỉnh sửa.

Đối với các trang tài liệu có thư mục dịch tùy chỉnh, hãy dùng
`translate -r docs --translations-dir i18n -l "ko" -md` để ghi vào
`docs/i18n/ko/`. Xem [tài liệu tham khảo CLI](./docs/cli.md#common-examples) để biết quy tắc đường dẫn.

Đối với các lô văn bản lớn hơn, hãy dùng `translate -l "ko ja" -md --concurrency 4` để xử lý đồng thời tối đa bốn bản dịch ngôn ngữ/của tệp. Mặc định là một. Xem [mức độ đồng thời khi xử lý văn bản](./docs/cli.md#text-concurrency) để biết phạm vi và cách sử dụng.

Muốn tạo yêu cầu kéo bản dịch trước? Hãy làm theo hướng dẫn [Yêu cầu kéo bản dịch README đầu tiên của bạn](./docs/github-actions.md#your-first-readme-translation-pr): chọn một ngôn ngữ, xem trước nội dung, sau đó tạo và xem lại bản dịch README trước khi hợp nhất. Không cần thiết lập dịch vụ hình ảnh.

## Cách hoạt động

1. **Lập kế hoạch:** quét kho lưu trữ, chuẩn hóa mã ngôn ngữ và xác định nội dung nguồn mới hoặc đã lỗi thời.
2. **Dịch:** xử lý Markdown, ô trong sổ tay và văn bản trong hình ảnh bằng các nhà cung cấp đã cấu hình. Tác tử lưu trữ MCP có thể dịch Markdown và các phần trong sổ tay.
3. **Giữ nguyên cấu trúc:** bảo vệ mã và đích URL, sau đó viết lại đường dẫn tương đối cho cây thư mục của kho lưu trữ đã dịch.
4. **Theo dõi và đánh giá:** lưu siêu dữ liệu theo từng ngôn ngữ để các lần chạy sau có thể bỏ qua những tệp không thay đổi và báo cáo các bản dịch còn thiếu, lỗi thời hoặc chưa hoàn chỉnh về cấu trúc.

Nội dung đã dịch vẫn nằm trong kho lưu trữ, nơi có thể được xem xét, quản lý phiên bản và cập nhật cùng với nội dung nguồn.

Các tệp nguồn và ô trong sổ tay hiện sử dụng SHA-256. Khi nâng cấp, siêu dữ liệu MD5 cũ sẽ khiến các bản dịch bị đánh dấu lỗi thời một lần. Xem trước các tệp bị ảnh hưởng bằng `translate -l "ko" -md --dry-run` trước khi chạy một lô dịch có tính phí.

Siêu dữ liệu theo từng ngôn ngữ theo dõi mức độ cập nhật của bản dịch; tìm hiểu thêm về [quản lý bản dịch như các cấu phần phần mềm có phiên bản](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## Chọn giao diện

| Giao diện | Phù hợp nhất với | Hướng dẫn |
| --- | --- | --- |
| CLI | Công việc và tập lệnh trong kho lưu trữ cục bộ | [Tài liệu tham khảo CLI](./docs/cli.md) |
| Python API | Ứng dụng và tự động hóa tùy chỉnh | [Python API](./docs/api.md) |
| Máy chủ MCP | Quy trình làm việc với tác tử và trình chỉnh sửa, bao gồm việc tác tử lưu trữ dịch Markdown và các phần trong sổ tay | [Máy chủ MCP](./docs/mcp.md) |
| GitHub Actions | Dịch kho lưu trữ trong CI | [GitHub Actions](./docs/github-actions.md) |
| Container | Các lượt chạy CLI biệt lập hoặc có thể lặp lại | [Chạy nhanh](#container) |

### Container

Chạy nhanh container bằng Bash hoặc Zsh:

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

Chạy nhanh container bằng PowerShell:

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## Được Microsoft giới thiệu

- **Loạt bài The Future of AI của Microsoft:** [Mở rộng cộng tác toàn cầu với Co-op Translator: Tự động hóa việc dịch Markdown và hình ảnh bằng Azure AI Foundry](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **Mở trên Microsoft:** [Tăng cường khả năng tiếp cận đa ngôn ngữ với Co-op Translator: Nghiên cứu điển hình về Phi-3 Cookbook](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [Làm chủ đa ngôn ngữ: Khám phá Co-op Translator với Azure](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![Mở trên Microsoft: Co-op Translator và Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## Nghiên cứu điển hình và phân tích chuyên sâu về kỹ thuật

### Nghiên cứu điển hình

- [Tự động hóa việc dịch Markdown và hình ảnh bằng Co-op Translator: Nghiên cứu điển hình về Phi-3 Cookbook](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [Dịch chương trình học AI và ML dành cho người mới bắt đầu trong chưa đầy một ngày](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### Phân tích chuyên sâu về kỹ thuật

- [Tư duy lại việc dịch tài liệu: Xem bản dịch như tài sản phần mềm có phiên bản](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [Khắc phục Markdown bị hỏng trong bản dịch AI: Củng cố quy trình xử lý trong môi trường sản xuất](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## Tài liệu

- [Trang tài liệu](https://azure.github.io/co-op-translator/)
- [Chọn quy trình làm việc](./docs/workflows.md)
- [Cấu hình](./docs/configuration.md)
- [Thiết lập Azure AI](./docs/azure-ai-setup.md)
- [Tài liệu tham khảo CLI](./docs/cli.md)
- [Python API](./docs/api.md)
- [Máy chủ MCP](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [Mẫu ngôn ngữ README](./docs/readme-languages-template.md)
- [Ngôn ngữ được hỗ trợ](./docs/supported-languages.md)
- [Khắc phục sự cố](./docs/troubleshooting.md)

### Hướng dẫn dành riêng cho Microsoft

> [!NOTE]
> Chỉ dành cho người duy trì các kho lưu trữ “For Beginners” của Microsoft.

- [Cập nhật danh sách “các khóa học khác”](./docs/microsoft-beginners.md)

## Ngôn ngữ được hỗ trợ và sao chép kho lưu trữ

Co-op Translator hỗ trợ hơn 50 mã ngôn ngữ và khu vực. Mở rộng phần này để duyệt các tệp README đã dịch và xem cách sao chép kho lưu trữ mà không cần tài nguyên dịch.

<details>
<summary>Xem ngôn ngữ được hỗ trợ và hướng dẫn sparse-checkout</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Tiếng Ả Rập](../ar/README.md) | [Tiếng Bengal](../bn/README.md) | [Tiếng Bulgaria](../bg/README.md) | [Tiếng Miến Điện (Myanmar)](../my/README.md) | [Tiếng Trung (Giản thể)](../zh-CN/README.md) | [Tiếng Trung (Phồn thể, Hồng Kông)](../zh-HK/README.md) | [Tiếng Trung (Phồn thể, Ma Cao)](../zh-MO/README.md) | [Tiếng Trung (Phồn thể, Đài Loan)](../zh-TW/README.md) | [Tiếng Croatia](../hr/README.md) | [Tiếng Séc](../cs/README.md) | [Tiếng Đan Mạch](../da/README.md) | [Tiếng Hà Lan](../nl/README.md) | [Tiếng Estonia](../et/README.md) | [Tiếng Phần Lan](../fi/README.md) | [Tiếng Pháp](../fr/README.md) | [Tiếng Đức](../de/README.md) | [Tiếng Hy Lạp](../el/README.md) | [Tiếng Hebrew](../he/README.md) | [Tiếng Hindi](../hi/README.md) | [Tiếng Hungary](../hu/README.md) | [Tiếng Indonesia](../id/README.md) | [Tiếng Ý](../it/README.md) | [Tiếng Nhật](../ja/README.md) | [Tiếng Kannada](../kn/README.md) | [Tiếng Khmer](../km/README.md) | [Tiếng Hàn](../ko/README.md) | [Tiếng Lithuania](../lt/README.md) | [Tiếng Mã Lai](../ms/README.md) | [Tiếng Malayalam](../ml/README.md) | [Tiếng Marathi](../mr/README.md) | [Tiếng Nepal](../ne/README.md) | [Tiếng pidgin Nigeria](../pcm/README.md) | [Tiếng Na Uy](../no/README.md) | [Tiếng Ba Tư (Farsi)](../fa/README.md) | [Tiếng Ba Lan](../pl/README.md) | [Tiếng Bồ Đào Nha (Brazil)](../pt-BR/README.md) | [Tiếng Bồ Đào Nha (Bồ Đào Nha)](../pt-PT/README.md) | [Tiếng Punjab (Gurmukhi)](../pa/README.md) | [Tiếng Romania](../ro/README.md) | [Tiếng Nga](../ru/README.md) | [Tiếng Serbia (Chữ Kirin)](../sr/README.md) | [Tiếng Slovakia](../sk/README.md) | [Tiếng Slovenia](../sl/README.md) | [Tiếng Tây Ban Nha](../es/README.md) | [Tiếng Swahili](../sw/README.md) | [Tiếng Thụy Điển](../sv/README.md) | [Tiếng Tagalog (Tiếng Filipino)](../tl/README.md) | [Tiếng Tamil](../ta/README.md) | [Tiếng Telugu](../te/README.md) | [Tiếng Thái](../th/README.md) | [Tiếng Thổ Nhĩ Kỳ](../tr/README.md) | [Tiếng Ukraina](../uk/README.md) | [Tiếng Urdu](../ur/README.md) | [Tiếng Việt](./README.md)

> **Ưu tiên sao chép về máy?**
>
> Kho lưu trữ này bao gồm hơn 50 bản dịch ngôn ngữ, làm tăng đáng kể dung lượng tải xuống. Để sao chép kho lưu trữ mà không có bản dịch, hãy dùng sparse checkout:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/Azure/co-op-translator.git
> cd co-op-translator
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/Azure/co-op-translator.git
> cd co-op-translator
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Cách này cung cấp mọi thứ bạn cần để hoàn thành khóa học với tốc độ tải xuống nhanh hơn nhiều.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## Đóng góp

Bạn biết một ngôn ngữ và nhận thấy vấn đề trong bản dịch? [Thực hiện đóng góp đầu tiên mà không cần lập trình](./CONTRIBUTING.md#your-first-contribution-no-coding-required) bằng cách chia sẻ ví dụ hoặc xem xét đề xuất chỉnh sửa.

Xem [CONTRIBUTING.md](./CONTRIBUTING.md) để biết cách thiết lập môi trường phát triển, quy ước lập trình và hướng dẫn tạo pull request.

[![những người đóng góp cho co-op-translator](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## Quy tắc ứng xử

Dự án này đã áp dụng [Quy tắc ứng xử về mã nguồn mở của Microsoft](https://opensource.microsoft.com/codeofconduct/).
Để biết thêm thông tin, hãy xem [Câu hỏi thường gặp về Quy tắc ứng xử](https://opensource.microsoft.com/codeofconduct/faq/) hoặc liên hệ [opencode@microsoft.com](mailto:opencode@microsoft.com) nếu bạn có thêm câu hỏi hoặc ý kiến.

## AI có trách nhiệm

Microsoft cam kết hỗ trợ khách hàng sử dụng các sản phẩm AI của chúng tôi một cách có trách nhiệm, chia sẻ những bài học kinh nghiệm và xây dựng quan hệ đối tác dựa trên lòng tin thông qua các công cụ như Ghi chú minh bạch và Đánh giá tác động. Bạn có thể tìm thấy nhiều tài nguyên trong số này tại [https://aka.ms/RAI](https://aka.ms/RAI).
Cách tiếp cận AI có trách nhiệm của Microsoft dựa trên các nguyên tắc AI của chúng tôi về công bằng, độ tin cậy và an toàn, quyền riêng tư và bảo mật, tính toàn diện, tính minh bạch và trách nhiệm giải trình.

Các mô hình ngôn ngữ tự nhiên, hình ảnh và giọng nói quy mô lớn — như những mô hình được sử dụng trong mẫu này — có khả năng hoạt động theo cách không công bằng, thiếu tin cậy hoặc gây xúc phạm, từ đó gây ra tác hại. Vui lòng tham khảo [Ghi chú minh bạch về dịch vụ Azure OpenAI](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) để hiểu rõ các rủi ro và hạn chế.

Cách tiếp cận được khuyến nghị để giảm thiểu những rủi ro này là đưa một hệ thống an toàn vào kiến trúc của bạn, có khả năng phát hiện và ngăn chặn hành vi gây hại. [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) cung cấp một lớp bảo vệ độc lập, có khả năng phát hiện nội dung có hại do người dùng tạo và do AI tạo trong các ứng dụng và dịch vụ. Azure AI Content Safety bao gồm các API văn bản và hình ảnh cho phép bạn phát hiện nội dung có hại. Chúng tôi cũng có Content Safety Studio tương tác, cho phép bạn xem, khám phá và thử mã mẫu để phát hiện nội dung có hại trên nhiều phương thức khác nhau. Tài liệu [hướng dẫn bắt đầu nhanh](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) sau đây sẽ hướng dẫn bạn gửi yêu cầu đến dịch vụ.

Một khía cạnh khác cần cân nhắc là hiệu suất tổng thể của ứng dụng. Với các ứng dụng đa phương thức và sử dụng nhiều mô hình, hiệu suất có nghĩa là hệ thống hoạt động như mong đợi của bạn và người dùng, bao gồm cả việc không tạo ra đầu ra có hại. Điều quan trọng là phải đánh giá hiệu suất tổng thể của ứng dụng bằng cách sử dụng [các chỉ số về chất lượng tạo sinh, rủi ro và an toàn](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

Bạn có thể đánh giá ứng dụng AI của mình trong môi trường phát triển bằng cách sử dụng [SDK prompt flow](https://microsoft.github.io/promptflow/index.html). Với một tập dữ liệu kiểm thử hoặc mục tiêu, đầu ra do ứng dụng AI tạo sinh của bạn tạo ra sẽ được đo lường định lượng bằng các bộ đánh giá tích hợp sẵn hoặc bộ đánh giá tùy chỉnh mà bạn chọn. Để bắt đầu sử dụng SDK prompt flow nhằm đánh giá hệ thống, bạn có thể làm theo [hướng dẫn bắt đầu nhanh](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk). Sau khi chạy một lượt đánh giá, bạn có thể [trực quan hóa kết quả trong Azure AI Studio](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## Nhãn hiệu

Dự án này có thể chứa nhãn hiệu hoặc logo của các dự án, sản phẩm hoặc dịch vụ. Việc sử dụng được cho phép các nhãn hiệu hoặc logo của Microsoft
phải tuân theo và làm đúng theo
[Hướng dẫn về nhãn hiệu và thương hiệu của Microsoft](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
Việc sử dụng nhãn hiệu hoặc logo của Microsoft trong các phiên bản đã chỉnh sửa của dự án này không được gây nhầm lẫn hoặc ngụ ý Microsoft tài trợ cho dự án.
Mọi việc sử dụng nhãn hiệu hoặc logo của bên thứ ba đều phải tuân theo chính sách của bên thứ ba đó.

## Nhận trợ giúp

Nếu gặp sự cố với dự án, hãy tạo một [issue trên GitHub](https://github.com/Azure/co-op-translator/issues). Nếu có câu hỏi về việc xây dựng ứng dụng AI, hãy sử dụng các kênh cộng đồng Microsoft Foundry:

[![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Diễn đàn nhà phát triển Microsoft Foundry](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)