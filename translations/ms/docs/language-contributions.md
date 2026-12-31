# Menyumbang kepada penambahbaikan bahasa

Pengetahuan bahasa anda boleh membantu menambah baik Co-op Translator. Mulakan dengan contoh, cadangan pembetulan dan penjelasan menggunakan [borang maklum balas terjemahan](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml). Anda tidak perlu menulis kod atau membayar untuk menjalankan model.

## Daripada laporan kepada penambahbaikan bersama

1. Penyumbang memberikan petikan sumber, terjemahannya dan konteks.
2. Penyemak bahasa menyemak makna, kealamian bahasa dan sama ada cadangan itu bergantung pada lokal atau kursus tertentu.
3. Penyelenggara memutuskan sama ada pembetulan itu patut dimasukkan ke dalam kursus sumber, arahan bahasa bersama, konfigurasi istilah atau kod terjemahan.
4. Bagi peraturan bersama, penyelenggara membandingkan output sebelum dan selepas perubahan pada contoh yang dilaporkan serta contoh yang tidak berkaitan. Penyumbang boleh menyemak output ini tanpa menjalankan alat itu sendiri.
5. PR yang terhasil memautkan laporan tersebut dan memberikan penghargaan kepada mereka yang menyediakan contoh dan semakan. Pelaksanaan atau penjanaan semula dalam repositori yang menggunakan kandungan itu ialah langkah yang berasingan.

Laporan tidak mengubah prompt secara automatik atau menjana semula terjemahan kursus. Pembetulan khusus kursus hendaklah kekal dikaitkan dengan repositori kursus tersebut. Jangan anggap suntingan manual akan kekal selepas terjemahan semula kemudian; sahkan tingkah laku bagi aliran kerja itu.

## Contoh sedia ada: pautan Markdown bahasa Jepun

Fail arahan bahasa [bahasa Jepun](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/templates/language/ja.md) mengarahkan model supaya menterjemahkan teks pautan sambil mengekalkan sintaks Markdown dan destinasi pautan. Contohnya, pautan yang ditulis sebagai `[text](../../../docs/URL)` tidak boleh menjadi `「text」（URL）`.

Ini ialah contoh khusus peraturan bahasa yang disokong oleh gambaran output yang betul dan salah. Ini bukan bukti bahawa arahan prompt sahaja menjamin Markdown yang betul.

Pembina [prompt Markdown](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/utils/markdown/prompts.py) memuatkan `templates/language/<language_code>.md` dengan menggunakan kod bahasa yang ditukar kepada huruf kecil dan dipangkas ruang putihnya. Jika tiada fail, arahan umum akan digunakan. Ini menerangkan laluan prompt Markdown; jangan anggap semua laluan terjemahan imej atau laluan terjemahan lain menggunakan arahan yang sama.

Ujian [prompt](https://github.com/Azure/co-op-translator/blob/main/tests/co_op_translator/utils/markdown/test_prompts.py) menyemak sama ada arahan bahasa Jepun disertakan. Ini mengesahkan penyusunan prompt, bukan kualiti terjemahan.

## Apakah yang patut dimasukkan dalam peraturan bahasa?

Cadangkan pembetulan yang khusus dan boleh diulang, berserta contoh sumber, tingkah laku yang dijangka dan contoh balas yang menunjukkan keadaan apabila peraturan itu tidak patut digunakan. Kekalkan makna, ruang letak, kod, URL dan struktur dokumen. Jangan jadikan pilihan gaya seseorang atau istilah bagi satu kursus sebagai peraturan sejagat.

Pelaksanaan [glosari semasa](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/glossary.py) melindungi istilah daripada diterjemahkan. Ia bukan kamus istilah sumber-ke-sasaran. Bincangkan tingkah laku istilah baharu sebelum menjanjikannya kepada penyumbang.

## Contoh komuniti: laporan nama produk dalam bahasa Jepun

Dalam [laporan #527](https://github.com/Azure/co-op-translator/issues/527), @hyoshioka0128 mengenal pasti terjemahan bahasa Jepun yang mengubah nama produk `Co-op Translator` menjadi `Co-op 翻訳`. Laporan itu menyertakan pautan kepada dokumen yang terjejas dan tangkapan skrin, menjadikan masalah itu mudah dicari.

Penyumbang itu turut memautkan [PR kursus berkaitan](https://github.com/microsoft/AZD-for-beginners/pull/109). Dalam perbincangan isu tersebut, penyelenggara mengakui laporan itu dan mencadangkan penyiasatan tentang sebab nama itu berubah, termasuk perlindungan istilah, tingkah laku glosari dan laluan terjemahan.

Ini menunjukkan bagaimana laporan kecil boleh menyokong penyiasatan yang melangkaui pembetulan satu perkataan. Ini bukan hasil perbandingan sebelum/dan selepas yang disahkan atau bukti bahawa arahan pautan Markdown bahasa Jepun di atas telah membetulkan isu nama produk ini.

Anda boleh menyumbang dengan cara yang sama: kongsi teks asal, terjemahan semasa, cadangan pembetulan dan sebab pembetulan itu penting. Sertakan pautan dokumen atau tangkapan skrin jika berguna. Anda tidak perlu mendiagnosis punca atau menulis prompt sebelum melaporkannya.

## Pengesahan sebelum menerima pakai peraturan

Gunakan sampel sumber, semakan penterjemah, penyedia/model dan tetapan penjanaan yang sama untuk larian garis dasar dan calon, dengan hanya mengubah arahan yang dicadangkan. Catat perubahan prompt sebenar dan output; ulangi contoh apabila perlu untuk membezakan kesan yang konsisten daripada variasi output. Sertakan kegagalan yang dilaporkan, konteks yang berbeza dan contoh yang sudah diterjemahkan dengan betul.

| Sampel | Sumber/konteks | Output garis dasar | Output calon | Penilaian penyemak |
| --- | --- | --- | --- | --- |
| Kegagalan yang dilaporkan | Untuk dikumpulkan | Belum dijalankan | Belum dijalankan | Menunggu |
| Contoh balas | Untuk dikumpulkan | Belum dijalankan | Belum dijalankan | Menunggu |
| Contoh yang tidak terjejas | Untuk dikumpulkan | Belum dijalankan | Belum dijalankan | Menunggu |

Semak invarian struktur secara berasingan daripada penilaian linguistik. Ujian pemuatan prompt yang berjaya bukan penilaian kualiti, dan satu ayat jangkaan yang tepat bukan satu-satunya terjemahan yang sah. Jika konteks, larian model atau semakan bahasa belum tersedia, biarkan cadangan itu berstatus menunggu dan bukannya mendakwa isu itu telah diselesaikan.