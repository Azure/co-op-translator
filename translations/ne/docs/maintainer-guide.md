# अनुरक्षक मार्गदर्शिका

यो पृष्ठले API, CLI, र कागजात साइट कसरी आपसमा जोडिएका छन् भन्ने सारांश दिन्छ।

## सार्वजनिक API सीमा

स्थिर Python API यहाँबाट निर्यात गरिन्छ:

```python
co_op_translator.api
```

सार्वजनिक API सामग्री अनुवाद सहयोगीहरू, पथ पुनर्लेखन सहयोगीहरू, परियोजना सञ्चालन, र समीक्षाका रूपमा व्यवस्थित गरिएको छ:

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

`TranslationStateProvider` होस्ट गरिएका एकीकरणहरूका लागि स्थायित्व सीमा हो।
यसले सिर्जना गरिएका उम्मेदवारहरूलाई स्वीकृत आधाररेखाबाट अलग राख्नुपर्छ, ताकि
मर्ज नगरिएको अनुवाद सत्यको स्रोत बन्न नसकोस्।

नयाँ सार्वजनिक API थप्दा, यी अद्यावधिक गर्नुहोस्:

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- अन्तर्गतका सम्बन्धित API परीक्षणहरू `tests/co_op_translator/`जस्तै `test_api.py` वा `test_review_api.py`

तल्लो तहका `core` मोड्युलहरूलाई स्थिर API का रूपमा दस्तावेजीकरण नगर्नुहोस्, जबसम्म परियोजनाले तिनलाई प्रत्यक्ष रूपमा समर्थन गर्ने उद्देश्य राख्दैन।

## CLI प्रवेश बिन्दुहरू

प्याकेजले यी Poetry स्क्रिप्टहरू परिभाषित गर्छ:

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` स्क्रिप्टको नामअनुसार पठाउँछ:

- `translate` लाई कल गर्छ `co_op_translator.cli.translate.translate_command`
- `evaluate` लाई कल गर्छ `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` लाई कल गर्छ `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` लाई कल गर्छ `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` छलेर `__main__.py` र कल गर्छ `co_op_translator.mcp.server:main` प्रत्यक्ष रूपमा।

CLI विकल्पहरू थप्दा वा परिवर्तन गर्दा, यी अद्यावधिक गर्नुहोस्:

- सम्बन्धित `src/co_op_translator/cli/*.py` आदेश
- `docs/cli.md`
- व्यवहार परिवर्तन भएमा CLI-सम्बन्धित परीक्षणहरू

## MCP सर्भर

MCP सर्भर यहाँ कार्यान्वयन गरिएको छ:

```python
co_op_translator.mcp.server
```

सर्भरले तल्लो तहका `core` मोड्युलहरूलाई कल गर्नुको सट्टा जानाजानी सार्वजनिक Python API आवरण गर्छ। MCP क्लाइन्टहरू, Python कलरहरू, र CLI ले एउटै व्यवहार साझा गरून् भनेर यो सीमा कायम राख्नुहोस्।

MCP उपकरणहरू थप्दा वा परिवर्तन गर्दा, यी अद्यावधिक गर्नुहोस्:

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` सार्वजनिक API सतह परिवर्तन भएमा

भण्डारका अनुवाद उपकरणहरू MCP मार्फत मोडेलले कल गर्न सक्छन् र धेरै फाइलहरू लेख्न सक्छन्। `dry_run=True` लाई पूर्वनिर्धारित रूपमा राख्नुहोस् र परियोजनाको अनुवाद ड्राइ रनबाहेक चलाउनुअघि `confirm_write=True` आवश्यक बनाउनुहोस्।

## अनुवाद प्रवाह

उच्च-स्तरीय परियोजना अनुवाद प्रवाह यस्तो छ:

1. CLI तर्कहरू वा API प्यारामिटरहरू पार्स गर्नुहोस्।
2. मार्फत LLM कन्फिगरेसन प्रमाणीकरण गर्नुहोस्। `LLMConfig`.
3. छवि अनुवाद चयन गरिएको अवस्थामा कन्फिगर गरिएको छवि प्रदायक प्रमाणीकरण गर्नुहोस्।
4. भाषा कोडहरू सामान्यीकृत गर्नुहोस्।
5. पुराना भाषा फोल्डरका उपनामहरू पत्ता लगाउनुहोस्।
6. अनुवादको परिमाण अनुमान गर्नुहोस्।
7. README भाषाका/पाठ्यक्रम खण्डहरू लागू हुने अवस्थामा अद्यावधिक गर्नुहोस्।
8. लाई परियोजना अनुवाद सुम्पनुहोस् `ProjectTranslator`.
9. `ProjectTranslator` फाइल प्रशोधन यसलाई सुम्पन्छ `TranslationManager`.

`TranslationManager` विशेषीकृत फाइल-प्रकार मिक्सिनहरूबाट बनेको छ:

- `ProjectMarkdownTranslationMixin` Markdown फाइल पढ्ने, सामग्री अनुवाद गर्ने, पथ पुनर्लेखन गर्ने, मेटाडेटा र अस्वीकरण व्यवस्थापन गर्ने, र लेख्ने काम गर्छ।
- `ProjectNotebookTranslationMixin` नोटबुक फाइल पढ्ने, Markdown सेल अनुवाद गर्ने, पथ पुनर्लेखन गर्ने, मेटाडेटा र अस्वीकरण व्यवस्थापन गर्ने, र लेख्ने काम गर्छ।
- `ProjectImageTranslationMixin` छविहरू पत्ता लगाउने, पाठ निकाल्ने/अनुवाद गर्ने, रेन्डर गरिएका छविहरू लेख्ने, र मेटाडेटा व्यवस्थापन गर्ने काम गर्छ।

तल्लो-स्तरका सामग्री API हरूले परियोजना कार्यप्रवाह छोड्छन्:

1. `translate_markdown_content` र `translate_notebook_content` ले इन-मेमोरी सामग्री मात्र अनुवाद गर्छन्।
2. `translate_image_content` ले एउटै छविमा रहेको पाठ अनुवाद गरी रेन्डर गरिएको छवि वस्तु फर्काउँछ।
3. `rewrite_markdown_paths` र `rewrite_notebook_paths` स्पष्ट पोस्ट-प्रोसेसिङ सहयोगीहरू हुन्। तिनले अनुवाद गर्दैनन् र परियोजनामा केही लेख्दैनन्।

## समीक्षा प्रवाह

निश्चित समीक्षा प्रवाह यस्तो छ:

1. CLI तर्कहरू वा API प्यारामिटरहरू पार्स गर्नुहोस्।
2. अनुरोध गरिएका भाषा कोडहरू सामान्यीकृत गर्नुहोस्।
3. यहाँबाट एक वा बढी समीक्षा लक्ष्यहरू बनाउनुहोस् `root_dir`, `root_dirs`वा `groups`.
4. मार्फत स्रोत फाइलहरू वैकल्पिक रूपमा सीमित गर्नुहोस् `--changed-from`.
5. संरचना, अनुवादको अद्यावधिकता, Markdown को अखण्डता, र स्थानीय लिङ्क/तथा छवि पथहरूका लागि निश्चित जाँचहरू चलाउनुहोस्।
6. पाठ वा GitHub-फ्लेभर्ड Markdown का रूपमा नतिजा देखाउनुहोस्।
7. समीक्षा त्रुटिहरू भेटिएमा असफलताको संकेतसहित बाहिर निस्कनुहोस्।

समीक्षा प्रवाहलाई API कुञ्जीहरू आवश्यक पर्दैन र स्थानीय जाँच वा उपभोक्ताले रोजेर चलाउने CI का लागि उपलब्ध रहन्छ। यो भण्डारले प्रत्येक पुल अनुरोधमा `co-op-review` स्वचालित रूपमा चलाउँदैन।

## पिन गरिएका निर्भरताहरू अद्यावधिक गर्दै

मा निर्भरता परिवर्तन गरेपछि `pyproject.toml`चलाउनुहोस् `poetry lock` र दुवै निर्यातहरू पुनः उत्पन्न गर्नुहोस् `poetry-plugin-export`। SHA-256 ह्यासहरू कायम राख्नुहोस्।

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

कायम राख्नुहोस् `az-ai-healthcheck[vision]` र `pyjwt[crypto]` मा `requirements.txt` यदि निर्यातकले अतिरिक्त नामहरू छोड्छ भने। संस्करण, ह्यास, र अतिरिक्त निर्भरताहरू लक फाइलसँग मिल्छन् कि जाँच गर्न `python -m pytest tests/test_dependency_manifests.py` चलाउनुहोस्।

बिल्ड, कागजात, र Poetry बुटस्ट्र्याप वातावरणका आ-आफ्नै `requirements-*.in` फाइलहरू छन्। कुनै एउटा ताजा बनाउन, सम्बन्धित `.txt` शीर्षकमा दिइएको आदेश `--upgrade`सँग चलाउनुहोस्। फज कार्यले Python 3.12 का लागि Linux x86-64 व्हील यहाँ प्रयोग गर्छ `requirements-fuzz.txt`.

## कागजात साइट

कागजात साइटको कन्फिगरेसन यहाँबाट गरिन्छ:

```text
mkdocs.yml
requirements-docs.txt
docs/
```

कागजातहरूको `docs/` डाइरेक्टरी आधिकारिक कागजात स्रोत हो। परियोजनाले जानाजानी अर्को प्रकाशित कागजात सतह थप्ने निर्णय नगरेसम्म, यस डाइरेक्टरीबाहिर अन्तिम प्रयोगकर्ताका लागि नयाँ मार्गदर्शिकाहरू नथप्नुहोस्।

स्थानीय रूपमा बिल्ड गर्नुहोस्:

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

स्थानीय रूपमा पूर्वावलोकन गर्नुहोस्:

```bash
python -m mkdocs serve
```

उत्पन्न साइट यहाँ लेखिन्छ `site/`, जसलाई git ले बेवास्ता गर्छ।

## GitHub Pages कार्यप्रवाह

`.github/workflows/docs.yml` ले पुल अनुरोधहरूमा साइट बिल्ड गर्छ र पुश हुँदा डिप्लोय गर्छ `main`.

कार्यप्रवाहले यी स्थापना गर्छ:

```bash
pip install --require-hashes -r requirements-docs.txt
```

कागजात कार्यप्रवाहले कागजातका उपकरणहरू मात्र स्थापना गर्छ। `mkdocs.yml` निर्देशित गर्छ `mkdocstrings` तर्फ `src/` ताकि पूर्ण रनटाइम निर्भरता समूह स्थापना नगरी स्रोत ट्रीबाट सार्वजनिक API पृष्ठहरू रेन्डर गर्न सकियोस्। भविष्यमा API कागजातहरू बिल्डका बेला वैकल्पिक रनटाइम प्रदायकहरू आयात गर्नुपर्ने भएमा, दुवै `.github/workflows/docs.yml` र यो मार्गदर्शिका सँगसँगै अद्यावधिक गर्नुहोस्।

## कागजात गुणस्तर मापदण्ड

कागजात परिवर्तनहरू मर्ज गर्नुअघि, यी चलाउनुहोस्:

```bash
python -m mkdocs build --strict
git diff --check
```

कडा बिल्ड प्रयोग गर्नुहोस्, ताकि बिग्रिएका लिङ्कहरू, अमान्य नेभिगेसन प्रविष्टिहरू, र API रेन्डरिङका समस्याहरू चाँडै पत्ता लागून्।