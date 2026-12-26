# Terjemahkan, edit, dan tinjau proyek kecil

Mulai dengan dua berkas Markdown pendek dan satu bahasa target. Anda akan melihat tempat terjemahan ditulis, apa yang terjadi saat sumber berubah, dan cara memeriksa hasilnya.

## Hasil yang tercatat

Contoh ini dijalankan pada 19 September 2026 dengan Co-op Translator 0.21.0 dan Azure OpenAI (`gpt-5-mini`). Perintah CLI yang tidak dimodifikasi dijalankan melalui `CliRunner` dengan menggunakan wheel yang dibangun dan dependensi Python yang sudah tersedia.

| Langkah | Hasil |
| --- | --- |
| Pratinjau | Keluar 0; tidak ada terjemahan oleh model yang diminta |
| Terjemahan awal | Keluar 0; 27,36 detik |
| Tinjauan awal | Keluar 0 |
| Edit README dan tinjau | Keluar 1; terjemahan kedaluwarsa terdeteksi |
| Perbarui terjemahan | Keluar 0; 22,17 detik |
| Tinjauan setelah pembaruan | Keluar 0; tanpa kesalahan atau peringatan |
| Panduan yang tidak berubah | Byte identik sebelum dan sesudah pembaruan README |
| Jalankan lagi | Keluar 0; hash semua berkas terjemahan identik |

Ini adalah pengukuran dari masing-masing proses, bukan jaminan kinerja. Waktu penyiapan tidak disertakan; biaya penyedia tidak diukur. Proses tanpa perubahan tetap dapat melakukan pemeriksaan kesehatan penyedia.

Periksa [terjemahan awal](../../../docs/assets/demo/before.txt), [terjemahan yang diperbarui](../../../docs/assets/demo/after.txt), [diff terjemahan lengkap](../../../docs/assets/demo/update.diff), [tinjauan terjemahan kedaluwarsa](../../../docs/assets/demo/review-stale.txt), [tinjauan akhir](../../../docs/assets/demo/review-after.txt), serta [detail proses](../../../docs/assets/demo/results.json). Terjemahan seluruh berkas dapat mengubah teks lain, seperti yang ditunjukkan oleh diff yang direkam. Kedua artefak teks tetap menyertakan penafian yang dihasilkan.

Tinjauan manusia tetap penting: pembaruan yang direkam menggunakan `[사용 가이드](guide.md)을`; partikel bahasa Korea seharusnya `[사용 가이드](guide.md)를`. Artefak teks mempertahankan keluaran ini secara utuh, alih-alih menyajikan terjemahan yang telah diedit sebagai keluaran model. Tinjauan struktural tetap lolos meskipun ada masalah pilihan kata ini.

## 1. Siapkan folder kecil

Gunakan Python 3.11–3.14 dan [penyiapan lingkungan virtual](configuration.md#local-runtime-setup). Versi yang dipatok di bawah ini mereproduksi contoh 0.21.0 yang tercatat; ini bukan versi yang direkomendasikan untuk proyek baru. Untuk penyiapan baru, ikuti panduan konfigurasi. [Alur kerja agen](agents.md) memerlukan versi 0.22.0 atau yang lebih baru.

Untuk mereproduksi contoh ini, instal versi yang tercatat:

```bash
python -m pip install co-op-translator==0.21.0
mkdir translation-demo
cd translation-demo
git init
```

Unduh [README.txt](../../../docs/assets/demo/README.txt) dan [guide.txt](../../../docs/assets/demo/guide.txt) ke folder ini, simpan dengan nama `README.md` dan `guide.md`. Dokumen fiksi ini berukuran kecil; tidak diperlukan instalasi aplikasi.

README menyertakan blok kode dan tautan ke `guide.md`. Kalimat terakhirnya adalah:

```text
Notes are saved locally.
```

Simpan hanya dua dokumen sumber ini di folder ini. Semua perintah berikutnya dijalankan di dalam `translation-demo` dan berfungsi di Bash dan PowerShell.

## 2. Pratinjau tanpa kredensial

```bash
translate -l "ko" -md --dry-run
```

Pratinjau memperkirakan pekerjaan penerjemahan tanpa memanggil model atau menulis terjemahan. Perkiraan token bukan penawaran biaya. Proses pertama seharusnya mengidentifikasi kedua berkas Markdown sebagai pekerjaan baru.

## 3. Pilih penyedia dan terjemahkan

Konfigurasikan satu penyedia dengan mengikuti [panduan konfigurasi](configuration.md): Azure OpenAI, OpenAI, atau Anthropic. Penerjemahan teks dengan OpenAI dan Anthropic tidak memerlukan akun Azure. Layanan gambar tidak diperlukan untuk contoh ini.

Jika Anda menggunakan berkas `.env` lokal, tambahkan `.env` ke folder ini `.gitignore`. Panggilan terjemahan menggunakan akun penyedia Anda dan dapat dikenai biaya.

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Buka `translations/ko/README.md` dan `translations/ko/guide.md`. Periksa pilihan kata bahasa Korea, blok kode, dan tautan dari README yang diterjemahkan ke panduan yang diterjemahkan. Teks keluaran dapat berbeda-beda tergantung model.

`co-op-review` memeriksa keterkinian, struktur, dan tautan lokal. Hasil yang lolos tidak menjamin ketepatan bahasa. Selesaikan semua kesalahan yang dilaporkan sebelum melanjutkan.

Catat kondisi awal yang berhasil dengan Git (konfigurasikan identitas Git Anda terlebih dahulu jika perlu):

```bash
git add README.md guide.md translations
git commit -m "Record initial Korean translation"
```

## 4. Ubah sumber

Di `README.md`, ganti `Notes are saved locally.` dengan:

```text
Notes are saved locally as Markdown files.
```

Biarkan `guide.md` tidak berubah. Lalu jalankan:

```bash
co-op-review -l "ko"
translate -l "ko" -md --dry-run
```

Tinjauan seharusnya melaporkan bahwa terjemahan README sudah kedaluwarsa dan berakhir dengan status gagal. Ini adalah kondisi sementara yang diharapkan. Pratinjau seharusnya mengidentifikasi pekerjaan untuk README yang berubah.

## 5. Perbarui dan periksa diff

```bash
translate -l "ko" -md
git diff -- README.md translations/ko/README.md
git diff -- translations/ko/guide.md
co-op-review -l "ko"
```

Periksa diff sebenarnya: CLI bawaan menerjemahkan ulang berkas yang berubah, sehingga model juga dapat merevisi teks lain dalam berkas tersebut. Panduan yang tidak berubah seharusnya tidak memiliki diff. Tinjauan tidak lagi seharusnya melaporkan README sebagai kedaluwarsa; selidiki temuan lain jika ada, alih-alih mengabaikannya.

Mempertahankan edit Markdown oleh manusia pada tingkat blok memerlukan penyedia status terjemahan opsional di [API Python](api.md). Fitur ini tidak diaktifkan oleh perintah CLI tersebut.

## 6. Jalankan lagi tanpa perubahan

Commit sumber dan terjemahan yang telah diperbarui:

```bash
git add README.md translations
git commit -m "Update Korean translation after source edit"
translate -l "ko" -md
git diff --exit-code -- translations
```

Dengan terjemahan terkini dan konfigurasi yang tidak berubah, penerjemah melewati berkas-berkas tersebut. Perintah Git terakhir seharusnya tidak menghasilkan diff dan berakhir dengan sukses.

## Langkah selanjutnya

- [Terjemahkan hanya README dan buka pull request](github-actions.md#your-first-readme-translation-pr).
- [Pilih CLI, API Python, atau MCP](workflows.md).
- [Laporkan masalah terjemahan tanpa menulis kode](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml).