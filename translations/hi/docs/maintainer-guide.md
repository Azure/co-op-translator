# रखरखावकर्ता मार्गदर्शिका

यह पृष्ठ बताता है कि API, CLI और दस्तावेज़ीकरण साइट आपस में कैसे जुड़ी हैं।

## सार्वजनिक API की सीमा

स्थिर Python API यहाँ से निर्यात की जाती है:

```python
co_op_translator.api
```

सार्वजनिक API को सामग्री अनुवाद सहायक फ़ंक्शन, पथ पुनर्लेखन सहायक फ़ंक्शन, परियोजना समन्वय और समीक्षा में व्यवस्थित किया गया है:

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

`TranslationStateProvider` होस्ट की गई इंटीग्रेशन के लिए स्थायी संग्रहण की सीमा है।
इसे जनरेट किए गए संभावित अनुवादों को स्वीकृत आधाररेखाओं से अलग रखना चाहिए, ताकि
अमर्ज किया गया अनुवाद प्रामाणिक स्रोत न बन सके।

नई सार्वजनिक API जोड़ते समय, ये अपडेट करें:

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- यहाँ संबंधित API परीक्षण `tests/co_op_translator/`उदाहरण के लिए `test_api.py` या `test_review_api.py`

निम्न-स्तरीय `core` मॉड्यूल को स्थिर API के रूप में दस्तावेज़ित करने से बचें, जब तक परियोजना उन्हें सीधे समर्थित करने का इरादा न रखती हो।

## CLI प्रवेश बिंदु

पैकेज में ये Poetry स्क्रिप्ट परिभाषित हैं:

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` स्क्रिप्ट के नाम के आधार पर भेजता है:

- `translate` को कॉल करता है `co_op_translator.cli.translate.translate_command`
- `evaluate` को कॉल करता है `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` को कॉल करता है `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` को कॉल करता है `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` को बायपास करता है `__main__.py` और कॉल करता है `co_op_translator.mcp.server:main` सीधे।

CLI विकल्प जोड़ते या बदलते समय, ये अपडेट करें:

- संबंधित `src/co_op_translator/cli/*.py` कमांड
- `docs/cli.md`
- व्यवहार बदलने पर CLI-संबंधित परीक्षण

## MCP सर्वर

MCP सर्वर यहाँ लागू किया गया है:

```python
co_op_translator.mcp.server
```

सर्वर जानबूझकर निम्न-स्तरीय मॉड्यूल को कॉल करने के बजाय सार्वजनिक Python API को रैप करता है `core` । इस सीमा को बनाए रखें, ताकि MCP क्लाइंट, Python कॉलर और CLI एक जैसा व्यवहार साझा करें।

MCP टूल जोड़ते या बदलते समय, ये अपडेट करें:

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` यदि सार्वजनिक API का दायरा बदलता है

रिपॉज़िटरी अनुवाद टूल MCP के ज़रिए मॉडल द्वारा चलाए जा सकते हैं और कई फ़ाइलें लिख सकते हैं। `dry_run=True` को डिफ़ॉल्ट रखें और `confirm_write=True` परियोजना का अनुवाद ड्राई-रन के बिना करने से पहले इसे अनिवार्य करें।

## अनुवाद प्रवाह

परियोजना का उच्च-स्तरीय अनुवाद प्रवाह इस प्रकार है:

1. CLI तर्क या API पैरामीटर पार्स करें।
2. LLM कॉन्फ़िगरेशन को इससे सत्यापित करें `LLMConfig`.
3. छवि अनुवाद चुने जाने पर, कॉन्फ़िगर किए गए छवि प्रदाता को सत्यापित करें।
4. भाषा कोड सामान्यीकृत करें।
5. पुराने भाषा फ़ोल्डर उपनामों का पता लगाएँ।
6. अनुवाद की मात्रा का अनुमान लगाएँ।
7. README भाषा/के पाठ्यक्रम अनुभागों को, जहाँ लागू हो, अपडेट करें।
8. परियोजना अनुवाद का काम सौंपें `ProjectTranslator`.
9. `ProjectTranslator` फ़ाइल प्रोसेसिंग का काम सौंपता है `TranslationManager`.

`TranslationManager` विशिष्ट फ़ाइल-प्रकार मिक्सिन से बना है:

- `ProjectMarkdownTranslationMixin` Markdown फ़ाइलें पढ़ने, सामग्री का अनुवाद करने, पथों को फिर से लिखने, मेटाडेटा और अस्वीकरण संभालने तथा फ़ाइलें लिखने का काम करता है।
- `ProjectNotebookTranslationMixin` नोटबुक फ़ाइलें पढ़ने, Markdown सेल का अनुवाद करने, पथों को फिर से लिखने, मेटाडेटा और अस्वीकरण संभालने तथा फ़ाइलें लिखने का काम करता है।
- `ProjectImageTranslationMixin` छवियों को ढूँढ़ने, पाठ निकालने/और उसका अनुवाद करने, रेंडर की गई छवियाँ लिखने तथा मेटाडेटा संभालने का काम करता है।

निम्न-स्तरीय सामग्री API परियोजना वर्कफ़्लो को छोड़ देती हैं:

1. `translate_markdown_content` और `translate_notebook_content` केवल मेमोरी में मौजूद सामग्री का अनुवाद करते हैं।
2. `translate_image_content` एक छवि के पाठ का अनुवाद करता है और रेंडर की गई छवि ऑब्जेक्ट लौटाता है।
3. `rewrite_markdown_paths` और `rewrite_notebook_paths` स्पष्ट रूप से चलाए जाने वाले पोस्ट-प्रोसेसिंग सहायक फ़ंक्शन हैं। वे न तो अनुवाद करते हैं और न ही परियोजना में फ़ाइलें लिखते हैं।

## समीक्षा प्रवाह

नियतात्मक समीक्षा प्रवाह इस प्रकार है:

1. CLI तर्क या API पैरामीटर पार्स करें।
2. अनुरोधित भाषा कोड सामान्यीकृत करें।
3. यहाँ से एक या अधिक समीक्षा लक्ष्य बनाएँ `root_dir`, `root_dirs`या `groups`.
4. वैकल्पिक रूप से, स्रोत फ़ाइलों को इससे सीमित करें `--changed-from`.
5. संरचना, अनुवाद की नवीनता, Markdown की अखंडता और स्थानीय लिंक/व छवि पथों के लिए नियतात्मक जाँच चलाएँ।
6. पाठ आउटपुट या GitHub-स्वाद वाला Markdown प्रिंट करें।
7. समीक्षा में त्रुटियाँ मिलने पर विफलता के साथ बाहर निकलें।

समीक्षा प्रवाह के लिए API कुंजियों की आवश्यकता नहीं होती और यह स्थानीय जाँचों या वैकल्पिक उपभोक्ता CI के लिए उपलब्ध रहता है। यह रिपॉज़िटरी हर पुल अनुरोध पर `co-op-review` स्वचालित रूप से नहीं चलता।

## पिन की गई निर्भरताओं को अपडेट करना

में किसी निर्भरता को बदलने के बाद `pyproject.toml`चलाएँ `poetry lock` और दोनों निर्यात फिर से जनरेट करें `poetry-plugin-export`। SHA-256 हैश बनाए रखें।

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

को बनाए रखें `az-ai-healthcheck[vision]` और `pyjwt[crypto]` में `requirements.txt` यदि निर्यातक अतिरिक्त नामों को छोड़ देता है। चलाएँ `python -m pytest tests/test_dependency_manifests.py` ताकि लॉक फ़ाइल के साथ संस्करणों, हैश और अतिरिक्त निर्भरताओं की जाँच की जा सके।

बिल्ड, दस्तावेज़ और Poetry बूटस्ट्रैप परिवेशों की अपनी अलग-अलग `requirements-*.in` फ़ाइलें हैं। किसी एक को रीफ़्रेश करने के लिए, संबंधित शीर्षक में दिया गया कमांड `.txt` के साथ चलाएँ `--upgrade`। फ़ज़ जॉब, Python 3.12 के लिए Linux x86-64 व्हील का उपयोग करता है `requirements-fuzz.txt`.

## दस्तावेज़ीकरण साइट

दस्तावेज़ साइट का कॉन्फ़िगरेशन यहाँ दिया गया है:

```text
mkdocs.yml
requirements-docs.txt
docs/
```

यह `docs/` डायरेक्टरी दस्तावेज़ों का प्रामाणिक स्रोत है। जब तक परियोजना जानबूझकर कोई अन्य प्रकाशित दस्तावेज़ीकरण क्षेत्र शुरू न करे, इस डायरेक्टरी के बाहर अंतिम उपयोगकर्ताओं के लिए नई मार्गदर्शिकाएँ न जोड़ें।

स्थानीय रूप से बिल्ड करें:

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

स्थानीय रूप से पूर्वावलोकन करें:

```bash
python -m mkdocs serve
```

जनरेट की गई साइट यहाँ लिखी जाती है `site/`और git द्वारा अनदेखी की जाती है।

## GitHub Pages वर्कफ़्लो

`.github/workflows/docs.yml` पुल अनुरोधों पर साइट बिल्ड करता है और पुश होने पर इसे यहाँ डिप्लॉय करता है `main`.

वर्कफ़्लो ये इंस्टॉल करता है:

```bash
pip install --require-hashes -r requirements-docs.txt
```

दस्तावेज़ वर्कफ़्लो केवल दस्तावेज़ीकरण टूलचेन इंस्टॉल करता है। `mkdocs.yml` को इंगित करता है `mkdocstrings` पर `src/` ताकि पूरे रनटाइम निर्भरता समूह को इंस्टॉल किए बिना स्रोत ट्री से सार्वजनिक API पृष्ठ रेंडर किए जा सकें। यदि भविष्य के API दस्तावेज़ों के लिए बिल्ड के दौरान वैकल्पिक रनटाइम प्रदाताओं को इम्पोर्ट करना आवश्यक हो, तो `.github/workflows/docs.yml` और इस मार्गदर्शिका—दोनों को साथ में अपडेट करें।

## दस्तावेज़ गुणवत्ता मानक

दस्तावेज़ीकरण में किए गए बदलावों को मर्ज करने से पहले, चलाएँ:

```bash
python -m mkdocs build --strict
git diff --check
```

सख्त बिल्ड का उपयोग करें, ताकि टूटे हुए लिंक, अमान्य नेविगेशन प्रविष्टियाँ और API रेंडरिंग की समस्याएँ शुरू में ही सामने आ जाएँ।