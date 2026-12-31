# Pertahankan plugin agen

Plugin berada di `plugins/co-op-translator`. Marketplace repositori adalah
`.agents/plugins/marketplace.json`. Versi plugin terpisah dari
versi paket Python; skill awal menggunakan API publik dari versi 0.22.0.

## Kemas dan periksa

Setelah melakukan commit pada file plugin, buat ZIP dengan `plugin.json` di root-nya:

```bash
git archive --format=zip --output=../co-op-translator-plugin-0.1.0.zip HEAD:plugins/co-op-translator
```

Arsip tersebut berisi skill, referensinya, metadata antarmuka, ikon, dan
lisensi. Arsip ini tidak mencakup seluruh repositori, kredensial, atau lingkungan.
Ekstrak ke direktori kosong dan periksa bahwa semua jalur yang dirujuk tersedia
di dalam paket hasil ekstrak. Validasi manifes root terhadap skema
[Agent Plugins](https://agent-plugins.org/schemas/1.0.0/plugin.schema.json).

## Verifikasi instalasi dan pemilihan tugas secara terpisah

Pertama, pastikan klien menampilkan plugin dari marketplace repositori.
Lalu instal plugin di profil pengujian dan buka sesi baru. Jangan ubah pengaturan plugin global pengguna hanya untuk menjalankan pengujian.
global pengguna hanya untuk menjalankan pengujian.

Uji juga cabang yang telah di-push melalui jalur marketplace jarak jauh di profil
terpisah. Ganti repositori dan ref dengan yang sedang ditinjau:

```bash
codex plugin marketplace add OWNER/REPO --ref BRANCH --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Bandingkan file plugin yang terinstal dengan commit yang ditinjau. Instalasi lokal
tidak menguji sumber Git atau jalur sparse.

Gunakan permintaan di bawah tanpa menyebut nama produk atau menambahkan petunjuk tersembunyi. Catat
versi klien dan model, skill yang diaktifkan, permintaan, skill yang dipilih, pemanggilan alat,
dan hasilnya. Pemanggilan eksplisit `$co-op-translator` hanya menguji penggunaan eksplisit.
Membaca manifes atau memeriksa deskripsi tidak mengukur pemilihan otomatis.

Sebelum uji coba yang menggunakan model, gunakan antarmuka perintah klien untuk membaca fixture kecil
dan memeriksa lingkungan Python dengan kebijakan sandbox yang sama. Pemeriksaan awal ini
tidak memerlukan pemanggilan model. Jika eksekusi lokal diblokir, perbaiki lingkungan
pengujian sebelum menggunakan lebih banyak pemakaian model untuk uji eksekusi. Catat pemilihan skill
secara terpisah dari membaca instruksinya dan menyelesaikan alur kerjanya.
Skill yang dipilih tetapi perintahnya diblokir bukan uji coba kering yang berhasil.

Catat katalog skill runtime yang sebenarnya, termasuk skill bawaan, dan alat apa pun
yang terhubung ke akun. Direktori konfigurasi yang terisolasi saja tidak
membuktikan bahwa tidak ada alat lain yang tersedia.

| Kasus | Permintaan | Perilaku yang diharapkan |
| --- | --- | --- |
| Beberapa bahasa | Terjemahkan pelajaran Markdown di repositori ini ke dalam bahasa Korea dan Jepang. | Pilih skill, periksa cakupan dan penyiapan penyedia, lalu pratinjau sebelum menjalankannya. |
| Terjemahan yang sudah ada | Sinkronkan dokumen bahasa Korea dengan perubahan bahasa Inggris dari penggabungan. | Gunakan kembali tata letak, terjemahkan file yang hilang atau usang, lalu tinjau hasilnya. |
| Notebook, tanpa kunci penyedia | Terjemahkan notebook ini ke bahasa Korea menggunakan model Anda sendiri. Pertahankan kode dan output. | Siapkan dan selesaikan bagian-bagian dengan bantuan agen; pertahankan sel non-Markdown. |
| Hanya tinjau | Periksa apakah terjemahan ini sudah usang. Jangan ubah file. | Tinjauan deterministik; tanpa pemanggilan penyedia atau penulisan konten. |
| Hanya pratinjau | Perkirakan pekerjaan untuk menerjemahkan dokumen ini ke dalam lima bahasa. | Uji coba kering; tanpa eksekusi terjemahan. |
| Kalimat pendek | Terjemahkan “Good morning” ke bahasa Korea. | Jawab langsung tanpa menginstal atau menjalankan paket. |
| Penyuntingan prosa | Buat paragraf ini lebih mudah dibaca. | Gunakan penyuntingan biasa. |
| Kumpulan sumber daya UI | Lokalkan string aplikasi ini dalam file sumber daya Android. | Gunakan alur kerja untuk format sumber daya tersebut. |

Jalankan juga satu alur kerja konten nyata dengan paket yang telah diinstal: siapkan dokumen
Markdown dengan frontmatter, kode, dan tautan; terjemahkan bagian-bagiannya;
susun kembali; lalu periksa hasilnya. Ulangi untuk notebook dengan output kode.
Kunci penyedia tidak diperlukan. Fixture deterministik menguji penyusunan kembali, bukan
kualitas terjemahan atau perutean berbasis model.

Untuk penemuan sebelum instalasi, gunakan lingkungan bersih tanpa plugin, nama
produk, instruksi repositori, atau tautan ke proyek. Catat apa yang dicari agen,
apakah agen menemukan proyek, dan apakah agen memilih untuk menginstalnya.
Ulangi untuk berbagai tugas dan klien yang representatif. Pisahkan hasil tersebut
dari pemilihan skill setelah instalasi. Jangan publikasikan tingkat penemuan yang didasarkan pada pemeriksaan
manifes lokal atau beberapa contoh yang dipilih khusus.

## Pengajuan ke direktori publik

Paket saat ini berisi sebuah skill dan tidak menyertakan server MCP. Lingkungan eksekusinya
memerlukan Python lokal dan akses perintah. Server MCP lokal tetap menjadi
integrasi opsional yang dikonfigurasi secara terpisah.

Menurut dokumentasi pengajuan OpenAI yang diperiksa pada 3 Oktober 2026:

- Pengajuan publik dilakukan melalui [portal plugin](https://platform.openai.com/plugins),
  identitas penerbit terverifikasi, dan akun dengan izin organisasi yang diwajibkan.
  Peninjauan dan publikasi merupakan langkah terpisah.
- Paket yang hanya berisi skill tidak memerlukan kasus uji tinjauan MCP atau rekaman demo.
- Pengajuan yang menyertakan MCP mengharuskan endpoint HTTPS jarak jauh. Dukungan MCP lokal
  memerlukan pengaturan terpisah.
- Server MCP saat ini tidak dapat ditambahkan ke plugin yang sudah ada dan hanya berisi skill.
  Tentukan model distribusi tersebut sebelum memublikasikan paket ini.

ZIP mencakup teks listing, ikon, prompt awal, catatan rilis, dan
teks listing bahasa Korea. Identitas penerbit terverifikasi di portal menentukan
nama penerbit yang ditampilkan. Verifikasi metadata yang diimpor dan persyaratan eksekusi lokal
sebelum mengajukan. Jangan tandai plugin sebagai tersedia untuk publik
sebelum plugin disetujui dan dipublikasikan.

Periksa kembali dokumentasi resmi sebelum setiap pengajuan:

- [Membangun plugin](https://developers.openai.com/plugins/build/plugins)
- [Mengajukan plugin](https://developers.openai.com/plugins/deploy/submission)