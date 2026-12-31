# Mga Sinusuportahang Wika

Sinusuportahan ng Co-op Translator ang mga sumusunod na code ng wika para sa mga output ng pagsasalin ng teksto, notebook, at larawan.

Kung gusto mong magdagdag ng bagong wika, i-update ang mga pagtutugma ng wika at font sa ilalim ng `src/co_op_translator/fonts/` at subukan ang wika bago magbukas ng pull request.

| Code ng Wika | Pangalan ng Wika | Font | Suporta sa RTL | Mga Kilalang Isyu |
| --- | --- | --- | --- | --- |
| en | Ingles | NotoSans-Medium.ttf | Hindi | Hindi |
| fr | Pranses | NotoSans-Medium.ttf | Hindi | Hindi |
| es | Espanyol | NotoSans-Medium.ttf | Hindi | Hindi |
| de | Aleman | NotoSans-Medium.ttf | Hindi | Hindi |
| ru | Ruso | NotoSans-Medium.ttf | Hindi | Hindi |
| ar | Arabe | NotoSansArabic-Medium.ttf | Oo | Hindi |
| fa | Persiano (Farsi) | NotoSansArabic-Medium.ttf | Oo | Hindi |
| ur | Urdu | NotoSansArabic-Medium.ttf | Oo | Hindi |
| zh-CN | Tsino (Pinasimple) | NotoSansCJK-Medium.ttc | Hindi | Hindi |
| zh-MO | Tsino (Tradisyonal, Macau) | NotoSansCJK-Medium.ttc | Hindi | Hindi |
| zh-HK | Tsino (Tradisyonal, Hong Kong) | NotoSansCJK-Medium.ttc | Hindi | Hindi |
| zh-TW | Tsino (Tradisyonal, Taiwan) | NotoSansCJK-Medium.ttc | Hindi | Hindi |
| ja | Hapones | NotoSansCJK-Medium.ttc | Hindi | Hindi |
| ko | Koreano | NotoSansCJK-Medium.ttc | Hindi | Hindi |
| hi | Hindi | NotoSansDevanagari-Medium.ttf | Hindi | Hindi |
| bn | Bengali | NotoSansBengali-Medium.ttf | Hindi | Hindi |
| mr | Marathi | NotoSansDevanagari-Medium.ttf | Hindi | Hindi |
| ne | Nepali | NotoSansDevanagari-Medium.ttf | Hindi | Hindi |
| pa | Punjabi (Gurmukhi) | NotoSansGurmukhi-Medium.ttf | Hindi | Hindi |
| pt-PT | Portuges (Portugal) | NotoSans-Medium.ttf | Hindi | Hindi |
| pt-BR | Portuges (Brazil) | NotoSans-Medium.ttf | Hindi | Hindi |
| it | Italyano | NotoSans-Medium.ttf | Hindi | Hindi |
| lt | Lithuanian | NotoSans-Medium.ttf | Hindi | Hindi |
| pl | Polako | NotoSans-Medium.ttf | Hindi | Hindi |
| tr | Turko | NotoSans-Medium.ttf | Hindi | Hindi |
| el | Griyego | NotoSans-Medium.ttf | Hindi | Hindi |
| th | Thai | NotoSansThai-Medium.ttf | Hindi | Hindi |
| sv | Suweko | NotoSans-Medium.ttf | Hindi | Hindi |
| da | Danish | NotoSans-Medium.ttf | Hindi | Hindi |
| no | Norwegian | NotoSans-Medium.ttf | Hindi | Hindi |
| fi | Finnish | NotoSans-Medium.ttf | Hindi | Hindi |
| nl | Olandes | NotoSans-Medium.ttf | Hindi | Hindi |
| he | Hebreo | NotoSansHebrew-Medium.ttf | Oo | Hindi |
| vi | Vietnamese | NotoSans-Medium.ttf | Hindi | Hindi |
| id | Indones | NotoSans-Medium.ttf | Hindi | Hindi |
| ms | Malay | NotoSans-Medium.ttf | Hindi | Hindi |
| tl | Tagalog (Filipino) | NotoSans-Medium.ttf | Hindi | Hindi |
| sw | Swahili | NotoSans-Medium.ttf | Hindi | Hindi |
| hu | Hungarian | NotoSans-Medium.ttf | Hindi | Hindi |
| cs | Czech | NotoSans-Medium.ttf | Hindi | Hindi |
| sk | Slovak | NotoSans-Medium.ttf | Hindi | Hindi |
| ro | Romanian | NotoSans-Medium.ttf | Hindi | Hindi |
| bg | Bulgarian | NotoSans-Medium.ttf | Hindi | Hindi |
| sr | Serbiano (Cyrillic) | NotoSans-Medium.ttf | Hindi | Hindi |
| hr | Croatian | NotoSans-Medium.ttf | Hindi | Hindi |
| sl | Slovenian | NotoSans-Medium.ttf | Hindi | Hindi |
| uk | Ukrainian | NotoSans-Medium.ttf | Hindi | Hindi |
| my | Burmese (Myanmar) | NotoSansMyanmar-Medium.ttf | Hindi | Hindi |
| ta | Tamil | NotoSansTamil-Medium.ttf | Hindi | Hindi |
| et | Estonian | NotoSans-Medium.ttf | Hindi | Hindi |
| pcm | Nigerian Pidgin | NotoSans-Medium.ttf | Hindi | Hindi |
| te | Telugu | NotoSans-Medium.ttf | Hindi | Hindi |
| ml | Malayalam | NotoSans-Medium.ttf | Hindi | Hindi |
| kn | Kannada | NotoSans-Medium.ttf | Hindi | Hindi |
| km | Khmer | NotoSansKhmer-Medium.ttf | Hindi | Hindi |

## Mga Pansamantalang Hindi Sinusuportahang Wika

| Code ng Wika | Pangalan ng Wika | Katayuan | Dahilan |
| --- | --- | --- | --- |
| mni | Manipuri (Meitei Mayek) | Pansamantalang hindi sinusuportahan | Hindi mapagkakatiwalaang nakakagawa ng wastong output sa Meitei Mayek ang mga kasalukuyang deployment ng modelo. Hindi ito isinasama sa `all` mga pagsasalin, at nabibigo ang mga tahasang kahilingan bago matawag ang anumang modelo. Muling susuriin ang suporta pagkatapos ng mga pag-update sa modelo sa hinaharap at ibabalik ito kapag pumasa na sa mga pagsusuri sa kalidad ng pagsasalin. |

## Pagpapatunay sa Kalidad ng Sistema ng Pagsulat

May ilang wikang isinusulat gamit ang mga sistema ng pagsulat na hindi maaasahang nalilikha ng mga modelo. Maaaring iwan ng mahinang modelo ang orihinal na tekstong Ingles, isulat sa mga letrang Latin ang pagbigkas ng target na wika, o gumamit ng ibang sistema ng pagsulat. Upang hindi maisulat ang ganitong output bilang matagumpay na pagsasalin, maaaring magdeklara ang isang wika ng `script_quality` patakaran sa `src/co_op_translator/fonts/font_language_mappings.yml`:

```yaml
mni:
  name: "Manipuri (Meitei Mayek)"
  font: "NotoSansMeeteiMayek-Medium.ttf"
  script_quality:
    required_blocks: ["ABC0-ABFF", "AAE0-AAFF"]   # Meetei Mayek + Extensions
    forbidden_blocks: ["0980-09FF"]               # Bengali script
    min_required_share: 0.6
    max_forbidden_share: 0.02
```

Pagkatapos isalin ang bawat tipak, inaalis ang mga code span, placeholder, URL, destinasyon ng link at HTML tag, at inuuri ayon sa Unicode block ang mga natitirang titik. Tinatanggihan ang tipak kapag mas kaunti sa `min_required_share` ng mga titik ang nasa loob ng `required_blocks`, o mahigit sa `max_forbidden_share` ang nasa loob ng `forbidden_blocks`. Pinapayagan ang mga letrang Latin hanggang sa natitirang bahagi upang manatiling nakasulat sa mga letrang Latin ang mga pangalan ng produkto, identifier at akronim. Hindi sinusuri ang mga tipak na may mas kaunti sa `min_letters` titik ((default ay 20)) .

Minsan pang susubukan ang tinanggihang tipak gamit ang parehong prompt. Kung mabigo rin ang muling pagsubok, mabibigo ang file na may error na `script_quality` sa halip na maisulat, at ang kaganapan ng pagsasalin ay maglalaman ng mga nasukat na porsiyento. Isinasagawa rin ng mga trabaho sa Agent Framework ang parehong pagsusuri sa `block_retry` at naglalabas ng `finish_markdown_agent_translation` na nagtutukoy sa mga tipak na nabigo. `ValueError` na naglilista sa mga tipak na nabigo.

Hindi naaapektuhan ang mga wikang walang `script_quality` block.

## Magdagdag ng Wika

Para magdagdag ng suporta para sa bagong wika:

1. Idagdag ang code ng wika at pangalan nito na ipapakita sa mga utility ng wika.
2. Magdagdag o magtakda ng font sa `src/co_op_translator/fonts/font_language_mappings.yml`.
3. Subukan ang output ng pagsasalin ng Markdown at mga larawan.
4. Magbukas ng pull request na may kasamang mga pagtutugma at tala sa pagpapatunay.