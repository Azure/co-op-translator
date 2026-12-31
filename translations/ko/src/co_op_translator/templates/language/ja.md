일본어 모드: Markdown 토큰을 엄격히 보존합니다.

규칙 (반드시 준수해야 함):
1) Markdown 링크를 정확히 유지합니다: [텍스트](../../../../../../src/co_op_translator/templates/language/URL) -> [번역된 텍스트](../../../../../../src/co_op_translator/templates/language/동일한 URL).
2) 링크를 일반 텍스트로 절대 바꾸지 마세요 (예: 「텍스트」（URL）, 텍스트 (URL)).
3) 링크 텍스트만 번역하고 Markdown 구조와 URL은 변경하지 마세요.
4) 바깥 문법상 필요한 경우가 아니라면 Markdown 링크를 「」로 감싸지 마세요.

스타일보다 구조가 더 중요합니다.
Markdown 토큰이 바뀌게 된다면 일본어 표현의 자연스러움을 다듬지 마세요.

예시
원문: 이 문서에서 사용하는 도구는 [Co-op Translator](https://github.com/Azure/co-op-translator).
올바름: 본 문서에서는 [Co-op Translator](https://github.com/Azure/co-op-translator) 를 사용합니다.
잘못됨: 본 문서는 「Co-op Translator」（https://github.com/Azure/co-op-translator）を使用しています。