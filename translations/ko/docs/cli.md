# CLI 참조

Co-op Translator는 다음 명령줄 진입점을 설치합니다:

- `translate`
- `evaluate`
- `migrate-links`
- `co-op-review`
- `co-op-translator-mcp`

명령은 `translate`, `evaluate`, `migrate-links`, 그리고 `co-op-review` 을 통해 디스패치되며 `co_op_translator.__main__`호출된 스크립트 이름을 기준으로 명령 구현을 선택합니다. MCP 서버는 `co_op_translator.mcp.server` 을 직접 사용합니다.

CLI, Python API, MCP 중에서 선택하려면 먼저 [워크플로 선택](workflows.md).

## 콘솔 출력

대화형 터미널에서는 명령 헤더, 진행 상황, 요약에 Rich 서식을 사용합니다. CI 및 비대화형 출력은 자동으로 일반 텍스트로 전환됩니다.

을 설정하면 `CO_OP_TRANSLATOR_OUTPUT_STYLE=plain` 일반 텍스트 출력이 강제되고, `CO_OP_TRANSLATOR_OUTPUT_STYLE=rich` Rich 출력을 강제합니다. `CO_OP_TRANSLATOR_NO_PROGRESS=1` 를 설정하면 실시간 진행률 표시줄은 숨기고 요약은 유지합니다.

을 사용하면 `translate --json-events progress.ndjson` 이 필요한 다른 시스템에
기계가 읽을 수 있는 진행 상황을 제공할 수 있습니다. CLI는 사용자에게 보여 주는 출력을 계속 렌더링하고,
NDJSON 파일에는 버전이 지정된 `co-op.translation.event.v1` 이벤트가 기록되며
다음과 같은 안정적인 필드가 포함됩니다: `type`, `stage_key`, `completed`, `total`, 그리고
`current_path`.

## CLI 첫 사용 흐름

터미널에서 Co-op Translator를 사용하는 경우 여기서 시작하세요:

1. 에 설명된 대로 LLM 공급자를 구성합니다 [구성](configuration.md).
2. 번역할 콘텐츠 유형을 선택합니다.
3. Markdown만 번역하는 것과 같이 범위를 좁힌 명령부터 실행합니다.
4. 를 사용합니다 `--dry-run` 대규모 저장소를 변경하기 전에.
5. 를 사용합니다 `co-op-review` 번역 후 구조와 최신 상태를 확인합니다.

| 목표 | 시작할 명령 |
| --- | --- |
| Markdown 문서 번역 | `translate -l "ko" -md` |
| 노트북 번역 | `translate -l "ko" -nb` |
| 이미지 텍스트 번역 | `translate -l "ko" -img` |
| 파일을 쓰지 않고 작업 미리 보기 | `translate -l "ko" -md --dry-run` |
| 기존 번역 검토 | `co-op-review -l "ko"` |
| 노트북 및 Markdown 링크 업데이트 | `migrate-links -l "ko" --dry-run` |
| MCP 클라이언트에 도구 제공 | 다음 항목을 구성합니다: [MCP 서버](mcp.md) CLI 명령을 직접 실행하는 대신. |

## translate

Markdown 파일, 노트북 및 이미지 텍스트를 하나 이상의 대상 언어로 번역합니다.

```bash
translate -l "ko ja fr"
```

### 일반적인 예

Markdown만 번역:

```bash
translate -l "de" -md
```

노트북만 번역:

```bash
translate -l "zh-CN" -nb
```

문서 번역을 다음 위치에 저장 `docs/i18n/<lang>/`:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md
```

`--source` 은 `--root-dir`의 별칭이며, `--output` 은
`--translations-dir`과 같은 소스 아래의 출력 경로도 올바르게 확인하고 자동으로
`--source docs --output docs/i18n`소스 검색에서 제외됩니다. 번역,
검토 및 링크 마이그레이션에도 동일한 경로 모델이 사용됩니다. 이미지 출력은 다음 경로 아래에 유지됩니다:
이다. 다음 항목이 없으면
`<source>/translated_images/`텍스트 출력은 기본적으로 다음 위치에 저장됩니다: `--output`UTF-8 컨텍스트 파일을 사용해 검색 범위를 제한하고 프로젝트 용어를 제공합니다:
`<source>/translations/`.

컨텍스트는 Co-op Translator의 필수 Markdown 보호 규칙 뒤에 삽입되므로

```bash
translate --source docs --output docs/i18n -l "ko" -md \
  --include "guides/**/*.md" --exclude "archive/**" \
  --context-file translation-context.md --non-interactive
```

코드나 링크 대상의 보존을 해제할 수 없습니다.
Markdown 및 이미지 번역:

기존 번역을 삭제하고 다시 만들어 업데이트:

```bash
translate -l "pt-BR" -md -img
```

대화형 프롬프트 없이 실행:

```bash
translate -l "ko" -u
```

로그 저장:

```bash
translate -l "ko ja" -md -y
```

구조화된 진행 이벤트 작성:

```bash
translate -l "ko" -s
```

대규모 실행 전에 계획 생성:

```bash
translate -l "ko ja" -md --json-events progress.ndjson
```

실행 중에는

```bash
translate --source docs --output docs/i18n -l "ko ja" -md \
  --include "**/*.md" --dry-run --plan-json plan.json
```

이 요청된 출력 파일만 `--dry-run`, `--plan-json` 기록됩니다. 공급자 자격 증명은 필요하지 않습니다.
텍스트 동시성

### 를 사용하면

여러 텍스트 파일 `--concurrency` //언어 쌍을 한 번에 처리합니다:

```bash
translate -l "ko ja fr" -md -nb --concurrency 4
```

기본값은 `1`이며 순차 실행을 유지합니다. 값은 양의
정수여야 합니다. 이 제한은 각 텍스트 단계에서 새 Markdown 및 노트북 번역,
서식 재시도, `--fix`및 README 전용 언어에 적용됩니다.
파일 내 청크와 노트북 셀은 기존 처리 순서를 유지합니다.
이미지 번역의 동시성은 변경되지 않습니다.

공급자의 요청 및 토큰 할당량에 맞는 값을 선택하고,
공급자가 요청을 제한하면 값을 낮추세요. 이 설정은 활성 파일/언어 작업의 수를 제한하며,
분당 요청 수를 제한하지는 않습니다. `--dry-run` 은 로컬 추정치로 유지되며 번역 작업자를 시작하지 않습니다.
옵션

### 옵션

| 필수 | 설명 | 예 |
| --- | --- | --- |
| `-l`, `--language-codes` | 공백으로 구분된 언어 코드(예: | 또는 `"es fr de"`아니요 `"all"`. |
| `-r`, `--root-dir`, `--source` | 소스 루트. 기본값은 현재 디렉터리입니다. | 아니요 |
| `--translations-dir`, `--output` | Markdown 및 노트북 출력 디렉터리. 상대 경로는 이미 소스 접두사가 포함되어 있지 않으면 소스 아래에서 확인됩니다. 기본값은 | 아니요 `translations`. |
| `--include` | 이 glob과 일치하는 소스 경로를 포함합니다. 여러 패턴을 지정하려면 반복합니다. | 아니요 |
| `--exclude` | 이 glob과 일치하는 소스 경로를 제외합니다. 여러 패턴을 지정하려면 반복합니다. | 아니요 |
| `--context-file` | 필수 구문 보존 규칙 이후에 적용되는 UTF-8 용어 및 스타일 지침입니다. | 아니요 |
| `--concurrency` | 동시에 처리할 최대 텍스트 파일 | 언어 번역 수입니다. 양의 정수이며 기본값은/아니요 `1`. |
| `-u`, `--update` | 선택한 언어의 기존 번역을 삭제하고 다시 만듭니다. | 아니요 |
| `-img`, `--images` | 이미지 파일만 번역합니다. | 아니요 |
| `-md`, `--markdown` | Markdown 파일만 번역합니다. | 아니요 |
| `-nb`, `--notebook` | Jupyter 노트북 파일만 번역합니다. | 아니요 |
| `-d`, `--debug` | 콘솔에서 디버그 로깅을 사용하도록 설정합니다. | 아니요 |
| `-s`, `--save-logs` | DEBUG 수준 로그를 다음 위치에 저장합니다: | 아니요 `<root-dir>/logs/`. |
| `--json-events` | 기계가 읽을 수 있는 번역 진행 이벤트를 NDJSON으로 작성합니다. | 아니요 |
| `--plan-json` | 버전이 지정된 JSON 번역 계획을 작성합니다. 이 기능은 | 중에도 활성화됩니다 `--dry-run`. |
| `-x`, `--fix` | 아니요 | 이전 평가 결과를 기반으로 신뢰도가 낮은 Markdown 파일을 재번역합니다. |
| `-c`, `--min-confidence` | 아니요 | 의 신뢰도 임계값입니다. 기본값은 `--fix`아니요 `0.7`. |
| `--add-disclaimer`, `--no-disclaimer` | 기계 번역 고지를 추가하거나 표시하지 않습니다. CLI에서는 기본적으로 사용하도록 설정되어 있습니다. | 아니요 |
| `-f`, `--fast` | 지원 중단된 빠른 이미지 모드입니다. | 아니요 |
| `-y`, `--yes`, `--non-interactive` | CI 및 에이전트 실행에 유용한 프롬프트 자동 확인입니다. | 아니요 |
| `--repo-url` | README 언어 표의 희소 체크아웃 안내에 사용되는 저장소 URL입니다. | 아니요 |
| `--migrate-language-folders` | 다음과 같은 레거시 별칭 폴더의 이름을 바꿉니다: | 또는 `cn` 을(를) 표준 BCP 47 폴더로 변경합니다. `tw`아니요 |
| `--dry-run` | 파일을 쓰지 않고 언어 폴더 마이그레이션 및 번역 예상량을 미리 봅니다. | 유형 플래그를 지정하지 않으면 |

Markdown, 노트북 및 이미지를 처리합니다. 이미지 번역은 기본적으로 Azure OpenAI의 GPT-6.1 Terra를 사용합니다. `translate` Terra를 구성하거나 별도의 OCR을 선택하세요 [evaluate](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

## 한 언어의 번역된 Markdown 품질을 평가합니다.

warning "실험적 기능"

!!! 은 실험적 기능입니다. 규칙 기반 및 LLM 기반 품질 검사를 사용할 수 있으며, 평가 결과를 번역 메타데이터에 기록합니다. 점수 산정 모델과 메타데이터 동작은 변경될 수 있습니다.
    `evaluate` 일반적인 예

```bash
evaluate -l "ko"
```

### 신뢰도가 낮은 번역에 더 엄격한 임계값 사용:

규칙 기반 검사만 실행:

```bash
evaluate -l "es" -c 0.8
```

LLM 기반 검사만 실행:

```bash
evaluate -l "fr" -f
```

옵션

```bash
evaluate -l "ja" -D
```

### 옵션

| 필수 | 설명 | 예 |
| --- | --- | --- |
| `-l`, `--language-code` | 평가할 단일 언어 코드입니다. 별칭 코드는 표준화됩니다. | 아니요 |
| `-r`, `--root-dir` | 프로젝트 루트. 기본값은 현재 디렉터리입니다. | 아니요 |
| `-c`, `--min-confidence` | 신뢰도가 낮은 번역을 나열할 때 사용하는 임계값입니다. 기본값은 | 아니요 `0.7`. |
| `-d`, `--debug` | 디버그 로깅을 사용하도록 설정합니다. | 아니요 |
| `-s`, `--save-logs` | DEBUG 수준 로그를 다음 위치에 저장합니다: | 아니요 `<root-dir>/logs/`. |
| `-f`, `--fast` | 규칙 기반 평가만 수행합니다. | 아니요 |
| `-D`, `--deep` | LLM 기반 평가만 수행합니다. | 기본적으로 |

는 규칙 기반 및 LLM 기반 평가를 모두 사용합니다. 결과는 번역 메타데이터에 기록되고 콘솔에 요약됩니다. `evaluate` co-op-review

## API 자격 증명 없이 결정론적 번역 유지 관리 검사를 실행합니다.

note "베타"

!!! 는 결정론적 검토 명령의 베타 버전입니다. 모델 공급자를 호출하거나 파일을 쓰지 않지만, 검사 항목과 문제 출력 스키마는 변경될 수 있습니다.
    `co-op-review` 일반적인 예

```bash
co-op-review -l "ko"
```

### 현재 디렉터리의 한국어 및 일본어 번역 검토:

특정 프로젝트 루트 검토:

```bash
co-op-review -l "ko ja"
```

README만 번역한 후 README만 검토:

```bash
co-op-review -l "fr" -r ./my-course
```

는 다른 문서와 중첩된 README를 무시합니다. 루트의

```bash
translate -l "ko" --readme-only -y
co-op-review -l "ko" --readme-only --format github
```

`--readme-only` 이 없으면 실패합니다. 다음 항목과 함께 사용하면
`README.md` 소스 파일이 변경된 경우에만 README를 검토합니다 `--changed-from`. README 전용 번역은 소스 README를 변경하지 않으며,
공유 섹션 표시도 그대로 유지됩니다.
기준 ref와 비교해 변경된 소스 파일만 검토:

CI 요약용 GitHub 스타일 Markdown 출력:

```bash
co-op-review -l "ko" --changed-from origin/main
```

버전이 지정된 검증 보고서를 JSON으로 출력:

```bash
co-op-review -l "ko ja" --changed-from origin/main --format github
```

옵션

```bash
co-op-review --source docs --output docs/i18n -l "ko" --format json
```

### 옵션

| 필수 | 설명 | 아니요 |
| --- | --- | --- |
| `-l`, `--language-code` | 검토할 언어 코드입니다. 여러 번 전달하거나 공백으로 구분된 값으로 전달할 수 있습니다. 기본값은 검색된 모든 번역 언어입니다. | 아니요 |
| `-r`, `--root-dir`, `--source` | 소스 루트. 기본값은 현재 디렉터리입니다. | 아니요 |
| `--translations-dir`, `--output` | 번역 출력 디렉터리. 기본값은 소스 아래의 | 입니다. `translations` 아니요 |
| `--include` | 이 glob과 일치하는 소스 경로를 포함합니다. 여러 패턴을 지정하려면 반복합니다. | 아니요 |
| `--exclude` | 이 glob과 일치하는 소스 경로를 제외합니다. 여러 패턴을 지정하려면 반복합니다. | 아니요 |
| `--changed-from` | 검토를 변경된 소스 파일로 제한하는 데 사용하는 Git ref입니다. | 아니요 |
| `--readme-only` | 루트의 | 번역만 검토합니다. `README.md` 아니요 |
| `--format` | 출력 형식: | , 또는 `text`, `github`. 기본값은 `json`누락되었거나 오래된 번역, Markdown 및 노트북 구조, 보호된 코드 리터럴, 로컬 링크, 누락되거나 중복된 산문 블록, 의심스러울 정도로 변경되지 않은 영어 산문을 검사합니다. `text`. |

`co-op-review` 완전성 및 미번역 산문 검사는 결정론적 휴리스틱으로, 의심스러운 출력을 식별하지만
언어적 품질을 입증하지는 않습니다. 누락된 링크와 의심스러운 산문은
기본적으로 경고입니다. 구조, 최신성, 누락된 블록 및 보호된 리터럴 문제는
명령을 실패하게 합니다.
co-op-translator-mcp
에이전트, 편집기 및 MCP 호환 클라이언트를 위한 Co-op Translator MCP 서버를 실행합니다.
기본 전송 방식은

## 입니다. 클라이언트 구성, 도구, 리소스 및 안전 참고 사항은

MCP 서버

```bash
co-op-translator-mcp
```

가이드를 참조하세요. `stdio`옵션 [옵션](mcp.md) 필수

### 설명

| 옵션 | 필수 | 설명 |
| --- | --- | --- |
| `--transport` | 아니요 | MCP 전송 방식: `stdio`, `streamable-http`, 또는 `sse`. 기본값은 `stdio`. |

## migrate-links

번역된 Markdown 파일을 다시 처리하고, 사용 가능한 경우 노트북 링크가 번역된 노트북을 가리키도록 업데이트합니다.

```bash
migrate-links -l "ko ja"
```

### 일반적인 예

링크 업데이트 미리 보기:

```bash
migrate-links -l "ko" --dry-run
```

확인 없이 지원되는 모든 언어 처리:

```bash
migrate-links -l "all" -y
```

번역된 노트북이 있는 경우에만 링크 다시 작성:

```bash
migrate-links -l "ko" --no-fallback-to-original
```

### 옵션

| 옵션 | 필수 | 설명 |
| --- | --- | --- |
| `-l`, `--language-codes` | 예 | 공백으로 구분된 언어 코드 또는 `"all"`. |
| `-r`, `--root-dir`, `--source` | 아니요 | 소스 루트. 기본값은 현재 디렉터리입니다. |
| `--translations-dir`, `--output` | 아니요 | 번역 출력 디렉터리. 기본값은 `translations` 소스 아래입니다. |
| `--include` | 아니요 | 이 glob과 일치하는 소스 경로를 포함합니다. 여러 패턴을 지정하려면 반복합니다. |
| `--exclude` | 아니요 | 이 glob과 일치하는 소스 경로를 제외합니다. 여러 패턴을 지정하려면 반복합니다. |
| `--image-dir` | 아니요 | 루트 기준 상대 경로로 지정하는 번역된 이미지 디렉터리. 기본값은 `translated_images`. |
| `--dry-run` | 아니요 | 업데이트를 기록하지 않고 변경될 파일을 표시합니다. |
| `--fallback-to-original`, `--no-fallback-to-original` | 아니요 | 번역된 노트북이 없는 경우 원본 노트북 링크를 사용합니다. 기본적으로 활성화되어 있습니다. |
| `-d`, `--debug` | 아니요 | 디버그 로깅을 활성화합니다. |
| `-s`, `--save-logs` | 아니요 | DEBUG 수준 로그를 다음 위치에 저장합니다: `<root-dir>/logs/`. |
| `-y`, `--yes`, `--non-interactive` | 아니요 | 모든 언어를 처리할 때 프롬프트에 자동으로 확인합니다. |

## 기계 판독 가능한 스키마

모든 스키마 이름에는 버전이 지정됩니다. 다음 범위에서는 필드를 추가할 수 있으며
소비자는 인식하지 못하는 필드를 무시해야 합니다.

- `co-op.translation.plan.v1` 포함합니다 `source`, `output`, `include`,
  `exclude`, `languages`, `new_files`, `outdated_files`, `current_files`,
  `estimated_words`, `estimated_tokens`, 그리고 `api_required`. 각 파일 항목은
  포함하며 `file` 그리고 `language`포함합니다. 여러 루트를 사용하는 API 계획은 개별 계획을 다음에 감쌉니다:
  `plans`.
- `co-op.translation.event.v1` NDJSON 줄마다 JSON 객체 하나가 들어갑니다. 각 이벤트는
  포함하며 `schema`, `type`, `run_id`, 그리고 `timestamp`. 상황에 따라 `type`에 따라
  포함할 수 있습니다 `file`, `language`, `block`, `attempt`, 단계 진행률, 토큰
  및 단어 추정치 또는 최종 `translated` 및 `failed` 횟수. 이벤트에는 다음이 절대 포함되지 않습니다:
  자격 증명, 공급자 비밀 정보, 프롬프트 또는 번역된 문서
  내용.
- `co-op.translation.verification.v1` 확정된 루트, 소스 파일,
  언어, 상태, 문제 수, 검증 불리언 및 문제 레코드를 포함합니다.
  검증 불리언은 소스 최신성, Markdown 구조,
  완전성 휴리스틱, 보호된 리터럴 및 링크를 다룹니다.

## 종료 코드

자동화에서 사용하는 명령은 다음 프로세스 종료 코드를 반환합니다:

| 코드 | 의미 |
| ---: | --- |
| `0` | 성공. |
| `1` | 검증 보고서 실패를 포함한 검증 결과. |
| `2` | 다른 파일 처리 완료 후 발생한 부분 번역 실패. |
| `3` | 구성 또는 경로가 잘못되었거나 필수 공급자 설정이 누락되었습니다. |
| `4` | 치명적인 실행 실패. |

변경되지 않은 성공 파일은 소스 해시를 사용해 건너뛰므로
중단된 실행은 파일 단위로 재개됩니다. 실패한 파일은 다음 실행에서 다시 처리됩니다.
현재 블록 단위로 저장되는 재개 상태는 지원되지 않습니다.

Markdown 번역에서는 모델을 호출하기 전에 펜스, 들여쓰기 및 인라인 코드를 보호합니다. 또한
HTTP(S) URL, GitHub 조각 대상, Markdown
링크 및 이미지 대상과 `href`/`src` HTML 속성도 보호합니다. 사람이 읽을 수 있는
레이블과 문장은 번역할 수 있습니다. 환경 변수
이름, 명령, 경로, 제품 이름 및 프로그래밍 식별자는 코드 스팬에 두거나
명시적인 보존 규칙을 추가하세요: `--context-file`.

## 환경

명령에 공급자 자격 증명이 필요한 경우, 다음 공급자 설정 중 하나를 구성하세요. `translate --dry-run` 그리고 `co-op-review` 공급자 자격 증명이 필요하지 않습니다:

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

이미지의 기본값은 [Azure OpenAI의 GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai)입니다. 대신 별도의 OCR을 사용하려면 Document Intelligence Read를 다음과 같이 구성하세요.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

## 출력 레이아웃

텍스트 번역은 다음 위치에 기록됩니다:

```text
translations/<language-code>/<original-path>
```

번역된 이미지 출력은 다음 위치에 기록됩니다:

```text
translated_images/<language-code>/<original-path>
```

예를 들어, 다음을 번역하면 `README.md` 그리고 `docs/setup.md` 한국어로 다음 결과가 생성됩니다:

```text
translations/ko/README.md
translations/ko/docs/setup.md
```

## 복사해 붙여넣을 수 있는 CLI 예시

Markdown을 세 가지 언어로 번역:

```bash
translate -l "ko ja fr" -md
```

노트북만 번역:

```bash
translate -l "zh-CN" -nb
```

이미지만 번역:

```bash
translate -l "pt-BR" -img
```

파일을 기록하지 않고 Markdown 번역 미리 보기:

```bash
translate -l "de es" -md --dry-run
```

신뢰도가 낮은 Markdown 번역 수정:

```bash
evaluate -l "ko" -c 0.8
translate -l "ko" --fix -c 0.8 -md
```

CI에 적합한 Markdown 번역 실행:

```bash
translate -l "ko ja" -md -y -s
```

번역된 출력 검토:

```bash
co-op-review -l "ko ja"
```

링크 마이그레이션 미리 보기:

```bash
migrate-links -l "ko" --dry-run
```