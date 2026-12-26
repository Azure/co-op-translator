# 워크플로 선택

Co-op Translator는 CLI, Python API, MCP 서버의 세 가지 방식으로 사용할 수 있습니다. 세 가지 방식은 동일한 번역 기능을 제공하지만, 각각 서로 다른 워크플로에 적합합니다.

어디서 시작할지 결정할 때 이 페이지를 참고하세요.

**번역을 직접 수정하는 경우:** 기본 CLI 및 Actions 워크플로는 변경된 원본 파일 전체를 다시 번역하므로, 해당 파일에서 직접 작성한 표현이 덮어써질 수 있습니다. 업데이트를 수락하기 전에 diff를 검토하세요. 수락한 편집 내용을 Markdown 블록 수준에서 보존하려면 선택 사항인 [Python API 번역 상태 공급자](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## 빠른 선택

| 원하는 작업 | 사용할 도구 | 여기서 시작 |
| --- | --- | --- |
| 터미널에서 저장소를 번역하거나 검토 | CLI | [CLI 참조](cli.md) |
| Python 스크립트, 서비스, 노트북 또는 CI 작업에 번역 기능 추가 | Python API | [Python API](api.md) |
| AI 에이전트가 저장소 문서를 번역하거나 동기화하도록 설정 | 에이전트 스킬 | [AI 에이전트 워크플로](agents.md) |
| 편집기 또는 MCP 호환 클라이언트에서 번역 도구 호출 | MCP 서버 | [MCP 서버](mcp.md) |
| 앱에서 이미 불러온 Markdown 문서, 노트북 또는 이미지 한 개 번역 | Python API 또는 MCP 서버 | [Python API](api.md) 또는 [MCP 서버](mcp.md) |
| 표준 출력 폴더 및 메타데이터를 사용해 저장소 전체 번역 | CLI 또는 `run_translation` | [CLI 참조](cli.md) 또는 [Python API](api.md) |

## CLI를 사용할 경우

사람이나 CI 작업이 셸에서 저장소 번역을 진행한다면 CLI를 선택하세요.

Co-op Translator가 프로젝트 파일을 검색하고, 번역 결과를 만들고, 프로젝트 구조를 보존하고, 메타데이터를 업데이트하고, 검토 명령을 실행하도록 하려면 CLI가 가장 직접적인 방법입니다.

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -md -nb
co-op-review -l "ko"
migrate-links -l "ko" --dry-run
```

이 예제는 Markdown과 노트북을 번역합니다. 추가하세요 `-img` 을 구성한 후에만 [이미지 공급자](configuration.md#azure-ai-vision). Markdown만 처음 실행하려면 다음을 따르세요: [첫 번역](first-translation.md).

다음과 같은 경우에 적합합니다.

- 터미널에서 저장소를 번역합니다.
- CI 또는 릴리스 워크플로에 반복 가능한 명령이 필요합니다.
- 프로젝트 검색, 출력 경로, 메타데이터, 정리 및 검토 기능이 기본 제공되기를 원합니다.
- Python 코드를 작성하는 것보다 명령 인터페이스를 선호합니다.

## Python API를 사용할 경우

직접 작성한 코드가 워크플로를 제어해야 한다면 Python API를 선택하세요.

API는 애플리케이션, 자동화 스크립트, 노트북, 서비스 및 사용자 지정 파이프라인에 유용합니다. 개별 파일에 저수준 콘텐츠 번역 API를 호출하거나, CLI에서 사용하는 것과 동일한 저장소 수준 오케스트레이션을 실행할 수 있습니다.

Markdown 문서 한 개를 번역하고 저장 위치를 지정합니다.

```python
import asyncio
from pathlib import Path

from co_op_translator.api import rewrite_markdown_paths, translate_markdown_content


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
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten, encoding="utf-8")


asyncio.run(main())
```

Python에서 저장소 번역을 실행합니다.

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    notebook=True,
    images=False,
    dry_run=True,
)
```

다음과 같은 경우에 적합합니다.

- 애플리케이션이 이미 파일, 버퍼, 노트북 또는 이미지 바이트를 읽습니다.
- 사용자 지정 검증, 저장, 로깅, 재시도 또는 승인 절차가 필요합니다.
- 저장소 전체를 처리하지 않고 문서, 노트북 또는 이미지 한 개를 번역하려고 합니다.
- 저장소 번역이 필요하지만 셸 명령 대신 Python 자동화를 사용하려고 합니다.

## MCP 서버를 사용할 경우

에이전트, 편집기 또는 MCP 호환 클라이언트에서 Co-op Translator 도구를 호출해야 한다면 MCP 서버를 선택하세요.

일반적인 로컬 설정에서는 사용자가 서버를 직접 실행해 두지 않습니다. MCP 클라이언트가 도구가 필요할 때 `co-op-translator-mcp` 를 `stdio` 시작합니다.

에이전트가 처리할 수 있는 사용자 요청 예시:

- "이 Markdown 파일을 한국어로 번역하고 링크를 올바르게 유지해 줘."
- "에이전트 지원 MCP 워크플로를 사용해 이 Markdown 파일을 한국어로 번역하고, 번역할 청크에는 자체 모델을 사용해 줘."
- "이 노트북을 한국어로 번역하고 코드 셀을 보존한 다음, Co-op Translator MCP를 사용해 노트북을 재구성해 줘."
- "이 이미지의 텍스트를 일본어로 번역하고 결과를 저장해 줘."
- "저장소를 스페인어로 번역하는 드라이런을 실행하고 무엇이 변경될지 알려 줘."
- "한국어 번역 결과가 최신 상태인지 검토해 줘."

Markdown과 노트북의 경우 MCP는 두 가지 모드로 작동할 수 있습니다.

| 모드 | 사용 시점 | 주요 도구 |
| --- | --- | --- |
| 에이전트 지원 | MCP 호스트 에이전트가 자체 모델로 청크를 번역해야 하며, Co-op Translator LLM 공급자 자격 증명은 사용하지 않습니다. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| 공급자 사용 | Co-op Translator가 Azure OpenAI, OpenAI 또는 Anthropic을 직접 호출해야 합니다. | `translate_markdown_content`, `translate_notebook_content` |

MCP 공급자 사용 Markdown 도구 호출 형식:

```json
{
  "tool": "translate_markdown_content",
  "arguments": {
    "document": "# Setup\n\nInstall Co-op Translator first.",
    "language_code": "ko",
    "options": {
      "source_path": "docs/setup.md"
    }
  }
}
```

MCP 이미지 도구 호출 형식:

```json
{
  "tool": "translate_image_content",
  "arguments": {
    "image_path": "assets/architecture.png",
    "language_code": "ko",
    "output_path": "translated_images/ko/assets/architecture.png"
  }
}
```

MCP를 통한 저장소 번역은 기본적으로 드라이런으로 실행됩니다.

```json
{
  "tool": "run_translation",
  "arguments": {
    "language_codes": ["ko"],
    "translate_markdown": true,
    "translate_notebooks": true,
    "translate_images": false,
    "dry_run": true
  }
}
```

다음과 같은 경우에 적합합니다.

- 에이전트나 편집기에서 자연어 번역 워크플로를 사용하려고 합니다.
- 호스트 에이전트 모델이 준비된 청크를 번역하는 Markdown 또는 노트북 번역을 원합니다.
- 저장소 전체가 아닌 선택한 콘텐츠를 에이전트가 번역하기를 원합니다.
- 저장소 전체를 기록하기 전에 승인 단계를 두고 싶습니다.
- Markdown, 노트북, 이미지, 검토 및 경로 재작성 도구를 제공하는 단일 인터페이스를 원합니다.

## 함께 사용하는 방법

사람이 저장소를 번역할 때는 CLI를 기본으로 사용하는 것이 가장 좋습니다. 코드가 워크플로를 담당한다면 Python API가 가장 적합합니다. 에이전트나 편집기가 워크플로를 담당한다면 MCP 서버가 가장 적합합니다.

세 가지 방식 모두 동일한 공개 Co-op Translator API를 사용하므로, CLI로 시작하고 나중에 Python으로 자동화한 다음 에이전트 기반 워크플로가 필요할 때 동일한 기능을 MCP 클라이언트에 제공할 수 있습니다.