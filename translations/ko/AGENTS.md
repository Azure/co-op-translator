# AGENTS.md

## 프로젝트 개요

Co‑op Translator는 Markdown 파일, Jupyter 노트북, 이미지의 텍스트를 여러 언어로 번역하는 Python 명령줄 도구이자 GitHub Actions 워크플로입니다. 언어별 폴더에 결과물을 정리하고 번역을 원본 콘텐츠와 동기화합니다. 이 프로젝트는 Poetry로 관리되는 라이브러리이며 CLI 진입점을 제공합니다.

### 아키텍처 개요

- CLI 진입점 (`translate`, `migrate-links`, `evaluate`) 번역, 링크 마이그레이션, 평가 흐름을 실행하는 통합 CLI를 호출합니다.
- 구성 로더는 `.env` 을 읽고 LLM 공급자를 자동으로 감지합니다 (Azure OpenAI 또는 OpenAI) 또 요청된 경우 구성된 이미지 번역 공급자를 감지합니다.
- 번역 핵심은 Markdown과 노트북을 처리하고, `-img` 을 사용할 때 비전 파이프라인은 이미지에서 텍스트를 추출합니다.
- 출력은 다음 위치에 정리됩니다 `translations/<lang>/` 텍스트의 경우 `translated_images/` 이미지의 경우이며, 원래 구조를 유지합니다.

### 주요 기술 및 프레임워크

- Python 3.11–3.14, 패키징에는 Poetry 사용
- CLI: `click`
- LLM/AI SDK: Azure OpenAI, OpenAI, Semantic Kernel, Microsoft Agent Framework
- 비전: Azure AI Vision, Document Intelligence Read 또는 Azure OpenAI
- HTTP 및 데이터: `httpx`, `pydantic`
- 이미지 처리: `pillow`, `opencv-python`, `matplotlib`
- 도구: `pytest`, `black`, `ruff`

## 설정 명령

### 필수 조건

- Python 3.11–3.14
- Azure 구독 (Azure AI 서비스를 사용하는 경우 선택 사항)
- LLM에 대한 인터넷 액세스/비전 API (예: Azure OpenAI/OpenAI, Azure AI Vision)

### 옵션 A: Poetry (권장)

```bash
# From repository root
pip install poetry
poetry install

# Run any command via Poetry
poetry run translate --help
```

### 옵션 B: pip/venv

```bash
# Create & activate virtual environment
python -m venv .venv
# Windows
.venv\\Scripts\\activate
# Linux/macOS
# source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# (Optional) Editable install for local development
pip install -e .
```

## 최종 사용자 사용법

### Docker (게시된 이미지)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

참고:
- 기본 진입점은 `translate`입니다. 다음을 사용해 재정의하세요 `--entrypoint migrate-links` 링크 마이그레이션에 사용합니다.
- 인증 없이 가져올 수 있도록 GHCR 패키지 공개 범위를 Public으로 설정하세요.

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### 환경 구성

저장소 루트에 `.env` 파일을 만들고 자격 증명을 입력하세요/선택한 언어 모델의 엔드포인트와 (선택적으로) 비전 서비스도 입력하세요. 공급자별 설정은 다음을 참조하세요 `docs/azure-ai-setup.md`.

### 필수 환경 변수

LLM 공급자를 하나 이상 구성해야 합니다. 이미지 번역을 사용하려면 비전 공급자를 구성하세요.

- Azure OpenAI (텍스트 번역):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (텍스트 번역 대안):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (선택 사항)
  - `OPENAI_CHAT_MODEL_ID` (OpenAI 공급자 사용 시 필수)
  - `OPENAI_BASE_URL` (선택 사항. 기본값은 `https://api.openai.com/v1`)

- 사용 시 이미지 번역 공급자를 선택하세요 `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (기본값) 인식과 번역 모두에 Azure OpenAI의 GPT-6.1 Terra를 사용합니다. 이미지 입력, JSON 모드, 낮은 추론 수준이 필요합니다. 이 모드에서는 별도의 OCR 자격 증명을 생략하세요.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` Document Intelligence Read를 선택합니다 (`2024-11-30`). 명시적으로 `azure_computer_vision` 지정하면 더 이상 권장되지 않는 Image Analysis를 사용합니다.
  - `AZURE_AI_SERVICE_API_KEY` (권장) 또는 레거시 `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

예시 `.env` 조각:

```bash
# Custom Terra deployment for image translation
AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME="<your-terra-deployment>"

# Azure OpenAI (primary option)
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<your-azure-openai>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"

# OpenAI (alternative option)
OPENAI_API_KEY="..."
OPENAI_ORG_ID="..."            # optional
OPENAI_CHAT_MODEL_ID="gpt-4o"   # required when using OpenAI
OPENAI_BASE_URL="https://api.openai.com/v1" # optional
```

참고:

- 이 도구는 사용 가능한 LLM 공급자를 자동으로 감지합니다. Azure OpenAI 또는 OpenAI를 구성하세요.
- 별도의 OCR에는 둘 다 필요합니다 `AZURE_AI_SERVICE_API_KEY` 그리고 `AZURE_AI_SERVICE_ENDPOINT`.
- 필수 변수가 누락되면 CLI에서 명확한 오류를 표시합니다.

## 개발 워크플로

- 소스 코드는 다음 위치에 있습니다 `src/co_op_translator`; 테스트는 다음 위치에 있습니다 `tests/`.
- 주요 CLI (진입점을 통해 설치됨):

```bash
# Translate content to one or more languages (space‑separated codes)
translate -l "fr es de"

# Restrict by content type
translate -l "ja" -md            # only Markdown
translate -l "ko" -nb            # only notebooks
translate -l "zh" -md -img       # Markdown + images

# Update links in previously translated notebooks/Markdown
migrate-links -l "all" -y
```

추가 사용 문서는 다음을 참조하세요 `docs/`.

## 테스트 지침

저장소 루트에서 테스트를 실행하세요. 일부 테스트에는 API 자격 증명이 필요할 수 있으므로 필요하면 해당 테스트를 건너뛰세요.

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

선택적 커버리지 (에는 다음이 필요합니다 `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## 코드 스타일 지침

- 포매터: Black (에서 구성됨 `pyproject.toml`, 줄 길이 88)
- 린터: Ruff (에서 구성됨 `pyproject.toml`, 줄 길이 120)
- 타입 검사: mypy (구성이 포함되어 있습니다. 설치된 경우 활성화하세요)

명령:

```bash
# Via Poetry
poetry run black .
poetry run ruff check .
poetry run ruff check . --fix   # safe auto‑fixes

# Or with global tools
black .
ruff check .
```

Python 소스는 다음 위치에 정리하세요 `src/`, 테스트는 다음 위치에 정리하고 `tests/`, 패키지 네임스페이스 내에서 명시적 가져오기를 우선하세요 (`co_op_translator.*`).

## 빌드 및 배포

빌드 아티팩트는 다음 위치에 게시됩니다 `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

GitHub Actions를 통한 자동화를 지원합니다. 다음을 참조하세요:

- `docs/github-actions.md`

### 컨테이너 이미지 (GHCR)

- 공식 이미지: `ghcr.io/azure/co-op-translator:<tag>`
- 태그: `latest` (main 브랜치에서)와 같은 시맨틱 태그 `vX.Y.Z`및 `sha` 태그
- 멀티 아키텍처: `linux/amd64, linux/arm64` Buildx를 통해 지원됨
- Dockerfile 패턴: 빌더에서 종속성 휠을 빌드하고 (및 `build-essential` 을 사용한 다음 `python3-dev`) 런타임에서 로컬 휠하우스를 통해 설치 (`pip install --no-index --find-links=/wheels`)
- 워크플로: `.github/workflows/docker-publish.yml` GHCR에 빌드하고 푸시합니다

## 보안 고려 사항

- API 키와 엔드포인트는 다음 위치에 보관하세요 `.env` 또는 CI 비밀 저장소에 보관하고, 비밀 정보를 커밋하지 마세요.
- 이미지 번역에는 선택한 비전 공급자의 자격 증명을 사용하세요.
- 공급자 할당량을 확인하고/대규모 번역 일괄 실행 시 요청 속도 제한을 확인하세요.

## 풀 리퀘스트 지침

### 제출 전

1. **변경 사항을 테스트하세요:**
   - 영향을 받는 노트북을 처음부터 끝까지 실행하세요
   - 모든 셀이 오류 없이 실행되는지 확인하세요
   - 출력이 적절한지 확인하세요

2. **문서 업데이트:**
   - 을 업데이트하세요 `README.md` 새로운 개념을 추가하는 경우
   - 복잡한 코드에는 노트북에 주석을 추가하세요
   - Markdown 셀에서 목적을 설명하도록 하세요

3. **파일 변경:**
   - 커밋하지 마세요 `.env` 파일 (사용하세요 `.env.example`)
   - 커밋하지 마세요 `venv/` 또는 `__pycache__/` 디렉터리
   - 개념을 설명하는 데 도움이 되는 노트북 출력은 유지하세요
   - 임시 파일과 백업 노트북을 제거하세요 (`*-backup.ipynb`)

4. **스타일 및 형식:**
   - 스타일 및 형식 지침을 따르세요
   - 을 실행하고 `poetry run black .` 와 `poetry run ruff check .` 을 사용해 스타일 및 형식 문제를 확인하세요

5. **추가 또는 업데이트/테스트와 CLI 도움말:**
   - 동작을 변경할 때는 테스트를 추가하거나 업데이트하세요
   - CLI 도움말을 변경 사항과 일치하게 유지하세요


### 커밋 메시지 및 병합 전략

기본 전략으로 Squash and Merge를 사용합니다. 최종 스쿼시 커밋 메시지는 다음 형식을 따라야 합니다:

```bash
<type>: <description> (#<PR number>)
```

허용되는 유형:
- `Docs` — 문서 업데이트
- `Build` — 빌드 시스템, 종속성, 구성/CI
- `Core` — 핵심 기능 및 기능 추가 (예: `src/co_op_translator/core`)

예시:
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

참고:
- PR 제목에는 라벨을 기준으로 접두사가 자동으로 붙는 경우가 많습니다. 생성된 접두사가 올바른지 확인하세요.

### PR 제목 형식

명확하고 간결한 제목을 사용하세요. 최종 스쿼시 커밋과 같은 구조를 권장합니다:
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## 디버깅 및 문제 해결

- 일반적인 문제와 해결 방법: `docs/troubleshooting.md`
- 지원 언어 및 참고 사항 (글꼴 포함/알려진 문제): `docs/supported-languages.md`
- 노트북의 링크 문제는 다음을 다시 실행하세요: `migrate-links -l "all" -y`

## 에이전트 참고 사항

- 재현 가능한 환경을 위해 Poetry를 우선 사용하세요. 그렇지 않으면 다음을 사용하세요 `requirements.txt`.
- CI에서 CLI를 실행할 때는 필요한 비밀 정보를 환경 변수 또는 `.env` 주입을 통해 제공하세요.
- 모노레포 사용자의 경우 이 저장소는 독립 실행형 패키지로 작동하므로 하위 패키지 간 조정이 필요하지 않습니다.

- 멀티 아키텍처 지침: 다음을 유지하세요 `linux/arm64` ARM 사용자 (Apple Silicon/ARM 서버) 를 대상으로 하는 경우, 그렇지 않으면 `linux/amd64` 만으로도 간단하게 사용할 수 있습니다.
- 컨테이너 사용을 선호하는 사용자에게 다음의 Docker 빠른 시작을 안내하세요 `README.md` 따옴표 처리 방식이 다르므로 Bash 및 PowerShell 변형을 포함하세요.