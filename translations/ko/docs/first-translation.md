# 작은 프로젝트 번역, 편집 및 검토

짧은 Markdown 파일 두 개와 대상 언어 하나로 시작하세요. 번역이 어디에 작성되는지, 원문이 바뀌면 어떤 일이 일어나는지, 결과를 어떻게 확인하는지 살펴봅니다.

## 기록된 결과

이 예제는 2026년 9월 19일 Co-op Translator 0.21.0 및 Azure OpenAI를 사용해 실행했습니다 (`gpt-5-mini`). 수정하지 않은 CLI 명령은 Click의 `CliRunner` 을 통해, 빌드된 wheel과 기존 Python 종속성을 사용하여 실행했습니다.

| 단계 | 결과 |
| --- | --- |
| 미리 보기 | 종료 코드 0; 모델 번역 요청 없음 |
| 최초 번역 | 종료 코드 0; 27.36초 |
| 최초 검토 | 종료 코드 0 |
| README 편집 및 검토 | 종료 코드 1; 오래된 번역 감지 |
| 번역 업데이트 | 종료 코드 0; 22.17초 |
| 업데이트 후 검토 | 종료 코드 0; 오류 또는 경고 없음 |
| 변경되지 않은 가이드 | README 업데이트 전후의 바이트가 동일함 |
| 다시 실행 | 모든 번역 파일의 해시가 동일함; 종료 코드 0 |

이는 개별 실행에서 측정한 결과이며 성능을 보장하지는 않습니다. 설정 시간은 제외했으며 공급자 요금은 측정하지 않았습니다. 변경 사항이 없는 실행도 공급자 상태 확인을 수행할 수 있습니다.

다음 항목을 살펴보세요: [최초 번역](../../../docs/assets/demo/before.txt), [업데이트된 번역](../../../docs/assets/demo/after.txt), [전체 번역 diff](../../../docs/assets/demo/update.diff), [오래된 검토](../../../docs/assets/demo/review-stale.txt), [최종 검토](../../../docs/assets/demo/review-after.txt)및 [실행 세부 정보](../../../docs/assets/demo/results.json). 전체 파일을 번역하면 캡처된 diff에서 볼 수 있듯이 다른 문구도 바뀔 수 있습니다. 두 텍스트 산출물 모두 생성된 고지 사항을 유지합니다.

사람의 검토는 여전히 중요합니다. 캡처된 업데이트에서는 `[사용 가이드](guide.md)을`을 사용하지만, 한국어 조사로는 `[사용 가이드](guide.md)를`이 적절합니다. 텍스트 산출물은 편집된 번역을 모델 출력으로 제시하지 않고 이 출력을 그대로 유지합니다. 이 표현 문제에도 불구하고 구조 검토는 통과합니다.

## 1. 작은 폴더 준비하기

Python 3.11–3.14와 [가상 환경 설정](configuration.md#local-runtime-setup)을 사용하세요. 아래 버전 고정은 기록된 0.21.0 예제를 재현하기 위한 것으로, 새 프로젝트에 권장되는 버전은 아닙니다. 새로 설정할 때는 구성 가이드를 따르세요. [에이전트 워크플로](agents.md) 에는 0.22.0 이상이 필요합니다.

이 예제를 재현하려면 기록된 버전을 설치하세요:

```bash
python -m pip install co-op-translator==0.21.0
mkdir translation-demo
cd translation-demo
git init
```

다음을 다운로드하세요: [README.txt](../../../docs/assets/demo/README.txt) 및 [guide.txt](../../../docs/assets/demo/guide.txt) 이 폴더에 저장하고 다음 이름으로 지정하세요: `README.md` 및 `guide.md`. 가상의 프로젝트 문서로 구성된 작은 파일들이므로 애플리케이션을 설치할 필요는 없습니다.

README에는 코드 블록과 다음으로 연결되는 링크가 있습니다: `guide.md`. 마지막 문장은 다음과 같습니다:

```text
Notes are saved locally.
```

이 폴더에는 이 두 원본 문서만 두세요. 이후의 모든 명령은 `translation-demo` 안에서 실행하며 Bash와 PowerShell에서 작동합니다.

## 2. 자격 증명 없이 미리 보기

```bash
translate -l "ko" -md --dry-run
```

미리 보기는 모델을 호출하거나 번역을 작성하지 않고 번역 작업량을 추정합니다. 토큰 추정치는 요금 견적이 아닙니다. 첫 실행에서는 두 Markdown 파일 모두 새 작업으로 표시되어야 합니다.

## 3. 공급자를 선택하고 번역하기

다음 안내에 따라 공급자 하나를 구성하세요: [구성 가이드](configuration.md): Azure OpenAI, OpenAI 또는 Anthropic. OpenAI 및 Anthropic의 텍스트 번역에는 Azure 계정이 필요하지 않습니다. 이 예제에서는 이미지 서비스가 필요하지 않습니다.

로컬 `.env` 파일을 사용하는 경우 `.env` 이 폴더의 `.gitignore`에 추가하세요. 번역 호출은 공급자 계정을 사용하며 요금이 부과될 수 있습니다.

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

다음을 여세요: `translations/ko/README.md` 및 `translations/ko/guide.md`. 한국어 문구, 코드 블록, 번역된 README에서 번역된 가이드로 연결되는 링크를 확인하세요. 출력 문구는 모델에 따라 달라집니다.

`co-op-review` 은 최신 상태, 구조 및 로컬 링크를 확인합니다. 검사를 통과해도 언어적 정확성이 보장되는 것은 아닙니다. 계속하기 전에 보고된 오류를 해결하세요.

Git으로 성공한 기준 상태를 기록하세요 (필요한 경우 먼저 Git ID를 설정하세요):

```bash
git add README.md guide.md translations
git commit -m "Record initial Korean translation"
```

## 4. 원본 변경하기

에서 `README.md`을 다음 내용으로 바꾸세요: `Notes are saved locally.` 다음을 그대로 유지하세요:

```text
Notes are saved locally as Markdown files.
```

은 변경하지 마세요. 그런 다음 다음을 실행하세요: `guide.md` 검토 결과 README 번역이 오래된 것으로 보고되고 실패 상태로 종료되어야 합니다. 이는 예상된 중간 상태입니다. 미리 보기에서는 변경된 README에 대한 작업이 표시되어야 합니다.

```bash
co-op-review -l "ko"
translate -l "ko" -md --dry-run
```

5. 업데이트하고 diff 확인하기

## 실제 diff를 확인하세요. 기본 CLI는 변경된 파일을 다시 번역하므로 모델이 해당 파일의 다른 문구도 수정할 수 있습니다. 변경되지 않은 가이드에는 diff가 없어야 합니다. 검토 결과 README가 더 이상 오래된 것으로 보고되지 않아야 합니다. 다른 문제가 발견되면 무시하지 말고 조사하세요.

```bash
translate -l "ko" -md
git diff -- README.md translations/ko/README.md
git diff -- translations/ko/guide.md
co-op-review -l "ko"
```

사람이 편집한 Markdown을 블록 단위로 보존하려면

의 선택적 번역 상태 공급자가 필요합니다: [Python API](api.md). 이 CLI 명령에서는 활성화되지 않습니다.

## 6. 변경 사항 없이 다시 실행하기

업데이트된 원본과 번역을 커밋하세요:

```bash
git add README.md translations
git commit -m "Update Korean translation after source edit"
translate -l "ko" -md
git diff --exit-code -- translations
```

현재 번역이 있고 구성이 변경되지 않았으면 번역기는 파일을 건너뜁니다. 마지막 Git 명령은 diff 없이 성공적으로 종료되어야 합니다.

## 다음 단계

- [README만 번역하고 pull request 열기](github-actions.md#your-first-readme-translation-pr).
- [CLI, Python API 또는 MCP 선택](workflows.md).
- [코드를 작성하지 않고 번역 문제 신고하기](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml).