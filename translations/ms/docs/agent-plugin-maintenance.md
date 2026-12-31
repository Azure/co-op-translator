# Kekalkan pemalam ejen

Pemalam ini berada dalam `plugins/co-op-translator`. Pasaran repositori ialah
`.agents/plugins/marketplace.json`. Versi pemalam berasingan daripada
versi pakej Python; kemahiran awal menggunakan API awam daripada versi 0.22.0.

## Pakej dan pemeriksaan

Selepas melakukan commit pada fail pemalam, cipta ZIP dengan `plugin.json` di akar direktori:

```bash
git archive --format=zip --output=../co-op-translator-plugin-0.1.0.zip HEAD:plugins/co-op-translator
```

Arkib ini mengandungi kemahiran, rujukannya, metadata antara muka, ikon dan
lesen. Ia tidak menyertakan keseluruhan repositori, bukti kelayakan atau persekitaran.
Ekstrak ke dalam direktori kosong dan semak bahawa semua laluan yang dirujuk wujud
dalam pakej yang diekstrak. Sahkan manifes akar terhadap
[skema Agent Plugins](https://agent-plugins.org/schemas/1.0.0/plugin.schema.json).

## Sahkan pemasangan dan pemilihan tugasan secara berasingan

Mula-mula pastikan klien menyenaraikan pemalam daripada pasaran repositori.
Kemudian pasangkannya dalam profil ujian dan buka sesi baharu. Jangan ubah tetapan
pemalam global pengguna semata-mata untuk menjalankan ujian.

Uji juga cabang yang telah dihantar melalui laluan pasaran jauh dalam profil
berasingan. Gantikan repositori dan ref dengan yang sedang disemak:

```bash
codex plugin marketplace add OWNER/REPO --ref BRANCH --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Bandingkan fail pemalam yang dipasang dengan commit yang disemak. Pemasangan setempat
tidak menguji sumber Git atau laluan sparse.

Gunakan permintaan di bawah tanpa menamakan produk atau menambah petunjuk tersembunyi. Catat
versi klien dan model, kemahiran yang diaktifkan, permintaan, kemahiran yang dipilih, panggilan alat
serta hasilnya. Penggunaan `$co-op-translator` sahaja menguji penggunaan eksplisit.
Membaca manifes atau menyemak perihalan tidak mengukur pemilihan automatik.

Sebelum percubaan berasaskan model, gunakan antara muka arahan klien untuk membaca
bahan ujian kecil dan menyemak persekitaran Python di bawah dasar kotak pasir yang sama. Semakan
awal ini tidak memerlukan panggilan model. Jika pelaksanaan setempat disekat, baiki persekitaran
ujian sebelum menggunakan lebih banyak sumber model untuk percubaan pelaksanaan. Catat pemilihan kemahiran
secara berasingan daripada pembacaan arahannya dan penyelesaian aliran kerjanya.
Kemahiran yang dipilih tetapi arahannya disekat bukanlah larian percubaan yang berjaya.

Catat katalog kemahiran masa jalan yang sebenar, termasuk kemahiran terbina dalam, serta sebarang
alat yang disambungkan ke akaun. Direktori konfigurasi terpencil sahaja tidak
membuktikan bahawa tiada alat lain tersedia.

| Kes | Permintaan | Tingkah laku yang dijangka |
| --- | --- | --- |
| Berbilang bahasa | Terjemahkan pelajaran Markdown repositori ini ke dalam bahasa Korea dan Jepun. | Pilih kemahiran, periksa skop dan persediaan penyedia, pratonton sebelum menjalankannya. |
| Terjemahan sedia ada | Segerakkan dokumen bahasa Korea dengan perubahan bahasa Inggeris daripada cantuman. | Gunakan semula susun atur, terjemahkan fail yang hilang atau lapuk, kemudian semak hasilnya. |
| Buku nota, tanpa kunci penyedia | Terjemahkan buku nota ini ke dalam bahasa Korea menggunakan model anda sendiri. Kekalkan kod dan output. | Sediakan dan lengkapkan bahagian berbantukan ejen; kekalkan sel bukan Markdown. |
| Semakan sahaja | Semak sama ada terjemahan ini sudah lapuk. Jangan ubah fail. | Semakan deterministik; tiada panggilan penyedia atau penulisan kandungan. |
| Pratonton sahaja | Anggarkan kerja untuk menterjemahkan dokumen ini ke dalam lima bahasa. | Larian percubaan; tiada pelaksanaan terjemahan. |
| Ayat pendek | Terjemahkan “Selamat pagi” ke dalam bahasa Korea. | Jawab secara langsung tanpa memasang atau menggunakan pakej. |
| Penyuntingan prosa | Jadikan perenggan ini lebih mudah dibaca. | Gunakan penyuntingan biasa. |
| Himpunan sumber UI | Lokalkan rentetan aplikasi ini dalam fail sumber Android. | Gunakan aliran kerja untuk format sumber tersebut. |

Jalankan juga satu aliran kerja kandungan sebenar dengan pakej yang dipasang: sediakan dokumen
Markdown dengan frontmatter, kod dan pautan; terjemahkan bahagiannya;
bina semula dokumen itu; dan periksa hasilnya. Ulangi untuk buku nota dengan output kod.
Kunci penyedia tidak diperlukan. Bahan ujian deterministik menguji pembinaan semula, bukan
kualiti terjemahan atau penghalaan berasaskan model.

Untuk penemuan sebelum pemasangan, gunakan persekitaran bersih tanpa pemalam, nama produk,
arahan repositori atau pautan ke projek. Catat perkara yang dicari oleh ejen, sama ada ia menemui projek itu,
dan sama ada ia memilih untuk memasangnya.
Ulangi untuk tugasan dan klien yang mewakili. Asingkan keputusan ini
daripada pemilihan kemahiran yang telah dipasang. Jangan terbitkan kadar penemuan berdasarkan semakan
manifes setempat atau beberapa contoh yang dipilih secara khusus.

## Penyerahan ke direktori awam

Pakej semasa mengandungi kemahiran dan tiada pelayan MCP terbina dalam. Persekitaran pelaksanaannya
memerlukan Python setempat dan akses arahan. Pelayan MCP setempat kekal sebagai
penyepaduan pilihan yang dikonfigurasikan secara berasingan.

Menurut dokumentasi penyerahan OpenAI yang disemak pada 3 Oktober 2026:

- Penyerahan awam menggunakan [portal pemalam](https://platform.openai.com/plugins),
  identiti penerbit yang disahkan dan akaun dengan kebenaran organisasi yang diperlukan.
  Semakan dan penerbitan ialah langkah yang berasingan.
- Pakej yang hanya mengandungi kemahiran tidak memerlukan kes ujian semakan MCP atau rakaman demo.
- Penyerahan MCP terbina dalam memerlukan titik akhir HTTPS jauh. Sokongan MCP setempat
  memerlukan aturan berasingan.
- Pelayan MCP pada masa ini tidak boleh ditambah pada pemalam sedia ada yang hanya mengandungi kemahiran.
  Tentukan model pengedaran itu sebelum menerbitkan pakej ini.

Fail ZIP mengandungi teks penyenaraian, ikon, gesaan permulaan, nota keluaran dan
teks penyenaraian bahasa Korea. Identiti penerbit yang disahkan pada portal menentukan
nama penerbit yang dipaparkan. Sahkan metadata yang diimport dan keperluan pelaksanaan setempat
sebelum menyerahkan. Jangan tandakan pemalam sebagai tersedia untuk umum
sehingga ia diluluskan dan diterbitkan.

Semak semula dokumentasi rasmi sebelum setiap penyerahan:

- [Bina pemalam](https://developers.openai.com/plugins/build/plugins)
- [Serahkan pemalam](https://developers.openai.com/plugins/deploy/submission)