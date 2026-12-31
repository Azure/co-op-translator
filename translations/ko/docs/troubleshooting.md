# 문제 해결

번역 실행이 예기치 않게 성공하거나, 구성 중에 실패하거나, 검토가 필요한 출력을 생성할 때 이 페이지를 사용하세요.

## 여기서 시작

1. 먼저 다음과 같이 범위를 좁힌 명령을 실행하세요 `translate -l "ko" -md`.
2. 콘솔 디버그 로그를 보려면 `-d` 을 추가하세요.
3. 디버그 로그를 `-s` 아래에 저장하려면 `<root-dir>/logs/`.
4. 번역 후 `co-op-review` 를 실행하여 최신 상태인지, 구조가 올바른지, 로컬 링크에 문제가 없는지 확인하세요.

```bash
translate -l "ko" -md -d -s
co-op-review -l "ko"
```

## 구성 오류

### 언어 모델 제공업체가 없음

오류:

```text
No language model configuration found.
```

해결 방법:

- Azure OpenAI, OpenAI 또는 Anthropic을 구성하세요.
- 명령이 실행되는 환경에 변수가 설정되어 있는지 확인하세요.
- 로컬에서 사용하려면 프로젝트 루트에 있는 `.env` 에 변수를 입력하세요.

자세한 내용은 [구성](configuration.md).

### 이미지 분석 서비스 종료 안내

이 경고는 이미지 번역에 Azure Vision Image Analysis 4.0을 사용하고 있다는 뜻입니다. Microsoft는 2028년 9월 25일에 이 서비스를 종료할 예정입니다. 서비스 종료 전까지는 기존 호출을 계속 사용할 수 있습니다. [로컬 환경과 CI 워크플로에서](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) 대체 서비스를 선택하세요.

### 이미지 제공업체 자격 증명 누락

- Document Intelligence Read를 사용하려면 `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`, `AZURE_AI_SERVICE_API_KEY` 및 `AZURE_AI_SERVICE_ENDPOINT`.
- 을 설정하세요. 기본 GPT-6.1 Terra 제공업체를 사용하려면 Azure OpenAI 자격 증명과 배포를 확인하세요. 배포가 누락된 경우 구성된 리소스에서 `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` 를 확인하세요.
- 텍스트만 번역하려면 `-md`, `-nb` 또는 둘 다 사용하세요.

### 잘못된 키 또는 엔드포인트

증상에는 `401`및 공개되지 않은 권한 오류, 엔드포인트 액세스 오류 등이 포함될 수 있습니다.

해결 방법:

- 키와 엔드포인트가 동일한 Azure 리소스에 속하는지 확인하세요.
- 를 사용할 때 해당 리소스가 선택한 이미지 제공업체를 지원하는지 확인하세요. `-img`.
- Azure OpenAI 배포 이름과 API 버전이 배포 설정과 일치하는지 확인하세요.
- 디버그 로그를 사용하여 실행하세요: `translate -l "ko" -md -d -s`.

## 번역된 파일이 없음

일반적인 원인:

- 선택한 플래그가 파일과 일치하지 않습니다.
- 이미 번역된 파일이 있습니다.
- 소스 파일이 제외된 디렉터리에 있습니다.
- 명령을 잘못된 프로젝트 루트에서 실행하고 있습니다.

확인 사항:

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -nb --dry-run
translate -l "ko" -img --dry-run
```

프로젝트 루트 외부에서 명령을 실행할 때는 `--root-dir` 를 사용하세요.

## 예상치 못한 링크 동작

링크 재작성은 선택한 콘텐츠 유형에 따라 달라집니다:

- `-nb` 포함됨: 노트북 링크가 번역된 노트북을 가리킬 수 있습니다.
- `-nb` 제외됨: 노트북 링크가 소스 노트북을 계속 가리킬 수 있습니다.
- `-img` 포함됨: 이미지 링크가 번역된 이미지를 가리킬 수 있습니다.
- `-img` 제외됨: 이미지 링크가 소스 이미지를 계속 가리킬 수 있습니다.

모든 내부 링크가 번역된 출력을 우선하도록 하려면 전체 콘텐츠를 번역하세요:

```bash
translate -l "ko" -md -nb -img
```

번역 후 링크를 검토하세요:

```bash
co-op-review -l "ko"
```

## Markdown 렌더링 문제

번역된 Markdown이 올바르게 렌더링되지 않는 경우:

- 프런트매터의 시작과 끝이 `---`.
- 로 표시되는지 확인하세요.
- 소스 파일과 번역 파일의 코드 펜스 개수가 일치하는지 확인하세요. `co-op-review` 를 실행하여 일반적인 구조 문제를 찾아보세요.
- 출력이 손상된 경우 해당 파일을 다시 번역하세요.

```bash
co-op-review -l "ko" --format github
```

## GitHub Action이 실행됐지만 풀 리퀘스트가 생성되지 않음

에서 `peter-evans/create-pull-request` 브랜치가 기준 브랜치보다 앞서 있지 않다고 보고하면, 워크플로에서 커밋할 파일을 찾지 못한 것입니다.

가능한 원인:

- 번역 실행으로 변경 사항이 생성되지 않았습니다.
- `.gitignore` 에서 `translations/`, `translated_images/`또는 번역된 노트북을 제외합니다.
- `add-paths` 가 생성된 출력 디렉터리와 일치하지 않습니다.
- 번역 단계가 일찍 종료되었습니다.

해결 방법:

1. 생성된 파일이 `translations/` 또는 `translated_images/`.
2. 가 생성된 출력을 무시하지 않는지 확인하세요. `.gitignore` 를 확인하세요.
3. 일치하는 `add-paths`:

   ```yaml
   with:
     add-paths: |
       translations/
       translated_images/
   ```

4. 를 사용하세요.

   ```bash
   translate -l "ko" -md -d -s
   ```

5. 번역 명령에 디버그 플래그를 임시로 추가하세요:

   ```yaml
   permissions:
     contents: write
     pull-requests: write
   ```

## 워크플로 권한에 다음 항목이 포함되어 있는지 확인하세요:

번역 품질 `evaluate` 기계 번역은 사람의 검토가 필요할 수 있습니다. 실험적 품질 점수 산정과 신뢰도가 낮은 번역을 수정하는 워크플로를 원할 때만

!!! 실험적
    `evaluate` 을 사용하세요. 규칙 기반 및 LLM 기반 검사를 사용할 수 있으며, 점수 산정 모델과 메타데이터 동작은 변경될 수 있습니다. 워크플로가 변경에 대비되어 있지 않다면 필수 CI 게이트에는 포함하지 마세요.

결정론적 CI 검사에는 `co-op-review` 를 대신 사용하세요.