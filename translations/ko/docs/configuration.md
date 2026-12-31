# 구성

Co-op Translator에는 언어 모델 공급자가 하나 필요합니다. 이미지 번역에는 이미지 공급자도 [이미지 공급자](#azure-ai-vision).

구성은 환경 변수에서 읽어옵니다. 로컬 프로젝트에서는 환경 변수를 `.env` 프로젝트 루트의 파일에 넣으세요.

Azure 리소스 설정은 다음을 참조하세요. [Azure AI 설정](azure-ai-setup.md).

## 로컬 런타임 설정

CLI를 로컬에서 실행하기 전에 가상 환경을 사용하세요. Co-op Translator는 Python 3.11부터 3.14까지 지원합니다.

일반적인 CLI 사용의 경우 가상 환경에 게시된 패키지를 설치하세요.

### Windows (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install co-op-translator
translate --help
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install co-op-translator
translate --help
```

### 저장소 개발

저장소 개발의 경우 대신 프로젝트 루트에서 종속 항목을 설치하세요.

```bash
poetry install
poetry run translate --help
```

CLI를 사용할 수 있게 되면 다음에서 언어 모델 공급자를 하나 구성하세요. `.env`.

## 공급자 선택

도구는 다음 순서로 공급자를 자동 감지합니다.

1. Azure OpenAI
2. OpenAI
3. Anthropic

다음과 같은 미리 보기를 제외하고 번역에는 공급자 인증 정보가 필요합니다. `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`, 그리고 `run_review` 는 결정론적 유지 관리 작업이므로 공급자 인증 정보가 필요하지 않습니다.

## 모델 클라이언트 백엔드

Co-op Translator 0.22.0부터 Azure OpenAI, OpenAI 및 Anthropic은 기본적으로 Microsoft Agent Framework를 사용합니다. 일반적인 사용에는 백엔드 설정이 필요하지 않습니다.

호환성을 위해 Semantic Kernel도 일시적으로 계속 사용할 수 있습니다. 명시적으로 선택하려면 다음을 설정하세요.

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

Semantic Kernel을 사용하면 사용 중단 경고가 표시됩니다. 호환성 테스트 결과와 사용자 피드백에 따라 0.23.0에서 Semantic Kernel을 선택적 종속 항목으로 전환하고 0.24.0에서 통합을 제거할 예정입니다. Anthropic에는 `agent-framework`이 필요하며, `semantic-kernel` 을 Anthropic과 함께 명시적으로 선택하면 구성 오류가 발생합니다. 잘못된 값은 조용히 대체되는 대신 공급자 기반 번역기 초기화 중에 오류를 발생시킵니다. 출시 진행 상황을 확인하고 차단 요인을 다음에 보고하세요. [GitHub 이슈 #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

모델이 Azure AI Foundry 또는 Azure OpenAI Service에 배포되어 있다면 Azure OpenAI를 사용하세요.

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

번역을 시작하기 전에 연결 확인을 통해 엔드포인트, API 키, API 버전 및 배포 이름을 확인합니다.

## OpenAI

OpenAI API를 직접 호출하는 경우 OpenAI를 사용하세요.

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` 번역기에서 API 호출에 사용할 채팅 모델을 명시적으로 지정해야 하므로 필수입니다.

은 `OPENAI_ORG_ID` 및 `OPENAI_BASE_URL` 을 기본 설정으로 두세요. 계정에 필요한 경우에만 조직 ID를 추가하고, 사용자 지정 엔드포인트를 사용하는 경우에만 기본 URL을 추가하세요. 선택적 설정에는 자리 표시자 값을 복사하지 마세요.

## Anthropic Claude

Claude API를 직접 호출하는 경우 Anthropic을 사용하세요. 다음을 생성하세요. [Anthropic API 키](https://platform.claude.com/docs/en/get-started) 그리고 지원되는 [Claude 모델 ID](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` 와 `ANTHROPIC_MODEL` 가 필요합니다. 다음을 설정할 필요는 없습니다. `CO_OP_TRANSLATOR_MODEL_CLIENT`; Agent Framework가 기본 백엔드입니다.

은 `ANTHROPIC_BASE_URL` Anthropic API의 기본값으로 두세요. 사용자 지정 엔드포인트를 사용할 때만 설정하세요.

`ANTHROPIC_MAX_TOKENS` 의 기본값은 `8192`이며, Meitei Mayek처럼 토큰 밀도가 높은 스크립트를 위한 여유 공간을 둡니다. 모델 또는 Anthropic 호환 엔드포인트의 출력 한도가 이보다 낮으면 값을 낮추세요.

## Azure AI Vision

이미지 번역은 기본적으로 다음을 사용합니다. [Azure OpenAI의 GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai). Terra 채팅 배포를 사용하며, 다른 텍스트 모델을 사용하는 경우에는 다음 이름의 배포를 사용합니다. `gpt-6.1-terra`을 설정하세요. `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` 사용자 지정 배포에 사용합니다. 별도의 OCR 키는 기본값을 변경하지 않습니다.

별도의 OCR을 사용하려면 기존 텍스트 공급자와 함께 Document Intelligence Read를 구성하세요. (Azure OpenAI, OpenAI 또는 Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

레거시 공급자에는 `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`가 필요합니다. Microsoft는 Image Analysis 4.0을 다음 날짜에 폐기합니다. **2028년 9월 25일**. [마이그레이션 단계 검토](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

이미지 번역을 다음과 함께 선택하거나 `-img`, `images=True`콘텐츠 유형 필터를 지정하지 않으면 번역이 시작되기 전에 도구가 Vision 구성을 검증합니다.

## 여러 인증 정보 세트

구성 계층에서는 변수 이름에 같은 인덱스 접미사를 붙여 여러 인증 정보 세트를 지원합니다.

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"

AZURE_OPENAI_API_KEY_2="..."
AZURE_OPENAI_ENDPOINT_2="https://<resource-2>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_2="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_2="<deployment-2>"
AZURE_OPENAI_API_VERSION_2="2024-12-01-preview"
```

각 세트의 구성이 완전해야 합니다. 상태 확인에서는 번역을 진행하기 전에 작동하는 세트를 선택합니다.

OpenAI와 Anthropic도 동일한 접미사 규칙을 지원합니다. 다음과 같은 선택적 값을 포함하여 인증 정보 세트의 모든 변수에 동일한 접미사를 사용하세요. `OPENAI_BASE_URL_1` 또는 `ANTHROPIC_BASE_URL_1`.

## 명령 요구 사항

| 명령 또는 API | LLM 필요 | Vision 필요 | 참고 |
| --- | --- | --- | --- |
| `translate -md` | 예 | 아니요 | Markdown만 번역합니다. |
| `translate -nb` | 예 | 아니요 | 노트북만 번역합니다. |
| `translate -img` | 예 | 예 | 이미지만 번역합니다. |
| `translate` 유형 플래그를 지정하지 않은 경우 | 예 | 예 | 기본 모드에는 Markdown, 노트북 및 이미지가 포함됩니다. |
| `evaluate` | 예 | 아니요 | 을 선택하지 않으면 LLM 평가를 사용합니다. `--fast` 을 선택한 경우. |
| `migrate-links` | 아니요 | 아니요 | 공급자 호출 없이 로컬 링크 마이그레이션을 수행합니다. |
| `co-op-review` | 아니요 | 아니요 | 결정론적 번역 구조, 최신 상태, Markdown, 노트북 및 로컬 링크 검사를 실행합니다. |
| `run_translation(markdown=True)` | 예 | 아니요 | 프로그래밍 방식의 Markdown 번역입니다. |
| `run_translation(images=True)` | 예 | 예 | 프로그래밍 방식의 이미지 번역입니다. |
| `run_review(...)` | 아니요 | 아니요 | 프로그래밍 방식의 결정론적 검토입니다. |

## 출력 디렉터리

기본 텍스트 번역 출력:

```text
translations/<language-code>/<source-relative-path>
```

기본 번역 이미지 출력:

```text
translated_images/<language-code>/<source-relative-path>
```

Python API에서 다음을 사용해 이 디렉터리를 재정의할 수 있습니다. `translations_dir` 및 `image_dir`.