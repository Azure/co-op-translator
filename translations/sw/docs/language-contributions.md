# Kuchangia maboresho ya lugha

Ujuzi wako wa lugha unaweza kusaidia kuboresha Co-op Translator. Anza kwa mfano, marekebisho yaliyopendekezwa na maelezo ukitumia [fomu ya kutoa maoni kuhusu tafsiri](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml). Huhitaji kuandika msimbo wala kulipia uendeshaji wa modeli.

## Kutoka kwenye ripoti hadi kwenye uboreshaji wa pamoja

1. Mchangiaji hutoa dondoo la maandishi chanzo, tafsiri yake na muktadha.
2. Mkaguzi wa lugha hukagua maana, uasilia wa lugha na iwapo pendekezo linategemea eneo au kozi fulani.
3. Msimamizi huamua iwapo marekebisho yanapaswa kuwa katika kozi chanzo, maagizo ya lugha ya pamoja, usanidi wa istilahi au msimbo wa tafsiri.
4. Kwa kanuni ya pamoja, msimamizi hulinganisha matokeo ya kabla na baada ya mabadiliko kwenye mfano ulioripotiwa na mifano isiyohusiana. Wachangiaji wanaweza kukagua matokeo haya bila kuendesha zana wenyewe.
5. PR inayotokana na kazi hiyo huunganisha ripoti na kuwataja watu waliotoa mifano na kufanya ukaguzi. Kuisambaza au kuzalisha upya katika hazina zinazoitumia ni hatua tofauti.

Ripoti haibadilishi vidokezo wala kuzalisha upya tafsiri za kozi moja kwa moja. Marekebisho mahususi ya kozi yanapaswa kuendelea kuhusishwa na hazina ya kozi hiyo. Usidhani kuwa marekebisho ya mkono yataendelea kuwepo baada ya kutafsiriwa upya; thibitisha tabia hiyo katika mtiririko huo wa kazi.

## Mfano uliopo: viungo vya Markdown vya Kijapani

Faili ya maagizo ya Kijapani [faili ya maagizo ya Kijapani](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/templates/language/ja.md) huiambia modeli itafsiri maandishi ya kiungo huku ikihifadhi sintaksia ya Markdown na mahali kiungo kinapoelekeza. Kwa mfano, kiungo kilichoandikwa kama `[text](../../../docs/URL)` hakipaswi kuwa `「text」（URL）`.

Huu ni mfano mahususi wa kanuni ya lugha inayoungwa mkono na kielelezo cha matokeo sahihi na yasiyo sahihi. Huu si ushahidi kwamba maagizo ya kidokezo pekee yanahakikisha Markdown sahihi.

Kijenzi cha vidokezo vya Markdown [kijenzi cha vidokezo vya Markdown](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/utils/markdown/prompts.py) hupakia `templates/language/<language_code>.md` kwa kutumia msimbo wa lugha uliobadilishwa kuwa herufi ndogo na kuondolewa nafasi za mwanzo na mwisho. Ikiwa hakuna faili, hutumia maagizo ya jumla. Haya yanaeleza njia ya vidokezo vya Markdown; usidhani kwamba njia zote za tafsiri za picha au aina nyingine hutumia maagizo yale yale.

Majaribio ya vidokezo [majaribio ya vidokezo](https://github.com/Azure/co-op-translator/blob/main/tests/co_op_translator/utils/markdown/test_prompts.py) hukagua iwapo maagizo ya Kijapani yamejumuishwa. Hilo huthibitisha uundaji wa vidokezo, si ubora wa tafsiri.

## Ni nini kinachofaa kujumuishwa katika kanuni ya lugha?

Pendekeza marekebisho finyu yanayoweza kurudiwa, yakiwa na mfano wa maandishi chanzo, tabia inayotarajiwa na mfano wa kinyume unaoonyesha mahali ambapo kanuni hiyo haipaswi kutumika. Hifadhi maana, viashika nafasi, msimbo, URL na muundo wa hati. Epuka kugeuza upendeleo wa mtindo wa mtu mmoja au istilahi za kozi moja kuwa kanuni ya jumla.

Utekelezaji wa sasa wa faharasa ya istilahi [utekelezaji wa sasa wa faharasa ya istilahi](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/glossary.py) huzuia istilahi kutafsiriwa. Si kamusi ya istilahi inayounganisha lugha chanzo na lugha lengwa. Jadili tabia mpya ya istilahi kabla ya kuwaahidi wachangiaji kuwa itapatikana.

## Mfano wa jamii: ripoti kuhusu jina la bidhaa la Kijapani

Katika ripoti [ripoti #527](https://github.com/Azure/co-op-translator/issues/527), @hyoshioka0128 alibainisha tafsiri ya Kijapani iliyobadilisha jina la bidhaa `Co-op Translator` kuwa `Co-op 翻訳`. Ripoti hiyo ilijumuisha kiungo cha hati iliyoathiriwa na picha ya skrini, hivyo kurahisisha kupata tatizo.

Mchangiaji pia aliunganisha PR ya kozi inayohusiana [PR ya kozi inayohusiana](https://github.com/microsoft/AZD-for-beginners/pull/109). Katika majadiliano ya suala hilo, msimamizi alikubali kupokea ripoti na akapendekeza kuchunguza kwa nini jina lilibadilika, ikiwemo ulinzi wa istilahi, tabia ya faharasa ya istilahi na njia ya tafsiri.

Hili linaonyesha jinsi ripoti ndogo inavyoweza kusaidia uchunguzi unaozidi marekebisho ya maneno ya mtu mmoja mmoja. Huu si uthibitisho wa matokeo ya kabla na/baada wala ushahidi kwamba maagizo ya viungo vya Markdown vya Kijapani hapo juu yalisuluhisha tatizo hili la jina la bidhaa.

Unaweza kuchangia vivyo hivyo: toa maandishi asilia, tafsiri ya sasa, marekebisho unayopendekeza na sababu ya umuhimu wake. Ongeza kiungo cha hati au picha ya skrini inapofaa. Huhitaji kutambua chanzo cha tatizo wala kuandika kidokezo kabla ya kuliripoti.

## Uthibitishaji kabla ya kupitisha kanuni

Tumia sampuli zilezile za maandishi chanzo, toleo lilelile la mfasiri, mtoa huduma/na modeli, pamoja na mipangilio ileile ya uzalishaji katika majaribio ya msingi na yale ya pendekezo, huku ukibadilisha maagizo yanayopendekezwa pekee. Rekodi mabadiliko halisi ya kidokezo na matokeo; rudia mifano inapohitajika ili kutofautisha athari thabiti na utofauti wa matokeo. Jumuisha hitilafu iliyoripotiwa, miktadha inayotofautiana na mifano ambayo tayari imetafsiriwa kwa usahihi.

| Sampuli | Chanzo/muktadha | Matokeo ya msingi | Matokeo ya pendekezo | Tathmini ya mkaguzi |
| --- | --- | --- | --- | --- |
| Hitilafu iliyoripotiwa | Kukusanya | Haijaendeshwa | Haijaendeshwa | Inasubiri |
| Mfano wa kinyume | Kukusanya | Haijaendeshwa | Haijaendeshwa | Inasubiri |
| Mfano usioathiriwa | Kukusanya | Haijaendeshwa | Haijaendeshwa | Inasubiri |

Kagua vipengele visivyobadilika vya kimuundo kando na hukumu za kiisimu. Jaribio lililofaulu la upakiaji wa vidokezo si tathmini ya ubora, na sentensi moja inayotarajiwa si tafsiri pekee iliyo sahihi. Ikiwa muktadha, majaribio ya modeli au ukaguzi wa lugha haupo, liache pendekezo likisubiri badala ya kudai kuwa tatizo limetatuliwa.