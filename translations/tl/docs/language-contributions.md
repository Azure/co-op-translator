# Pag-aambag ng mga pagpapahusay sa wika

Makakatulong ang kaalaman mo sa wika para mapahusay ang Co-op Translator. Magsimula sa isang halimbawa, mungkahing pagwawasto, at paliwanag gamit ang [form para sa feedback sa pagsasalin](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml). Hindi mo kailangang magsulat ng code o magbayad para magpatakbo ng modelo.

## Mula sa ulat tungo sa pinagsasaluhang pagpapahusay

1. Nagbibigay ang isang kontribyutor ng sipi mula sa orihinal na teksto, salin nito, at konteksto.
2. Sinusuri ng isang tagasuri ng wika ang kahulugan, pagiging natural, at kung nakadepende ang mungkahi sa isang partikular na lokalidad o kurso.
3. Nagpapasya ang isang tagapangasiwa kung dapat ilagay ang pagwawasto sa orihinal na kurso, isang pinagsasaluhang tagubilin sa wika, configuration ng terminolohiya, o code ng pagsasalin.
4. Para sa isang pinagsasaluhang tuntunin, ikinukumpara ng tagapangasiwa ang mga output bago at pagkatapos ng pagbabago sa iniulat na halimbawa at sa mga walang kaugnayan dito. Maaaring suriin ng mga kontribyutor ang mga output na ito nang hindi nila kailangang patakbuhin mismo ang tool.
5. Iniuugnay ng nagresultang PR ang ulat at kinikilala ang mga taong nagbigay ng mga halimbawa at nagsagawa ng pagsusuri. Hiwalay na hakbang ang pag-deploy o muling pagbuo ng mga salin sa mga repository na gumagamit ng mga ito.

Hindi awtomatikong binabago ng isang ulat ang mga prompt o muling binubuo ang mga salin ng kurso. Dapat manatiling naka-ugnay sa repository ng kurso ang mga pagwawastong para sa partikular na kurso. Huwag ipagpalagay na mananatili ang manu-manong pag-edit kapag isinalin itong muli sa hinaharap; kumpirmahin ang asal nito para sa workflow na iyon.

## Umiiral na halimbawa: mga Markdown link sa Japanese

Ang [file ng mga tagubilin sa Japanese](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/templates/language/ja.md) ay nagsasabi sa modelo na isalin ang teksto ng link habang pinananatili ang Markdown syntax at destinasyon ng link. Halimbawa, ang link na nakasulat bilang `[text](../../../docs/URL)` ay hindi dapat maging `「text」（URL）`.

Isa itong nakatuong halimbawa ng tuntunin sa wika na sinusuportahan ng ilustrasyon ng tama at maling output. Hindi ito patunay na ginagarantiyahan ng mga tagubilin sa prompt lamang ang wastong Markdown.

Ang [tagabuo ng Markdown prompt](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/utils/markdown/prompts.py) ay naglo-load ng `templates/language/<language_code>.md` gamit ang code ng wika na ginawang maliliit na titik at inalisan ng mga puwang sa magkabilang dulo. Kung walang file, ginagamit nito ang mga karaniwang tagubilin. Inilalarawan nito ang landas ng Markdown prompt; huwag ipagpalagay na ginagamit ng bawat landas ng pagsasalin ng larawan o iba pang pagsasalin ang parehong mga tagubilin.

Sinusuri ng [mga pagsubok sa prompt](https://github.com/Azure/co-op-translator/blob/main/tests/co_op_translator/utils/markdown/test_prompts.py) kung kasama ang mga tagubilin sa Japanese. Pinatutunayan nito ang pagbuo ng prompt, hindi ang kalidad ng pagsasalin.

## Ano ang dapat mapabilang sa isang tuntunin sa wika?

Magmungkahi ng makitid at nauulit na pagwawasto na may halimbawa mula sa orihinal na teksto, inaasahang asal, at salungat na halimbawa kung saan hindi dapat ilapat ang tuntunin. Panatilihin ang kahulugan, mga placeholder, code, URL, at estruktura ng dokumento. Iwasang gawing pangkalahatang tuntunin ang kagustuhan sa estilo ng isang tao o terminolohiya ng iisang kurso.

Pinoprotektahan ng kasalukuyang [implementasyon ng talasalitaan](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/glossary.py) ang mga termino laban sa pagsasalin. Hindi ito diksyunaryo ng terminolohiya mula sa orihinal tungo sa target na wika. Talakayin muna ang bagong asal para sa terminolohiya bago ito ipangako sa mga kontribyutor.

## Halimbawa mula sa komunidad: ulat tungkol sa pangalan ng produktong Japanese

Sa [ulat #527](https://github.com/Azure/co-op-translator/issues/527), tinukoy ni @hyoshioka0128 ang isang salin sa Japanese na nagbago sa pangalan ng produkto `Co-op Translator` bilang `Co-op 翻訳`. May kasama ang ulat na link sa apektadong dokumento at screenshot, kaya madaling mahanap ang problema.

Nag-link din ang kontribyutor sa isang [kaugnay na PR ng kurso](https://github.com/microsoft/AZD-for-beginners/pull/109). Sa talakayan sa issue, kinilala ng tagapangasiwa ang ulat at iminungkahing siyasatin kung bakit nagbago ang pangalan, kabilang ang proteksiyon sa terminolohiya, asal ng talasalitaan, at landas ng pagsasalin.

bago/o pagkatapos na resulta, o katibayan na naayos ng mga tagubilin sa Markdown link sa Japanese sa itaas ang isyung ito tungkol sa pangalan ng produkto.

Maaari ka ring mag-ambag sa ganitong paraan: ibahagi ang orihinal na teksto, kasalukuyang salin, mungkahing pagwawasto, at kung bakit ito mahalaga. Magdagdag ng link sa dokumento o screenshot kung makatutulong. Hindi mo kailangang tukuyin ang sanhi o magsulat ng prompt bago iulat ang problema.

## Pagpapatunay bago pagtibayin ang isang tuntunin

Gamitin ang parehong mga sample ng orihinal na teksto, rebisyon ng tagasalin, provider/na modelo, at mga setting ng pagbuo para sa mga baseline at candidate na pagtakbo; baguhin lamang ang iminungkahing tagubilin. Itala ang aktuwal na pagbabago sa prompt at mga output; ulitin ang mga halimbawa kung kinakailangan upang maihiwalay ang pare-parehong epekto sa pagkakaiba-iba ng output. Isama ang iniulat na pagkabigo, magkakaibang konteksto, at mga halimbawang naisalin na nang tama.

| Sample | Orihinal na teksto/konteksto | Output ng baseline | Output ng candidate | Pagtatasa ng tagasuri |
| --- | --- | --- | --- | --- |
| Iniulat na pagkabigo | Kokolektahin | Hindi pinatakbo | Hindi pinatakbo | Nakabinbin |
| Salungat na halimbawa | Kokolektahin | Hindi pinatakbo | Hindi pinatakbo | Nakabinbin |
| Halimbawang hindi naapektuhan | Kokolektahin | Hindi pinatakbo | Hindi pinatakbo | Nakabinbin |

Suriin nang hiwalay ang mga estruktural na invariant at mga pasyang pangwika. Hindi pagsusuri sa kalidad ang matagumpay na pagsubok sa paglo-load ng prompt, at hindi lamang iisang eksaktong inaasahang pangungusap ang maituturing na wastong salin. Kung kulang ang konteksto, mga pagtakbo ng modelo, o pagsusuri sa wika, panatilihing nakabinbin ang mungkahi sa halip na sabihing naayos na ang isyu.