# API Python

API Python công khai ổn định được xuất từ `co_op_translator.api`. Hầu hết các tích hợp sử dụng một trong những quy trình sau:

| Tình huống | Sử dụng khi | API chính |
| --- | --- | --- |
| Dịch từng tệp hoặc tài liệu | Ứng dụng của bạn đọc nội dung nguồn, gọi Co-op Translator để dịch và quyết định nơi lưu kết quả. | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Chuẩn bị nội dung để tác tử máy chủ dịch | Máy chủ MCP hoặc mô hình ứng dụng của bạn sẽ dịch các phần, còn Co-op Translator xử lý việc chia phần và ghép lại. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Dịch toàn bộ kho lưu trữ | Bạn muốn API Python hoạt động như CLI và xử lý việc tìm kiếm, đường dẫn đầu ra, siêu dữ liệu, dọn dẹp và ghi tệp. | `run_translation` |

Hầu hết các mô-đun cấp thấp hơn trong `core`, `config`, `review`và `utils` là chi tiết triển khai được các điểm truy cập API này sử dụng.

Máy khách MCP sử dụng cùng API công khai thông qua [Máy chủ MCP](mcp.md). Hãy dùng trang này khi gọi Python trực tiếp, và hướng dẫn MCP khi cung cấp Co-op Translator cho một tác tử hoặc trình soạn thảo. Nếu bạn đang cân nhắc giữa CLI, API Python và MCP, hãy bắt đầu với [Chọn quy trình làm việc](workflows.md).

## Quy trình API lần đầu

Bắt đầu tại đây nếu bạn gọi Co-op Translator từ mã Python:

1. Cấu hình nhà cung cấp LLM như mô tả trong [Cấu hình](configuration.md), trừ khi bạn chỉ chuẩn bị các phần Markdown hoặc notebook để tác tử máy chủ dịch.
2. Quyết định xem ứng dụng của bạn phụ trách I/O.
3. Dùng các API nội dung khi ứng dụng của bạn đọc và ghi từng tệp.
4. Dùng `run_translation` khi Co-op Translator cần xử lý một kho lưu trữ như CLI.
5. Dùng `run_review` sau khi dịch nếu bạn cần các bước kiểm tra xác định trong tự động hóa.

| Mục tiêu | API nên bắt đầu |
| --- | --- |
| Dịch một chuỗi hoặc tệp Markdown | `translate_markdown_content` |
| Dịch một dữ liệu notebook | `translate_notebook_content` |
| Dịch một hình ảnh | `translate_image_content` |
| Để tác tử máy chủ dịch các phần Markdown hoặc notebook | `start_markdown_agent_translation` hoặc `start_notebook_agent_translation` |
| Viết lại liên kết đã dịch sau khi chọn đường dẫn đầu ra | `rewrite_markdown_paths` hoặc `rewrite_notebook_paths` |
| Dịch toàn bộ kho lưu trữ | `run_translation` |
| Rà soát nội dung đầu ra đã dịch | `run_review` |

## Tình huống 1: Dịch từng tệp hoặc tài liệu

Dùng quy trình này khi bạn đã có tệp, vùng đệm trong trình soạn thảo, dữ liệu notebook, yêu cầu MCP hoặc đầu vào từ quy trình tùy chỉnh. Mã của bạn phụ trách I/O:

1. Đọc nội dung nguồn.
2. Gọi API dịch nội dung.
3. Tùy chọn gọi API viết lại đường dẫn nếu nội dung đã dịch sẽ được ghi vào thư mục bản dịch của dự án.
4. Lưu hoặc trả kết quả từ ứng dụng của bạn.

Các API dịch nội dung không tìm kiếm dự án, không ghi siêu dữ liệu, không thêm tuyên bố miễn trừ trách nhiệm và không tự động viết lại liên kết.

### Tệp Markdown

```python
import asyncio
from pathlib import Path

from co_op_translator.api import (
    rewrite_markdown_paths,
    translate_markdown_content,
)


async def main() -> None:
    source_path = Path("docs/guide.md")
    target_path = Path("translations/ko/docs/guide.md")

    translated = await translate_markdown_content(
        source_path.read_text(encoding="utf-8"),
        "ko",
        {"source_path": source_path},
    )

    rewritten = rewrite_markdown_paths(
        translated,
        source_path=source_path,
        target_path=target_path,
        policy={
            "language_code": "ko",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["markdown", "images"],
        },
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten, encoding="utf-8")


asyncio.run(main())
```

Nếu Markdown đã dịch không nằm trong bố cục dự án Co-op Translator, hãy bỏ qua `rewrite_markdown_paths` và lưu trực tiếp chuỗi đã dịch.

### Tệp Notebook

```python
import asyncio
from pathlib import Path

from co_op_translator.api import (
    rewrite_notebook_paths,
    translate_notebook_content,
)


async def main() -> None:
    source_path = Path("docs/tutorial.ipynb")
    target_path = Path("translations/ja/docs/tutorial.ipynb")

    translated_json = await translate_notebook_content(
        source_path.read_text(encoding="utf-8"),
        "ja",
        {"source_path": source_path},
    )

    rewritten_json = rewrite_notebook_paths(
        translated_json,
        source_path=source_path,
        target_path=target_path,
        policy={
            "language_code": "ja",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["notebook", "images"],
        },
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten_json, encoding="utf-8")


asyncio.run(main())
```

`translate_notebook_content` dịch các ô Markdown và giữ nguyên các ô không phải Markdown. Việc viết lại đường dẫn chỉ áp dụng cho các ô Markdown.

### Tệp hình ảnh

```python
from pathlib import Path

from co_op_translator.api import translate_image_content

source_path = Path("docs/images/hero.png")
target_path = Path("translated_images/fr/hero.png")

translated_image = translate_image_content(
    source_path,
    "fr",
    {
        "root_dir": ".",
        "fast_mode": False,
    },
)

target_path.parent.mkdir(parents=True, exist_ok=True)
translated_image.save(target_path)
```

`translate_image_content` đọc hình ảnh nguồn và trả về một `PIL.Image.Image`. Thao tác này không ghi siêu dữ liệu hình ảnh đã dịch.

## Tình huống 2: Dịch toàn bộ kho lưu trữ

Dùng quy trình này khi bạn muốn API Python hoạt động như `translate` CLI. `run_translation` tìm kiếm các tệp được hỗ trợ, dịch các loại nội dung đã chọn, viết lại đường dẫn, ghi tệp đầu ra, cập nhật siêu dữ liệu và thực hiện các tác vụ bảo trì bản dịch như dọn dẹp.

`run_translation` là điểm truy cập điều phối dự án được khuyến nghị. `translate_project` được xuất dưới dạng bí danh tương thích với cùng hành vi.

Dịch các tệp Markdown trong kho lưu trữ hiện tại sang tiếng Hàn và tiếng Nhật:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

Chỉ dịch notebook từ một thư mục gốc dự án cụ thể:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

Xem trước khối lượng bản dịch mà không ghi tệp:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

Dùng cài đặt nguồn, đầu ra, tìm kiếm và ngữ cảnh tường minh cho lần chạy tác tử:

```python
run_translation(
    language_codes="ko ja",
    source="docs",
    output="docs/i18n",
    include=["guides/**/*.md"],
    exclude=["archive/**"],
    markdown=True,
    context_file="translation-context.md",
    dry_run=True,
    plan_json_path="artifacts/translation-plan.json",
)
```

`source` và `output` là các bí danh của `root_dir` và `translations_dir`.
Bộ phân giải đường dẫn dùng chung tự động loại trừ thư mục đầu ra nằm bên trong
thư mục nguồn. Chuỗi ngữ cảnh hoặc tệp ngữ cảnh UTF-8 được chèn sau
các quy tắc bắt buộc giữ nguyên cú pháp và trước nội dung nguồn.

Dịch đồng thời các tệp văn bản trong từng giai đoạn dịch:

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` phải là số nguyên dương và mặc định là `1`. Nó giới hạn số lượng tác vụ
tệp/và ngôn ngữ đang chạy, bao gồm cả bản dịch đã lỗi thời và các ngôn ngữ chỉ có README.
Hình ảnh vẫn giữ mức đồng thời hiện có, còn các thư mục gốc và nhóm vẫn chạy
tuần tự. Hãy chọn giới hạn phù hợp với hạn mức của nhà cung cấp; đây không phải bộ giới hạn tốc độ
yêu cầu mỗi phút. Kết quả vẫn được ghép với cặp
tệp/và ngôn ngữ đầu vào tương ứng, kể cả khi các tác vụ hoàn tất không theo thứ tự.

Ghi lại các sự kiện tiến độ có cấu trúc cho một tích hợp:

```python
from co_op_translator.api import TranslationEvent, run_translation


def on_event(event: TranslationEvent) -> None:
    payload = event.to_dict()
    # Store payload in your job-event table or stream it to your UI.


run_translation(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    progress_callback=on_event,
)
```

Sự kiện sử dụng lược đồ có phiên bản `co-op.translation.event.v1`. Tích hợp nên
dựa vào các trường ổn định như `type` và `stage_key`, thay vì văn bản
hiển thị cho người dùng trong bảng điều khiển hoặc `stage_label`. Mỗi sự kiện đều bao gồm `schema`, `type`,
`run_id`và `timestamp`; các trường theo từng loại bao gồm tệp và ngôn ngữ,
khối thử lại và số lần thử, tiến độ giai đoạn, ước tính, cùng số lượng đã dịch và
thất bại cuối cùng. Sự kiện không chứa thông tin xác thực của nhà cung cấp, lời nhắc hoặc
nội dung tài liệu đã dịch.

Khi `plan_json_path` được đặt, kế hoạch sử dụng
`co-op.translation.plan.v1`. Kế hoạch ghi lại các đường dẫn đã phân giải, mẫu bao gồm và loại trừ,
ngôn ngữ, các cặp tệp-ngôn ngữ mới/đã lỗi thời/hiện tại, ước tính và
việc có cần quyền truy cập nhà cung cấp hay không. Kế hoạch nhiều thư mục gốc chứa một `plans`
mảng các bản ghi theo từng thư mục gốc.

Dịch nhiều thư mục nội dung gốc trong một lần gọi:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

Ghi bản dịch vào các nhóm đầu ra tường minh:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ja",
    markdown=True,
    groups=[
        ("./course-a", "./localized/course-a"),
        ("./course-b", "./localized/course-b"),
    ],
)
```

Dùng chỗ giữ chỗ theo từng ngôn ngữ khi mỗi ngôn ngữ cần có một thư mục con lồng bên trong:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    groups=[
        ("./course", "./translations/<lang>/course"),
    ],
)
```

Nếu không đặt mục nào trong số `markdown`, `notebook`, hoặc `images` , API sẽ dịch tất cả các loại được hỗ trợ: Markdown, notebook và hình ảnh.

<a id="configure-markdown-recovery-models"></a>

**Cấu hình các mô hình khôi phục Markdown**

Truyền tên triển khai từ tài nguyên Azure OpenAI đầu tiên đã cấu hình để chọn
mô hình chính và mô hình khôi phục cho một lần chạy dịch Python.

```python
from co_op_translator.api import MarkdownModelOptions, run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    markdown_models=MarkdownModelOptions(
        primary_deployment="markdown-primary",
        recovery_deployment="markdown-recovery",
        max_recovery_calls=20,
    ),
)
```

Khi triển khai chính hai lần không vượt qua được bước kiểm tra đầu ra của phần, Co-op
Translator sẽ dùng triển khai khôi phục một lần cho phần đó. Nếu bộ dịch
đã xác minh phần đầu của đoạn, nó chỉ gửi phần còn thiếu. Ngân sách
được áp dụng cho tất cả các tệp và nhóm trong lần chạy này. Khi yêu cầu nhiều ngôn ngữ,
ngân sách được chia đều, các lượt gọi dư được phân bổ theo
thứ tự yêu cầu. Nếu số ngôn ngữ vượt quá ngân sách, mỗi ngôn ngữ
có thể dùng một lượt gọi trong khi lần chạy vẫn còn ngân sách.

Khi kiểm tra vị trí liên kết hoặc mã không đạt, lần thử lại sẽ dịch các phần văn bản
có thể chỉnh sửa, ghép lại theo Markdown ban đầu và xác thực
kết quả. Khi định tuyến mô hình Markdown tường minh, bước xác thực giữ nguyên
thứ tự của các dấu đánh dấu liên kết và mã được bảo vệ trên mỗi dòng, đồng thời từ chối
mã Markdown mới được thêm bên ngoài các dấu đánh dấu đó.

### Giữ lại các chỉnh sửa đã được chấp nhận của con người bằng nhà cung cấp trạng thái dịch

Theo mặc định, Co-op Translator tiếp tục xử lý ở cấp độ tệp. Các tệp đã hoàn tất có
hàm băm nguồn khớp sẽ được bỏ qua, còn các tệp thất bại sẽ được thử lại trong lần
chạy tiếp theo. Khi nguồn Markdown đã lỗi thời, toàn bộ tệp đã dịch sẽ được tạo lại.
Hiện chưa hỗ trợ trạng thái tiếp tục đã lưu ở cấp độ khối. Các tích hợp
được lưu trữ có thể tùy chọn truyền một `TranslationStateProvider` để giữ lại các chỉnh sửa của con người
trong những khối nguồn không thay đổi.

Nhà cung cấp cung cấp cặp nguồn-đích được chấp nhận gần nhất/và ghi lại từng
ứng viên mới. Tích hợp chịu trách nhiệm chấp nhận — ví dụ,
sau khi yêu cầu kéo bản dịch được hợp nhất:

```python
from pathlib import Path

from co_op_translator.api import (
    TranslationBaseline,
    TranslationUpdate,
    run_translation,
)


class DatabaseTranslationState:
    def load_baseline(
        self,
        *,
        source_path: Path,
        translation_path: Path,
        language_code: str,
    ) -> TranslationBaseline | None:
        row = load_accepted_translation(
            source_path=source_path,
            translation_path=translation_path,
            language_code=language_code,
        )
        if row is None:
            return None
        return TranslationBaseline(
            source_text=row.source_text,
            target_text=row.target_text,
            revision=row.accepted_revision,
        )

    def record_candidate(
        self,
        *,
        source_path: Path,
        translation_path: Path,
        language_code: str,
        source_text: str,
        target_text: str,
        update: TranslationUpdate,
    ) -> None:
        save_translation_candidate(
            source_path=source_path,
            translation_path=translation_path,
            language_code=language_code,
            source_text=source_text,
            target_text=target_text,
            mode=update.mode,
            fallback_reason=update.fallback_reason,
        )


run_translation(
    language_codes="ko",
    root_dir="./course",
    markdown=True,
    translation_state_provider=DatabaseTranslationState(),
)
```

Với các tệp Markdown có bản chuẩn được chấp nhận hợp lệ, Co-op Translator căn chỉnh
các khối Markdown cấp cao nhất. Các khối nguồn không thay đổi sẽ dùng lại các khối
đã dịch hiện tại, bao gồm cả chỉnh sửa của con người; các khối nguồn đã thay đổi hoặc được thêm sẽ được gửi
đi dịch; các khối nguồn đã xóa sẽ bị loại bỏ. Nếu việc căn chỉnh không rõ ràng,
cấu trúc đích đã thay đổi, bản dịch của khối không hợp lệ hoặc không có bản chuẩn,
Co-op Translator sẽ an toàn quay lại quy trình dịch
toàn bộ tệp hiện có.

API này lưu trạng thái dịch tài liệu, không lưu bộ nhớ dịch cụm từ hoặc đoạn văn
xuyên tài liệu. Hiện API chỉ áp dụng cho việc dịch dự án
Markdown. Hành vi của notebook và hình ảnh không thay đổi. Truyền `update=True`
vẫn sẽ yêu cầu tạo lại toàn bộ.

Nếu không thể dịch một hoặc nhiều tệp, `run_translation` sẽ phát sinh một
`PartialTranslationError` sau khi quy trình dự án kết thúc, thay vì
báo cáo lần chạy thành công dù thiếu đầu ra. Các trường `translated`, `failed`,
và `errors` mô tả kết quả một phần. Tích hợp nên giữ lại
trạng thái bản dịch đã chấp nhận trước đó cho các tệp thất bại.

## Rà soát nội dung đã dịch

`run_review` chạy các bước kiểm tra bản dịch xác định mà không cần thông tin xác thực LLM hoặc Vision.

!!! ghi chú “Beta”
    `run_review` là API rà soát xác định đang ở giai đoạn beta. API không gọi nhà cung cấp mô hình hoặc ghi tệp, nhưng lược đồ kiểm tra và sự cố có thể thay đổi.

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

Sau khi chỉ dịch README, hãy dùng cùng phạm vi để rà soát:

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` chỉ rà soát `README.md` trong từng thư mục nguồn gốc đã cấu hình,
bao gồm cả các thư mục `groups` tùy chỉnh và thư mục đầu ra. Các tài liệu khác và
README lồng bên trong sẽ bị loại trừ. Nếu thiếu README nguồn, API sẽ phát sinh `ValueError`; các bước kiểm tra bản dịch thất bại sẽ phát sinh
. `RuntimeError`.

Chỉ rà soát các tệp đã thay đổi so với một ref cơ sở và in kết quả theo định dạng GitHub:

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    changed_from="origin/main",
    output_format="github",
)
```

## Ví dụ API có thể sao chép-dán

Dịch nội dung Markdown mà không ghi tệp:

```python
import asyncio

from co_op_translator.api import translate_markdown_content


async def main() -> None:
    translated = await translate_markdown_content(
        "# Hello\n\nWelcome to the course.",
        "ko",
    )
    print(translated)


asyncio.run(main())
```

Quá trình dịch Markdown bảo vệ mã nằm trong khối có dấu rào, mã thụt lề và mã nội tuyến, URL HTTP(S) ,
đích neo phân đoạn GitHub, đích liên kết và hình ảnh Markdown, cùng các thuộc tính HTML trước khi gửi văn bản cho mô hình. Nhãn liên kết hiển thị
`href`/`src` văn bản HTML và phần văn xuôi xung quanh vẫn có thể dịch được. Hãy đặt tên
biến môi trường, lệnh shell, đường dẫn tệp và mã định danh lập trình trong
đoạn mã, hoặc cung cấp hướng dẫn giữ nguyên cụ thể thông qua
hoặc `context` .
`context_file`.

Dịch và viết lại liên kết Markdown:

```python
import asyncio

from co_op_translator.api import rewrite_markdown_paths, translate_markdown_content


async def main() -> None:
    translated = await translate_markdown_content(
        "[Setup](../setup.md)\n\n![Hero](images/hero.png)",
        "ko",
        {"source_path": "docs/guide.md"},
    )
    rewritten = rewrite_markdown_paths(
        translated,
        source_path="docs/guide.md",
        target_path="translations/ko/docs/guide.md",
        policy={
            "language_code": "ko",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["markdown", "images"],
        },
    )
    print(rewritten)


asyncio.run(main())
```

Dịch một kho lưu trữ từ Python:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

Dịch nhiều thư mục gốc:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=[
        "./docs",
        "./labs",
    ],
)
```

Giữ nguyên các thuật ngữ trong bảng thuật ngữ:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    markdown=True,
    glossaries=[
        "Co-op Translator",
        "Azure AI Foundry",
        "GitHub Actions",
    ],
)
```

## Các điểm truy cập công khai

```python
from co_op_translator.api import (
    ImageTranslationOptions,
    MarkdownTranslationOptions,
    NotebookTranslationOptions,
    TranslationBaseline,
    TranslationStateProvider,
    TranslationUpdate,
    finish_markdown_agent_translation,
    finish_notebook_agent_translation,
    run_review,
    run_translation,
    rewrite_markdown_paths,
    rewrite_notebook_paths,
    start_markdown_agent_translation,
    start_notebook_agent_translation,
    translate_image_content,
    translate_markdown_content,
    translate_notebook_content,
    translate_project,
)
```

::: co_op_translator.api.translate_markdown_content

::: co_op_translator.api.translate_notebook_content

::: co_op_translator.api.translate_image_content

::: co_op_translator.api.start_markdown_agent_translation

::: co_op_translator.api.finish_markdown_agent_translation

::: co_op_translator.api.start_notebook_agent_translation

::: co_op_translator.api.finish_notebook_agent_translation

::: co_op_translator.api.rewrite_markdown_paths

::: co_op_translator.api.rewrite_notebook_paths

::: co_op_translator.api.MarkdownTranslationOptions

::: co_op_translator.api.NotebookTranslationOptions

::: co_op_translator.api.ImageTranslationOptions

::: co_op_translator.api.TranslationBaseline

::: co_op_translator.api.TranslationStateProvider

::: co_op_translator.api.TranslationUpdate

::: co_op_translator.api.run_translation

::: co_op_translator.api.translate_project

::: co_op_translator.api.run_review

## Các API dịch nội dung

Các API dịch nội dung dành cho những tích hợp đã có sẵn nội dung trong bộ nhớ, chẳng hạn như tiện ích mở rộng trình soạn thảo, công cụ MCP, bộ xử lý notebook hoặc quy trình tùy chỉnh.

| Hàm | Đầu vào | Đầu ra | Tệp I/O | Ghi chú |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | Không | Bất đồng bộ. Chỉ dịch nội dung Markdown. Không viết lại liên kết, ghi siêu dữ liệu hoặc thêm tuyên bố miễn trừ trách nhiệm. |
| `translate_notebook_content` | JSON Notebook `str` hoặc `dict` | JSON Notebook `str` | Không | Bất đồng bộ. Dịch các ô Markdown và giữ nguyên các ô không phải Markdown. Không viết lại liên kết, ghi siêu dữ liệu hoặc thêm tuyên bố miễn trừ trách nhiệm. |
| `translate_image_content` | Đường dẫn hình ảnh | `PIL.Image.Image` | Chỉ đọc hình ảnh nguồn | Đồng bộ. Trích xuất và dịch văn bản trong hình ảnh, sau đó trả về hình ảnh đã được kết xuất. Không lưu siêu dữ liệu hình ảnh đã dịch. |

`translate_markdown_content` và `translate_notebook_content` chấp nhận một `source_path` tùy chọn thông qua các tùy chọn của chúng. Đường dẫn được truyền làm ngữ cảnh cho trình dịch; bên gọi vẫn chịu trách nhiệm viết lại đường dẫn theo yêu cầu riêng của dự án sau khi dịch.

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

Có thể truyền các tùy chọn tương tự dưới dạng từ điển:

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## API dịch có hỗ trợ tác tử

Các API có hỗ trợ tác tử không gọi nhà cung cấp LLM được cấu hình từ Co-op Translator. Chúng chuẩn bị các đoạn Markdown hoặc notebook để tác tử của máy chủ dịch, sau đó dựng lại nội dung cuối cùng từ các đoạn đã dịch.

| Hàm | Mục đích |
| --- | --- |
| `start_markdown_agent_translation` | Trả về một tác vụ Markdown độc lập, bao gồm các đoạn, lời nhắc và trạng thái dựng lại. |
| `finish_markdown_agent_translation` | Dựng lại Markdown từ một tác vụ và các đoạn đã được tác tử máy chủ dịch. |
| `start_notebook_agent_translation` | Trả về một tác vụ notebook gồm các đoạn trong ô Markdown để tác tử máy chủ dịch. |
| `finish_notebook_agent_translation` | Dựng lại JSON notebook trong khi giữ nguyên các ô mã, đầu ra và siêu dữ liệu. |

Quy trình này chủ yếu dành cho các máy chủ MCP. Nếu bạn cần dịch kho lưu trữ trong môi trường production và muốn Co-op Translator quản lý các lệnh gọi nhà cung cấp, hãy dùng `translate_markdown_content`, `translate_notebook_content`, hoặc `run_translation`.

## API viết lại đường dẫn

API viết lại đường dẫn không thực hiện dịch thuật. Chúng cập nhật liên kết và đường dẫn frontmatter sau khi bên gọi xác định đường dẫn nguồn, đường dẫn đích đã dịch và bố cục dự án.

| Hàm | Phạm vi | Ghi chú |
| --- | --- | --- |
| `rewrite_markdown_paths` | Nội dung Markdown và frontmatter | Viết lại liên kết Markdown và các trường đường dẫn frontmatter được hỗ trợ cho đích đã dịch. |
| `rewrite_notebook_paths` | Các ô Markdown trong JSON notebook | Áp dụng việc viết lại đường dẫn Markdown cho từng ô Markdown và giữ nguyên các ô không phải Markdown. |

Đối số `policy` có thể là một từ điển gồm các trường sau:

| Trường | Bắt buộc | Mục đích |
| --- | --- | --- |
| `language_code` | Có | Mã ngôn ngữ đích, chẳng hạn như `"ko"` hoặc `"pt-BR"`. |
| `root_dir` | Không | Thư mục gốc của dự án nguồn. Mặc định là `"."`. |
| `translations_dir` | Không | Thư mục đầu ra bản dịch văn bản. Mặc định là `translations` bên trong `root_dir`. |
| `translated_images_dir` | Không | Thư mục đầu ra hình ảnh đã dịch. Mặc định là `translated_images` bên trong `root_dir`. |
| `translation_types` | Không | Các loại nội dung cần dịch được bật. Mặc định gồm Markdown, notebook và hình ảnh. |
| `lang_subdir` | Không | Thư mục con tùy chọn bên trong mỗi thư mục ngôn ngữ. |

## Tham số dịch dự án

| Tham số | Kiểu | Mặc định | Mục đích |
| --- | --- | --- | --- |
| `language_codes` | `str` | Bắt buộc | Mã ngôn ngữ đích, phân tách bằng dấu cách, chẳng hạn như `"ko ja fr"`, hoặc `"all"`. Mã bí danh được chuẩn hóa thành các giá trị BCP 47 chuẩn. |
| `root_dir` | `str` | `"."` | Thư mục gốc dự án cho một đích dịch. Bị bỏ qua khi `root_dirs` hoặc `groups` được cung cấp. |
| `source` | `str \| Path \| None` | `None` | Bí danh của `root_dir` cho một đích dịch. |
| `update` | `bool` | `False` | Xóa và tạo lại các bản dịch hiện có cho những ngôn ngữ đã chọn. |
| `images` | `bool` | `False` | Bao gồm dịch hình ảnh bằng [nhà cung cấp đã cấu hình](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | Bao gồm dịch Markdown. |
| `notebook` | `bool` | `False` | Bao gồm dịch notebook Jupyter. |
| `debug` | `bool` | `False` | Bật ghi nhật ký gỡ lỗi. |
| `save_logs` | `bool` | `False` | Lưu các tệp nhật ký mức DEBUG trong thư mục gốc `logs/` . |
| `yes` | `bool` | `True` | Tự động xác nhận lời nhắc khi dùng trong chương trình và CI. |
| `add_disclaimer` | `bool` | `False` | Thêm tuyên bố miễn trừ trách nhiệm về dịch máy vào Markdown và notebook đã dịch. |
| `translations_dir` | `str \| None` | `None` | Thư mục đầu ra bản dịch văn bản tùy chỉnh. Đường dẫn tương đối được tính từ từng thư mục gốc. |
| `output` | `str \| Path \| None` | `None` | Bí danh của `translations_dir`. |
| `image_dir` | `str \| None` | `None` | Thư mục đầu ra hình ảnh đã dịch tùy chỉnh. Đường dẫn tương đối được tính từ từng thư mục gốc. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Nhiều thư mục gốc dùng chung các tùy chọn đầu ra. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Các cặp `(root_dir, translations_dir)` tường minh. Được ưu tiên hơn `root_dirs`. |
| `repo_url` | `str \| None` | `None` | URL kho lưu trữ được dùng khi tạo hướng dẫn về bảng ngôn ngữ README. |
| `glossaries` | `Iterable[str] \| None` | `None` | Các thuật ngữ trong bảng thuật ngữ cần giữ nguyên khi dịch. Các thuật ngữ trùng lặp và để trống được chuẩn hóa. |
| `dry_run` | `bool` | `False` | Ước tính khối lượng dịch và xem trước hành vi di chuyển mà không ghi tệp. |
| `concurrency` | `int` | `1` | Số lượng tệp văn bản đồng thời tối đa/bản dịch ngôn ngữ trong mỗi giai đoạn. Phải là số nguyên dương; không thay đổi mức độ đồng thời của hình ảnh. |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | Tên triển khai Azure tùy chọn và ngân sách áp dụng cho toàn bộ lượt chạy để khôi phục các đoạn Markdown. |
| `include` | `Iterable[str] \| None` | `None` | Bao gồm các đường dẫn nguồn khớp với bất kỳ mẫu glob nào được cung cấp. |
| `exclude` | `Iterable[str] \| None` | `None` | Loại trừ các đường dẫn nguồn khớp với bất kỳ mẫu glob nào được cung cấp. Cây đầu ra đã phân giải luôn bị loại trừ nếu nằm bên trong nguồn. |
| `context` | `str \| None` | `None` | Hướng dẫn thuật ngữ và văn phong được áp dụng sau các quy tắc cú pháp bắt buộc. |
| `context_file` | `str \| Path \| None` | `None` | Tệp UTF-8 chứa ngữ cảnh dịch. Khi `context` cũng được đặt, nội dung tệp sẽ được nối thêm sau nội dung đó. |
| `progress_callback` | `Callable \| None` | `None` | Nhận các đối tượng `co-op.translation.event.v1` . |
| `json_events_path` | `str \| Path \| None` | `None` | Ghi các sự kiện tiến độ dưới dạng NDJSON. Tắt trong lần chạy thử. |
| `plan_json_path` | `str \| Path \| None` | `None` | Ghi một `co-op.translation.plan.v1` kế hoạch, kể cả trong lần chạy thử. |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | Bộ điều hợp lưu trữ tùy chọn cho đường cơ sở đã chấp nhận và ứng viên, dùng cho các cập nhật Markdown tăng dần. Nếu bỏ qua, hành vi xử lý toàn bộ tệp hiện tại vẫn được giữ nguyên. |

## Tham số đánh giá

`run_review` cố ý mô phỏng `run_translation` chữ ký khi có thể, để quy trình tự động có thể chuyển đổi giữa quy trình dịch và đánh giá với ít nhánh điều kiện nhất.

| Tham số | Kiểu | Mặc định | Mục đích |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | Các thư mục ngôn ngữ đích cần đánh giá. Chấp nhận chuỗi phân tách bằng dấu cách và các đối tượng có thể lặp. `"all"` đánh giá mọi ngôn ngữ bản dịch được phát hiện. |
| `root_dir` | `str` | `"."` | Thư mục gốc dự án cho một đích đánh giá. Bị bỏ qua khi `root_dirs` hoặc `groups` được cung cấp. |
| `markdown` | `bool` | `False` | Bao gồm các tệp nguồn Markdown và MDX. |
| `notebook` | `bool` | `False` | Bao gồm các tệp nguồn notebook Jupyter. |
| `images` | `bool` | `False` | Dành riêng để tương thích với các tùy chọn dịch. Tham chiếu liên kết đến hình ảnh được kiểm tra từ Markdown. |
| `translations_dir` | `str \| None` | `None` | Thư mục đầu ra bản dịch văn bản tùy chỉnh. Đường dẫn tương đối được tính từ từng thư mục gốc. |
| `include` | `Iterable[str] \| None` | `None` | Bao gồm các đường dẫn nguồn khớp với bất kỳ mẫu glob nào được cung cấp. |
| `exclude` | `Iterable[str] \| None` | `None` | Loại trừ các đường dẫn nguồn khớp với bất kỳ mẫu glob nào được cung cấp. Cây đầu ra lồng bên trong được tự động loại trừ. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Nhiều thư mục gốc dùng chung các tùy chọn đầu ra. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Các cặp `(root_dir, translations_dir)` tường minh. Được ưu tiên hơn `root_dirs`. |
| `changed_from` | `str \| None` | `None` | Git ref dùng để giới hạn đánh giá chỉ ở các tệp nguồn đã thay đổi. |
| `readme_only` | `bool` | `False` | Chỉ đánh giá `README.md` trong mỗi thư mục gốc nguồn. Nếu thiếu README nguồn, sẽ phát sinh `ValueError`. |
| `output_format` | `str` | `"text"` | Định dạng đầu ra đánh giá. Các giá trị được hỗ trợ là `"text"`, `"github"`, và `"json"`. |
| `fail_on_warnings` | `bool` | `False` | Xem cảnh báo là lỗi, ngoài các lỗi thông thường. |
| `debug` | `bool` | `False` | Bật ghi nhật ký gỡ lỗi. |
| `save_logs` | `bool` | `False` | Lưu các tệp nhật ký mức DEBUG trong thư mục gốc `logs/` . |

Nếu không đặt mục nào trong số `markdown`, `notebook`, hoặc `images` API sẽ đánh giá Markdown, notebook và các tham chiếu liên kết hình ảnh nếu phù hợp. Việc đánh giá không gọi nhà cung cấp LLM và không yêu cầu khóa API.

Đầu ra đánh giá JSON sử dụng `co-op.translation.verification.v1`. Nội dung này báo cáo
các tệp nguồn và ngôn ngữ đã phân giải, trạng thái và số lượng vấn đề, các giá trị boolean cho
tính mới của nguồn, cấu trúc Markdown, mức độ đầy đủ có vẻ đạt yêu cầu, các ký tự
được bảo vệ và liên kết, tiếp theo là các bản ghi vấn đề có cấu trúc. Việc phát hiện khối bị thiếu,
khối trùng lặp và văn xuôi đáng ngờ chưa được dịch sử dụng các phương pháp phỏng đoán
xác định. Những kiểm tra này gắn cờ các khả năng hư hỏng hoặc thiếu sót; chúng không đo lường
độ chính xác ngôn ngữ hay chất lượng văn phong.

## Yêu cầu cấu hình

Các API dịch sử dụng nhà cung cấp cần được cấu hình trước khi dịch:

- Dịch Markdown và notebook yêu cầu nhà cung cấp LLM. Hãy cấu hình Azure OpenAI, OpenAI hoặc Anthropic.
- Dịch hình ảnh sử dụng [nhà cung cấp hình ảnh đã cấu hình](configuration.md#azure-ai-vision).
- `run_translation` thực hiện kiểm tra kết nối cơ bản trước khi bắt đầu dịch dự án.
- Các API có hỗ trợ tác tử `start_*_agent_translation` và `finish_*_agent_translation` không gọi nhà cung cấp LLM của Co-op Translator. Ứng dụng máy chủ hoặc tác tử MCP dịch các đoạn đã chuẩn bị.
- `rewrite_markdown_paths`, `rewrite_notebook_paths`, và `run_review` có tính xác định và không yêu cầu thông tin xác thực của nhà cung cấp.

Các biến Azure OpenAI bắt buộc:

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Các biến OpenAI bắt buộc:

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

Các biến Anthropic bắt buộc:

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` và `ANTHROPIC_MAX_TOKENS` là tùy chọn. Microsoft Agent Framework là ứng dụng khách mô hình mặc định cho tất cả nhà cung cấp kể từ Co-op Translator 0.22.0. Vẫn có thể tạm thời chọn Semantic Kernel bằng `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`, nhưng thao tác này sẽ phát cảnh báo ngừng hỗ trợ; xem [cấu hình](configuration.md#model-client-backend) để biết kế hoạch loại bỏ theo từng giai đoạn.

Hình ảnh mặc định sử dụng [GPT-6.1 Terra trên Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Để thay vào đó sử dụng OCR riêng, hãy cấu hình Document Intelligence Read như sau.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` có tính xác định và không yêu cầu cấu hình LLM hoặc Azure AI Vision.

## Ghi chú về hành vi

- Các API dịch nội dung giữ riêng việc dịch và viết lại đường dẫn dự án. Hãy gọi `rewrite_markdown_paths` hoặc `rewrite_notebook_paths` một cách tường minh khi cần điều chỉnh các liên kết tương đối theo dự án trong nội dung đã dịch cho vị trí đích.
- Các API điều phối dự án bổ sung hành vi cấp dự án xung quanh việc dịch nội dung, bao gồm khám phá tệp, ghi tệp, viết lại đường dẫn, siêu dữ liệu, dọn dẹp và tuyên bố miễn trừ tùy chọn.
- `run_translation` in tiến độ và bản tóm tắt ước tính thông qua cùng một trình báo cáo dựa trên Rich được CLI sử dụng. Đầu ra không tương tác sẽ chuyển sang văn bản thuần.
- `dry_run=True` tính toán ước tính bằng các bản cập nhật README ảo, nhưng không ghi README hoặc các tệp bản dịch.
- `groups` được xử lý tuần tự. Một ước tính tổng hợp duy nhất được in trước khi bắt đầu công việc.
- Khi chọn dịch hình ảnh, nếu thiếu cấu hình Vision thì sẽ phát sinh lỗi trước khi bắt đầu dịch.
- Các thư mục ngôn ngữ hiện có dựa trên bí danh sẽ được phát hiện và có thể được chuyển sang tên thư mục ngôn ngữ chuẩn trong quá trình chạy.
- `run_review` báo lỗi khi thiếu tệp đã dịch, thiếu siêu dữ liệu bản dịch hoặc siêu dữ liệu đã lỗi thời, frontmatter Markdown không hợp lệ, khối mã/được phân định và JSON của notebook đã dịch không hợp lệ.
- `run_review` mặc định cảnh báo khi thiếu đích liên kết Markdown hoặc hình ảnh cục bộ.

## Luồng gọi nội bộ

API ủy quyền cho cùng một phần triển khai cốt lõi mà CLI sử dụng:

Dịch:

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`, hoặc `translate_image_content` để dịch trong bộ nhớ.
2. `co_op_translator.api.translation.rewrite_markdown_paths` hoặc `rewrite_notebook_paths` để hậu xử lý đường dẫn một cách tường minh.
3. `co_op_translator.api.translation.run_translation` để điều phối toàn bộ dự án.
4. `co_op_translator.config.Config`, `LLMConfig`, và `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. Các mixin dịch dự án chuyên biệt cho Markdown, notebook và hình ảnh.
8. Các trình dịch Markdown, notebook, văn bản và hình ảnh trong `co_op_translator.core`.

Rà soát:

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. Các bước kiểm tra xác định trong `co_op_translator.review.checks`

Các lớp sau hữu ích cho người bảo trì, nhưng không được xuất dưới dạng API ổn định cấp gói.

| Lớp | Mô-đun | Trách nhiệm |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | Điều phối việc dịch ở cấp dự án, quản lý thư mục, chuẩn hóa siêu dữ liệu theo từng ngôn ngữ và ủy quyền cho các trình dịch Markdown, notebook và hình ảnh. |
| `TranslationManager` | `co_op_translator.core.project.translation` | Thực hiện xử lý tệp bất đồng bộ cho Markdown, notebook, hình ảnh, phát hiện nội dung lỗi thời và cập nhật siêu dữ liệu bản dịch. |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | Điều phối việc đọc tệp Markdown, dịch nội dung, viết lại đường dẫn, siêu dữ liệu, tuyên bố miễn trừ và ghi tệp. |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | Điều phối việc đọc tệp notebook, dịch các ô Markdown, viết lại đường dẫn, siêu dữ liệu, tuyên bố miễn trừ và ghi tệp. |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | Điều phối việc khám phá hình ảnh nguồn, dịch hình ảnh, đường dẫn đầu ra, siêu dữ liệu và ghi tệp. |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | Tìm các cặp Markdown đã dịch, đánh giá chất lượng bản dịch và đọc siêu dữ liệu độ tin cậy cho quy trình sửa chữa các bản dịch có độ tin cậy thấp. |
| `ReviewRunner` | `co_op_translator.review.runner` | Điều phối các bước kiểm tra rà soát xác định trên các tệp nguồn, ngôn ngữ đích và thư mục gốc bản dịch đã cấu hình. |
| `ReviewTarget` | `co_op_translator.review.targets` | Mô tả thư mục gốc nguồn và thư mục đầu ra bản dịch được rà soát cho thư mục gốc đó. |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | Phát hiện các thư mục ngôn ngữ bí danh cũ và chuẩn bị kế hoạch di chuyển sang thư mục chuẩn BCP 47. |
| `Config` | `co_op_translator.config.base_config` | Tải các tệp `.env` và kiểm tra xem các nhà cung cấp LLM bắt buộc và Vision tùy chọn đã được cấu hình hay chưa. |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | Tự động phát hiện Azure OpenAI, OpenAI hoặc Anthropic, xác thực các biến môi trường bắt buộc và chạy kiểm tra kết nối nhà cung cấp. |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | Phát hiện nhà cung cấp hình ảnh được chọn và chạy kiểm tra kết nối để dịch hình ảnh. |