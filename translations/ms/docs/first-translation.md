# Terjemah, edit dan semak projek kecil

Mulakan dengan dua fail Markdown pendek dan satu bahasa sasaran. Anda akan melihat tempat terjemahan ditulis, perkara yang berlaku apabila sumber berubah dan cara menyemak hasilnya.

## Hasil yang direkodkan

Contoh ini dijalankan pada 19 September 2026 dengan Co-op Translator 0.21.0 dan Azure OpenAI (`gpt-5-mini`). Perintah CLI yang tidak diubah suai dipanggil melalui `CliRunner` Click menggunakan wheel yang dibina dan kebergantungan Python sedia ada.

| Langkah | Hasil |
| --- | --- |
| Pratonton | Keluar 0; tiada terjemahan model diminta |
| Terjemahan awal | Keluar 0; 27.36 saat |
| Semakan awal | Keluar 0 |
| Edit README dan semak | Keluar 1; terjemahan lapuk dikesan |
| Kemas kini terjemahan | Keluar 0; 22.17 saat |
| Semakan selepas kemas kini | Keluar 0; tiada ralat atau amaran |
| Panduan tidak berubah | Bait sebelum dan selepas kemas kini README adalah sama |
| Jalankan sekali lagi | Keluar 0; cincangan semua fail terjemahan adalah sama |

Ini ialah ukuran bagi setiap pelaksanaan, bukannya jaminan prestasi. Masa persediaan tidak disertakan; pengebilan penyedia tidak diukur. Pelaksanaan tanpa perubahan masih boleh melakukan pemeriksaan kesihatan penyedia.

Periksa [terjemahan awal](../../../docs/assets/demo/before.txt), [terjemahan yang dikemas kini](../../../docs/assets/demo/after.txt), [perbezaan terjemahan lengkap](../../../docs/assets/demo/update.diff), [semakan lapuk](../../../docs/assets/demo/review-stale.txt), [semakan akhir](../../../docs/assets/demo/review-after.txt)dan [butiran pelaksanaan](../../../docs/assets/demo/results.json). Terjemahan fail penuh mungkin mengubah perkataan lain, seperti yang ditunjukkan oleh perbezaan yang direkodkan. Kedua-dua artifak teks mengekalkan penafian yang dijana.

Semakan manusia masih penting: kemas kini yang direkodkan menggunakan `[사용 가이드](guide.md)을`; partikel bahasa Korea sepatutnya ialah `[사용 가이드](guide.md)를`. Artifak teks mengekalkan output ini seadanya dan bukannya menyajikan terjemahan yang disunting sebagai output model. Semakan struktur lulus walaupun terdapat isu penggunaan perkataan ini.

## 1. Sediakan folder kecil

Gunakan Python 3.11–3.14 dan [persediaan persekitaran maya](configuration.md#local-runtime-setup). Pin di bawah menghasilkan semula contoh 0.21.0 yang direkodkan; ini bukan versi yang disyorkan untuk projek baharu. Untuk persediaan baharu, ikut panduan konfigurasi. [Aliran kerja ejen](agents.md) memerlukan versi 0.22.0 atau lebih baharu.

Untuk menghasilkan semula contoh ini, pasang versi yang direkodkan:

```bash
python -m pip install co-op-translator==0.21.0
mkdir translation-demo
cd translation-demo
git init
```

Muat turun [README.txt](../../../docs/assets/demo/README.txt) dan [guide.txt](../../../docs/assets/demo/guide.txt) ke dalam folder ini, lalu simpan sebagai `README.md` dan `guide.md`. Dokumen projek rekaan ini ringkas; pemasangan aplikasi tidak diperlukan.

README mengandungi blok kod dan pautan ke `guide.md`. Ayat terakhirnya ialah:

```text
Notes are saved locally.
```

Simpan hanya dua dokumen sumber ini dalam folder ini. Semua perintah seterusnya dijalankan di dalam `translation-demo` dan berfungsi dalam Bash dan PowerShell.

## 2. Pratonton tanpa kelayakan

```bash
translate -l "ko" -md --dry-run
```

Pratonton menganggarkan kerja terjemahan tanpa memanggil model atau menulis terjemahan. Anggaran token bukan sebut harga pengebilan. Pelaksanaan pertama sepatutnya mengenal pasti kedua-dua fail Markdown sebagai kerja baharu.

## 3. Pilih penyedia dan terjemahkan

Konfigurasikan satu penyedia dengan menggunakan [panduan konfigurasi](configuration.md): Azure OpenAI, OpenAI atau Anthropic. Terjemahan teks OpenAI dan Anthropic tidak memerlukan akaun Azure. Perkhidmatan imej tidak diperlukan untuk contoh ini.

Jika anda menggunakan fail `.env` setempat, tambahkannya `.env` ke folder ini sebagai `.gitignore`. Panggilan terjemahan menggunakan akaun penyedia anda dan mungkin dikenakan caj.

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Buka `translations/ko/README.md` dan `translations/ko/guide.md`. Semak perkataan bahasa Korea, blok kod dan pautan daripada README yang diterjemahkan ke panduan yang diterjemahkan. Perkataan output berbeza-beza mengikut model.

`co-op-review` menyemak kebaharuan, struktur dan pautan setempat. Keputusan lulus tidak mengesahkan ketepatan linguistik. Selesaikan sebarang ralat yang dilaporkan sebelum meneruskan.

Rekodkan garis dasar yang berjaya dengan Git (konfigurasikan identiti Git anda dahulu jika perlu):

```bash
git add README.md guide.md translations
git commit -m "Record initial Korean translation"
```

## 4. Ubah sumber

Dalam `README.md`, gantikan `Notes are saved locally.` dengan:

```text
Notes are saved locally as Markdown files.
```

Biarkan `guide.md` tanpa perubahan. Kemudian jalankan:

```bash
co-op-review -l "ko"
translate -l "ko" -md --dry-run
```

Semakan sepatutnya melaporkan terjemahan README sebagai lapuk dan keluar dengan kegagalan. Ini ialah keadaan perantaraan yang dijangka. Pratonton sepatutnya mengenal pasti kerja untuk README yang telah diubah.

## 5. Kemas kini dan periksa perbezaan

```bash
translate -l "ko" -md
git diff -- README.md translations/ko/README.md
git diff -- translations/ko/guide.md
co-op-review -l "ko"
```

Periksa perbezaan sebenar: CLI lalai menterjemah semula fail yang berubah, jadi model juga boleh menyemak semula perkataan lain dalam fail itu. Panduan yang tidak berubah sepatutnya tiada perbezaan. Semakan tidak sepatutnya lagi melaporkan README sebagai lapuk; siasat sebarang dapatan lain dan bukannya mengabaikannya.

Pengekalan suntingan Markdown manusia pada peringkat blok memerlukan penyedia keadaan terjemahan pilihan dalam [API Python](api.md). Ia tidak diaktifkan oleh perintah CLI ini.

## 6. Jalankan sekali lagi tanpa perubahan

Komit sumber dan terjemahan yang dikemas kini:

```bash
git add README.md translations
git commit -m "Update Korean translation after source edit"
translate -l "ko" -md
git diff --exit-code -- translations
```

Dengan terjemahan terkini dan konfigurasi yang tidak berubah, penterjemah melangkau fail. Perintah Git terakhir sepatutnya tidak menghasilkan perbezaan dan keluar dengan jayanya.

## Langkah seterusnya

- [Terjemahkan README sahaja dan buka permintaan tarik](github-actions.md#your-first-readme-translation-pr).
- [Pilih CLI, API Python atau MCP](workflows.md).
- [Laporkan masalah terjemahan tanpa menulis kod](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml).