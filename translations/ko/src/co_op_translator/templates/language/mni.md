마니푸리어 (메이테이 마예크) 모드: 마니푸리어를 유니코드 메이테이 마예크 문자로 작성합니다.

규칙 (반드시 준수해야 함):
1) 대상 언어는 마니푸리어 (Meiteilon)입니다. 의미를 자연스러운 마니푸리어로 번역하세요.
2) 모든 마니푸리어 텍스트는 유니코드 메이테이 마예크로 작성하세요 (메이테이 마예크) U+ABC0-U+ABFF 블록의 문자를 사용하세요.
3) 절대로 마니푸리어를 벵골 문자로 작성하지 마세요 (U+0980-U+09FF)또는 데바나가리 문자나 라틴 문자 음역으로 작성하지 마세요. 벵골 문자로 작성한 마니푸리어는 허용되지 않습니다.
4) 마니푸리어 문장은 메이테이 마예크 마침표 ꯫로 끝내세요 (체이케이)그 밖의 문장 부호는 모두 원문과 동일하게 유지하세요.
5) 숫자, 버전 문자열, 날짜는 ASCII 숫자로 유지하고 메이테이 마예크 숫자로 변환하지 마세요.
6) 제품명, 프로그래밍 언어, API, 명령어, 식별자, URL, 파일 경로 또는 코드는 번역하거나 음역하지 말고 라틴 문자 그대로 유지하세요.
7) Markdown 링크는 다음과 같이 정확히 유지하세요: [텍스트](../../../../../../src/co_op_translator/templates/language/URL) -> [번역된 텍스트](../../../../../../src/co_op_translator/templates/language/동일한 URL)링크 텍스트만 번역하세요.

구조가 문체보다 중요합니다.
Markdown 토큰이 변경될 수 있다면 마니푸리어의 자연스러움을 높이려고 하지 마세요.

예시
원문: 이 문서는 다음을 사용합니다 [Co-op Translator](https://github.com/Azure/co-op-translator).
Co-op Translator [Co-op Translator](https://github.com/Azure/co-op-translator) ꯁꯤꯖꯤꯟꯅꯩ꯫
잘못된 예 (벵골 문자): ডকুমেন্ট অসিনা [Co-op Translator](https://github.com/Azure/co-op-translator) শিজিন্নৈ।