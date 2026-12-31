# Python API

안정적인 공개 Python API는 다음에서 내보냅니다 `co_op_translator.api`. 대부분의 통합에서는 다음 워크플로 중 하나를 사용합니다:

| 시나리오 | 사용할 경우 | 주요 API |
| --- | --- | --- |
| 개별 파일 또는 문서 번역 | 애플리케이션이 소스 콘텐츠를 읽고, Co-op Translator를 호출해 번역한 다음, 결과를 저장할 위치를 결정합니다. | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| 호스트 에이전트 번역을 위한 콘텐츠 준비 | MCP 호스트 또는 애플리케이션 모델이 청크를 번역하고, Co-op Translator가 청크 분할과 재구성을 처리합니다. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| 전체 저장소 번역 | Python API가 CLI처럼 동작하며 파일 검색, 출력 경로, 메타데이터, 정리 및 쓰기를 처리하도록 하려는 경우입니다. | `run_translation` |

다음 하위 수준 모듈 대부분은 `core`, `config`, `review`및 `utils` 이 API 진입점에서 사용하는 구현 세부 정보입니다.

MCP 클라이언트는 다음을 통해 동일한 공개 API를 사용합니다 [MCP Server](mcp.md). Python을 직접 호출할 때는 이 페이지를 사용하고, 에이전트나 편집기에 Co-op Translator를 제공할 때는 MCP 가이드를 사용하세요. CLI, Python API, MCP 중에서 선택하려면 다음 문서부터 살펴보세요 [워크플로 선택](workflows.md).

## 처음 API를 사용하는 흐름

Python 코드에서 Co-op Translator를 호출하려면 여기서 시작하세요:

1. 에 설명된 대로 LLM 제공자를 구성하세요 [구성](configuration.md), 호스트 에이전트 번역을 위해 Markdown 또는 노트북 청크만 준비하는 경우는 예외입니다.
2. 애플리케이션이 파일 I/O를 관리하는지 결정합니다.
3. 애플리케이션에서 개별 파일을 읽고 쓰는 경우 콘텐츠 API를 사용합니다.
4. 를 사용하여 `run_translation` Co-op Translator가 CLI처럼 저장소를 처리하도록 합니다.
5. 번역 후 자동화에서 결정론적 검사가 필요한 경우 `run_review` 를 사용합니다.

| 목표 | 먼저 사용할 API |
| --- | --- |
| Markdown 문자열 또는 파일 하나 번역 | `translate_markdown_content` |
| 노트북 페이로드 하나 번역 | `translate_notebook_content` |
| 이미지 하나 번역 | `translate_image_content` |
| 호스트 에이전트가 Markdown 또는 노트북 청크를 번역하도록 하기 | `start_markdown_agent_translation` 또는 `start_notebook_agent_translation` |
| 출력 경로를 선택한 후 번역된 링크 다시 쓰기 | `rewrite_markdown_paths` 또는 `rewrite_notebook_paths` |
| 전체 저장소 번역 | `run_translation` |
| 번역된 출력 검토 | `run_review` |

## 시나리오 1: 개별 파일 또는 문서 번역

이미 파일, 편집기 버퍼, 노트북 페이로드, MCP 요청 또는 사용자 지정 파이프라인 입력이 있는 경우 이 워크플로를 사용합니다. 파일 I/O는 코드에서 관리합니다:

1. 소스 콘텐츠를 읽습니다.
2. 콘텐츠 번역 API를 호출합니다.
3. 번역된 콘텐츠를 프로젝트 번역 폴더에 쓸 경우 경로 재작성 API를 선택적으로 호출합니다.
4. 애플리케이션에서 결과를 저장하거나 반환합니다.

콘텐츠 번역 API는 프로젝트를 검색하거나, 메타데이터를 쓰거나, 면책 조항을 추가하거나, 링크를 자동으로 다시 쓰지 않습니다.

### Markdown 파일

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

번역된 Markdown을 Co-op Translator 프로젝트 레이아웃에 두지 않을 경우 다음을 생략하고 `rewrite_markdown_paths` 번역된 문자열을 바로 저장합니다.

### 노트북 파일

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

`translate_notebook_content` 은 Markdown 셀을 번역하고 Markdown이 아닌 셀은 그대로 유지합니다. 경로 재작성은 Markdown 셀에만 적용됩니다.

### 이미지 파일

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

`translate_image_content` 은 소스 이미지를 읽고 렌더링된 `PIL.Image.Image`을 반환합니다. 번역된 이미지 메타데이터는 쓰지 않습니다.

## 시나리오 2: 전체 저장소 번역

Python API가 다음과 같이 동작하게 하려면 이 워크플로를 사용합니다 `translate` CLI. `run_translation` 는 지원되는 파일을 검색하고, 선택된 콘텐츠 유형을 번역하며, 경로를 다시 쓰고, 출력 파일을 작성하고, 메타데이터를 업데이트하며, 정리와 같은 번역 유지 관리 작업을 수행합니다.

`run_translation` 은 프로젝트 오케스트레이션에 권장되는 진입점입니다. `translate_project` 은 동일한 동작을 하는 호환성 별칭으로 내보냅니다.

현재 저장소의 Markdown 파일을 한국어와 일본어로 번역합니다:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

특정 프로젝트 루트의 노트북만 번역합니다:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

파일을 쓰지 않고 번역 분량을 미리 확인합니다:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

에이전트 실행을 위해 명시적인 소스, 출력, 검색 및 컨텍스트 설정을 사용합니다:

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

`source` 및 `output` 은 다음의 별칭입니다 `root_dir` 및 `translations_dir`.
공유 경로 확인기는 소스 안에 중첩된 출력 디렉터리를 자동으로 제외합니다. 컨텍스트 문자열이나 UTF-8 컨텍스트 파일은
필수 구문 보존 규칙 다음에,
소스 콘텐츠 앞에 삽입됩니다.

각 번역 단계에서 텍스트 파일을 동시에 번역합니다:

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` 은 양의 정수여야 하며 기본값은 `1`입니다. 이는 동시에 실행되는
파일/언어 작업 수를 제한하며, 오래된 번역과 README 전용 언어도 포함합니다.
이미지는 기존 동시성 설정을 유지하고, 루트와 그룹은 계속
순차적으로 실행됩니다. 제공자의 할당량에 맞는 제한을 선택하세요. 이는
분당 요청 수를 제한하는 기능이 아닙니다. 작업이 순서와 다르게 완료되더라도 결과는 입력된
파일/언어 쌍과 계속 연결됩니다.

통합용 구조화된 진행 이벤트를 기록합니다:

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

이벤트는 버전이 지정된 스키마를 사용합니다 `co-op.translation.event.v1`. 통합에서는
및 `type` 와 같은 안정적인 필드에 의존해야 하며, `stage_key`사용자에게 표시되는
콘솔 텍스트나 `stage_label`에 의존해서는 안 됩니다. 모든 이벤트에는 `schema`, `type`,
`run_id`및 `timestamp`이 포함되고, 유형별 필드에는 파일과 언어,
재시도 블록과 시도 횟수, 단계 진행률, 예상치, 최종 번역 및 실패
건수가 포함됩니다. 이벤트에는 제공자 인증 정보, 프롬프트 또는
번역된 문서 내용이 포함되지 않습니다.

가 `plan_json_path` 설정되면 계획은 다음을 사용합니다
`co-op.translation.plan.v1`. 확인된 경로, 포함 및 제외 패턴, 언어, 신규
파일,/오래된 파일,/현재 파일-언어 쌍, 예상치 및
제공자 액세스가 필요한지 여부를 기록합니다. 여러 루트가 포함된 계획에는 `plans`
루트별 레코드 배열이 포함됩니다.

한 번의 호출로 여러 콘텐츠 루트를 번역합니다:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

번역 결과를 명시적인 출력 그룹에 작성합니다:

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

언어별로 중첩된 하위 디렉터리를 포함하려면 언어별 자리 표시자를 사용합니다:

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

다음 중 어느 것도 `markdown`, `notebook`, 또는 `images` 설정하지 않으면 API는 지원되는 모든 유형인 Markdown, 노트북, 이미지를 번역합니다.

<a id="configure-markdown-recovery-models"></a>

**Markdown 복구 모델 구성**

Python 번역 실행에 사용할 기본 모델과 복구 모델을 선택하려면 처음 구성된 Azure OpenAI 리소스의 배포 이름을 전달합니다.
기본 배포가 청크의 출력 검사를 두 번 통과하지 못하면 Co-op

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

Translator는 해당 청크에 복구 배포를 한 번 사용합니다. 번역기가
청크의 시작 부분을 확인했다면 누락된 부분만 전송합니다. 호출 예산은
이 실행의 모든 파일과 그룹에 걸쳐 적용됩니다. 여러 언어를
요청하면 예산이 균등하게 분배되며, 추가 호출이 있다면 요청
순서에 따라 할당됩니다. 언어 수가 예산보다 많으면 실행에 예산이
남아 있는 동안 각 언어가 한 번씩 호출될 수 있습니다.
실행에 예산이 남아 있는 동안 각 언어는 한 번의 호출을 사용할 수 있습니다.

링크 또는 코드 배치 검증이 실패하면 재시도 시 편집 가능한
텍스트 조각을 번역하고, 원본 Markdown에서 다시 조립한 다음 결과를 검증합니다.
Markdown 모델 라우팅을 명시하면 검증 과정에서 각 줄에 있는 보호된 링크 및
코드 마커의 원래 순서를 유지하고 해당 마커 밖에 새로 추가된
Markdown 코드를 거부합니다.

### 번역 상태 제공자를 사용해 승인된 사람의 편집 내용 보존

기본적으로 Co-op Translator는 파일 단위로 작업을 재개합니다. 소스 해시가 일치하는
완료된 파일은 건너뛰고, 실패한 파일은 다음 실행에서 다시 시도합니다.
Markdown 소스가 오래된 경우 번역된 파일 전체를 다시 생성합니다.
블록 단위로 저장된 재개 상태는 현재 사용할 수 없습니다. 호스팅
통합은 선택적으로 다음을 전달하여 `TranslationStateProvider` 변경되지 않은 소스 블록의 사람 편집 내용을 보존할 수 있습니다.
제공자는 마지막으로 승인된 소스-대상 쌍을 제공하고 새

후보를 기록합니다. 승인 여부는 통합 측에서 결정해야 합니다. 예를 들어/번역 풀 리퀘스트가 병합된 후 승인할 수 있습니다:
유효한 승인 기준선이 있는 Markdown 파일의 경우 Co-op Translator는
최상위 Markdown 블록을 정렬합니다. 변경되지 않은 소스 블록은 사람이 편집한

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

내용을 포함해 현재 번역 블록을 재사용하고, 변경되거나 추가된 소스 블록은
번역을 위해 전송하며, 삭제된 소스 블록은 제거합니다. 정렬이 모호하거나,
대상 구조가 변경되었거나, 블록 번역이 유효하지 않거나, 기준선이
없으면 Co-op Translator는 기존의 전체 파일
번역 경로로 안전하게 대체합니다.
이 API는 문서 번역 상태를 저장하며, 문서 간 구문 또는
세그먼트 번역 메모리는 저장하지 않습니다. 현재는 Markdown 프로젝트

번역에 적용됩니다. 노트북과 이미지의 동작은 변경되지 않습니다.
를 전달하면
전체 재생성을 요청합니다. `update=True`
하나 이상의 파일을 번역할 수 없는 경우

프로젝트 워크플로가 완료된 뒤 `run_translation` 를 발생시키며,
`PartialTranslationError` 누락된 출력을 성공적인 실행으로 보고하지 않습니다. 해당 객체의
및 `translated`, `failed`,
필드에는 부분 결과가 기록됩니다. 통합에서는 실패한 파일의 이전 승인된 번역 상태를 `errors` 유지해야 합니다.
번역된 출력 검토

## 는 LLM 또는 Vision 인증 정보 없이 결정론적 번역 검사를 실행합니다.

`run_review` 참고: “베타”

!!! 는 베타 버전의 결정론적 검토 API입니다. 모델 제공자를 호출하거나 파일을 작성하지는 않지만, 검사 및 이슈 스키마는 변경될 수 있습니다.
    `run_review` README 전용 번역 후에는 검토에도 동일한 범위를 사용합니다:

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

각 구성된 소스 루트 아래의

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` 만 검토하며, `README.md` 사용자 지정
및 출력 디렉터리도 포함합니다. 그 외 문서와 중첩된 `groups` README 파일은 제외됩니다. 소스 README가 없으면
이 발생하고, 실패한 `ValueError`번역 검사는
을 발생시킵니다. `RuntimeError`.

기준 ref와 비교해 변경된 파일만 검토하고 GitHub 스타일 출력을 인쇄합니다:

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

## 복사해 바로 사용할 수 있는 API 예제

파일을 쓰지 않고 Markdown 콘텐츠를 번역합니다:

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

Markdown 번역은 모델로 텍스트를 보내기 전에 펜스형, 들여쓰기형 및 인라인 코드, HTTP(S) URL,
GitHub 프래그먼트 대상, Markdown 링크 및 이미지 대상과
`href`/`src` HTML 속성을 보호합니다. 표시되는 링크
레이블, HTML 텍스트 및 주변 산문은 번역할 수 있습니다. 환경
변수 이름, 셸 명령, 파일 경로 및 프로그래밍 식별자는 코드
구간 안에 넣거나, 명시적인 보존 지침을 다음을 통해 제공하세요 `context` 또는
`context_file`.

Markdown 링크를 번역하고 다시 씁니다:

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

Python에서 저장소를 번역합니다:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

여러 루트를 번역합니다:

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

용어집 용어를 보존합니다:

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

## 공개 진입점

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

## 콘텐츠 번역 API

콘텐츠 번역 API는 편집기 확장 프로그램, MCP 도구, 노트북 처리기 또는 사용자 지정 파이프라인처럼 메모리에 이미 콘텐츠가 있는 통합을 위한 것입니다.

| 함수 | 입력 | 출력 | 파일 I/O | 참고 |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | 아니요 | 비동기. Markdown 콘텐츠만 번역합니다. 링크를 다시 쓰거나, 메타데이터를 쓰거나, 면책 조항을 추가하지 않습니다. |
| `translate_notebook_content` | 노트북 JSON `str` 또는 `dict` | 노트북 JSON `str` | 아니요 | 비동기. Markdown 셀을 번역하고 Markdown이 아닌 셀은 그대로 유지합니다. 링크를 다시 쓰거나, 메타데이터를 쓰거나, 면책 조항을 추가하지 않습니다. |
| `translate_image_content` | 이미지 경로 | `PIL.Image.Image` | 원본 이미지만 읽습니다 | 동기식입니다. 이미지 텍스트를 추출하고 번역한 다음 렌더링된 이미지를 반환합니다. 번역된 이미지 메타데이터는 저장하지 않습니다. |

`translate_markdown_content` 및 `translate_notebook_content` 선택적 `source_path` 옵션을 통해 전달합니다. 경로는 번역기에 컨텍스트로 전달되며, 번역 후 프로젝트별 경로 재작성은 호출자가 담당합니다.

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

동일한 옵션을 딕셔너리로 전달할 수도 있습니다:

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## 에이전트 지원 번역 API

에이전트 지원 API는 Co-op Translator에서 구성된 LLM 공급자를 호출하지 않습니다. 호스트 에이전트가 번역할 Markdown 또는 노트북 청크를 준비한 다음, 번역된 청크에서 최종 콘텐츠를 재구성합니다.

| 함수 | 용도 |
| --- | --- |
| `start_markdown_agent_translation` | 청크, 프롬프트, 재구성 상태가 포함된 독립 실행형 Markdown 작업을 반환합니다. |
| `finish_markdown_agent_translation` | 작업과 호스트 에이전트가 번역한 청크에서 Markdown을 재구성합니다. |
| `start_notebook_agent_translation` | 호스트 에이전트 번역을 위한 Markdown 셀 청크가 포함된 노트북 작업을 반환합니다. |
| `finish_notebook_agent_translation` | 코드 셀, 출력 및 메타데이터를 보존하면서 노트북 JSON을 재구성합니다. |

이 워크플로는 주로 MCP 호스트를 위한 것입니다. Co-op Translator가 공급자 호출을 관리하는 프로덕션 저장소 번역이 필요하다면 다음을 사용하세요: `translate_markdown_content`, `translate_notebook_content`또는 `run_translation`.

## 경로 재작성 API

경로 재작성 API는 번역을 수행하지 않습니다. 호출자가 원본 경로, 번역된 대상 경로 및 프로젝트 레이아웃을 파악한 후 링크와 프런트매터 경로를 업데이트합니다.

| 함수 | 범위 | 참고 |
| --- | --- | --- |
| `rewrite_markdown_paths` | Markdown 본문 및 프런트매터 | 번역된 대상에 맞춰 Markdown 링크와 지원되는 프런트매터 경로 필드를 재작성합니다. |
| `rewrite_notebook_paths` | 노트북 JSON의 Markdown 셀 | 각 Markdown 셀에 Markdown 경로 재작성을 적용하고, Markdown이 아닌 셀은 변경하지 않습니다. |

인수는 `policy` 다음 필드가 포함된 딕셔너리일 수 있습니다:

| 필드 | 필수 | 용도 |
| --- | --- | --- |
| `language_code` | 예 | 대상 언어 코드. 예: `"ko"` 또는 `"pt-BR"`. |
| `root_dir` | 아니요 | 단일 번역 대상의 원본 프로젝트 루트. 기본값은 `"."`. |
| `translations_dir` | 아니요 | 텍스트 번역 출력 디렉터리. 기본값은 `translations` 아래의 `root_dir`. |
| `translated_images_dir` | 아니요 | 번역된 이미지 출력 디렉터리. 기본값은 `translated_images` 아래의 `root_dir`. |
| `translation_types` | 아니요 | 사용할 번역 유형. 기본값은 Markdown, 노트북 및 이미지입니다. |
| `lang_subdir` | 아니요 | 각 언어 폴더 아래의 선택적 하위 디렉터리입니다. |

## 프로젝트 번역 매개변수

| 매개변수 | 유형 | 기본값 | 용도 |
| --- | --- | --- | --- |
| `language_codes` | `str` | 필수 | 공백으로 구분된 대상 언어 코드. 예: `"ko ja fr"`, 또는 `"all"`. 별칭 코드는 표준 BCP 47 값으로 정규화됩니다. |
| `root_dir` | `str` | `"."` | 단일 번역 대상의 프로젝트 루트입니다. 다음이 지정된 경우 무시됩니다: `root_dirs` 또는 `groups` . |
| `source` | `str \| Path \| None` | `None` | 단일 번역 대상에서 다음의 별칭입니다: `root_dir` . |
| `update` | `bool` | `False` | 선택한 언어의 기존 번역을 삭제하고 다시 만듭니다. |
| `images` | `bool` | `False` | 다음을 사용하는 이미지 번역을 포함합니다: [구성된 공급자](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | Markdown 번역을 포함합니다. |
| `notebook` | `bool` | `False` | Jupyter 노트북 번역을 포함합니다. |
| `debug` | `bool` | `False` | 디버그 로깅을 활성화합니다. |
| `save_logs` | `bool` | `False` | DEBUG 수준 로그 파일을 루트 `logs/` 디렉터리 아래에 저장합니다. |
| `yes` | `bool` | `True` | 프로그래밍 방식 및 CI 사용 시 프롬프트에 자동으로 확인합니다. |
| `add_disclaimer` | `bool` | `False` | 번역된 Markdown과 노트북에 기계 번역 고지문을 추가합니다. |
| `translations_dir` | `str \| None` | `None` | 사용자 지정 텍스트 번역 출력 디렉터리입니다. 상대 경로는 각 루트를 기준으로 확인합니다. |
| `output` | `str \| Path \| None` | `None` | 다음의 별칭입니다: `translations_dir`. |
| `image_dir` | `str \| None` | `None` | 사용자 지정 번역 이미지 출력 디렉터리입니다. 상대 경로는 각 루트를 기준으로 확인합니다. |
| `root_dirs` | `Iterable[str] \| None` | `None` | 동일한 출력 설정을 공유하는 여러 루트입니다. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | 명시적 `(root_dir, translations_dir)` 쌍입니다. 다음보다 우선 적용됩니다: `root_dirs`. |
| `repo_url` | `str \| None` | `None` | README 언어 표 안내를 렌더링할 때 사용하는 저장소 URL입니다. |
| `glossaries` | `Iterable[str] \| None` | `None` | 번역 중 보존할 용어집 용어입니다. 중복 용어와 빈 용어는 정규화됩니다. |
| `dry_run` | `bool` | `False` | 파일을 쓰지 않고 번역량을 추정하고 마이그레이션 동작을 미리 확인합니다. |
| `concurrency` | `int` | `1` | 각 단계에서 동시에 처리할 최대 텍스트 파일/언어 번역 수입니다. 양의 정수여야 하며 이미지 동시성은 변경하지 않습니다. |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | 선택적 Azure 배포 이름과 Markdown 청크 복구를 위한 전체 실행 예산입니다. |
| `include` | `Iterable[str] \| None` | `None` | 제공된 글로브 패턴 중 하나와 일치하는 원본 경로를 포함합니다. |
| `exclude` | `Iterable[str] \| None` | `None` | 제공된 글로브 패턴과 일치하는 원본 경로를 제외합니다. 확인된 출력 트리가 원본 아래에 중첩된 경우 항상 제외됩니다. |
| `context` | `str \| None` | `None` | 필수 구문 규칙을 적용한 후 적용되는 용어 및 스타일 지침입니다. |
| `context_file` | `str \| Path \| None` | `None` | 번역 컨텍스트가 담긴 UTF-8 파일입니다. 다음도 설정된 경우: `context` 파일 내용은 그 뒤에 추가됩니다. |
| `progress_callback` | `Callable \| None` | `None` | 다음을 받습니다: `co-op.translation.event.v1` 객체입니다. |
| `json_events_path` | `str \| Path \| None` | `None` | 진행 이벤트를 NDJSON으로 기록합니다. 드라이 런 중에는 비활성화됩니다. |
| `plan_json_path` | `str \| Path \| None` | `None` | 다음을 기록합니다: `co-op.translation.plan.v1` 드라이 런 중에도 계획을 기록합니다. |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | 증분 Markdown 업데이트를 위한 선택적 승인 기준 및 후보 영속성 어댑터입니다. 생략하면 기존 전체 파일 동작이 유지됩니다. |

## 검토 매개변수

`run_review` 의도적으로 가능한 경우 `run_translation` 시그니처와 일치하도록 하여, 자동화가 번역 및 검토 워크플로 간에 최소한의 분기만으로 전환할 수 있습니다.

| 매개변수 | 유형 | 기본값 | 용도 |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | 검토할 대상 언어 폴더입니다. 공백으로 구분된 문자열과 반복 가능한 값이 허용됩니다. `"all"` 발견된 모든 번역 언어를 검토합니다. |
| `root_dir` | `str` | `"."` | 단일 검토 대상의 프로젝트 루트입니다. 다음이 지정된 경우 무시됩니다: `root_dirs` 또는 `groups` . |
| `markdown` | `bool` | `False` | Markdown 및 MDX 원본 파일을 포함합니다. |
| `notebook` | `bool` | `False` | Jupyter 노트북 원본 파일을 포함합니다. |
| `images` | `bool` | `False` | 번역 옵션과의 호환성을 위해 예약되어 있습니다. 이미지 링크 참조는 Markdown에서 확인합니다. |
| `translations_dir` | `str \| None` | `None` | 사용자 지정 텍스트 번역 출력 디렉터리입니다. 상대 경로는 각 루트를 기준으로 확인합니다. |
| `include` | `Iterable[str] \| None` | `None` | 제공된 글로브 패턴 중 하나와 일치하는 원본 경로를 포함합니다. |
| `exclude` | `Iterable[str] \| None` | `None` | 제공된 글로브 패턴과 일치하는 원본 경로를 제외합니다. 중첩된 출력 트리는 자동으로 제외됩니다. |
| `root_dirs` | `Iterable[str] \| None` | `None` | 동일한 출력 설정을 공유하는 여러 루트입니다. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | 명시적 `(root_dir, translations_dir)` 쌍입니다. 다음보다 우선 적용됩니다: `root_dirs`. |
| `changed_from` | `str \| None` | `None` | 검토를 변경된 원본 파일로 제한하는 데 사용할 Git 참조입니다. |
| `readme_only` | `bool` | `False` | 다음 항목만 검토합니다: `README.md` 각 원본 루트 아래에 해당합니다. 원본 README가 없으면 `ValueError`. |
| `output_format` | `str` | `"text"` | 검토 출력 형식입니다. 지원되는 값은 `"text"`, `"github"`, 및 `"json"`. |
| `fail_on_warnings` | `bool` | `False` | 오류 외에 경고도 실패로 처리합니다. |
| `debug` | `bool` | `False` | 디버그 로깅을 활성화합니다. |
| `save_logs` | `bool` | `False` | DEBUG 수준 로그 파일을 루트 `logs/` 디렉터리 아래에 저장합니다. |

다음 중 어느 것도 `markdown`, `notebook`, 또는 `images` 설정되지 않으면 API는 Markdown, 노트북 및 해당되는 경우 이미지 링크 참조를 검토합니다. 검토는 LLM 공급자를 호출하지 않으며 API 키도 필요하지 않습니다.

JSON 검토 출력은 `co-op.translation.verification.v1`를 사용합니다. 다음을 보고합니다:
확인된 원본 파일 및 언어, 상태 및 문제 수, 다음에 대한 부울 값:
원본 최신성, Markdown 구조, 완전성 추정, 보호된
리터럴 및 링크, 이어서 구조화된 문제 레코드입니다. 누락 블록,
중복 블록 및 번역되지 않은 것으로 의심되는 산문 탐지는 결정론적
휴리스틱을 사용합니다. 이러한 검사는 손상이나 누락 가능성을 표시하지만
언어적 정확성이나 문체 품질을 측정하지는 않습니다.

## 구성 요구 사항

공급자를 사용하는 번역 API는 번역 전에 공급자 구성이 필요합니다:

- Markdown 및 노트북 번역에는 LLM 공급자가 필요합니다. Azure OpenAI, OpenAI 또는 Anthropic을 구성하세요.
- 이미지 번역은 다음을 사용합니다: [구성된 이미지 공급자](configuration.md#azure-ai-vision).
- `run_translation` 프로젝트 번역을 시작하기 전에 경량 연결 검사를 수행합니다.
- 에이전트 지원 `start_*_agent_translation` 및 `finish_*_agent_translation` API는 Co-op Translator의 LLM 공급자를 호출하지 않습니다. 호스트 애플리케이션 또는 MCP 에이전트가 준비된 청크를 번역합니다.
- `rewrite_markdown_paths`, `rewrite_notebook_paths`, 및 `run_review` 는 결정론적이며 공급자 자격 증명이 필요하지 않습니다.

필수 Azure OpenAI 변수:

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

필수 OpenAI 변수:

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

필수 Anthropic 변수:

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` 및 `ANTHROPIC_MAX_TOKENS` 는 선택 사항입니다. Co-op Translator 0.22.0부터 Microsoft Agent Framework가 모든 공급자의 기본 모델 클라이언트입니다. Semantic Kernel은 다음을 사용해 임시로 계속 선택할 수 있지만: `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`, 이렇게 하면 사용 중단 경고가 표시됩니다. 단계별 제거 계획은 다음을 참조하세요: [구성](configuration.md#model-client-backend) .

이미지의 기본값은 [Azure OpenAI의 GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai)입니다. 별도의 OCR을 사용하려면 다음과 같이 Document Intelligence Read를 구성하세요.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` 결정적이며 LLM 또는 Azure AI Vision 구성이 필요하지 않습니다.

## 동작 참고 사항

- 콘텐츠 번역 API는 번역과 프로젝트 경로 재작성을 별도로 처리합니다. 다음을 호출하거나 `rewrite_markdown_paths` 또는 `rewrite_notebook_paths` 번역된 콘텐츠의 프로젝트 상대 링크를 대상 위치에 맞게 조정해야 하는 경우 명시적으로 호출하세요.
- 프로젝트 오케스트레이션 API는 파일 검색, 쓰기, 경로 재작성, 메타데이터, 정리 및 선택적 면책 문구를 포함해 콘텐츠 번역에 프로젝트 동작을 추가합니다.
- `run_translation` CLI에서 사용하는 것과 동일한 Rich 기반 리포터를 통해 진행 상황과 예상치 요약을 출력합니다. 비대화형 출력은 일반 텍스트로 대체됩니다.
- `dry_run=True` 가상 README 업데이트를 사용해 예상치를 계산하지만 README나 번역 파일은 기록하지 않습니다.
- `groups` 순차적으로 처리됩니다. 작업을 시작하기 전에 통합 예상치 하나를 출력합니다.
- 이미지 번역을 선택했는데 Vision 구성이 누락된 경우, 번역을 시작하기 전에 오류가 발생합니다.
- 기존 별칭 기반 언어 폴더를 감지하며 실행의 일부로 표준 언어 폴더 이름으로 마이그레이션할 수 있습니다.
- `run_review` 번역된 파일 누락, 번역 메타데이터 누락 또는 오래된 메타데이터, 잘못된 Markdown frontmatter,/코드 펜스, 번역된 노트북 JSON의 유효성 오류가 있으면 실패합니다.
- `run_review` 기본적으로 누락된 로컬 Markdown 링크 대상과 이미지 링크 대상을 경고로 보고합니다.

## 내부 호출 경로

API는 CLI에서 사용하는 것과 동일한 핵심 구현에 위임합니다:

번역:

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`, 또는 `translate_image_content` 메모리 내 번역에 사용합니다.
2. `co_op_translator.api.translation.rewrite_markdown_paths` 또는 `rewrite_notebook_paths` 명시적 경로 후처리에 사용합니다.
3. `co_op_translator.api.translation.run_translation` 전체 프로젝트 오케스트레이션에 사용합니다.
4. `co_op_translator.config.Config`, `LLMConfig`, 그리고 `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. Markdown, 노트북 및 이미지용 집중 프로젝트 번역 믹스인.
8. 다음에 있는 Markdown, 노트북, 텍스트 및 이미지 번역기 `co_op_translator.core`.

검토:

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. 다음에 있는 결정적 검사 `co_op_translator.review.checks`

다음 클래스는 유지 관리 담당자에게 유용하지만 패키지 수준의 안정 API로 내보내지지는 않습니다.

| 클래스 | 모듈 | 역할 |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | 프로젝트 수준 번역, 디렉터리 관리, 언어별 메타데이터 정규화, Markdown·노트북·이미지 번역기 위임을 조정합니다. |
| `TranslationManager` | `co_op_translator.core.project.translation` | Markdown, 노트북, 이미지, 오래된 항목 감지 및 번역 메타데이터 업데이트를 위한 비동기 파일 처리를 수행합니다. |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | Markdown 파일 읽기, 콘텐츠 번역, 경로 재작성, 메타데이터, 면책 문구 및 쓰기를 오케스트레이션합니다. |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | 노트북 파일 읽기, Markdown 셀 번역, 경로 재작성, 메타데이터, 면책 문구 및 쓰기를 오케스트레이션합니다. |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | 원본 이미지 검색, 이미지 번역, 출력 경로, 메타데이터 및 쓰기를 오케스트레이션합니다. |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | 번역된 Markdown 쌍을 찾고, 번역 품질을 평가하며, 신뢰도가 낮은 번역을 수정하는 워크플로를 위해 신뢰도 메타데이터를 읽습니다. |
| `ReviewRunner` | `co_op_translator.review.runner` | 원본 파일, 대상 언어 및 구성된 번역 루트 전반의 결정적 검토 검사를 조정합니다. |
| `ReviewTarget` | `co_op_translator.review.targets` | 원본 루트와 해당 루트에 대해 검토하는 번역 출력 디렉터리를 설명합니다. |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | 기존 별칭 언어 폴더를 감지하고 표준 BCP 47 폴더 마이그레이션 계획을 준비합니다. |
| `Config` | `co_op_translator.config.base_config` | 불러오는 `.env` 파일을 확인하고 필수 LLM 및 선택적 Vision 공급자가 구성되어 있는지 검사합니다. |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | Azure OpenAI, OpenAI 또는 Anthropic을 자동 감지하고 필수 환경 변수를 검증한 뒤 공급자 연결 검사를 실행합니다. |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | 선택된 이미지 공급자를 감지하고 이미지 번역을 위한 연결 검사를 실행합니다. |