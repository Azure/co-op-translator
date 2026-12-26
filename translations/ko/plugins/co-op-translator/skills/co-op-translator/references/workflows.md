# 워크플로 명령

프로젝트의 Python 환경에서 소스 루트를 기준으로 명령을 실행하고,
루트를 명시적으로 지정하지 않는 한 예시 언어를
사용자가 선택한 언어로 바꾸세요.

## 저장소 번역 및 동기화

기본 `translations/<lang>/` 레이아웃의 Markdown 및 노트북에 대해서는:

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

다음만 사용하세요 `-md` 노트북이 범위에 포함되지 않는 경우에만. 콘텐츠 유형 플래그를 지정하지 않으면,
번역에 이미지가 포함되며 Vision 구성이 필요합니다.
검토 CLI는 Markdown과 노트북을 함께 검사합니다. 더 좁은 범위로 검토하려면 `run_review` 와 함께
명시적 유형을 사용하세요. 오류를 발견하면 검토 과정에서 0이 아닌 종료
상태를 반환하거나 Python을 통해 `RuntimeError` 을 발생시킵니다. 실행 실패로 간주하기 전에
보고된 문제를 확인하세요.

두 번째 명령은 공급자를 호출하고 파일을 씁니다. 일반적인 오케스트레이션에서는
README 언어 표 업데이트, 기존 언어 폴더 마이그레이션,
고아 번역 정리도 수행할 수 있습니다. 최종 diff를 확인하세요. `-y` 대화형
프롬프트를 제거하지만 사용자의 권한을 확장하지는 않습니다.

구조화된 진행 상황에는 `co-op.translation.event.v1`을 사용합니다. `type`, `stage_key`,
`language`, `current_path`, `completed`와 `total` 가 있으면 확인하세요. 개수는
단계별로 집계됩니다. 오류와 최종 검토를 확인하고 마지막 이벤트만 보지 마세요.
`--dry-run` 이벤트 파일을 쓰지 않습니다.

사용자 지정 레이아웃에는 공개 API를 사용하세요. 이 방법은 최신
CLI 출력 디렉터리 플래그에 의존하지 않고 작동합니다:

```python
from co_op_translator.api import run_review, run_translation

settings = dict(
    language_codes="ko ja",
    root_dir="./docs",
    translations_dir="i18n",
    markdown=True,
)
run_translation(**settings, dry_run=True)
# After checking the preview, run these in the same environment:
run_translation(**settings, json_events_path="translation-events.ndjson")
run_translation(**settings, dry_run=True)
run_review(**settings)
```

사용자 지정 레이아웃은 주의 깊게 검토하세요. 진단 도구에서 생성된 번역을
소스 파일로 취급한다면, 개수를 해석하기 전에 파일 검색 및 제외 설정을 확인하세요.
검토를 통과시키려고 번역을 삭제하거나 경고 범주 전체를 억제하지 마세요.

기존 MCP의 경우 `run_translation` 동일한 설정으로
`dry_run=true`하세요. 이미 승인된 작업을 실행하려면 `dry_run=false` 와
`confirm_write=true`를 확인하세요: `ok`, `error`, 그리고 `events`를 사용하세요 `run_review`
이후에. 도구 이름에는 호스트별 네임스페이스가 사용될 수 있습니다.

## 에이전트 지원 Markdown

공개 Python API와 MCP는 동일한 prepare/finish 계약을 사용합니다. Python에서는
작업과 번역된 청크를 UTF-8 JSON으로 저장하세요. 별도의 명령에서 상태를 공유해야 한다면 소스 검색 경로 밖에
저장해야 합니다. 작업 상태를 셸 프로세스 간에 메모리에만
보관하지 마세요.

```python
from co_op_translator.api import (
    start_markdown_agent_translation,
    finish_markdown_agent_translation,
)

job = start_markdown_agent_translation(
    document=source_text,
    language_code="ko",
    source_path="docs/guide.md",
)
# Read job["chunks"]. Translate each chunk["source"] using chunk["prompt"].
# Keep every placeholder exactly as returned. Use chunk["id"] as chunk_id.
translated_chunks = [
    {"chunk_id": chunk_id, "translated_text": translated_text}
    for chunk_id, translated_text in completed_translations
]
result = finish_markdown_agent_translation(job, translated_chunks)
# Inspect result["warnings"], then use result["content"].
```

`source_text` 및 `completed_translations` 위에 있는 것은 호스트 에이전트가 제공한 원본 및 실제
번역입니다. 자동 공급자 반복 처리가 아닙니다. 대상 경로에서 상대 경로가 변경되면
저장하기 전에 호출하고, 다시 작성된 코드 예제를 확인하세요: `rewrite_markdown_paths`
저장하기 전에 호출하고 다시 작성된 코드 예제를 확인하세요:

```python
from co_op_translator.api import rewrite_markdown_paths

content = rewrite_markdown_paths(
    result["content"],
    source_path="docs/guide.md",
    target_path="translations/ko/docs/guide.md",
    policy={
        "language_code": "ko",
        "root_dir": ".",
        "translations_dir": "translations",
        "translation_types": ["markdown"],
    },
)
```

MCP를 사용할 때는 완전한 원본 `job` 및 번역된 청크를
`finish_markdown_agent_translation`로 보낸 다음 반환된 `content`.

## 에이전트 지원 노트북

를 사용하고 `start_notebook_agent_translation(notebook, language_code, source_path)` 와
`finish_notebook_agent_translation(job, translated_chunks)` 를 대신 사용하세요. 반환된 Markdown 셀 청크를 번역하세요.
셀 ID, 코드, 출력, 실행 횟수 및 노트북 메타데이터를 보존하세요. 변경된 경로에는
변경된 경로에는 `rewrite_notebook_paths` 를 사용하세요.
finish 결과는 JSON 문자열을 `result["notebook"]`에 저장합니다. Markdown
은 `result["content"]`를 확인하고, 노트북 `result["warnings"]`JSON을 구문 분석한 다음
Markdown이 아닌 셀을 원본과 비교하세요.

## 구성 및 최신 참고 자료

기존 구성을 사용하세요. 저장소 배치 작업에는 Azure OpenAI, OpenAI 또는 Anthropic 자격 증명이 필요하며, 이미지 텍스트에는 Azure AI Vision도 필요합니다. 위의 호스트 에이전트 모드에서는
이 공급자 자격 증명을 사용하지 않습니다.
위의 호스트 에이전트 모드에서는 해당 공급자 자격 증명을 사용하지 않습니다.

- [공급자 구성](https://azure.github.io/co-op-translator/configuration/)
- [Python API](https://azure.github.io/co-op-translator/api/)
- [MCP 설정 및 도구](https://azure.github.io/co-op-translator/mcp/)
- [CLI 참고 자료](https://azure.github.io/co-op-translator/cli/)

동작이 다를 경우 설치된 버전의 도움말과 다음 참고 자료를 확인하세요.