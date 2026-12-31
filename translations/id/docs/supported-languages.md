# Bahasa yang Didukung

Co-op Translator mendukung kode bahasa berikut untuk keluaran terjemahan teks, notebook, dan gambar.

Jika ingin menambahkan bahasa baru, perbarui pemetaan bahasa dan font di bawah `src/co_op_translator/fonts/` dan uji bahasa tersebut sebelum membuka pull request.

| Kode Bahasa | Nama Bahasa | Font | Dukungan RTL | Masalah yang Diketahui |
| --- | --- | --- | --- | --- |
| en | Inggris | NotoSans-Medium.ttf | Tidak | Tidak |
| fr | Prancis | NotoSans-Medium.ttf | Tidak | Tidak |
| es | Spanyol | NotoSans-Medium.ttf | Tidak | Tidak |
| de | Jerman | NotoSans-Medium.ttf | Tidak | Tidak |
| ru | Rusia | NotoSans-Medium.ttf | Tidak | Tidak |
| ar | Arab | NotoSansArabic-Medium.ttf | Ya | Tidak |
| fa | Persia (Farsi) | NotoSansArabic-Medium.ttf | Ya | Tidak |
| ur | Urdu | NotoSansArabic-Medium.ttf | Ya | Tidak |
| zh-CN | Tionghoa (Sederhana) | NotoSansCJK-Medium.ttc | Tidak | Tidak |
| zh-MO | Tionghoa (Tradisional, Makau) | NotoSansCJK-Medium.ttc | Tidak | Tidak |
| zh-HK | Tionghoa (Tradisional, Hong Kong) | NotoSansCJK-Medium.ttc | Tidak | Tidak |
| zh-TW | Tionghoa (Tradisional, Taiwan) | NotoSansCJK-Medium.ttc | Tidak | Tidak |
| ja | Jepang | NotoSansCJK-Medium.ttc | Tidak | Tidak |
| ko | Korea | NotoSansCJK-Medium.ttc | Tidak | Tidak |
| hi | Hindi | NotoSansDevanagari-Medium.ttf | Tidak | Tidak |
| bn | Bengali | NotoSansBengali-Medium.ttf | Tidak | Tidak |
| mr | Marathi | NotoSansDevanagari-Medium.ttf | Tidak | Tidak |
| ne | Nepal | NotoSansDevanagari-Medium.ttf | Tidak | Tidak |
| pa | Punjabi (Gurmukhi) | NotoSansGurmukhi-Medium.ttf | Tidak | Tidak |
| pt-PT | Portugis (Portugal) | NotoSans-Medium.ttf | Tidak | Tidak |
| pt-BR | Portugis (Brasil) | NotoSans-Medium.ttf | Tidak | Tidak |
| it | Italia | NotoSans-Medium.ttf | Tidak | Tidak |
| lt | Lituania | NotoSans-Medium.ttf | Tidak | Tidak |
| pl | Polandia | NotoSans-Medium.ttf | Tidak | Tidak |
| tr | Turki | NotoSans-Medium.ttf | Tidak | Tidak |
| el | Yunani | NotoSans-Medium.ttf | Tidak | Tidak |
| th | Thai | NotoSansThai-Medium.ttf | Tidak | Tidak |
| sv | Swedia | NotoSans-Medium.ttf | Tidak | Tidak |
| da | Denmark | NotoSans-Medium.ttf | Tidak | Tidak |
| no | Norwegia | NotoSans-Medium.ttf | Tidak | Tidak |
| fi | Finlandia | NotoSans-Medium.ttf | Tidak | Tidak |
| nl | Belanda | NotoSans-Medium.ttf | Tidak | Tidak |
| he | Ibrani | NotoSansHebrew-Medium.ttf | Ya | Tidak |
| vi | Vietnam | NotoSans-Medium.ttf | Tidak | Tidak |
| id | Indonesia | NotoSans-Medium.ttf | Tidak | Tidak |
| ms | Melayu | NotoSans-Medium.ttf | Tidak | Tidak |
| tl | Tagalog (Filipino) | NotoSans-Medium.ttf | Tidak | Tidak |
| sw | Swahili | NotoSans-Medium.ttf | Tidak | Tidak |
| hu | Hungaria | NotoSans-Medium.ttf | Tidak | Tidak |
| cs | Ceko | NotoSans-Medium.ttf | Tidak | Tidak |
| sk | Slovakia | NotoSans-Medium.ttf | Tidak | Tidak |
| ro | Rumania | NotoSans-Medium.ttf | Tidak | Tidak |
| bg | Bulgaria | NotoSans-Medium.ttf | Tidak | Tidak |
| sr | Serbia (Sirilik) | NotoSans-Medium.ttf | Tidak | Tidak |
| hr | Kroasia | NotoSans-Medium.ttf | Tidak | Tidak |
| sl | Slovenia | NotoSans-Medium.ttf | Tidak | Tidak |
| uk | Ukraina | NotoSans-Medium.ttf | Tidak | Tidak |
| my | Burma (Myanmar) | NotoSansMyanmar-Medium.ttf | Tidak | Tidak |
| ta | Tamil | NotoSansTamil-Medium.ttf | Tidak | Tidak |
| et | Estonia | NotoSans-Medium.ttf | Tidak | Tidak |
| pcm | Pidgin Nigeria | NotoSans-Medium.ttf | Tidak | Tidak |
| te | Telugu | NotoSans-Medium.ttf | Tidak | Tidak |
| ml | Malayalam | NotoSans-Medium.ttf | Tidak | Tidak |
| kn | Kannada | NotoSans-Medium.ttf | Tidak | Tidak |
| km | Khmer | NotoSansKhmer-Medium.ttf | Tidak | Tidak |

## Bahasa yang Untuk Sementara Tidak Didukung

| Kode Bahasa | Nama Bahasa | Status | Alasan |
| --- | --- | --- | --- |
| mni | Manipuri (Meitei Mayek) | Untuk sementara tidak didukung | Penerapan model saat ini belum secara konsisten menghasilkan keluaran Meitei Mayek yang valid. Bahasa ini dikecualikan dari `all` terjemahan, dan permintaan eksplisit akan gagal sebelum model dipanggil. Dukungan akan dievaluasi kembali setelah pembaruan model mendatang dan dipulihkan setelah pemeriksaan kualitas terjemahan lulus. |

## Validasi Kualitas Aksara

Beberapa bahasa ditulis menggunakan aksara yang tidak dapat dihasilkan model secara konsisten. Model yang lemah dapat membiarkan teks sumber berbahasa Inggris tetap ada, meromanisasi bahasa sasaran dengan huruf Latin, atau beralih ke aksara lain. Agar keluaran seperti ini tidak ditulis sebagai terjemahan yang berhasil, suatu bahasa dapat menetapkan `script_quality` kebijakan di `src/co_op_translator/fonts/font_language_mappings.yml`:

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

Setelah setiap potongan diterjemahkan, rentang kode, placeholder, URL, tujuan tautan, dan tag HTML dihapus, lalu huruf yang tersisa diklasifikasikan berdasarkan blok Unicode. Potongan ditolak jika kurang dari `min_required_share` huruf-huruf tersebut termasuk dalam `required_blocks`, atau lebih dari `max_forbidden_share` termasuk dalam `forbidden_blocks`. Huruf Latin diizinkan hingga bagian yang tersisa agar nama produk, identifier, dan akronim dapat tetap menggunakan aksara Latin. Potongan dengan kurang dari `min_letters` huruf (20 secara default) tidak dinilai.

Potongan yang ditolak dicoba ulang satu kali dengan prompt yang sama. Jika percobaan ulang juga gagal, file akan gagal dengan kesalahan `script_quality` alih-alih ditulis, dan peristiwa `block_retry` terjemahan akan menyertakan proporsi yang terukur. Tugas Agent Framework menerapkan pemeriksaan yang sama di `finish_markdown_agent_translation` dan memunculkan `ValueError` yang menyebutkan potongan yang gagal.

Bahasa yang tidak memiliki blok `script_quality` tidak terpengaruh.

## Menambahkan Bahasa

Untuk menambahkan dukungan bagi bahasa baru:

1. Tambahkan kode bahasa dan nama tampilannya ke utilitas bahasa.
2. Tambahkan atau petakan font di `src/co_op_translator/fonts/font_language_mappings.yml`.
3. Uji keluaran terjemahan Markdown dan gambar.
4. Buka pull request yang menyertakan pemetaan dan catatan validasi.