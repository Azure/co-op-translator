# Berkontribusi meningkatkan kualitas bahasa

Pengetahuan bahasa Anda dapat membantu meningkatkan Co-op Translator. Mulailah dengan contoh, koreksi yang disarankan, dan penjelasan menggunakan [formulir masukan terjemahan](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml). Anda tidak perlu menulis kode atau membayar biaya penggunaan model.

## Dari laporan menjadi peningkatan bersama

1. Kontributor memberikan kutipan teks sumber, terjemahannya, dan konteksnya.
2. Peninjau bahasa memeriksa makna, kewajaran, dan apakah saran tersebut bergantung pada lokal atau kursus tertentu.
3. Pemelihara memutuskan apakah perbaikan tersebut sebaiknya diterapkan pada kursus sumber, instruksi bahasa bersama, konfigurasi terminologi, atau kode terjemahan.
4. Untuk aturan bersama, pemelihara membandingkan keluaran sebelum dan sesudah perubahan pada contoh yang dilaporkan serta contoh lain yang tidak terkait. Kontributor dapat meninjau keluaran ini tanpa menjalankan alatnya sendiri.
5. PR yang dihasilkan menautkan laporan dan mencantumkan kredit bagi orang-orang yang memberikan contoh dan tinjauan. Penerapan atau pembuatan ulang di repositori yang menggunakan hasilnya merupakan langkah terpisah.

Laporan tidak otomatis mengubah prompt atau membuat ulang terjemahan kursus. Koreksi khusus kursus sebaiknya tetap terhubung dengan repositori kursus tersebut. Jangan berasumsi bahwa penyuntingan manual akan bertahan setelah penerjemahan ulang berikutnya; pastikan perilakunya untuk alur kerja tersebut.

## Contoh yang sudah ada: tautan Markdown berbahasa Jepang

Berkas instruksi bahasa [bahasa Jepang](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/templates/language/ja.md) meminta model menerjemahkan teks tautan sambil mempertahankan sintaks Markdown dan tujuan tautan. Misalnya, tautan yang ditulis sebagai `[text](../../../docs/URL)` tidak boleh diubah menjadi `「text」（URL）`.

Ini adalah contoh terarah tentang aturan bahasa yang didukung oleh ilustrasi keluaran yang benar dan salah. Ini bukan bukti bahwa instruksi prompt saja menjamin Markdown yang benar.

Pembuat prompt [Markdown](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/utils/markdown/prompts.py) memuat `templates/language/<language_code>.md` dengan kode bahasa yang diubah menjadi huruf kecil dan spasi di awal serta akhirnya dihapus. Jika tidak ada berkas, instruksi umum akan digunakan. Ini menjelaskan alur prompt Markdown; jangan berasumsi bahwa setiap jalur penerjemahan gambar atau konten lain menggunakan instruksi yang sama.

Pengujian [prompt](https://github.com/Azure/co-op-translator/blob/main/tests/co_op_translator/utils/markdown/test_prompts.py) memeriksa apakah instruksi bahasa Jepang disertakan. Hal ini memverifikasi perakitan prompt, bukan kualitas terjemahan.

## Apa yang termasuk dalam aturan bahasa?

Ajukan koreksi yang spesifik dan dapat diulang, disertai contoh sumber, perilaku yang diharapkan, serta contoh tandingan yang menunjukkan kapan aturan tersebut tidak boleh diterapkan. Pertahankan makna, placeholder, kode, URL, dan struktur dokumen. Hindari mengubah preferensi gaya seseorang atau istilah dari satu kursus menjadi aturan universal.

Implementasi [glosarium](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/glossary.py) saat ini melindungi istilah agar tidak diterjemahkan. Ini bukan kamus terminologi dari bahasa sumber ke bahasa sasaran. Diskusikan perilaku terminologi baru sebelum menjanjikannya kepada kontributor.

## Contoh komunitas: laporan nama produk dalam bahasa Jepang

Dalam [laporan #527](https://github.com/Azure/co-op-translator/issues/527), @hyoshioka0128 menemukan terjemahan bahasa Jepang yang mengubah nama produk `Co-op Translator` menjadi `Co-op 翻訳`. Laporan tersebut menyertakan tautan ke dokumen yang terdampak dan tangkapan layar sehingga masalahnya mudah ditemukan.

Kontributor tersebut juga menautkan [PR kursus terkait](https://github.com/microsoft/AZD-for-beginners/pull/109). Dalam diskusi masalah, pemelihara mengakui laporan tersebut dan mengusulkan penyelidikan tentang alasan nama itu berubah, termasuk perlindungan terminologi, perilaku glosarium, dan jalur penerjemahan.

Ini menunjukkan bagaimana laporan kecil dapat mendukung penyelidikan yang lebih luas daripada sekadar koreksi kata tertentu. Ini bukan hasil terverifikasi sebelum/dan sesudah, atau bukti bahwa instruksi tautan Markdown bahasa Jepang di atas memperbaiki masalah nama produk ini.

Anda dapat berkontribusi dengan cara yang sama: bagikan teks asli, terjemahan saat ini, koreksi yang disarankan, dan alasan pentingnya koreksi tersebut. Tambahkan tautan dokumen atau tangkapan layar jika berguna. Anda tidak perlu mendiagnosis penyebab atau menulis prompt sebelum melaporkannya.

## Validasi sebelum menerapkan aturan

Gunakan sampel sumber, revisi penerjemah, penyedia/model, dan setelan pembuatan yang sama untuk proses dasar dan proses kandidat, dengan hanya mengubah instruksi yang diusulkan. Catat perubahan prompt dan keluarannya yang sebenarnya; ulangi contoh jika diperlukan untuk membedakan efek yang konsisten dari variasi keluaran. Sertakan kegagalan yang dilaporkan, konteks yang kontras, dan contoh yang sudah diterjemahkan dengan benar.

| Sampel | Sumber/konteks | Keluaran dasar | Keluaran kandidat | Penilaian peninjau |
| --- | --- | --- | --- | --- |
| Kegagalan yang dilaporkan | Perlu dikumpulkan | Belum dijalankan | Belum dijalankan | Menunggu |
| Contoh tandingan | Perlu dikumpulkan | Belum dijalankan | Belum dijalankan | Menunggu |
| Contoh yang tidak terdampak | Perlu dikumpulkan | Belum dijalankan | Belum dijalankan | Menunggu |

Periksa invarian struktural secara terpisah dari penilaian kebahasaan. Pengujian pemuatan prompt yang berhasil bukan evaluasi kualitas, dan satu kalimat yang diharapkan secara persis bukan satu-satunya terjemahan yang valid. Jika konteks, proses penggunaan model, atau peninjauan bahasa belum tersedia, biarkan usulan tetap menunggu alih-alih menyatakan masalahnya telah diperbaiki.