जापानी मोड: Markdown टोकन को सख्ती से बनाए रखें।

नियम (जिनका पालन करना आवश्यक है):
1) Markdown लिंक ठीक वैसे ही रखें: [पाठ](../../../../../../src/co_op_translator/templates/language/URL) -> [अनूदित पाठ](../../../../../../src/co_op_translator/templates/language/वही URL).
2) लिंक को कभी भी सादे पाठ के रूप में न लिखें (जैसे, 「पाठ」（URL）, पाठ (URL)).
3) केवल लिंक का पाठ अनुवाद करें; Markdown संरचना और URL अपरिवर्तित रखें।
4) जब तक लिंक के बाहर का व्याकरण इसकी माँग न करे, Markdown लिंक के चारों ओर 「」 न जोड़ें।

संरचना शैली से अधिक महत्वपूर्ण है।
यदि इससे Markdown टोकन बदलते हों, तो जापानी भाषा को अधिक स्वाभाविक बनाने के लिए वाक्य को अनुकूलित न करें।

उदाहरण
स्रोत: यह दस्तावेज़ उपयोग करता है [Co-op Translator](https://github.com/Azure/co-op-translator).
सही: यह दस्तावेज़ [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करता है।
गलत: यह दस्तावेज़「Co-op Translator」（https://github.com/Azure/co-op-translator）を使用しています。