# 유지관리자 안내서

이 페이지에서는 API, CLI 및 문서 사이트가 어떻게 연결되는지 요약합니다.

## 공개 API 경계

안정적인 Python API는 다음에서 내보냅니다:

```python
co_op_translator.api
```

공개 API는 콘텐츠 번역 도우미, 경로 재작성 도우미, 프로젝트 오케스트레이션 및 검토 기능으로 구성됩니다:

```python
from co_op_translator.api import (
    ImageTranslationOptions,
    MarkdownTranslationOptions,
    NotebookTranslationOptions,
    TranslationBaseline,
    TranslationStateProvider,
    TranslationUpdate,
    run_review,
    run_translation,
    rewrite_markdown_paths,
    rewrite_notebook_paths,
    translate_image_content,
    translate_markdown_content,
    translate_notebook_content,
    translate_project,
)
```

`TranslationStateProvider` 은 호스팅 통합을 위한 영속성 경계입니다.
생성된 후보를 승인된 기준선과 분리해 두어
병합되지 않은 번역이 기준 정보의 원천이 되지 않도록 해야 합니다.

새 공개 API를 추가할 때는 다음을 업데이트합니다:

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- 다음에 있는 관련 API 테스트 `tests/co_op_translator/`, 예를 들어 `test_api.py` 또는 `test_review_api.py`

하위 수준 `core` 프로젝트에서 직접 지원하려는 경우가 아니라면 모듈을 안정적인 API로 문서화하지 마세요.

## CLI 진입점

패키지는 다음 Poetry 스크립트를 정의합니다:

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` 스크립트 이름에 따라 디스패치합니다:

- `translate` 을 호출합니다 `co_op_translator.cli.translate.translate_command`
- `evaluate` 을 호출합니다 `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` 을 호출합니다 `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` 을 호출합니다 `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` 을 우회하고 `__main__.py` 을 호출합니다 `co_op_translator.mcp.server:main` 직접 호출합니다.

CLI 옵션을 추가하거나 변경할 때는 다음을 업데이트합니다:

- 관련 `src/co_op_translator/cli/*.py` 명령
- `docs/cli.md`
- 동작이 바뀌는 경우 CLI 관련 테스트

## MCP 서버

MCP 서버는 다음에 구현되어 있습니다:

```python
co_op_translator.mcp.server
```

이 서버는 의도적으로 하위 수준 모듈을 호출하는 대신 공개 Python API를 래핑합니다 `core` 모듈. MCP 클라이언트, Python 호출자 및 CLI가 동일한 동작을 공유하도록 이 경계를 유지하세요.

MCP 도구를 추가하거나 변경할 때는 다음을 업데이트합니다:

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` 공개 API 표면이 바뀌는 경우

저장소 번역 도구는 MCP를 통해 모델이 호출할 수 있으며 많은 파일을 쓸 수 있습니다. 기본값으로 `dry_run=True` 을 유지하고 `confirm_write=True` 실제 실행 모드로 프로젝트를 번역하기 전에 요구합니다.

## 번역 흐름

프로젝트 번역의 상위 수준 흐름은 다음과 같습니다:

1. CLI 인수 또는 API 매개변수를 파싱합니다.
2. 을 사용해 LLM 구성을 검증합니다. `LLMConfig`.
3. 이미지 번역을 선택한 경우 구성된 이미지 공급자를 검증합니다.
4. 언어 코드를 정규화합니다.
5. 기존 언어 폴더 별칭을 감지합니다.
6. 번역 분량을 추정합니다.
7. README의 언어/해당하는 경우 강좌 섹션을 업데이트합니다.
8. 프로젝트 번역을 다음에 위임합니다: `ProjectTranslator`.
9. `ProjectTranslator` 파일 처리를 다음에 위임합니다 `TranslationManager`.

`TranslationManager` 은 용도별 파일 형식 믹스인으로 구성됩니다:

- `ProjectMarkdownTranslationMixin` Markdown 파일 읽기, 콘텐츠 번역, 경로 재작성, 메타데이터, 면책 고지 및 쓰기를 처리합니다.
- `ProjectNotebookTranslationMixin` 노트북 파일 읽기, Markdown 셀 번역, 경로 재작성, 메타데이터, 면책 고지 및 쓰기를 처리합니다.
- `ProjectImageTranslationMixin` 이미지 검색, 텍스트 추출/및 번역, 렌더링된 이미지 쓰기와 메타데이터를 처리합니다.

하위 수준 콘텐츠 API는 프로젝트 워크플로를 건너뜁니다:

1. `translate_markdown_content` 와 `translate_notebook_content` 메모리 내 콘텐츠만 번역합니다.
2. `translate_image_content` 단일 이미지의 텍스트를 번역하고 렌더링된 이미지 객체를 반환합니다.
3. `rewrite_markdown_paths` 와 `rewrite_notebook_paths` 은 명시적인 후처리 도우미입니다. 번역이나 프로젝트 쓰기를 수행하지 않습니다.

## 검토 흐름

결정적 검토 흐름은 다음과 같습니다:

1. CLI 인수 또는 API 매개변수를 파싱합니다.
2. 요청된 언어 코드를 정규화합니다.
3. 다음에서 하나 이상의 검토 대상을 구성합니다 `root_dir`, `root_dirs`, 또는 `groups`.
4. 선택적으로 원본 파일을 다음 옵션으로 제한합니다 `--changed-from`.
5. 구조, 번역 최신성, Markdown 무결성 및 로컬 링크/이미지 경로에 대해 결정적 검사를 실행합니다.
6. 일반 텍스트 또는 GitHub 스타일 Markdown으로 출력합니다.
7. 검토 오류가 발견되면 실패 상태로 종료합니다.

검토 흐름에는 API 키가 필요하지 않으며 로컬 검사나 선택적 소비자 CI에서 계속 사용할 수 있습니다. 이 저장소는 `co-op-review` 모든 풀 리퀘스트에서 자동으로 실행하지 않습니다.

## 고정된 종속성 업데이트

다음에서 종속성을 변경한 후 `pyproject.toml`을 실행하고 `poetry lock` 을 사용해 두 내보내기 파일을 모두 다시 생성합니다. SHA-256 해시를 유지하세요. `poetry-plugin-export`.

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

유지합니다 `az-ai-healthcheck[vision]` 와 `pyjwt[crypto]` 에 `requirements.txt` 내보내기 도구가 추가 이름을 생략하는 경우에. 다음을 실행해 `python -m pytest tests/test_dependency_manifests.py` 잠금 파일의 버전, 해시 및 추가 항목과 대조합니다.

빌드, 문서 및 Poetry 부트스트랩 환경에는 각각 별도의 `requirements-*.in` 파일이 있습니다. 하나를 새로 고치려면 해당하는 `.txt` 헤더에 있는 명령을 실행하고 `--upgrade`을 사용합니다. 퍼즈 작업은 Python 3.12용 Linux x86-64 휠을 사용합니다 `requirements-fuzz.txt`.

## 문서 사이트

문서 사이트는 다음으로 구성됩니다:

```text
mkdocs.yml
requirements-docs.txt
docs/
```

디렉터리는 `docs/` 문서의 기준 소스입니다. 프로젝트에서 다른 공개 문서 영역을 의도적으로 도입하지 않는 한 이 디렉터리 밖에 최종 사용자용 안내서를 새로 추가하지 마세요.

로컬에서 빌드:

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

로컬에서 미리 보기:

```bash
python -m mkdocs serve
```

생성된 사이트는 다음에 기록됩니다 `site/`에 생성되며, 이 경로는 git에서 무시됩니다.

## GitHub Pages 워크플로

`.github/workflows/docs.yml` 풀 리퀘스트에서 사이트를 빌드하고 다음으로 푸시할 때 배포합니다 `main`.

이 워크플로는 다음을 설치합니다:

```bash
pip install --require-hashes -r requirements-docs.txt
```

문서 워크플로는 문서 도구 체인만 설치합니다. `mkdocs.yml` 을 가리킵니다 `mkdocstrings` 을 `src/` 을 가리키므로 전체 런타임 종속성 집합을 설치하지 않고도 소스 트리에서 공개 API 페이지를 렌더링할 수 있습니다. 향후 API 문서 빌드 중 선택적 런타임 공급자를 가져와야 하는 경우, 다음 항목도 함께 업데이트하세요: `.github/workflows/docs.yml` 와 이 안내서를 함께 업데이트하세요.

## 문서 품질 기준

문서 변경 사항을 병합하기 전에 다음을 실행합니다:

```bash
python -m mkdocs build --strict
git diff --check
```

엄격한 빌드를 사용하면 깨진 링크, 잘못된 탐색 항목 및 API 렌더링 문제를 조기에 발견할 수 있습니다.