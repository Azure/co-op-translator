# Co-op Translator에 기여하기

## 첫 기여: 코딩이 필요하지 않습니다

언어를 알고 있고 번역 문제를 발견하셨나요? Python을 설치하거나 API를 구성하거나 프롬프트를 작성하지 않고도 도움을 줄 수 있습니다.

다음을 여세요: [번역 피드백 보고서](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml) 그리고 다음 내용을 공유하세요:

1. 어떤 언어를 검토하고 있나요?
2. 문제를 어디에서 발견했나요? 문서 링크와 섹션을 포함하세요.
3. 원문과 현재 번역에는 각각 무엇이라고 되어 있나요?
4. 무엇을 왜 바꾸고 싶나요? 확실하지 않다면 무엇이 이해하기 어려운지 설명하세요.

다른 사람이 제안한 내용을 검토할 수도 있습니다. 의미가 잘 보존되었는지 설명하고, 맥락을 제공하며, 지역별 차이나 용어 차이를 언급하세요. 시작하기에는 간단한 예시 하나면 충분합니다. 공개된 발췌문을 사용하고 자격 증명이나 비공개 문서는 포함하지 마세요.

특정 강의에만 해당하는 표현 수정은 해당 강의의 기여 절차를 이용하세요. 반복되는 번역 동작, 구조 손상 또는 재사용 가능한 언어 규칙은 여기에 보고하고, 전체 논의를 복사하는 대신 관련 강의 이슈가 있으면 링크하세요. 확실하지 않다면 그렇게 알려 주세요. 유지 관리자가 범위를 판단하는 데 도움을 줄 수 있습니다.

다음을 참조하세요: [언어 개선 기여](docs/language-contributions.md) 일본어 커뮤니티 보고서와 기존 언어 규칙의 예시입니다. 코드를 수정하지 않더라도 예시를 보고하고 검토하는 것은 가치 있는 기여입니다. 수정 결과를 설명할 때 유지 관리자는 보고자와 검토자에게 감사를 표해야 합니다.

## 풀 리퀘스트 동의서

이 프로젝트는 기여와 제안을 환영합니다. 대부분의 기여에는 다음에 동의해야 합니다:
기여자 라이선스 계약 (CLA) 귀하가 다음 권리를 보유하고 있으며 실제로 당사에 부여함을 선언하는 계약입니다:
귀하의 기여물을 사용할 권리. 자세한 내용은 다음을 방문하세요: https://cla.opensource.microsoft.com.

풀 리퀘스트를 제출하면 CLA 봇이 자동으로 확인하여 다음을 제공해야 하는지 판단합니다:
CLA를 작성하고 PR에 적절한 표시를 합니다 (예: 상태 확인, 댓글). 다음 지침을 따르기만 하면 됩니다:
봇이 제공하는 안내입니다. CLA를 사용하는 모든 저장소에서 이 작업은 한 번만 하면 됩니다.

## 개발 환경 설정

이 프로젝트의 개발 환경을 설정하려면 의존성 관리에 Poetry를 사용하는 것을 권장합니다. 다음을 사용해 `pyproject.toml` 프로젝트 의존성을 관리하므로, 의존성을 설치할 때 Poetry를 사용해야 합니다.

### 가상 환경 만들기

#### pip 사용

```bash
python -m venv .venv
```

#### Poetry 사용

의존성을 설치할 때 Poetry가 프로젝트 가상 환경을 만들고 관리합니다:

```bash
poetry install
```

### 가상 환경 활성화

#### pip와 Poetry 모두

- Windows:

    ```bash
    .venv\Scripts\activate.bat
    ```

- Mac/Linux:

    ```bash
    source .venv/bin/activate
    ```

#### Poetry 사용

```bash
poetry shell
```

### 패키지 및 필수 패키지 설치

#### Poetry 사용 (pyproject.toml에서)

```bash
poetry install
```

### 수동 테스트

PR을 제출하기 전에 실제 문서로 번역 기능을 테스트하는 것이 중요합니다:

1. 루트 디렉터리에 테스트 디렉터리를 만드세요:
    ```bash
    mkdir test_docs
    ```

2. 번역하려는 Markdown 문서와 이미지를 테스트 디렉터리에 복사하세요. 예를 들면 다음과 같습니다:
    ```bash
    cp /path/to/your/docs/*.md test_docs/
    cp /path/to/your/images/*.png test_docs/
    ```

3. 패키지를 로컬에 설치하세요:
    ```bash
    pip install -e .
    ```

4. 테스트 문서에 Co-op Translator를 실행하세요:
    ```bash
    python -m co_op_translator --language-codes ko --root-dir test_docs
    ```

5. 번역된 파일을 확인하여 `test_docs/translations` 및 `test_docs/translated_images` 다음 항목을 검증하세요:
   - 번역 품질
   - 메타데이터 주석이 올바른지
   - 원본 Markdown 구조가 유지되는지
   - 링크와 이미지가 제대로 작동하는지

이 수동 테스트를 통해 실제 환경에서도 변경 사항이 잘 작동하는지 확인할 수 있습니다.

### 환경 변수

1. 다음을 만드세요: `.env` 제공된 다음 파일을 복사해 루트 디렉터리에 `.env.template` 파일을 만드세요.
1. 안내에 따라 환경 변수를 입력하세요.

> [!TIP]
>
> ### 추가 개발 환경 옵션
>
> 프로젝트를 로컬에서 실행하는 것 외에도 GitHub Codespaces 또는 VS Code Dev Containers를 사용해 다른 개발 환경을 설정할 수 있습니다.
>
> #### GitHub Codespaces
>
> GitHub Codespaces를 사용하면 별도의 설정이나 구성이 필요 없이 이 샘플을 가상 환경에서 실행할 수 있습니다.
>
> 버튼을 누르면 브라우저에서 웹 기반 VS Code 인스턴스가 열립니다:
>
> 1. 템플릿 열기 (몇 분 정도 걸릴 수 있습니다):
>
>     [![GitHub Codespaces에서 열기](https://github.com/codespaces/badge.svg)](https://codespaces.new/azure/co-op-translator)
>
> #### VS Code Dev Containers를 사용해 로컬에서 실행하기
>
> ⚠️ 이 옵션은 Docker Desktop에 최소 16GB의 RAM이 할당된 경우에만 작동합니다. RAM이 16GB 미만이라면 다음을 시도해 보세요: [GitHub Codespaces 옵션](#github-codespaces) 또는 [로컬에서 설정](#development-environment-setup).
>
> 또 다른 옵션은 VS Code Dev Containers입니다. 이를 사용하면 다음을 통해 로컬 VS Code에서 프로젝트를 열 수 있습니다: [Dev Containers 확장](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers):
>
> 1. Docker Desktop 시작 (아직 설치하지 않았다면 설치하세요)
> 2. 프로젝트 열기:
>
>    [![Dev Containers에서 열기](https://img.shields.io/static/v1?style=for-the-badge&label=Dev%20Containers&message=Open&color=blue&logo=visualstudiocode)](https://vscode.dev/redirect?url=vscode://ms-vscode-remote.remote-containers/cloneInVolume?url=https://github.com/azure/co-op-translator)


### 코드 스타일

다음을 사용합니다: [Black](https://github.com/psf/black) 프로젝트 전반에서 일관된 코드 스타일을 유지하기 위한 Python 코드 포매터입니다. Black은 타협 없는 코드 포매터로, Python 코드를 Black 스타일에 맞게 자동으로 다시 포맷합니다.

예를 들어 `__init__.py`와 같은 패키지 재내보내기 모듈에서는 명시적 가져오기와 명시적인 `__all__` 목록을 사용하고 와일드카드 가져오기는 피하세요.

#### 구성

Black 구성은 다음 파일에 지정되어 있습니다: `pyproject.toml`:

```toml
[tool.black]
line-length = 88
target-version = ['py311']
include = '\.pyi?$'
```

#### Black 설치

Black은 Poetry 또는 다음을 사용해 설치할 수 있습니다: (권장) 또는 pip:

##### Poetry 사용

개발 환경을 설정하면 Black이 자동으로 설치됩니다:
```bash
poetry install
```

##### pip 사용

pip를 사용하는 경우 Black을 직접 설치할 수 있습니다:
```bash
pip install black
```

#### Black 사용

##### Poetry 사용

1. 프로젝트의 모든 Python 파일을 포맷합니다:
    ```bash
    poetry run black .
    ```

2. 특정 파일 또는 디렉터리를 포맷합니다:
    ```bash
    poetry run black path/to/file_or_directory
    ```

##### pip 사용

1. 프로젝트의 모든 Python 파일을 포맷합니다:
    ```bash
    black .
    ```

2. 특정 파일 또는 디렉터리를 포맷합니다:
    ```bash
    black path/to/file_or_directory
    ```

> [!TIP]
> 저장할 때 Black으로 코드가 자동 포맷되도록 편집기를 설정하는 것을 권장합니다. 대부분의 최신 편집기는 확장 프로그램이나 플러그인을 통해 이 기능을 지원합니다.

## Co-op Translator 실행

환경에서 Poetry를 사용해 Co-op Translator를 실행하려면 다음 단계를 따르세요:

1. 번역 테스트를 수행할 디렉터리로 이동하거나 테스트용 임시 폴더를 만드세요.

2. 다음 명령을 실행하세요. 다음을 바꾸세요: `-l ko` 번역 대상 언어 코드로 바꾸세요. 다음 `-d` 플래그는 디버그 모드를 나타냅니다.

    ```bash
    poetry run co-op-translator translate -l ko -d
    ```

> [!NOTE]
> Poetry 환경이 활성화되어 있는지 확인하세요 (poetry shell) 명령을 실행하기 전에.

## 새 언어 기여

새 언어 지원을 추가하는 기여를 환영합니다. 원활한 검토를 위해 PR을 열기 전에 아래 단계를 완료하세요.

1. 글꼴 매핑에 언어 추가
   - 수정하세요: `src/co_op_translator/fonts/font_language_mappings.yml`
   - 다음 항목을 추가하세요:
     - `code`: ISO 형식과 유사한 언어 코드 (예: `vi`)
     - `name`: 사람이 읽기 쉬운 표시 이름
     - `font`: 다음에 포함된 글꼴 `src/co_op_translator/fonts/` 해당 문자를 지원하는 글꼴
     - `rtl`: `true` 오른쪽에서 왼쪽으로 쓰는 언어라면 해당 글꼴을, 그렇지 않다면 `false`

2. 필수 글꼴 파일 포함 (필요한 경우)
   - 새 글꼴이 필요한 경우 오픈 소스 배포에 사용할 수 있는 라이선스인지 확인하세요
   - 글꼴 파일을 다음 위치에 추가하세요: `src/co_op_translator/fonts/`

3. 로컬 검증
   - 소규모 샘플로 번역을 실행하세요 (필요에 따라 Markdown, 이미지 및 노트북을 사용하세요)
   - 해당되는 경우 글꼴과 RTL 레이아웃을 포함해 출력이 올바르게 렌더링되는지 확인하세요

4. 문서 업데이트
   - 언어가 다음에 표시되는지 확인하세요: `docs/supported-languages.md`
   - 다음은 수정할 필요가 없습니다: `docs/readme-languages-template.md` 지원 목록에서 생성됩니다

5. PR 열기
   - 추가한 언어와 글꼴에 관한 사항을 설명하세요/라이선스 고려 사항
   - 가능하다면 렌더링된 출력의 스크린샷을 첨부하세요

YAML 항목 예시:

```yaml
new_lang(code):
  name: "New Language"
  font: "NotoSans-Medium.ttf"
  rtl: false
```

### 새 언어 테스트

다음 명령을 실행해 새 언어를 테스트할 수 있습니다:

```bash
# Create and activate a virtual environment
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
# Install the development package
pip install -e .
# Run the translation
translate -l "new_lang"
```

## 유지 관리자

### 커밋 메시지 및 병합 전략

프로젝트의 커밋 기록을 일관되고 명확하게 유지하기 위해 특정 커밋 메시지 형식을 따릅니다 **최종 커밋 메시지에** 다음 전략을 사용할 때 **Squash and Merge** .

풀 리퀘스트가 (PR) 병합되면 개별 커밋이 하나의 커밋으로 합쳐집니다. 깔끔하고 일관된 기록을 유지하려면 최종 커밋 메시지가 아래 형식을 따라야 합니다.

#### 커밋 메시지 형식 (squash and merge용)

커밋 메시지에는 다음 형식을 사용합니다:

```bash
<type>: <description> (#<PR number>)
```

- <strong>유형</strong>: 커밋의 범주를 지정합니다. 다음 유형을 사용합니다:
  - `Docs`: 문서 업데이트.
  - `Build`: 구성 파일, CI 워크플로 또는 Dockerfile 업데이트를 포함해 빌드 시스템이나 의존성과 관련된 변경.
  - `Core`: 프로젝트의 핵심 기능이나 기능 추가 및 수정. 특히 다음 디렉터리에 있는 파일과 관련된 변경: `src/co_op_translator/core` 디렉터리.

- <strong>설명</strong>: 변경 사항을 간결하게 요약합니다.
- **PR 번호**: 커밋과 관련된 풀 리퀘스트의 번호.

<strong>예시</strong>:

- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

> [!NOTE]
> 현재 **`Docs`**, **`Core`**, 및 **`Build`** 접두사는 수정된 소스 코드에 적용된 레이블을 바탕으로 PR 제목에 자동으로 추가됩니다. 올바른 레이블이 적용되어 있다면 일반적으로 PR 제목을 직접 수정할 필요가 없습니다. 모든 내용이 올바른지 확인하고 접두사가 적절히 생성되었는지 검토하면 됩니다.

#### 병합 전략

다음을 사용합니다: **Squash and Merge** 를 풀 리퀘스트의 기본 전략으로 사용합니다. 이 전략을 사용하면 개별 커밋이 형식에 맞지 않더라도 커밋 메시지는 지정된 형식을 따릅니다.

<strong>이유</strong>:

- 깔끔하고 선형적인 프로젝트 기록.
- 일관된 커밋 메시지.
- 사소한 커밋으로 인한 불필요한 기록 감소 (예: "오타 수정").

병합할 때 최종 커밋 메시지가 위에 설명된 커밋 메시지 형식을 따르는지 확인하세요.

**Squash and Merge 예시**
PR에 다음 커밋이 포함된 경우:

- `fix typo`
- `update README`
- `adjust formatting`

다음과 같이 하나로 합쳐야 합니다:
`Docs: Improve documentation clarity and formatting (#65)`

### 릴리스 프로세스

이 섹션에서는 유지 관리자가 Co-op Translator의 새 릴리스를 게시하는 가장 간단한 방법을 설명합니다.

#### 1. 다음에서 버전을 올리세요: `pyproject.toml`

1. 다음 버전 번호를 결정하세요 (시맨틱 버저닝을 따릅니다: `MAJOR.MINOR.PATCH`).
2. 수정하세요: `pyproject.toml` 그리고 다음 항목을 업데이트하세요: `version` 아래의 필드 `[tool.poetry]`.
3. 버전만 변경하는 전용 풀 리퀘스트를 여세요 (및 자동으로 업데이트되는 잠금 파일/해당하는 경우 메타데이터 파일도 포함합니다).
4. 검토 후 다음을 사용하세요: **Squash and Merge** 그리고 최종 커밋 메시지가 위에 설명된 형식을 따르는지 확인하세요.

#### 2. GitHub 릴리스 만들기

이 저장소에서 처음으로 신뢰할 수 있는 게시를 수행하기 전에 프로젝트에 PyPI Trusted Publishing을 구성하세요. 그러면 GitHub Actions 워크플로가 GitHub OIDC ID를 PyPI 업로드에 사용할 수 있습니다. 이를 통해 게시 워크플로에서 저장소 범위 API 토큰을 사용하지 않아도 됩니다.

1. GitHub 저장소 페이지로 이동해 다음을 여세요: <strong>릴리스</strong> → **새 릴리스 초안 작성**.
2. 새 태그 만들기 (예: `v0.13.0`) 다음 브랜치에서 `main` .
3. 릴리스 제목을 동일한 버전으로 설정하세요 (예: `v0.13.0`).
4. 클릭하세요: **릴리스 노트 생성** 변경 로그를 자동으로 채웁니다.
5. 필요하다면 텍스트를 수정하세요 (예를 들어 새로 지원되는 언어나 주요 변경 사항을 강조할 수 있습니다).
6. 릴리스를 게시하세요.
7. PyPI 게시 워크플로가 성공적으로 완료되고 새 패키지가 프로젝트 페이지에 표시되는지 확인하세요.