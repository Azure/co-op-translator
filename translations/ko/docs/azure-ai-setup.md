# Azure AI 설정

이 가이드를 사용해 텍스트 및 이미지 번역을 위한 Azure OpenAI를 구성하거나 별도의 OCR 서비스를 추가하세요.

## Azure Vision Image Analysis에서 마이그레이션

!!! warning "Azure Vision Image Analysis 4.0은 2028년 9월 25일에 지원이 종료됩니다"
    Microsoft는 [Image Analysis 4.0을 더 이상 사용하지 않도록 했습니다](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview-image-analysis). 지원 종료 후에는 요청이 실패합니다. 이 공급자를 일시적으로 계속 사용하려면 명시적으로 설정하고 `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision` Azure AI Service 자격 증명을 유지하세요.

0.25.0부터 공급자가 설정되지 않았거나 빈 값이면 **Azure OpenAI의 GPT-6.1 Terra**. 가 선택됩니다. 별도의 OCR 키가 있더라도 구성된 Azure OpenAI 리소스로 전체 이미지가 전송됩니다. 업그레이드하기 전에 데이터 처리 요구 사항과 배포를 확인하세요. 이는 `translate -img`콘텐츠 유형 플래그 없이 실행하는 경우와 이미지를 번역하는 API 워크플로에 영향을 줍니다. 텍스트 전용 실행에는 영향을 주지 않습니다.

프로젝트의 `.env` 파일이나 번역 단계의 `env` 설정에서 다음 옵션 중 하나를 선택하세요.

| 공급자 | 설정 `CO_OP_TRANSLATOR_VISION_PROVIDER` 을 | 확인할 사항 |
| --- | --- | --- |
| [Azure OpenAI의 GPT-6.1 Terra](#translate-images-with-azure-openai) | `azure_openai` (기본값) | Terra 배포를 구성하세요. 별도의 OCR 키나 엔드포인트는 필요하지 않습니다. |
| [Document Intelligence Read](#configure-separate-image-ocr) | `azure_document_intelligence` | 텍스트 모델은 그대로 사용하세요. 해당 리소스가 `AZURE_AI_SERVICE_ENDPOINT` Read를 지원하는지, 키가 해당 리소스에 속하는지 확인하세요. |


Microsoft의 [OCR 마이그레이션 가이드](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options) 에는 대안으로 Document Intelligence가 소개되어 있습니다. 전체 워크플로를 전환하기 전에 새 공급자를 새 이미지로 테스트하세요. 기존 번역은 캐시에서 재사용할 수 있습니다.

## 필수 조건

- Azure 구독.
- Azure AI 리소스와 모델 배포를 만들거나 사용할 수 있는 권한.
- 선택한 공급자에 필요한 Azure 리소스에 대한 액세스 권한.

## Azure AI 프로젝트 만들기

1. 열기 [Azure AI Foundry](https://ai.azure.com).
2. 프로젝트를 만들거나 선택합니다.
3. 프로젝트의 AI 허브를 만들거나 선택합니다.
4. 만든 후 프로젝트 개요를 엽니다.

## Azure OpenAI 모델 배포

1. 프로젝트에서 **모델 + 엔드포인트**.
2. 를 선택합니다. **모델 배포**.
3. 를 선택합니다. `gpt-6.1-terra` 기본 이미지 워크플로에는 이를 선택하고, 텍스트에는 원하는 모델을 선택합니다.
4. 모델을 배포합니다.
5. 엔드포인트, 배포 이름, 모델 이름, API 키 및 API 버전을 기록합니다.

!!! note
    Azure OpenAI API 버전은 Azure AI Foundry에 표시되는 모델 버전과 별개입니다. 배포에 지원되는 API 버전을 선택하세요.

## Azure OpenAI로 이미지 번역

가 `AZURE_OPENAI_MODEL_NAME=gpt-6.1-terra`이면 이미지는 채팅 배포를 사용합니다. 다른 텍스트 모델을 사용하는 경우, 이미지는 기본적으로 같은 Azure 리소스에 있는 `gpt-6.1-terra` 이름의 배포를 사용합니다. 어느 쪽 이름이든 재정의하려면 `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` 을 설정하세요. 번호가 붙은 자격 증명 세트에는 `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME_1`와 같은 해당 접미사를 사용하세요. 이 설정은 텍스트 번역에 영향을 주지 않습니다. Co-op Translator는 배포를 프로비저닝하거나 공급자를 자동으로 전환하지 않습니다.

Azure OpenAI v1 Chat Completions 엔드포인트에서 이미지 입력, JSON 객체 응답 및 낮은 추론 수준을 지원하는 배포를 사용하세요. 다음 예제에서는 GPT-6.1 Terra를 사용합니다. 배포 이름을 Foundry에서 선택한 이름으로 바꾸세요.

```bash
# Default image provider, no selector required
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

작은 폴더에서 `translate -l ko -img --root-dir ./sample-images --concurrency 1` 를 실행하고 새 이미지를 사용하세요. 기존 번역은 원본을 기준으로 캐시되므로 공급자만 전환해도 새로 번역되지 않습니다.

- 이 모드에서는 구성된 Azure OpenAI 배포로 첫 번째 프레임 전체가 전송됩니다. 별도의 OCR 설정을 건너뛰고 `AZURE_AI_SERVICE_*`을 생략할 수 있습니다. 표준 Azure OpenAI 구성과 상태 확인에 사용할 API 버전은 유지하세요.
- 작은 이미지 탐색을 포함한 시작 확인이 끝나면 이미지 및 대상 언어별로 요청 하나를 보내 원문 텍스트, 번역 및 사각형을 반환합니다. 번호가 붙은 자격 증명 세트로 대체하면 요청이 추가될 수 있습니다. 각 배포는 동일한 기능을 지원해야 합니다.
- 렌더러는 변경되지 않은 텍스트를 원래 위치에 둡니다. 사각형이 없거나 잘못되었거나 하나로 합쳐진 경우, 또는 응답이 불완전한 경우에는 이미지를 저장하기 전에 실패 처리합니다. 명시적으로 빈 목록을 반환하면 원본이 유지됩니다.
- 게시하기 전에 결과를 확인하세요. 단어가 정확하더라도 작은 라벨, 회전된 텍스트, 줄바꿈된 문장 및 가까이 있는 아이콘은 잘못 배치될 수 있습니다.

## 별도의 이미지 OCR 구성

이미지 번역은 텍스트와 픽셀 다각형을 추출하고, 텍스트를 번역한 다음, 번역된 줄을 원본 이미지에 다시 렌더링합니다. 이미지 전체를 새로 생성하지는 않습니다.

선택 사항인 별도 OCR에는 **Document Intelligence Read** 를 API 버전 `2024-11-30`과 함께 사용하세요. Document Intelligence 리소스 또는 이 API를 지원하는 Foundry/Azure AI Services 리소스를 사용하세요. 다음을 사용해 선택합니다. `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`OCR 자격 증명에는 번호가 붙은 대체 세트를 포함해 아래의 동일한 `AZURE_AI_SERVICE_*` 변수를 사용합니다.

원본 PNG, JPEG 및 WebP 이미지는 렌더러의 픽셀 그리드를 변경하지 않고 OCR용 PNG로 정규화됩니다. 기존 렌더러와 마찬가지로 애니메이션 이미지의 첫 번째 프레임만 번역됩니다.

Document Intelligence를 선택하면 Read에 직접 연결해 연결 상태를 확인합니다.

Azure AI 프로젝트에서 Azure AI Services 키와 엔드포인트를 찾습니다.

![Azure AI 서비스 정보 찾기](../../../docs/assets/find-azure-ai-info.png)

다음 항목을 기록합니다.

- Azure AI Service 엔드포인트
- Azure AI Service API 키

## 환경 변수

자격 증명을 `.env` 파일이나 CI 비밀에 추가하세요.

```bash
# Separate OCR with Document Intelligence Read
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"

# Example text provider for translating extracted lines
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

텍스트 모델은 계속 구성할 수 있습니다. Terra는 예시일 뿐, 하드코딩된 필수 모델이 아닙니다. Luna를 사용하려면 사용 가능한 Luna 배포에 맞게 모델 및 배포 변수를 설정하세요. 선택한 배포는 구조화된 번역 출력을 지원하고 OCR 줄마다 하나의 출력을 유지해야 합니다.

또한 `azure_openai` 을 선택된 상태로 유지하고 동일한 `AZURE_AI_SERVICE_*` 자격 증명을 대체 항목으로 구성할 수 있습니다. Azure OpenAI가 잘못되었거나 잘린 이미지 응답을 반환하면 Co-op Translator는 해당 이미지와 언어에 한해서만 Document Intelligence Read로 재시도한 다음, 추출된 줄을 소규모 묶음으로 번역합니다. OCR 자격 증명이 없으면 원래 응답 오류가 보고됩니다.

먼저 이미지 전용 번역을 소규모로 실행하세요.

```bash
translate -l ko -img --root-dir ./sample-images --concurrency 1
```

실패한 이미지는 실패로 보고되며, 부분 실패를 나타내는 0이 아닌 CLI 종료 코드가 반환됩니다. 원본 이미지의 성공한 복사본처럼 보이도록 대체되지 않으며 다음 실행에서 다시 시도됩니다. 인식된 텍스트가 없는 성공한 이미지는 원본을 유지할 수 있습니다. 명시적 성공 상태가 기록되기 전에 생성된 이미지 메타데이터는 한 번 다시 처리됩니다. 이전 메타데이터에 원본 이미지로 대체된 실패가 기록되어 있을 수 있기 때문입니다.

Co-op Translator는 선택적 대체 자격 증명 세트도 지원합니다. 전체 공급자 세트를 복사하고 다음과 같은 접미사를 추가하세요. `_1` 또는 `_2`; 대체 세트의 모든 변수는 동일한 접미사를 사용해야 합니다.

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"
```

## 다음 단계

- 다음으로 돌아가세요. [구성](configuration.md) 에서 로컬 또는 CI 환경 변수를 설정하세요.
- 를 사용해 [CLI 참조](cli.md) 에서 번역 명령을 확인하세요.
- 를 사용해 [GitHub Actions](github-actions.md) 에서 번역 풀 리퀘스트를 자동화하세요.