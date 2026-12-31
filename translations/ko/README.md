# Co-op Translator

소스가 발전해도 GitHub 문서를 최신 상태로 유지하세요.

Co-op Translator는 변경된 소스 콘텐츠를 감지하고, 오래된 번역을 업데이트하며, Markdown, Jupyter 노트북 및 이미지의 링크와 구조를 보존합니다.

**AI 에이전트를 사용하나요?** 저장소 문서를 번역하려면 [Co-op Translator 스킬](./docs/agents.md) 을 설치하세요. 변경된 파일을 동기화하고 결과를 검토할 수 있습니다. 여러 언어, 서로 연결된 문서 또는 반복적인 업데이트를 일관된 워크플로로 처리할 때 사용하세요.

다음으로 Markdown과 노트북을 번역하세요: **Azure OpenAI, OpenAI 또는 Anthropic**. 이미지 번역의 기본 제공자는 **Azure OpenAI의 GPT-6.1 Terra**. 입니다. 한 번의 요청으로 텍스트를 읽고 번역한 다음, 기존 렌더러가 원본 이미지에 텍스트를 배치합니다. [Terra를 구성하거나 Document Intelligence Read를 선택하세요](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Document Intelligence 자격 증명이 구성되어 있으면, Azure OpenAI 이미지 응답이 유효하지 않을 경우 해당 이미지와 언어에 대해 OCR과 텍스트 번역을 별도로 수행해 다시 시도합니다.

> [!WARNING]
> **0.24.x에서 업그레이드** — 이미지 제공자를 선택하지 않으면 이제 이미지 작업에서 전체 이미지를 Azure OpenAI로 보냅니다. 업그레이드하기 전에 Terra 배포를 구성하거나 `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` 별도의 OCR을 사용하도록 설정하세요. 이전 제공자를 임시로 계속 사용하려면 `azure_computer_vision` 을 명시적으로 설정하세요. Microsoft는 [2028년 9월 25일에 Image Analysis 4.0 지원을 종료합니다](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options). 텍스트만 처리하는 작업에는 영향이 없습니다.

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![Python 패키지](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![컨테이너: GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![라이선스: MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![월간 다운로드](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[시작하기](#get-started)** · **[실제 저장소 보기](#see-co-op-translator-in-real-repositories)** · **[문서 읽기](https://azure.github.io/co-op-translator/)**

## 결과를 확인하고 직접 사용해 보세요

다음에서 Co-op Translator가 사용되는 모습을 확인하세요: **초보자를 위한 AI 에이전트**: 동일한 README 섹션을 영어와 한국어로 볼 수 있습니다.

| 영어 | 한국어 |
| --- | --- |
| [![영어 README: 시작하기](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![한국어 README: 시작하기](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[영어 원문](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [한국어 번역](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[간단한 번역 예제를 사용해 보세요](./docs/first-translation.md)**: 자격 증명 없이 Markdown 파일 두 개를 미리 보고 번역한 다음, 소스를 수정하고 번역 차이와 검토 결과를 확인하세요.

CLI는 변경된 파일을 업데이트하고 변경되지 않은 번역은 건너뜁니다.

**번역을 직접 수정하는 경우?** 소스가 변경되면 기본 CLI 및 Actions 워크플로는 영향을 받는 파일 전체를 다시 번역하므로 작성한 문구를 덮어쓸 수 있습니다. 병합하기 전에 각 업데이트를 검토하세요. Markdown 블록 수준에서 승인된 사람의 수정을 보존하려면 선택 사항인 [Python API 번역 상태 제공자](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

Python 통합에서는 별도의 [Markdown 복구용 Azure 배포](./docs/api.md#configure-markdown-recovery-models).

## Co-op Translator를 선택해야 하는 이유

모델이 텍스트를 반환한다고 번역이 끝나는 것은 아닙니다. 저장소 규모의 문서는 모든 소스 변경 후에도 완전하고 탐색하기 쉬우며 동기화된 상태를 유지해야 합니다.

| 문제 | Co-op Translator의 지원 방식 |
| --- | --- |
| 소스 콘텐츠가 계속 변경됨 | 소스 해시와 언어별 메타데이터로 오래된 파일을 식별하고, 변경되지 않은 번역은 건너뜁니다. |
| 긴 문서는 한 번의 안정적인 모델 응답으로 처리하기 어려움 | Markdown을 관리하기 쉬운 청크로 분할하며, 실패한 섹션은 재시도하고 다시 분할합니다. |
| 모델이 Markdown 구조나 링크 대상을 변경할 수 있음 | 구조 검사와 파서 기반 보호 기능으로 Markdown URL, 코드 및 구조를 보존합니다. |
| 링크는 번역된 저장소 트리를 따라야 함 | Markdown, 노트북, 이미지 및 README 파일의 상대 링크를 번역된 저장소 트리에 맞게 다시 작성합니다. `translations/<lang>/...`. |
| 저장소에는 일반 텍스트 외에도 더 많은 것이 포함됨 | 하나의 워크플로로 Markdown, Jupyter 노트북, 이미지 텍스트 및 저장소 수준의 검토를 처리할 수 있습니다. |

## 실제 저장소에서 Co-op Translator 사용 사례 보기

Co-op Translator는 강의, 코드 샘플, 링크, 노트북 및 지원 자산을 결합한 Microsoft 오픈 소스 학습 저장소에서 사용되어 왔습니다.

| 저장소 | 번역 |
| --- | --- |
| [초보자를 위한 AI 에이전트](https://github.com/microsoft/ai-agents-for-beginners) | [번역 찾아보기](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [초보자를 위한 생성형 AI](https://github.com/microsoft/generative-ai-for-beginners) | [번역 찾아보기](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [초보자를 위한 MCP](https://github.com/microsoft/mcp-for-beginners) | [번역 찾아보기](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>다국어로 제공되는 Microsoft 학습 저장소 더 살펴보기</summary>

- [초보자를 위한 LangChain4j](https://github.com/microsoft/LangChain4j-for-Beginners)
- [초보자를 위한 AZD](https://github.com/microsoft/AZD-for-beginners)
- [초보자를 위한 Edge AI](https://github.com/microsoft/edgeai-for-beginners)
- [AI 에이전트 구축: 기초부터 프로덕션까지](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)
- [MCP 서버 및 PostgreSQL 샘플 - 소매 판매 분석](https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail)
- [.NET을 활용한 초보자를 위한 생성형 AI](https://github.com/microsoft/Generative-AI-for-beginners-dotnet)
- [Java를 활용한 초보자를 위한 생성형 AI](https://github.com/microsoft/generative-ai-for-beginners-java)
- [초보자를 위한 머신러닝](https://aka.ms/ml-beginners)
- [초보자를 위한 데이터 과학](https://aka.ms/datascience-beginners)
- [초보자를 위한 AI](https://aka.ms/ai-beginners)
- [초보자를 위한 사이버 보안](https://github.com/microsoft/Security-101)
- [초보자를 위한 웹 개발](https://aka.ms/webdev-beginners)
- [초보자를 위한 IoT](https://aka.ms/iot-beginners)
- [PhiCookBook](https://github.com/microsoft/PhiCookBook)

</details>

## 시작하기

제공자 자격 증명을 구성하지 않고도 Co-op Translator를 설치하고 작업을 미리 볼 수 있습니다:

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

구성 [Azure OpenAI, OpenAI 또는 Anthropic 자격 증명](./docs/configuration.md)을 설정한 다음 번역 및 결정적 검토를 실행하세요:

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

처음 실행하는 경우 [워크플로를 선택하세요](./docs/workflows.md). 로컬 번역, Python 자동화, GitHub Actions, 컨테이너, 에이전트 또는 편집기 통합을 비교합니다.

사용자 지정 번역 폴더가 있는 문서 사이트에서는
`translate -r docs --translations-dir i18n -l "ko" -md` 를 사용해 결과를
`docs/i18n/ko/`에 작성하세요. 경로 규칙은 [CLI 참조](./docs/cli.md#common-examples) 를 확인하세요.

더 많은 텍스트를 일괄 처리하려면 `translate -l "ko ja" -md --concurrency 4` 를 사용해 최대 네 개 파일의/언어 번역을 동시에 처리하세요. 기본값은 하나입니다. 자세한 범위와 사용법은 [텍스트 동시성](./docs/cli.md#text-concurrency) 을 확인하세요.

번역 풀 리퀘스트를 먼저 만들고 싶으신가요? 다음 안내를 따르세요: [첫 README 번역 PR](./docs/github-actions.md#your-first-readme-translation-pr): 언어 하나를 선택하고 작업을 미리 본 다음, 병합 전에 README 번역을 생성하고 검토하세요. 이미지 서비스 설정은 필요하지 않습니다.

## 작동 방식

1. **계획:** 저장소를 검색하고, 언어 코드를 정규화하며, 새 소스 콘텐츠와 오래된 소스 콘텐츠를 식별합니다.
2. **번역:** 구성된 제공자를 사용해 Markdown, 노트북 셀 및 이미지 텍스트를 처리합니다. MCP 호스트 에이전트는 Markdown 및 노트북 청크를 번역할 수 있습니다.
3. **구조 보존:** 코드와 URL 대상을 보호한 다음, 번역된 저장소 트리에 맞게 상대 경로를 다시 작성합니다.
4. **추적 및 검토:** 언어별 메타데이터를 저장하여 이후 실행에서 변경되지 않은 파일을 건너뛰고, 누락되거나 오래되었거나 구조가 불완전한 번역을 보고합니다.

번역된 콘텐츠는 저장소에 남아 검토와 버전 관리가 가능하며, 소스와 함께 업데이트할 수 있습니다.

이제 소스 파일과 노트북 셀에 SHA-256을 사용합니다. 업그레이드 시 이전 MD5 메타데이터가 있는 번역은 한 번 오래된 것으로 표시됩니다. 유료 번역을 일괄 실행하기 전에 `translate -l "ko" -md --dry-run` 를 사용해 영향을 받는 파일을 미리 확인하세요.

언어별 메타데이터는 번역의 최신 상태를 추적합니다. 자세한 내용은 [번역을 버전 관리되는 소프트웨어 아티팩트로 관리하기](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## 인터페이스 선택

| 인터페이스 | 적합한 용도 | 안내서 |
| --- | --- | --- |
| CLI | 로컬 저장소 작업 및 스크립트 | [CLI 참조](./docs/cli.md) |
| Python API | 애플리케이션 및 사용자 지정 자동화 | [Python API](./docs/api.md) |
| MCP 서버 | Markdown 및 노트북 청크의 호스트 에이전트 번역을 포함한 에이전트 및 편집기 워크플로 | [MCP 서버](./docs/mcp.md) |
| GitHub Actions | CI에서 저장소 번역 | [GitHub Actions](./docs/github-actions.md) |
| 컨테이너 | 격리되거나 반복 가능한 CLI 실행 | [빠른 실행](#container) |

### 컨테이너

Bash 또는 Zsh를 사용한 컨테이너 빠른 실행:

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

PowerShell을 사용한 컨테이너 빠른 실행:

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## Microsoft 소개 자료

- **Microsoft의 AI의 미래 시리즈:** [Co-op Translator로 글로벌 협업 실현: Azure AI Foundry를 사용한 Markdown 및 이미지 번역 자동화](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **Microsoft에서 열기:** [Co-op Translator로 다국어 접근성 향상: Phi-3 Cookbook 사례 연구](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [다국어 활용 역량 높이기: Azure로 Co-op Translator 알아보기](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![Microsoft에서 열기: Co-op Translator와 Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## 사례 연구 및 엔지니어링 심층 분석

### 사례 연구

- [Co-op Translator를 사용한 Markdown 및 이미지 번역 자동화: Phi-3 Cookbook 사례 연구](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [하루도 안 되어 AI 및 ML 초보자 교육과정 번역하기](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### 엔지니어링 심층 분석

- [문서 번역 다시 생각하기: 번역을 버전 관리되는 소프트웨어 자산으로 다루기](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [AI 번역에서 손상된 Markdown 수정하기: 프로덕션 파이프라인 강화](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## 문서

- [문서 사이트](https://azure.github.io/co-op-translator/)
- [워크플로 선택](./docs/workflows.md)
- [구성](./docs/configuration.md)
- [Azure AI 설정](./docs/azure-ai-setup.md)
- [CLI 참조](./docs/cli.md)
- [Python API](./docs/api.md)
- [MCP 서버](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [README 언어 템플릿](./docs/readme-languages-template.md)
- [지원 언어](./docs/supported-languages.md)
- [문제 해결](./docs/troubleshooting.md)

### Microsoft 전용 안내서

> [!NOTE]
> Microsoft “For Beginners” 저장소의 유지 관리자만을 위한 안내입니다.

- [“기타 강좌” 목록 업데이트](./docs/microsoft-beginners.md)

## 지원 언어 및 복제

Co-op Translator는 50개 이상의 언어 및 로캘 코드를 지원합니다. 이 섹션을 펼쳐 번역된 README 파일을 찾아보고, 번역 자산 없이 저장소를 복제하는 방법을 확인하세요.

<details>
<summary>지원 언어 및 sparse-checkout 안내 보기</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[아랍어](../ar/README.md) | [벵골어](../bn/README.md) | [불가리아어](../bg/README.md) | [버마어 (미얀마어)](../my/README.md) | [중국어 (간체)](../zh-CN/README.md) | [중국어 (번체(홍콩))](../zh-HK/README.md) | [중국어 (번체(마카오))](../zh-MO/README.md) | [중국어 (번체(대만))](../zh-TW/README.md) | [크로아티아어](../hr/README.md) | [체코어](../cs/README.md) | [덴마크어](../da/README.md) | [네덜란드어](../nl/README.md) | [에스토니아어](../et/README.md) | [핀란드어](../fi/README.md) | [프랑스어](../fr/README.md) | [독일어](../de/README.md) | [그리스어](../el/README.md) | [히브리어](../he/README.md) | [힌디어](../hi/README.md) | [헝가리어](../hu/README.md) | [인도네시아어](../id/README.md) | [이탈리아어](../it/README.md) | [일본어](../ja/README.md) | [칸나다어](../kn/README.md) | [크메르어](../km/README.md) | [한국어](./README.md) | [리투아니아어](../lt/README.md) | [말레이어](../ms/README.md) | [말라얄람어](../ml/README.md) | [마라티어](../mr/README.md) | [네팔어](../ne/README.md) | [나이지리아 피진어](../pcm/README.md) | [노르웨이어](../no/README.md) | [페르시아어 (파르시어)](../fa/README.md) | [폴란드어](../pl/README.md) | [포르투갈어 (브라질)](../pt-BR/README.md) | [포르투갈어 (포르투갈)](../pt-PT/README.md) | [펀자브어 (구르무키 문자)](../pa/README.md) | [루마니아어](../ro/README.md) | [러시아어](../ru/README.md) | [세르비아어 (키릴 문자)](../sr/README.md) | [슬로바키아어](../sk/README.md) | [슬로베니아어](../sl/README.md) | [스페인어](../es/README.md) | [스와힐리어](../sw/README.md) | [스웨덴어](../sv/README.md) | [타갈로그어 (필리핀어)](../tl/README.md) | [타밀어](../ta/README.md) | [텔루구어](../te/README.md) | [태국어](../th/README.md) | [터키어](../tr/README.md) | [우크라이나어](../uk/README.md) | [우르두어](../ur/README.md) | [베트남어](../vi/README.md)

> **로컬에서 복제하기?**
>
> 이 저장소에는 50개가 넘는 언어 번역이 포함되어 있어 다운로드 크기가 크게 늘어납니다. 번역 없이 복제하려면 sparse checkout을 사용하세요:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/Azure/co-op-translator.git
> cd co-op-translator
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/Azure/co-op-translator.git
> cd co-op-translator
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> 이렇게 하면 훨씬 빠르게 다운로드하면서도 강좌를 완료하는 데 필요한 모든 항목을 가져올 수 있습니다.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## 기여하기

언어를 아시나요? 번역에 문제가 있는 것을 발견하셨나요? [코딩 없이 첫 기여를 해보세요](./CONTRIBUTING.md#your-first-contribution-no-coding-required) 예시를 공유하거나 제안된 수정 사항을 검토할 수 있습니다.

다음을 참조하세요 [CONTRIBUTING.md](./CONTRIBUTING.md) 개발 환경 설정, 코딩 규칙, 풀 리퀘스트 지침을 확인할 수 있습니다.

[![co-op-translator 기여자](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## 행동 강령

이 프로젝트는 다음을 채택했습니다: [Microsoft 오픈 소스 행동 강령](https://opensource.microsoft.com/codeofconduct/).
자세한 내용은 다음을 참조하세요: [행동 강령 FAQ](https://opensource.microsoft.com/codeofconduct/faq/) 또는 다음 주소로 문의하세요: [opencode@microsoft.com](mailto:opencode@microsoft.com) 추가 질문이나 의견을 보내실 수 있습니다.

## 책임 있는 AI

Microsoft는 고객이 AI 제품을 책임감 있게 사용할 수 있도록 지원하고, 배운 내용을 공유하며, 투명성 노트와 영향 평가와 같은 도구를 통해 신뢰를 바탕으로 한 파트너십을 구축하기 위해 노력하고 있습니다. 이러한 자료 중 다수는 다음에서 확인할 수 있습니다 [https://aka.ms/RAI](https://aka.ms/RAI).
Microsoft의 책임 있는 AI 접근 방식은 공정성, 신뢰성 및 안전성, 개인정보 보호 및 보안, 포용성, 투명성, 책임성이라는 AI 원칙에 기반합니다.

이 샘플에서 사용된 것과 같은 대규모 자연어, 이미지 및 음성 모델은 불공정하거나 신뢰할 수 없거나 불쾌감을 주는 방식으로 작동할 가능성이 있으며, 그 결과 피해를 일으킬 수 있습니다. 다음 자료를 참조하여 [Azure OpenAI 서비스 투명성 노트](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) 위험과 제한 사항에 대해 알아보세요.

이러한 위험을 완화하기 위해 권장되는 접근 방식은 유해한 동작을 감지하고 방지할 수 있는 안전 시스템을 아키텍처에 포함하는 것입니다. [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) 는 애플리케이션 및 서비스에서 사용자 생성 및 AI 생성 유해 콘텐츠를 감지할 수 있는 독립적인 보호 계층을 제공합니다. Azure AI Content Safety에는 유해한 자료를 감지할 수 있는 텍스트 및 이미지 API가 포함되어 있습니다. 또한 다양한 형식의 유해 콘텐츠를 감지하는 샘플 코드를 확인하고, 살펴보고, 시험해 볼 수 있는 대화형 Content Safety Studio도 제공합니다. 다음 [빠른 시작 설명서](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) 에서는 서비스에 요청을 보내는 방법을 안내합니다.

고려해야 할 또 다른 측면은 애플리케이션의 전반적인 성능입니다. 다중 모달 및 다중 모델 애플리케이션에서 성능이란 유해한 출력을 생성하지 않는 것을 포함하여 시스템이 사용자와 여러분의 기대대로 작동하는 것을 의미합니다. 다음을 사용하여 전체 애플리케이션의 성능을 평가하는 것이 중요합니다 [생성 품질 및 위험·안전성 메트릭](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

개발 환경에서 다음을 사용하여 AI 애플리케이션을 평가할 수 있습니다 [prompt flow SDK](https://microsoft.github.io/promptflow/index.html). 테스트 데이터 세트나 목표를 제공하면, 기본 제공 평가기 또는 원하는 사용자 지정 평가기를 사용하여 생성형 AI 애플리케이션의 생성 결과를 정량적으로 측정할 수 있습니다. prompt flow SDK를 사용하여 시스템 평가를 시작하려면 다음을 따르세요 [빠른 시작 가이드](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk). 평가 실행을 완료하면 다음을 수행할 수 있습니다 [Azure AI Studio에서 결과 시각화](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## 상표

이 프로젝트에는 프로젝트, 제품 또는 서비스의 상표나 로고가 포함될 수 있습니다. Microsoft 상표
또는 로고의 승인된 사용은
[Microsoft 상표 및 브랜드 가이드라인](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
을 준수해야 합니다. 이 프로젝트의 수정 버전에서 Microsoft 상표나 로고를 사용해 혼동을 일으키거나 Microsoft가 후원하는 것처럼 암시해서는 안 됩니다.
타사 상표나 로고를 사용하는 경우 해당 타사의 정책을 따라야 합니다.

## 도움 받기

프로젝트에 문제가 있으면 다음을 열어 주세요: [GitHub 이슈](https://github.com/Azure/co-op-translator/issues). AI 애플리케이션 개발에 관한 질문은 Microsoft Foundry 커뮤니티 채널을 이용하세요:

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Microsoft Foundry 개발자 포럼](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)