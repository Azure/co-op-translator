# Co-op Translator를 AI 에이전트와 함께 사용하기

저장소 문서를 번역한 다음 소스가 변경될 때 최신 상태로 유지합니다.
Co-op Translator 스킬은 에이전트가 범위를 검사하고 미리 보고
작업을 번역하고 결과를 확인하는 단계를 제공합니다.

## 사용 시기

| 요청 | Co-op Translator를 사용해야 하나요? |
| --- | --- |
| 링크된 Markdown 강의를 여러 언어로 번역 | 예: 저장소 레이아웃을 보존하고 결과를 검토합니다. |
| 병합 후 기존 번역 새로 고침 | 예: 누락되었거나 오래된 파일을 탐지하고 변경되지 않은 번역은 건너뜁니다. |
| 코드 셀과 출력을 유지하면서 노트북 번역 | 예: 에이전트 지원 콘텐츠 API 또는 구성된 공급자를 사용합니다. |
| 모델을 호출하지 않고 번역 최신 상태 확인 | 예: 결정론적 검토를 실행합니다. |
| 채팅에서 짧은 문장 하나 번역 | 보통은 도구가 필요하지 않습니다. |
| 리소스 번들에서 애플리케이션 UI 문자열 현지화 | 해당 리소스 형식에 맞는 워크플로를 사용합니다. |

고정된 문서 크기 임계값은 없습니다. 유용한 신호는 여러 개의
파일 또는 언어, 번역 후에도 유지되어야 하는 링크 및 코드, 반복적인
업데이트입니다. 작은 저장소라도 동기화의 이점을 얻을 수 있습니다.

## 스킬 설치

패키지는 다음 위치에 있습니다
[`plugins/co-op-translator`](https://github.com/Azure/co-op-translator/tree/main/plugins/co-op-translator).
여기에는 이식 가능한 플러그인 매니페스트와 하나의 스킬이 포함됩니다. 로컬 파일 및
명령에 액세스할 수 있는 에이전트가 필요합니다. Python, 모델 자격 증명 또는
MCP 서버는 포함되지 않습니다.

### Codex 플러그인

플러그인이 포함된 체크아웃에서 마켓플레이스를 등록하고 설치합니다:

```bash
codex plugin marketplace add .
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

패키지가 업스트림 기본 브랜치에 제공되면 원격 설치를
다음과 같이 할 수 있습니다:

```bash
codex plugin marketplace add Azure/co-op-translator --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
```

sparse 경로는 체크아웃을 마켓플레이스 및 플러그인 파일로 제한합니다. 패키지를 테스트할 때는 다음을 추가합니다
`--ref <branch-or-tag>` 패키지가 기본 브랜치에 도달하기 전에
브랜치.

설치 후 새 에이전트 세션을 엽니다. 지원되는 데스크톱 클라이언트에서는
저장소 마켓플레이스의 플러그인 브라우저에서도 플러그인을 찾을 수 있습니다.
변경 사항이 표시되지 않으면 플러그인 문서에 설명된 대로 클라이언트를 다시 로드합니다.

### Agent Skills를 지원하는 기타 클라이언트

전체 `plugins/co-op-translator/skills/co-op-translator` 디렉터리
를 클라이언트가 지원하는 스킬 위치에 복사합니다. 이름은 `references/` 로
`SKILL.md`유지합니다. 클라이언트의 설치 지침을 따르세요. 스킬을 저장소 안의
아무 위치에나 두어도 클라이언트가 불러온다는 보장은 없습니다.

MCP를 사용하는 클라이언트에서는 기존 [MCP 서버가](mcp.md) 동일한
번역 API를 제공합니다. 로컬 Python 명령 대신 도구 호출을 원한다면 별도로
구성합니다.

## 에이전트에게 번역 요청하기

Codex 플러그인을 처음 명시적으로 사용하는 경우:

```text
Use $co-op-translator:co-op-translator to translate this repository's Markdown
docs into Korean and Japanese. Preview the work, run the translation, and check
the results.
```

Codex에서는 플러그인 스킬을 다음과 같이 표시합니다 `plugin-name:skill-name`. 독립형 스킬을 복사한 경우
이름은 `co-op-translator`입니다. 클라이언트의 스킬 선택기에 표시된
이름을 사용합니다.

그런 다음 제품 이름 없이 요청해 보세요:

```text
The English docs changed after the merge. Sync the existing Korean and Japanese
translations and show any remaining issues.
```

스킬은 암시적 호출을 허용합니다. 스킬이 선택되는지는
호스트, 요청 및 사용 가능한 다른 스킬에 따라 달라집니다. 설치하면 스킬을
사용할 수 있지만 모든 번역 요청에서 선택된다는 보장은 없습니다.

## 모델 호출 주체 선택

| 모드 | 작동 방식 | 자격 증명 |
| --- | --- | --- |
| 저장소 일괄 처리 | Co-op Translator가 파일을 찾아 공급자를 호출하고 번역 및 최신 상태 메타데이터를 기록합니다. | [Azure OpenAI, OpenAI 또는 Anthropic](configuration.md) |
| 에이전트 지원 콘텐츠 | 호스트 에이전트가 준비된 Markdown 또는 노트북 청크를 번역하고 Co-op Translator가 콘텐츠를 재구성합니다. | 별도의 Co-op Translator LLM 키 불필요 |
| 검토 또는 드라이 런 | Co-op Translator가 로컬 파일을 확인하거나 작업량을 추정합니다. | 공급자 자격 증명 불필요 |

에이전트 구독은 저장소 일괄 처리를 위한 공급자 자격 증명을 제공하지
않습니다. 에이전트 지원 콘텐츠는 저장소 동기화 메타데이터를 생성하지 않습니다.
에이전트 지원 번역도 호스트 에이전트의 모델 사용량을 소비합니다.
저장소 일괄 처리는 구성된 공급자의 요금 및 할당량을 사용합니다. 검토 및
드라이 런은 번역 모델을 호출하지 않지만, 에이전트에게 이를 실행하도록 요청하면
여전히 해당 에이전트의 사용 한도가 차감됩니다.
이미지 텍스트 번역은 [구성된 이미지 공급자](configuration.md#azure-ai-vision)를 사용합니다. 정확한 계약은 [API](api.md) 및 [MCP 예시](mcp.md) 를 참조하세요.

일반 동기화는 오래된 파일을 다시 번역하고 승인된
사람의 표현을 덮어쓸 수 있습니다. diff를 검토하세요. 승인된 편집 내용을 보존하는 통합 기능은 선택 사항인
을 사용할 수 있습니다 [번역 상태 공급자](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## 사용하는 저장소에서 워크플로를 명확히 안내하기

저장소에서 이미 Co-op Translator를 사용하는 경우 클라이언트가 실제로 읽는 에이전트 지침에
간단한 안내를 추가합니다. 예를 들면 다음과 같습니다:

```text
For repository documentation translation or synchronization, use the
co-op-translator skill when available. Keep our existing source root, language
selection, and output layout. Preview the work, run the authorized translation,
then review freshness and run our documentation checks.
```

이는 해당 저장소를 위한 라우팅 힌트입니다. 패키지를 설치하거나
스킬을 전역으로 등록하지는 않습니다.

## 설치 전 검색 가능성

다음은 서로 다른 단계입니다:

1. **프로젝트 찾기.** 검색 가능한 문서, 패키지 메타데이터,
   사용하는 저장소의 링크, 게시된 디렉터리 목록은 에이전트가 Co-op Translator를
   발견할 수 있는 경로를 제공합니다.
2. **통합 설치 또는 활성화.** 사용자 또는 에이전트가 스킬을
   지원되는 설치 경로를 통해 불러옵니다.
3. **작업에 맞게 선택.** 호스트는 해당 설명을 확인하고 일치하는
   요청에 사용할 수 있습니다.

README 변경만으로 모든 에이전트가 도구를 발견하고 설치하게 할 수는 없습니다.
저장소 마켓플레이스는 배포 경로이지 공개 디렉터리 목록이 아닙니다.
공개 디렉터리에 게시하려면 별도의 제출과 검토가 필요합니다. 참조:
[플러그인 유지 관리](agent-plugin-maintenance.md) 패키징 및 유효성 검사에 관한 내용은