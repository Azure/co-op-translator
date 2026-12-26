# Bahasa yang Disokong

Co-op Translator menyokong kod bahasa berikut untuk output terjemahan teks, buku nota dan imej.

Jika anda ingin menambah bahasa baharu, kemas kini pemetaan bahasa dan fon di `src/co_op_translator/fonts/` dan uji bahasa itu sebelum membuka pull request.

| Kod Bahasa | Nama Bahasa | Fon | Sokongan RTL | Isu Diketahui |
| --- | --- | --- | --- | --- |
| en | Inggeris | NotoSans-Medium.ttf | Tidak | Tidak |
| fr | Perancis | NotoSans-Medium.ttf | Tidak | Tidak |
| es | Sepanyol | NotoSans-Medium.ttf | Tidak | Tidak |
| de | Jerman | NotoSans-Medium.ttf | Tidak | Tidak |
| ru | Rusia | NotoSans-Medium.ttf | Tidak | Tidak |
| ar | Arab | NotoSansArabic-Medium.ttf | Ya | Tidak |
| fa | Parsi (Farsi) | NotoSansArabic-Medium.ttf | Ya | Tidak |
| ur | Urdu | NotoSansArabic-Medium.ttf | Ya | Tidak |
| zh-CN | Cina (Ringkas) | NotoSansCJK-Medium.ttc | Tidak | Tidak |
| zh-MO | Cina (Tradisional, Macau) | NotoSansCJK-Medium.ttc | Tidak | Tidak |
| zh-HK | Cina (Tradisional, Hong Kong) | NotoSansCJK-Medium.ttc | Tidak | Tidak |
| zh-TW | Cina (Tradisional, Taiwan) | NotoSansCJK-Medium.ttc | Tidak | Tidak |
| ja | Jepun | NotoSansCJK-Medium.ttc | Tidak | Tidak |
| ko | Korea | NotoSansCJK-Medium.ttc | Tidak | Tidak |
| hi | Hindi | NotoSansDevanagari-Medium.ttf | Tidak | Tidak |
| bn | Benggali | NotoSansBengali-Medium.ttf | Tidak | Tidak |
| mr | Marathi | NotoSansDevanagari-Medium.ttf | Tidak | Tidak |
| ne | Nepal | NotoSansDevanagari-Medium.ttf | Tidak | Tidak |
| pa | Punjabi (Gurmukhi) | NotoSansGurmukhi-Medium.ttf | Tidak | Tidak |
| pt-PT | Portugis (Portugal) | NotoSans-Medium.ttf | Tidak | Tidak |
| pt-BR | Portugis (Brazil) | NotoSans-Medium.ttf | Tidak | Tidak |
| it | Itali | NotoSans-Medium.ttf | Tidak | Tidak |
| lt | Lithuania | NotoSans-Medium.ttf | Tidak | Tidak |
| pl | Poland | NotoSans-Medium.ttf | Tidak | Tidak |
| tr | Turki | NotoSans-Medium.ttf | Tidak | Tidak |
| el | Yunani | NotoSans-Medium.ttf | Tidak | Tidak |
| th | Thai | NotoSansThai-Medium.ttf | Tidak | Tidak |
| sv | Sweden | NotoSans-Medium.ttf | Tidak | Tidak |
| da | Denmark | NotoSans-Medium.ttf | Tidak | Tidak |
| no | Norway | NotoSans-Medium.ttf | Tidak | Tidak |
| fi | Finland | NotoSans-Medium.ttf | Tidak | Tidak |
| nl | Belanda | NotoSans-Medium.ttf | Tidak | Tidak |
| he | Ibrani | NotoSansHebrew-Medium.ttf | Ya | Tidak |
| vi | Vietnam | NotoSans-Medium.ttf | Tidak | Tidak |
| id | Indonesia | NotoSans-Medium.ttf | Tidak | Tidak |
| ms | Melayu | NotoSans-Medium.ttf | Tidak | Tidak |
| tl | Tagalog (Filipino) | NotoSans-Medium.ttf | Tidak | Tidak |
| sw | Swahili | NotoSans-Medium.ttf | Tidak | Tidak |
| hu | Hungaria | NotoSans-Medium.ttf | Tidak | Tidak |
| cs | Czech | NotoSans-Medium.ttf | Tidak | Tidak |
| sk | Slovak | NotoSans-Medium.ttf | Tidak | Tidak |
| ro | Romania | NotoSans-Medium.ttf | Tidak | Tidak |
| bg | Bulgaria | NotoSans-Medium.ttf | Tidak | Tidak |
| sr | Serbia (Cyrillic) | NotoSans-Medium.ttf | Tidak | Tidak |
| hr | Croatia | NotoSans-Medium.ttf | Tidak | Tidak |
| sl | Slovenia | NotoSans-Medium.ttf | Tidak | Tidak |
| uk | Ukraine | NotoSans-Medium.ttf | Tidak | Tidak |
| my | Burma (Myanmar) | NotoSansMyanmar-Medium.ttf | Tidak | Tidak |
| ta | Tamil | NotoSansTamil-Medium.ttf | Tidak | Tidak |
| et | Estonia | NotoSans-Medium.ttf | Tidak | Tidak |
| pcm | Pidgin Nigeria | NotoSans-Medium.ttf | Tidak | Tidak |
| te | Telugu | NotoSans-Medium.ttf | Tidak | Tidak |
| ml | Malayalam | NotoSans-Medium.ttf | Tidak | Tidak |
| kn | Kannada | NotoSans-Medium.ttf | Tidak | Tidak |
| km | Khmer | NotoSansKhmer-Medium.ttf | Tidak | Tidak |

## Bahasa yang Tidak Disokong Buat Sementara

| Kod Bahasa | Nama Bahasa | Status | Sebab |
| --- | --- | --- | --- |
| mni | Manipuri (Meitei Mayek) | Tidak disokong buat sementara | Penerapan model semasa tidak menghasilkan output Meitei Mayek yang sah secara konsisten. Bahasa ini dikecualikan daripada `all` terjemahan dan permintaan eksplisit akan gagal sebelum sebarang panggilan model dibuat. Sokongan akan dinilai semula selepas kemas kini model pada masa hadapan dan dipulihkan apabila pemeriksaan kualiti terjemahan lulus. |

## Pengesahan Kualiti Aksara

Sesetengah bahasa ditulis menggunakan aksara yang tidak dapat dijana oleh model dengan andal. Model yang lemah mungkin mengekalkan teks sumber bahasa Inggeris, merumikan bahasa sasaran menggunakan huruf Latin atau beralih kepada aksara lain. Untuk mengelakkan output sedemikian daripada dianggap sebagai terjemahan yang berjaya, sesuatu bahasa boleh menetapkan `script_quality` dasar dalam `src/co_op_translator/fonts/font_language_mappings.yml`:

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

daripada huruf berada dalam `min_required_share` blok Unicode `required_blocks`daripada huruf berada dalam `max_forbidden_share` blok Unicode `forbidden_blocks`Huruf Latin dibenarkan sehingga bahagian yang selebihnya supaya nama produk, pengecam dan akronim boleh kekal dalam aksara Latin. Bahagian teks yang mempunyai kurang daripada `min_letters` huruf (20 secara lalai) tidak dinilai.

Bahagian teks yang ditolak akan dicuba semula sekali dengan prompt yang sama. Jika percubaan semula juga gagal, fail akan gagal dengan ralat `script_quality` dan bukannya ditulis, dan peristiwa terjemahan `block_retry` tugas Agent Framework menggunakan pemeriksaan yang sama dalam `finish_markdown_agent_translation` dan mencetuskan ralat `ValueError` yang menyenaraikan bahagian teks yang gagal.

Bahasa tanpa blok `script_quality` tidak terjejas.

## Tambah Bahasa

Untuk menambah sokongan bagi bahasa baharu:

1. Tambahkan kod bahasa dan nama paparan pada utiliti bahasa.
2. Tambah atau petakan fon dalam `src/co_op_translator/fonts/font_language_mappings.yml`.
3. Uji output terjemahan Markdown dan imej.
4. Buka pull request yang menyertakan pemetaan dan nota pengesahan.