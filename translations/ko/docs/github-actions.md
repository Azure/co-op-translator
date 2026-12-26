# GitHub Actions

변경된 문서를 자동으로 번역하고 생성된 결과물과 함께 풀 리퀘스트를 열려면 GitHub Actions를 사용하세요.

표준 `GITHUB_TOKEN` 설정부터 시작하세요. 정책이 허용하는 조직 저장소에도 적용할 수 있습니다. 다음을 참조하세요. [GitHub App 설정](#github-app-setup) 조직에서 App ID를 요구하거나 후속 워크플로 실행을 자동화해야 하는 경우에 사용하세요.

**사람이 수정한 내용:** 이 워크플로는 변경된 원본 파일을 전체 재번역하므로, 번역본에서 직접 수정한 문구를 덮어쓸 수 있습니다. 병합하기 전에 각 PR을 검토하세요. 승인된 수정 사항을 Markdown 블록 단위로 보존하려면 [Python API 번역 상태 제공자](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## 첫 README 번역 PR

루트에 있는 `README.md` 하나와 대상 언어 하나로 시작하세요. 이 워크플로는 Markdown만 번역하므로 Azure AI Vision은 필요하지 않습니다.

1. 복사 [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([GitHub에서 템플릿 보기](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) 을 `.github/workflows/translate-readme.yml` 번역하려는 저장소에 추가하고 해당 저장소의 기본 브랜치에 커밋하세요. 이 템플릿은 `Azure/co-op-translator@main`의 루트 Action을 사용하며, 같은 소스 ref에서 CLI를 설치합니다. 실행을 재현할 수 있도록 검토가 완료된 커밋에 고정하세요.
2. 열고 **작업 > README 번역 > 워크플로 실행**, 언어를 선택한 다음 **미리 보기만** 선택된 상태로 두세요. 미리 보기 단계에서 토큰 예상치를 확인하세요. 미리 보기에서는 모델 제공자를 호출하거나 번역을 작성하거나 PR을 만들지 않습니다.
3. 텍스트 제공자 [하나에 대한 시크릿을 추가하고](#prerequisites)활성화하세요 **GitHub Actions에서 풀 리퀘스트를 생성하고 승인하도록 허용** 아래에서 **설정 > 작업 > 일반**. 템플릿은 해당 작업에 `contents: write` 및 `pull-requests: write` 을 요청합니다. 모든 워크플로의 기본 권한을 변경할 필요는 없습니다. 조직 정책에서 이러한 권한이나 이 설정을 차단하는 경우, 승인된 [GitHub App](#github-app-setup).
4. 다시 워크플로를 실행하되 **미리 보기만** 선택을 해제하세요. 미리 보기, 번역, `co-op-review --readme-only`실행을 거치며, 번역과 검토가 성공한 경우에만 번역 PR을 만들거나 업데이트합니다. 워크플로 요약에는 PR 링크가 표시됩니다.
5. PR의 문구와 파일 변경 사항을 검토한 다음 준비가 되면 병합하세요. 워크플로는 자동으로 병합하지 않습니다.

PR에는 `translations/<language>/README.md` 와 해당 언어의 메타데이터 파일만 포함됩니다. 원본 README는 변경되지 않으며 다른 문서로 연결되는 링크는 계속 원본 문서를 가리킵니다. PR 본문에는 변경된 파일과 구조 검토 결과가 나열됩니다. 번역이나 검토에 실패하면 워크플로 요약과 실패한 단계의 로그를 확인하세요. PR은 생성되지 않습니다. 변경 사항이 없으면 새 PR을 만들 필요가 없습니다.

**조직 및 CI 관련 참고 사항:** GitHub App은 선택 사항이며 조직 소유 저장소의 필수 요건은 아닙니다. 단, `GITHUB_TOKEN`을 사용하는 경우 PR을 열거나 업데이트하거나 다시 여는 풀 리퀘스트 워크플로를 실행하려면 쓰기 액세스 권한이 있는 사용자가 **워크플로 실행 승인**. 을 선택해야 합니다. 이 토큰으로는 푸시 워크플로가 트리거되지 않습니다. 무인 후속 CI를 설정하려면 [GitHub App 설정](#github-app-setup) 및 GitHub의 [워크플로 트리거 규칙](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## 사전 요구 사항

워크플로를 만들기 전에 번역 실행에 필요한 AI 서비스 시크릿을 설정하세요.

텍스트 번역에는 언어 모델 제공자 하나가 필요합니다.

- Azure OpenAI: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI: `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`및 선택 사항인 `OPENAI_ORG_ID` 및 `OPENAI_BASE_URL`
- Anthropic: `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`및 선택 사항인 `ANTHROPIC_BASE_URL`

이미지 번역에는 기본적으로 GPT-6.1 Terra가 사용됩니다. [워크플로를 업그레이드하기 전에 마이그레이션 단계를 확인하세요.](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) 을 생략하는 워크플로 `CO_OP_TRANSLATOR_VISION_PROVIDER`번역 단계에서 제공자를 설정하려면 `env` 을 지정하여 재정의하세요.

- `azure_document_intelligence` 을 사용하며 `AZURE_AI_SERVICE_API_KEY` 및 `AZURE_AI_SERVICE_ENDPOINT` 시크릿을 텍스트 제공자와 함께 사용합니다.
- `azure_openai` (기본 설정) 은 위의 Azure OpenAI 시크릿을 사용합니다. 채팅 모델과 별도의 사용자 지정 Terra 배포를 지정하려면 `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` 을 설정하세요.
- `azure_computer_vision` 은 더 이상 사용되지 않습니다. Image Analysis 4.0은 2028년 9월 25일에 서비스가 종료됩니다.

다음 항목을 참조하세요. [구성](configuration.md) 및 [Azure AI 설정](azure-ai-setup.md) 에서 로컬 구성 세부 정보를 확인하세요.

## 표준 설정

README 워크플로를 사용해 본 후, 이 설정을 사용하여 저장소의 Markdown 파일을 여러 언어로 번역하세요. PR을 열기 전에 Markdown 검토를 실행하며 Azure AI Vision은 필요하지 않습니다.

### 1단계: 저장소 시크릿 추가

대상 저장소에서 <strong>설정</strong> > **시크릿 및 변수** > <strong>작업</strong>, 으로 이동한 다음 워크플로에서 사용할 제공자 시크릿을 추가하세요.

![작업 시크릿 선택](../../../docs/assets/github-actions/select-setting-action.png)

### 2단계: 워크플로 권한 활성화

다음으로 이동하세요. <strong>설정</strong> > <strong>작업</strong> > <strong>일반</strong>.

의 **워크플로 권한**:

1. 에서 **GitHub Actions에서 풀 리퀘스트를 생성하고 승인하도록 허용**.
2. 을 활성화하세요.

아래 작업은 `contents: write` 및 `pull-requests: write` 을 명시적으로 요청합니다. 저장소의 기본 워크플로 권한은 변경하지 마세요. 조직 정책에서 PR 생성을 차단하는 경우 관리자에게 승인된 [GitHub App](#github-app-setup).

### 3단계: 워크플로 추가

을 생성하세요. `.github/workflows/co-op-translator.yml`:

```yaml
name: Co-op Translator

on:
  push:
    branches:
      - main

jobs:
  co-op-translator:
    runs-on: ubuntu-latest
    env:
      TARGET_LANGUAGES: "es fr de"

    permissions:
      contents: write
      pull-requests: write

    steps:
      - name: Checkout repository
        uses: actions/checkout@v4
        with:
          fetch-depth: 0

      - name: Set up Python
        uses: actions/setup-python@v7
        with:
          python-version: "3.11"

      - name: Install Co-op Translator
        run: |
          python -m pip install --upgrade pip
          pip install co-op-translator

      - name: Run Co-op Translator
        env:
          PYTHONIOENCODING: utf-8
          AZURE_OPENAI_API_KEY: ${{ secrets.AZURE_OPENAI_API_KEY }}
          AZURE_OPENAI_ENDPOINT: ${{ secrets.AZURE_OPENAI_ENDPOINT }}
          AZURE_OPENAI_MODEL_NAME: ${{ secrets.AZURE_OPENAI_MODEL_NAME }}
          AZURE_OPENAI_CHAT_DEPLOYMENT_NAME: ${{ secrets.AZURE_OPENAI_CHAT_DEPLOYMENT_NAME }}
          AZURE_OPENAI_API_VERSION: ${{ secrets.AZURE_OPENAI_API_VERSION }}
          OPENAI_API_KEY: ${{ secrets.OPENAI_API_KEY }}
          OPENAI_ORG_ID: ${{ secrets.OPENAI_ORG_ID }}
          OPENAI_CHAT_MODEL_ID: ${{ secrets.OPENAI_CHAT_MODEL_ID }}
          OPENAI_BASE_URL: ${{ secrets.OPENAI_BASE_URL }}
          ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
          ANTHROPIC_MODEL: ${{ secrets.ANTHROPIC_MODEL }}
          ANTHROPIC_BASE_URL: ${{ secrets.ANTHROPIC_BASE_URL }}
        run: |
          translate -l "$TARGET_LANGUAGES" -md -y

      - name: Review Markdown translations
        run: |
          python - <<'PY'
          import os
          from co_op_translator.api import run_review

          run_review(
              language_codes=os.environ["TARGET_LANGUAGES"].split(),
              markdown=True,
              notebook=False,
              output_format="github",
          )
          PY

      - name: Create Pull Request with translations
        uses: peter-evans/create-pull-request@v5
        with:
          token: ${{ secrets.GITHUB_TOKEN }}
          commit-message: "Update translations via Co-op Translator"
          title: "Update translations via Co-op Translator"
          body: |
            This PR updates translations for recent changes to the main branch.
            Markdown structure, freshness, and local links were reviewed.
            Review translation wording before merging.

            Generated by Co-op Translator.
          branch: update-translations
          base: main
          labels: translation, automated-pr
          delete-branch: true
          add-paths: |
            translations/
```

를 프로젝트에 필요한 언어로 변경하세요. 검토 단계는 번역 단계와 동일하게 Python API를 사용하여 Markdown만 확인합니다. 번역 또는 검토 중 오류가 발생하면 PR을 만들기 전에 작업이 중단됩니다. 워크플로는 PR을 자동으로 병합하지 않습니다. 대규모 저장소의 경우 `TARGET_LANGUAGES` 필터를 추가하여 `paths:` 아래에서 `on.push` 문서가 변경될 때만 워크플로가 실행되도록 하세요.

### 선택 사항: 노트북 및 이미지

노트북의 경우 번역 명령에 `-nb` 을 추가하고 검토 단계에서 `notebook=True` 을 설정하세요. 이미지 텍스트의 경우 [제공자 선택 옵션과 필수 시크릿](#prerequisites) 을 번역 단계의 `env`에 전달하고, `-img` 을 명령에 추가하며, `translated_images/` 를 PR 단계의 `add-paths`에 추가하세요. 번역된 이미지를 눈으로 검토하세요. 결정론적 검토는 이미지 텍스트의 정확성이나 언어적 정확성을 보증하지 않습니다.

## GitHub App 설정

조직에서 App ID를 요구하거나 생성된 PR이 `GITHUB_TOKEN` 승인 단계를 거치지 않고 후속 CI를 트리거해야 하는 경우 승인된 GitHub App을 사용하세요. App은 조직 정책을 우회하지 않습니다. 관리자는 여전히 App 설치 및 권한을 제어합니다.

### 1단계: GitHub App 생성 또는 설치

사용할 수 있다면 조직에서 제공하는 기존 App을 사용하거나, 다음에 대한 읽기/쓰기 액세스 권한이 있는 App을 만드세요. <strong>콘텐츠</strong> 및 **풀 리퀘스트**. 필요한 조직 승인을 받은 후 대상 저장소에 설치하세요.

다음 정보를 기록하세요.

- App ID
- 비공개 키 내용

다음과 같이 저장소 시크릿에 저장하세요.

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### 2단계: App 토큰 생성

기존 풀 리퀘스트 단계 바로 앞에 이 단계를 추가하세요. README 템플릿에서는 미리 보기 및 번역 실패 시 App 토큰을 요청하지 않도록 동일한 성공 조건을 사용하세요.

```yaml
      - name: Authenticate GitHub App
        id: generate_token
        if: ${{ !inputs.preview && steps.translate.outcome == 'success' && steps.review.outcome == 'success' }}
        uses: actions/create-github-app-token@v2
        with:
          app-id: ${{ secrets.GH_APP_ID }}
          private-key: ${{ secrets.GH_APP_PRIVATE_KEY }}
          permission-contents: write
          permission-pull-requests: write
```

그런 다음 기존 풀 리퀘스트 단계의 `token` 입력값만 `${{ steps.generate_token.outputs.token }}`으로 변경하세요. 성공 조건, 브랜치, PR 본문 및 `add-paths` 은 그대로 유지하세요. 기본적으로 토큰은 현재 저장소로 범위가 제한됩니다. README 템플릿 대신 표준 설정을 적용하는 경우에는 위의 `if` 를 생략하세요. 해당 워크플로는 기본 성공 조건을 사용하므로 번역과 검토가 성공한 후에만 토큰 및 PR 생성이 실행됩니다.

설치 및 토큰 권한에 관한 자세한 내용은 공식 [create-github-app-token Action](https://github.com/actions/create-github-app-token/tree/v2) 을 참조하세요.

## 실행기 제한

GitHub 호스팅 실행기에는 최대 작업 실행 시간이 있습니다. 저장소가 크거나 대상 언어가 많으면 이 제한을 초과할 수 있습니다.

대규모 번역 작업의 경우 다음을 따르세요.

- 실행당 번역하는 언어 수를 줄이세요.
- 과 같은 콘텐츠 플래그를 사용하거나 `-md`, `-nb`또는 `-img`.
- 저장소 규모나 모델 응답 시간 때문에 호스팅 실행기가 불안정해진다면 자체 호스팅 실행기를 사용하세요.

## CI에서 검토

풀 리퀘스트에서 LLM 또는 Vision 제공자를 호출하지 않고 생성된 번역을 검증하려면 `co-op-review` 을 사용하세요.

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` 은 베타 버전의 결정론적 검토 명령입니다. 검사 항목과 출력 스키마는 변경될 수 있지만, 파일을 쓰거나 모델 제공자를 호출하지 않으므로 CI에서 안전하게 사용할 수 있도록 설계되었습니다.