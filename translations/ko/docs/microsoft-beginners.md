# Microsoft Beginners 리포지토리

이 페이지는 공유된 "Other Courses" README 섹션을 사용하는 Microsoft "For Beginners" 리포지토리의 유지 관리자를 위한 페이지입니다.

대부분의 Co-op Translator 사용자는 이 페이지가 필요하지 않습니다.

## Other Courses 섹션 자동 동기화

README의 "Other Courses" 섹션을 다음 마커로 둘러싸세요:

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

Co-op Translator가 CLI 또는 GitHub Actions를 통해 실행될 때마다 마커 사이의 콘텐츠를 패키지에 포함된 템플릿으로 바꿉니다.

## 공유 템플릿 업데이트

템플릿 소스는 다음 위치에 있습니다:

```text
src/co_op_translator/templates/other_courses.md
```

공유 콘텐츠를 업데이트하려면:

1. 템플릿을 수정합니다.
2. Co-op Translator에 풀 리퀘스트를 엽니다.
3. 변경 사항이 릴리스된 후 대상 리포지토리에서 Co-op Translator를 실행합니다.

## 희소 체크아웃 안내

번역된 출력물이 많이 포함된 대규모 강좌 리포지토리는 복제 비용이 많이 들 수 있습니다. 생성된 언어 섹션에 다음 안내를 포함할 수 있습니다:

```markdown
> **Prefer to Clone Locally?**
>
> This repository includes many language translations, which can significantly increase download size. To clone without translations, use sparse checkout:
>
> ```bash
> git clone --filter=blob:none --sparse https://github.com/org/repo.git
> cd repo
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
```