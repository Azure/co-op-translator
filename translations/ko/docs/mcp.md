# MCP 서버

Co-op Translator에는 에이전트, 편집기 및 MCP 호환 클라이언트를 위한 Model Context Protocol 서버가 포함되어 있습니다.

기본 로컬 설정에서는 사용자가 별도의 서버를 직접 실행해 두지 않습니다. MCP 클라이언트를 구성하면 클라이언트가 필요할 때 Co-op Translator 도구를 `co-op-translator-mcp` 를 통해 자동으로 `stdio` 시작합니다.

CLI, Python API, MCP 중에서 선택하려면 먼저 [워크플로 선택](workflows.md).

에이전트나 편집기에서 Co-op Translator를 직접 호출하도록 하려면 MCP를 사용하세요:

| 사용자 목표 | MCP 도구 |
| --- | --- |
| Markdown 문서, 노트북 또는 이미지 하나 번역 | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| 호스트 에이전트 모델을 사용해 Markdown 또는 노트북 콘텐츠 번역 | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| 출력 경로를 선택한 후 번역된 Markdown 또는 노트북 링크 다시 작성 | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| CLI처럼 전체 저장소 번역 | `run_translation`, `translate_project` |
| LLM 자격 증명 없이 번역된 출력 검토 | `run_review` |
| 기능 및 환경 상태 확인 | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

MCP 서버는 다음에 문서화된 것과 동일한 공개 Python API를 래핑합니다: [Python API](api.md). 공급자 기반 도구는 CLI 및 Python API와 동일하게 구성된 공급자를 사용합니다. 에이전트 지원 도구는 MCP 호스트 에이전트가 번역할 청크를 준비한 다음 Co-op Translator를 사용해 최종 Markdown 또는 노트북을 재구성합니다.

## 1단계: Co-op Translator 설치 및 구성

MCP 클라이언트가 사용할 Python 환경에 Co-op Translator를 설치하세요:

```bash
pip install co-op-translator
```

이 저장소에서 로컬 개발을 하는 경우 패키지를 편집 가능 모드로 설치하세요:

```bash
pip install -e .
```

MCP 클라이언트에서 사용할 번역 모드를 선택하세요:

| 모드 | 용도 | 자격 증명 |
| --- | --- | --- |
| 공급자 기반 | Co-op Translator가 호출 `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`또는 `run_translation`. | 번역하려면 Azure OpenAI, OpenAI 또는 Anthropic이 필요합니다. 이미지 번역에는 이미지 공급자도 필요합니다. |
| 에이전트 지원 | MCP 호스트 에이전트가 반환된 청크를 번역 `start_markdown_agent_translation` 또는 `start_notebook_agent_translation`. | Markdown 또는 노트북 청크에는 Co-op Translator LLM 공급자 자격 증명이 필요하지 않습니다. 이미지 번역은 아직 에이전트 지원 모드에서 제공되지 않습니다. |

Codex 또는 Claude Code와 같은 에이전트 내에서 Markdown 또는 노트북 번역을 시작하려면 에이전트 지원 모드부터 사용하세요. Co-op Translator가 구성된 공급자를 직접 호출하도록 하거나 이미지를 번역하거나 CLI처럼 저장소 수준 번역을 수행하려는 경우에는 공급자 기반 모드를 사용하세요.

공급자 기반 워크플로를 위해 공급자를 하나 구성하세요:

```bash
# Azure OpenAI
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"

# Or OpenAI
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"

# Or Anthropic
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

이미지 번역은 기본적으로 [Azure OpenAI의 GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai)를 사용합니다. 대신 별도의 OCR을 사용하려면 다음과 같이 Document Intelligence Read를 구성하세요.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! 참고
    에이전트 지원 모드는 현재 Markdown 및 노트북 Markdown 셀을 지원합니다. 이미지 번역은 선택한 이미지 공급자를 사용하는 공급자 기반 이미지 파이프라인을 계속 사용합니다.

## 2단계: MCP 클라이언트 구성

일반적인 로컬 `stdio` 설정에서는 MCP 클라이언트 구성에 Co-op Translator를 추가하세요. 클라이언트가 프로세스를 자동으로 시작하고 중지합니다.

설치된 패키지 구성:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "co-op-translator-mcp",
      "args": []
    }
  }
}
```

Windows의 소스 체크아웃 구성:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "C:\\Users\\you\\dev\\co-op-translator\\.venv\\Scripts\\python.exe",
      "args": ["-m", "co_op_translator.mcp.server"],
      "cwd": "C:\\Users\\you\\dev\\co-op-translator"
    }
  }
}
```

macOS 또는 Linux의 소스 체크아웃 구성:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "/Users/you/dev/co-op-translator/.venv/bin/python",
      "args": ["-m", "co_op_translator.mcp.server"],
      "cwd": "/Users/you/dev/co-op-translator"
    }
  }
}
```

MCP 클라이언트 구성을 변경한 후에는 클라이언트를 다시 시작하거나 새로고침하여 새 서버를 검색할 수 있게 하세요.

## 3단계: 클라이언트에서 서버 확인

MCP 클라이언트에 사용 가능한 도구 목록을 표시하도록 요청하거나 먼저 읽기 전용 도우미 중 하나를 호출하세요:

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

먼저 확인할 항목:

| 도구 | 확인할 사항 |
| --- | --- |
| `get_api_overview` | 서버에 연결할 수 있는지 확인하고 사용 가능한 워크플로를 표시합니다. |
| `list_supported_languages` | 패키지에 포함된 언어 데이터를 불러올 수 있는지 확인합니다. |
| `get_configuration_status` | 비밀 값을 노출하지 않고 LLM 및 Vision 공급자의 사용 가능 여부를 확인합니다. |

## 4단계: 워크플로 선택

### 개별 파일 또는 문서 번역

MCP 클라이언트가 이미 문서 콘텐츠 또는 이미지 경로를 가지고 있고 Co-op Translator가 구성된 번역 공급자를 호출해야 하는 경우 공급자 기반 콘텐츠 도구를 사용하세요.

Markdown의 경우:

1. 호출 `translate_markdown_content` 와 함께 `document`, `language_code`및 선택적으로 `source_path`.
2. 번역된 결과를 Co-op Translator 출력 레이아웃에 기록할 경우 호출 `rewrite_markdown_paths`.
3. 클라이언트가 최종 결과를 기록하거나 반환하도록 합니다 `content`.

노트북의 경우:

1. 호출 `translate_notebook_content` 노트북 JSON 및 `language_code`.
2. 호출 `rewrite_notebook_paths` 번역된 노트북 링크를 대상 경로에 맞게 조정해야 하는 경우.
3. 최종 노트북 JSON을 기록하거나 반환합니다.

이미지의 경우:

1. 호출 `translate_image_content` 와 함께 `image_path`, `language_code`및 선택적 `root_dir` 또는 `fast_mode`.
2. 반환된 결과를 읽고 `data_base64` 그리고 `mime_type`.
3. 가 `output_path` 제공되면 번역된 이미지도 해당 경로에 저장됩니다.

콘텐츠 도구는 프로젝트 검색, 메타데이터 업데이트, 고지문 추가 또는 자동 경로 재작성을 수행하지 않습니다. Co-op Translator LLM 공급자 자격 증명 없이 호스트 에이전트가 Markdown 또는 노트북 청크를 번역하도록 하려면 아래의 에이전트 지원 워크플로를 사용하세요.

### 호스트 에이전트 모델로 번역

Co-op Translator용 LLM 공급자를 구성하는 대신 코딩 도우미와 같은 MCP 호스트 에이전트가 번역된 텍스트를 생성하도록 하려면 에이전트 지원 도구를 사용하세요.

채팅 기반 MCP 클라이언트에서는 일반적으로 도구 JSON을 직접 작성할 필요가 없습니다. 에이전트에게 에이전트 지원 워크플로를 사용하도록 요청하세요:

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

노트북에서도 같은 방식을 사용하세요:

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

MCP 클라이언트가 서버 프롬프트를 지원하는 경우 다음을 사용해 `agent_assisted_markdown_translation_prompt` 클라이언트가 동일한 워크플로 지침을 불러오게 하세요.

Markdown의 경우:

1. 호출 `start_markdown_agent_translation` 와 함께 `document`, `language_code`및 선택적으로 `source_path`.
2. 청크 지침을 따라 호스트 에이전트에서 반환된 각 청크를 번역합니다 `prompt`.
3. 호출 `finish_markdown_agent_translation` 원본 `job` 및 번역된 청크와 함께 `chunk_id` 및 `translated_text`.
4. 콘텐츠를 번역된 대상 경로에 기록할 경우 호출 `rewrite_markdown_paths`.

노트북의 경우:

1. 호출 `start_notebook_agent_translation` 노트북 JSON 및 `language_code`.
2. 호스트 에이전트에서 반환된 각 청크를 번역합니다.
3. 호출 `finish_notebook_agent_translation` 원본 `job` 및 번역된 청크와 함께.
4. 호출 `rewrite_notebook_paths` 번역된 노트북 링크를 대상 경로에 맞게 조정해야 하는 경우.

에이전트 지원 도구는 Co-op Translator에서 구성된 LLM 공급자를 호출하지 않습니다. 반환된 청크를 번역하는 작업은 호스트 에이전트가 담당합니다. Co-op Translator는 Markdown 청크 분할, 자리 표시자 보존, frontmatter 재구성, 노트북 셀 교체 및 번역 후 정규화를 처리합니다.

### 전체 저장소 번역

다음을 사용하세요: `run_translation` 사용자가 Co-op Translator가 다음처럼 동작하기를 원하는 경우 `translate` CLI.

저장소 번역은 기본적으로 다음을 사용하므로 `dry_run=true` 에이전트가 파일을 변경하기 전에 범위를 확인할 수 있습니다:

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

결과에는 `run_translation` 버전이 지정된 `events` 배열이 포함되어 있으며, 여기에는
`co-op.translation.event.v1` 진행 이벤트가 들어 있습니다. MCP 클라이언트는 캡처된 콘솔 텍스트를
등의 필드를 `type`, `stage_key`, `completed`, `total`및 `current_path` 대신
구문 분석해야 합니다. 다음을 전달하면 `json_events_path` 이 이벤트도
NDJSON 파일에 기록합니다.

쓰기 작업을 허용하려면 호출자가 다음 두 항목을 모두 설정해야 합니다: `dry_run=false` 및 `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` 은 다음에 대한 호환성 별칭으로 제공됩니다: `run_translation`.

### 번역된 출력 검토

다음을 사용하세요: `run_review` LLM 또는 Vision 자격 증명 없이 결정론적 검사를 수행하는 경우:

!!! 참고 "베타"
    MCP는 베타 `run_review` API를 제공합니다. 읽기 전용 검토 워크플로에는 안전하지만, 검토 검사와 이슈 스키마는 변경될 수 있습니다.

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

결과에는 캡처된 텍스트 출력과 가능한 경우 구조화된 검토 요약이 포함됩니다.

## 수동 서버 실행

수동 실행은 주로 디버깅 또는 장기 실행 서버처럼 작동하는 전송 방식에 사용됩니다.

기본 stdio 서버 디버깅:

```bash
co-op-translator-mcp
```

소스 체크아웃에서 실행:

```bash
python -m co_op_translator.mcp.server
```

장기 실행 HTTP 또는 SSE 서버 실행:

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

로컬 편집기 및 에이전트 통합에는 2단계의 클라이언트 관리 `stdio` 구성을 사용하는 것이 좋습니다.

## 도구

| 도구 | 용도 | 파일 쓰기 |
| --- | --- | --- |
| `translate_markdown_content` | Markdown 문자열을 번역합니다. | 아니요 |
| `translate_notebook_content` | 노트북 JSON의 Markdown 셀을 번역합니다. | 아니요 |
| `translate_image_content` | 이미지 하나의 텍스트를 번역하고 base64 이미지 데이터를 반환합니다. | 선택 사항이며, 다음이 `output_path` 제공된 경우에만 해당 |
| `start_markdown_agent_translation` | Co-op Translator LLM 자격 증명 없이 호스트 에이전트가 번역할 Markdown 청크를 준비합니다. | 아니요 |
| `finish_markdown_agent_translation` | 호스트 에이전트가 번역한 청크에서 Markdown을 재구성합니다. | 아니요 |
| `start_notebook_agent_translation` | 호스트 에이전트가 번역할 노트북 Markdown 셀 청크를 준비합니다. | 아니요 |
| `finish_notebook_agent_translation` | 호스트 에이전트가 번역한 청크에서 노트북 JSON을 재구성합니다. | 아니요 |
| `rewrite_markdown_paths` | 번역된 대상에 맞게 Markdown 본문 및 frontmatter 경로를 다시 작성합니다. | 아니요 |
| `rewrite_notebook_paths` | 노트북 Markdown 셀 안의 경로를 다시 작성합니다. | 아니요 |
| `run_translation` | CLI처럼 프로젝트 수준 번역을 실행합니다. | 다음과 같은 경우 예 `dry_run=false` 및 `confirm_write=true` |
| `translate_project` | 다음에 대한 호환성 별칭 `run_translation`. | 다음과 같은 경우 예 `dry_run=false` 및 `confirm_write=true` |
| `run_review` | 결정론적 검토 검사를 실행합니다. | 아니요 |
| `get_configuration_status` | 비밀을 노출하지 않고 구성된 LLM 및 Vision 공급자를 보고합니다. | 아니요 |
| `list_supported_languages` | 지원되는 대상 언어 코드를 나열합니다. | 아니요 |
| `get_api_overview` | 사용 가능한 MCP 워크플로와 도구를 설명합니다. | 아니요 |

## 리소스

| 리소스 URI | 용도 |
| --- | --- |
| `co-op://api` | 워크플로 및 도구의 JSON 개요. |
| `co-op://supported-languages` | 지원되는 언어 코드의 JSON 목록. |
| `co-op://configuration` | 비밀 정보가 없는 공급자 사용 가능 여부 JSON 요약. |

## 프롬프트

| 프롬프트 | 용도 |
| --- | --- |
| `translate_markdown_document_prompt` | 콘텐츠 번역과 선택적 경로 재작성을 MCP 클라이언트가 수행하도록 안내합니다. |
| `agent_assisted_markdown_translation_prompt` | Co-op Translator LLM 공급자 자격 증명 없이 호스트 에이전트가 Markdown을 번역하도록 MCP 클라이언트를 안내합니다. |
| `translate_repository_prompt` | 먼저 시험 실행을 수행하는 저장소 번역을 MCP 클라이언트가 수행하도록 안내합니다. |

## 복사해 붙여넣을 수 있는 예제

Markdown 콘텐츠 번역:

```json
{
  "tool": "translate_markdown_content",
  "arguments": {
    "document": "# Hello\n\nWelcome to the course.",
    "language_code": "ko",
    "source_path": "docs/guide.md"
  }
}
```

번역된 Markdown 링크 다시 작성:

```json
{
  "tool": "rewrite_markdown_paths",
  "arguments": {
    "content": "[Setup](../setup.md)\n\n![Hero](images/hero.png)",
    "source_path": "docs/guide.md",
    "target_path": "translations/ko/docs/guide.md",
    "policy": {
      "language_code": "ko",
      "root_dir": ".",
      "translations_dir": "translations",
      "translated_images_dir": "translated_images",
      "translation_types": ["markdown", "images"]
    }
  }
}
```

호스트 에이전트 모델로 Markdown 번역:

```json
{
  "tool": "start_markdown_agent_translation",
  "arguments": {
    "document": "# Hello\n\nUse `pip install` to get started.",
    "language_code": "ko",
    "source_path": "docs/guide.md"
  }
}
```

호스트 에이전트가 반환된 각 청크를 번역한 후, 전체 `job` 객체를 사용해 작업을 완료합니다. 이 객체는 다음이 반환합니다: `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

저장소 번역 미리보기:

```json
{
  "tool": "run_translation",
  "arguments": {
    "language_codes": "ko",
    "root_dir": ".",
    "markdown": true,
    "dry_run": true
  }
}
```

## 문제 해결

| 문제 | 시도할 방법 |
| --- | --- |
| MCP 클라이언트에서 다음을 찾을 수 없음 `co-op-translator-mcp`. | Python 실행 파일의 절대 경로를 사용하고 `["-m", "co_op_translator.mcp.server"]` 소스 체크아웃 구성을 사용하세요. |
| 서버가 목록에 표시되지만 번역이 실패합니다. | 호출 `get_configuration_status` 하고 LLM 공급자를 사용할 수 있는지 확인하세요. |
| 공급자 자격 증명 없이 Markdown 또는 노트북을 번역하고 싶습니다. | 다음을 사용하세요: `start_markdown_agent_translation` / `finish_markdown_agent_translation` 또는 이에 해당하는 노트북 도구를 사용해 호스트 에이전트가 청크를 번역하게 하세요. |
| 이미지 번역이 실패합니다. | 선택한 이미지 공급자 자격 증명을 확인하고 호출하세요: `get_configuration_status`. |
| 저장소 번역에서 파일이 기록되지 않습니다. | 설정 `dry_run=false` 및 `confirm_write=true` 은 사용자의 명시적 승인 후에만 설정하세요. |
| 클라이언트 구성 변경 사항이 표시되지 않습니다. | MCP 클라이언트를 다시 시작하거나 새로고침하세요. |

## 안전 관련 참고 사항

- MCP 도구 호출은 호스트 애플리케이션이 제어하는 모델에 의해 실행되므로 저장소 번역은 기본적으로 시험 실행 모드입니다.
- 전체 저장소 번역은 많은 파일을 생성, 업데이트 또는 제거할 수 있습니다. 설정하기 전에 사용자의 명시적 승인을 받으세요 `confirm_write=true`.
- 구성 상태 도구는 API 키, 엔드포인트 또는 기타 비밀 값을 반환하지 않습니다.
- 이미지 번역은 base64 이미지 데이터를 반환합니다. 이미지가 크면 도구 응답도 커질 수 있습니다.
- 에이전트 지원 도구는 소스 청크와 프롬프트를 MCP 호스트로 전송합니다. 사용자가 해당 호스트의 에이전트 모델로 보내도 괜찮다고 여기는 콘텐츠에만 이 도구를 사용하세요.