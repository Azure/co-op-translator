# देखभालकर्ता मार्गदर्शक

या पृष्ठावर API, CLI आणि दस्तऐवजीकरण साइट एकमेकांशी कसे जोडलेले आहेत याचा सारांश दिला आहे.

## सार्वजनिक API ची सीमा

स्थिर Python API येथून निर्यात केले जाते:

```python
co_op_translator.api
```

सार्वजनिक API ची रचना मजकूर भाषांतर सहाय्यक, पथ पुनर्लेखन सहाय्यक, प्रकल्प समन्वय आणि पुनरावलोकन अशा भागांत केली आहे:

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

`TranslationStateProvider` होस्ट केलेल्या एकत्रीकरणांसाठी सातत्यपूर्ण संचयनाची सीमा आहे.
तयार केलेले पर्याय स्वीकारलेल्या आधाररेषांपासून वेगळे ठेवले पाहिजेत, जेणेकरून
विलीन न केलेले भाषांतर सत्याचा एकमेव स्रोत बनू शकणार नाही.

नवीन सार्वजनिक API जोडताना, पुढील गोष्टी अद्ययावत करा:

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- संबंधित API चाचण्या येथे `tests/co_op_translator/`; उदाहरणार्थ, `test_api.py` किंवा `test_review_api.py`

खालच्या स्तरावरील `core` मॉड्यूल्सना स्थिर API म्हणून दस्तऐवजीकरण करणे टाळा, जोपर्यंत प्रकल्प त्यांना थेट समर्थन देण्याचा हेतू ठेवत नाही.

## CLI प्रवेशबिंदू

पॅकेजमध्ये या Poetry स्क्रिप्ट्स परिभाषित केल्या आहेत:

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` स्क्रिप्टच्या नावानुसार पाठवते:

- `translate` ला कॉल करते `co_op_translator.cli.translate.translate_command`
- `evaluate` ला कॉल करते `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` ला कॉल करते `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` ला कॉल करते `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` याला वगळते `__main__.py` आणि याला कॉल करते `co_op_translator.mcp.server:main` थेट.

CLI पर्याय जोडताना किंवा बदलताना, पुढील गोष्टी अद्ययावत करा:

- संबंधित `src/co_op_translator/cli/*.py` आदेश
- `docs/cli.md`
- वर्तन बदलल्यास CLI-संबंधित चाचण्या

## MCP सर्व्हर

MCP सर्व्हर येथे कार्यान्वित केला आहे:

```python
co_op_translator.mcp.server
```

हा सर्व्हर खालच्या स्तरावरील `core` मॉड्यूल्सना थेट कॉल करण्याऐवजी मुद्दाम सार्वजनिक Python API चा वापर करतो. MCP क्लायंट, Python कॉलर आणि CLI यांचे वर्तन समान राहावे यासाठी ही सीमा कायम ठेवा.

MCP टूल्स जोडताना किंवा बदलताना, पुढील गोष्टी अद्ययावत करा:

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` सार्वजनिक API पृष्ठभाग बदलल्यास

रिपॉझिटरी भाषांतर साधने MCP द्वारे मॉडेलकडून कॉल केली जाऊ शकतात आणि अनेक फाइल्स लिहू शकतात. पुढील गोष्ट `dry_run=True` डीफॉल्ट म्हणून ठेवा आणि आवश्यक करा `confirm_write=True` ड्राय-रन नसलेले प्रकल्प भाषांतर करण्यापूर्वी.

## भाषांतर प्रक्रिया

प्रकल्प भाषांतराची उच्च-स्तरीय प्रक्रिया अशी आहे:

1. CLI वितर्क किंवा API पॅरामीटर्सचे विश्लेषण करा.
2. LLM संरचना यासह प्रमाणित करा `LLMConfig`.
3. प्रतिमा भाषांतर निवडले असल्यास, कॉन्फिगर केलेल्या प्रतिमा प्रदात्याची पडताळणी करा.
4. भाषा कोड सामान्य स्वरूपात आणा.
5. जुन्या भाषा फोल्डरची उपनावे शोधा.
6. भाषांतराच्या प्रमाणाचा अंदाज घ्या.
7. README मधील भाषांसाठीचे/विभाग लागू असल्यास अद्ययावत करा.
8. प्रकल्प भाषांतराची जबाबदारी सोपवा `ProjectTranslator`.
9. `ProjectTranslator` फाइल प्रक्रिया याच्याकडे सोपवते `TranslationManager`.

`TranslationManager` ही लक्ष-केंद्रित फाइल-प्रकार मिक्सिन्सपासून बनलेली आहे:

- `ProjectMarkdownTranslationMixin` Markdown फाइल वाचणे, मजकूर भाषांतर, पथ पुनर्लेखन, मेटाडेटा, अस्वीकरणे आणि लेखन हाताळते.
- `ProjectNotebookTranslationMixin` नोटबुक फाइल वाचणे, Markdown सेलचे भाषांतर, पथ पुनर्लेखन, मेटाडेटा, अस्वीकरणे आणि लेखन हाताळते.
- `ProjectImageTranslationMixin` प्रतिमा शोधणे, मजकूर काढणे/आणि भाषांतर, रेंडर केलेल्या प्रतिमा लिहिणे व मेटाडेटा हाताळते.

खालच्या स्तरावरील मजकूर API प्रकल्पाची कार्यपद्धती वगळतात:

1. `translate_markdown_content` आणि `translate_notebook_content` फक्त मेमरीतील मजकुराचे भाषांतर करतात.
2. `translate_image_content` एका प्रतिमेतील मजकुराचे भाषांतर करते आणि रेंडर केलेला प्रतिमा ऑब्जेक्ट परत करते.
3. `rewrite_markdown_paths` आणि `rewrite_notebook_paths` ही स्पष्टपणे स्वतंत्र पोस्ट-प्रोसेसिंग सहाय्यक साधने आहेत. ती कोणतेही भाषांतर किंवा प्रकल्पातील लेखन करत नाहीत.

## पुनरावलोकन प्रक्रिया

निश्चित पुनरावलोकन प्रक्रिया अशी आहे:

1. CLI वितर्क किंवा API पॅरामीटर्सचे विश्लेषण करा.
2. विनंती केलेले भाषा कोड सामान्य स्वरूपात आणा.
3. यापासून एक किंवा अधिक पुनरावलोकन लक्ष्ये तयार करा `root_dir`, `root_dirs`, किंवा `groups`.
4. पर्यायाने स्रोत फाइल्सची मर्यादा याच्या मदतीने घाला `--changed-from`.
5. रचना, भाषांतराची ताजेपणा, Markdown अखंडता आणि स्थानिक दुवे यांसाठी निश्चित तपासण्या चालवा/आणि प्रतिमा पथ.
6. मजकूर स्वरूपात किंवा GitHub-flavored Markdown मध्ये आउटपुट द्या.
7. पुनरावलोकनात त्रुटी आढळल्यास अपयश दर्शवा.

पुनरावलोकन प्रक्रियेसाठी API की आवश्यक नाहीत; ती स्थानिक तपासण्यांसाठी किंवा ऐच्छिक ग्राहक CI साठी उपलब्ध राहते. हे रिपॉझिटरी प्रत्येक पुल रिक्वेस्टवर आपोआप `co-op-review` चालत नाही.

## पिन केलेल्या अवलंबित्वांचे अद्ययावतीकरण

मध्ये अवलंबित्व बदलल्यानंतर `pyproject.toml`, चालवा `poetry lock` आणि दोन्ही निर्यात केलेल्या फाइल्स पुन्हा तयार करा `poetry-plugin-export`. SHA-256 हॅश जतन करा.

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

ठेवा `az-ai-healthcheck[vision]` आणि `pyjwt[crypto]` मध्ये `requirements.txt` जर एक्सपोर्टर अतिरिक्त नावे समाविष्ट करत नसेल. चालवा `python -m pytest tests/test_dependency_manifests.py` लॉक फाइलशी आवृत्त्या, हॅश आणि अतिरिक्त अवलंबित्वे तपासण्यासाठी.

बिल्ड, दस्तऐवज आणि Poetry बूटस्ट्रॅप वातावरणांसाठी स्वतंत्र `requirements-*.in` फाइल्स आहेत. एखादी अद्ययावत करण्यासाठी, संबंधित शीर्षकातील आदेश `.txt` सह चालवा `--upgrade`. फझ जॉब Python 3.12 साठी Linux x86-64 व्हील वापरतो `requirements-fuzz.txt`.

## दस्तऐवजीकरण साइट

दस्तऐवजीकरण साइटचे कॉन्फिगरेशन पुढील फाइलद्वारे केले जाते:

```text
mkdocs.yml
requirements-docs.txt
docs/
```

ही `docs/` डिरेक्टरी दस्तऐवजीकरणाचा अधिकृत स्रोत आहे. प्रकल्पाने जाणीवपूर्वक आणखी एखादे प्रकाशित दस्तऐवजीकरण पृष्ठभाग सुरू केले नाही, तर या डिरेक्टरीबाहेर नवीन अंतिम-वापरकर्ता मार्गदर्शक जोडू नका.

स्थानिकरीत्या बिल्ड करा:

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

स्थानिकरीत्या पूर्वावलोकन करा:

```bash
python -m mkdocs serve
```

तयार केलेली साइट येथे लिहिली जाते `site/`, आणि ही डिरेक्टरी git द्वारे दुर्लक्षित आहे.

## GitHub Pages कार्यप्रवाह

`.github/workflows/docs.yml` पुल रिक्वेस्टवर साइट बिल्ड करतो आणि पुश केल्यावर तैनात करतो `main`.

कार्यप्रवाह पुढील गोष्टी स्थापित करतो:

```bash
pip install --require-hashes -r requirements-docs.txt
```

दस्तऐवजीकरण कार्यप्रवाह फक्त दस्तऐवजीकरणासाठीची टूलचेन स्थापित करतो. `mkdocs.yml` निर्देशित करतो `mkdocstrings` कडे `src/` जेणेकरून संपूर्ण रनटाइम अवलंबित्व संच स्थापित न करता स्रोत ट्रीतून सार्वजनिक API पृष्ठे रेंडर करता येतील. भविष्यात API दस्तऐवज तयार करताना बिल्डदरम्यान ऐच्छिक रनटाइम प्रदाते इम्पोर्ट करण्याची आवश्यकता भासल्यास, `.github/workflows/docs.yml` आणि हे मार्गदर्शक दोन्ही एकत्र अद्ययावत करा.

## दस्तऐवजांसाठीची गुणवत्ता मर्यादा

दस्तऐवजीकरणातील बदल विलीन करण्यापूर्वी, पुढील आदेश चालवा:

```bash
python -m mkdocs build --strict
git diff --check
```

कठोर बिल्ड वापरा, जेणेकरून तुटलेले दुवे, अवैध नेव्हिगेशन नोंदी आणि API रेंडरिंगमधील समस्या लवकर आढळतील.