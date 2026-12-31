# Berkontribusi pada Co-op Translator

## Kontribusi pertama Anda: tanpa perlu coding

Menguasai suatu bahasa dan menemukan masalah terjemahan? Anda dapat membantu tanpa memasang Python, mengonfigurasi API, atau menulis prompt.

Buat [laporan umpan balik terjemahan](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml) dan sampaikan:

1. Bahasa apa yang Anda tinjau?
2. Di mana Anda menemukan masalahnya? Sertakan tautan dokumen dan bagiannya.
3. Apa isi teks asli dan terjemahan saat ini?
4. Apa yang akan Anda ubah, dan mengapa? Jika Anda tidak yakin, jelaskan bagian yang membingungkan.

Anda juga dapat meninjau saran orang lain: jelaskan apakah saran itu mempertahankan makna, berikan konteks, serta sebutkan perbedaan regional atau terminologi. Contoh kecil sudah cukup untuk memulai. Gunakan kutipan publik dan jangan sertakan kredensial atau dokumen pribadi.

Untuk koreksi susunan kata yang khusus untuk suatu kursus, gunakan proses kontribusi kursus tersebut. Untuk perilaku terjemahan yang berulang, struktur yang rusak, atau aturan bahasa yang dapat digunakan kembali, laporkan di sini dan tautkan masalah kursus terkait alih-alih menyalin seluruh diskusi. Jika Anda tidak yakin, sampaikan saja; pengelola dapat membantu menentukan cakupannya.

Lihat [Berkontribusi pada perbaikan bahasa](docs/language-contributions.md) untuk laporan komunitas berbahasa Jepang dan contoh aturan bahasa yang sudah ada. Melaporkan dan meninjau contoh merupakan kontribusi yang berharga, meskipun Anda tidak mengirimkan perubahan kode. Pengelola sebaiknya mengapresiasi pelapor dan peninjau saat menjelaskan perbaikan yang dihasilkan.

## Perjanjian pull request

Proyek ini menyambut kontribusi dan saran. Sebagian besar kontribusi mengharuskan Anda menyetujui
Perjanjian Lisensi Kontributor (CLA) yang menyatakan bahwa Anda berhak untuk, dan benar-benar memberikan kepada kami
hak untuk menggunakan kontribusi Anda. Untuk detailnya, kunjungi https://cla.opensource.microsoft.com.

Saat Anda mengirimkan pull request, bot CLA akan secara otomatis menentukan apakah Anda perlu memberikan
CLA dan menandai PR yang sesuai (misalnya, pemeriksaan status, komentar). Cukup ikuti petunjuk
yang diberikan bot. Anda hanya perlu melakukannya sekali untuk semua repositori yang menggunakan CLA kami.

## Penyiapan lingkungan pengembangan

Untuk menyiapkan lingkungan pengembangan proyek ini, kami menyarankan penggunaan Poetry untuk mengelola dependensi. Kami menggunakan `pyproject.toml` untuk mengelola dependensi proyek, sehingga Anda sebaiknya menggunakan Poetry untuk memasang dependensi.

### Buat lingkungan virtual

#### Menggunakan pip

```bash
python -m venv .venv
```

#### Menggunakan Poetry

Poetry membuat dan mengelola lingkungan virtual proyek saat dependensi dipasang:

```bash
poetry install
```

### Aktifkan lingkungan virtual

#### Untuk pip maupun Poetry

- Windows:

    ```bash
    .venv\Scripts\activate.bat
    ```

- Mac/Linux:

    ```bash
    source .venv/bin/activate
    ```

#### Menggunakan Poetry

```bash
poetry shell
```

### Memasang Paket dan Paket yang diperlukan

#### Menggunakan Poetry (dari pyproject.toml)

```bash
poetry install
```

### Pengujian manual

Sebelum mengirimkan PR, penting untuk menguji fungsionalitas terjemahan dengan dokumentasi nyata:

1. Buat direktori pengujian di direktori root:
    ```bash
    mkdir test_docs
    ```

2. Salin beberapa dokumentasi Markdown dan gambar yang ingin Anda terjemahkan ke direktori pengujian. Contohnya:
    ```bash
    cp /path/to/your/docs/*.md test_docs/
    cp /path/to/your/images/*.png test_docs/
    ```

3. Pasang paket secara lokal:
    ```bash
    pip install -e .
    ```

4. Jalankan Co-op Translator pada dokumen pengujian Anda:
    ```bash
    python -m co_op_translator --language-codes ko --root-dir test_docs
    ```

5. Periksa file terjemahan di `test_docs/translations` dan `test_docs/translated_images` untuk memastikan:
   - Kualitas terjemahannya
   - Komentar metadata sudah benar
   - Struktur Markdown asli tetap terjaga
   - Tautan dan gambar berfungsi dengan baik

Pengujian manual ini membantu memastikan perubahan Anda berfungsi dengan baik dalam skenario nyata.

### Variabel lingkungan

1. Buat file `.env` di direktori root dengan menyalin file yang disediakan `.env.template` .
1. Isi variabel lingkungan sesuai petunjuk.

> [!TIP]
>
> ### Opsi lingkungan pengembangan tambahan
>
> Selain menjalankan proyek secara lokal, Anda juga dapat menggunakan GitHub Codespaces atau VS Code Dev Containers sebagai alternatif penyiapan lingkungan pengembangan.
>
> #### GitHub Codespaces
>
> Anda dapat menjalankan contoh ini secara virtual menggunakan GitHub Codespaces tanpa memerlukan pengaturan atau konfigurasi tambahan.
>
> Tombol tersebut akan membuka instans VS Code berbasis web di browser Anda:
>
> 1. Buka templat (proses ini mungkin memerlukan beberapa menit):
>
>     [![Buka di GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/azure/co-op-translator)
>
> #### Menjalankan secara lokal menggunakan VS Code Dev Containers
>
> ⚠️ Opsi ini hanya berfungsi jika Docker Desktop Anda dialokasikan setidaknya 16 GB RAM. Jika RAM Anda kurang dari 16 GB, Anda dapat mencoba opsi [GitHub Codespaces](#github-codespaces) atau [menyiapkannya secara lokal](#development-environment-setup).
>
> Opsi terkait lainnya adalah VS Code Dev Containers, yang akan membuka proyek di VS Code lokal Anda menggunakan [ekstensi Dev Containers](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers):
>
> 1. Jalankan Docker Desktop (pasang jika belum terpasang)
> 2. Buka proyek:
>
>    [![Buka di Dev Containers](https://img.shields.io/static/v1?style=for-the-badge&label=Dev%20Containers&message=Open&color=blue&logo=visualstudiocode)](https://vscode.dev/redirect?url=vscode://ms-vscode-remote.remote-containers/cloneInVolume?url=https://github.com/azure/co-op-translator)


### Gaya Kode

Kami menggunakan [Black](https://github.com/psf/black) sebagai pemformat kode Python untuk menjaga konsistensi gaya kode di seluruh proyek. Black adalah pemformat kode yang ketat dan secara otomatis memformat ulang kode Python agar sesuai dengan gaya kode Black.

Untuk modul ekspor ulang paket seperti `__init__.py`, utamakan impor eksplisit dan daftar `__all__` yang eksplisit daripada impor wildcard.

#### Konfigurasi

Konfigurasi Black ditentukan dalam `pyproject.toml`:

```toml
[tool.black]
line-length = 88
target-version = ['py311']
include = '\.pyi?$'
```

#### Memasang Black

Anda dapat memasang Black menggunakan Poetry (disarankan) atau pip:

##### Menggunakan Poetry

Black dipasang secara otomatis saat Anda menyiapkan lingkungan pengembangan:
```bash
poetry install
```

##### Menggunakan pip

Jika menggunakan pip, Anda dapat memasang Black secara langsung:
```bash
pip install black
```

#### Menggunakan Black

##### Dengan Poetry

1. Format semua file Python dalam proyek:
    ```bash
    poetry run black .
    ```

2. Format file atau direktori tertentu:
    ```bash
    poetry run black path/to/file_or_directory
    ```

##### Dengan pip

1. Format semua file Python dalam proyek:
    ```bash
    black .
    ```

2. Format file atau direktori tertentu:
    ```bash
    black path/to/file_or_directory
    ```

> [!TIP]
> Kami menyarankan untuk mengatur editor agar otomatis memformat kode dengan Black saat disimpan. Sebagian besar editor modern mendukung hal ini melalui ekstensi atau plugin.

## Menjalankan Co-op Translator

Untuk menjalankan Co-op Translator menggunakan Poetry di lingkungan Anda, ikuti langkah-langkah berikut:

1. Buka direktori tempat Anda ingin melakukan pengujian terjemahan atau buat folder sementara untuk keperluan pengujian.

2. Jalankan perintah berikut. Ganti `-l ko` dengan kode bahasa tujuan terjemahan Anda. Tanda `-d` menunjukkan mode debug.

    ```bash
    poetry run co-op-translator translate -l ko -d
    ```

> [!NOTE]
> Pastikan lingkungan Poetry Anda telah diaktifkan (poetry shell) sebelum menjalankan perintah.

## Berkontribusi menambahkan bahasa baru

Kami menyambut kontribusi untuk menambahkan dukungan bahasa baru. Sebelum membuka PR, selesaikan langkah-langkah berikut agar proses peninjauan berjalan lancar.

1. Tambahkan bahasa ke pemetaan font
   - Edit `src/co_op_translator/fonts/font_language_mappings.yml`
   - Tambahkan entri dengan:
     - `code`: kode bahasa yang menyerupai ISO (misalnya, `vi`)
     - `name`: nama tampilan yang mudah dipahami
     - `font`: font yang disertakan dalam `src/co_op_translator/fonts/` dan mendukung aksara tersebut
     - `rtl`: `true` jika ditulis dari kanan ke kiri, jika tidak `false`

2. Sertakan file font yang diperlukan (jika diperlukan)
   - Jika font baru diperlukan, pastikan lisensinya sesuai untuk distribusi sumber terbuka
   - Tambahkan file font ke `src/co_op_translator/fonts/`

3. Verifikasi lokal
   - Jalankan terjemahan untuk sampel kecil (Markdown, gambar, dan notebook jika sesuai)
   - Pastikan hasilnya ditampilkan dengan benar, termasuk font dan tata letak RTL jika berlaku

4. Perbarui dokumentasi
   - Pastikan bahasa tersebut tercantum di `docs/supported-languages.md`
   - Tidak diperlukan perubahan pada `docs/readme-languages-template.md` karena berkas itu dibuat dari daftar bahasa yang didukung

5. Buka PR
   - Jelaskan bahasa yang ditambahkan dan pertimbangan/lisensi font
   - Lampirkan tangkapan layar hasil yang ditampilkan jika memungkinkan

Contoh entri YAML:

```yaml
new_lang(code):
  name: "New Language"
  font: "NotoSans-Medium.ttf"
  rtl: false
```

### Uji bahasa baru

Anda dapat menguji bahasa baru dengan menjalankan perintah berikut:

```bash
# Create and activate a virtual environment
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
# Install the development package
pip install -e .
# Run the translation
translate -l "new_lang"
```

## Pengelola

### Pesan commit dan strategi penggabungan

Untuk memastikan konsistensi dan kejelasan riwayat commit proyek, kami mengikuti format pesan commit tertentu **untuk pesan commit akhir** saat menggunakan strategi **Squash and Merge** .

Saat sebuah pull request (PR) digabungkan, masing-masing commit akan digabungkan menjadi satu commit. Pesan commit akhir harus mengikuti format di bawah ini agar riwayat tetap rapi dan konsisten.

#### Format pesan commit (untuk squash dan merge)

Kami menggunakan format berikut untuk pesan commit:

```bash
<type>: <description> (#<PR number>)
```

- **jenis**: Menentukan kategori commit. Kami menggunakan jenis berikut:
  - `Docs`: Untuk pembaruan dokumentasi.
  - `Build`: Untuk perubahan terkait sistem build atau dependensi, termasuk pembaruan file konfigurasi, alur kerja CI, atau Dockerfile.
  - `Core`: Untuk perubahan pada fungsionalitas inti atau fitur proyek, khususnya yang melibatkan file di direktori `src/co_op_translator/core` .

- **deskripsi**: Ringkasan singkat perubahan.
- **nomor PR**: Nomor pull request yang terkait dengan commit.

**Contoh**:

- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

> [!NOTE]
> Saat ini, prefiks **`Docs`**, **`Core`**, dan **`Build`** ditambahkan secara otomatis ke judul PR berdasarkan label yang diterapkan pada kode sumber yang diubah. Selama label yang benar diterapkan, biasanya Anda tidak perlu memperbarui judul PR secara manual. Anda hanya perlu memeriksa bahwa semuanya sudah benar dan prefiks telah dibuat dengan sesuai.

#### Strategi penggabungan

Kami menggunakan **Squash and Merge** sebagai strategi default untuk pull request. Strategi ini memastikan pesan commit mengikuti format kami, meskipun masing-masing commit tidak mengikutinya.

**Alasan**:

- Riwayat proyek yang rapi dan linear.
- Konsistensi pesan commit.
- Mengurangi kebisingan dari commit kecil (misalnya, "memperbaiki salah ketik").

Saat menggabungkan, pastikan pesan commit akhir mengikuti format pesan commit yang dijelaskan di atas.

**Contoh Squash and Merge**
Jika sebuah PR berisi commit berikut:

- `fix typo`
- `update README`
- `adjust formatting`

Commit tersebut sebaiknya digabungkan menjadi:
`Docs: Improve documentation clarity and formatting (#65)`

### Proses rilis

Bagian ini menjelaskan cara paling sederhana bagi pengelola untuk menerbitkan rilis baru Co-op Translator.

#### 1. Naikkan versi di `pyproject.toml`

1. Tentukan nomor versi berikutnya (kami mengikuti pembuatan versi semantik: `MAJOR.MINOR.PATCH`).
2. Edit `pyproject.toml` dan perbarui field `version` di bagian `[tool.poetry]`.
3. Buka pull request khusus yang hanya mengubah versi (serta file lock apa pun yang diperbarui secara otomatis/beserta file metadata, jika ada).
4. Setelah ditinjau, gunakan **Squash and Merge** dan pastikan pesan commit akhir mengikuti format yang dijelaskan di atas.

#### 2. Buat Rilis GitHub

Sebelum publikasi tepercaya pertama dari repositori ini, konfigurasi PyPI Trusted Publishing untuk proyek agar alur kerja GitHub Actions dapat menukar identitas OIDC GitHub dengan izin unggah ke PyPI. Ini menggantikan token API yang dibatasi ke repositori dalam alur kerja publikasi.

1. Buka halaman repositori GitHub dan pilih **Releases** → **Buat rilis baru**.
2. Buat tag baru (misalnya, `v0.13.0`) dari cabang `main` .
3. Atur judul rilis agar sama dengan versinya (misalnya, `v0.13.0`).
4. Klik **Generate release notes** untuk mengisi catatan perubahan secara otomatis.
5. Edit teks jika perlu (misalnya, untuk menyoroti bahasa baru yang didukung atau perubahan penting).
6. Terbitkan rilis.
7. Pastikan alur kerja publikasi PyPI berhasil dan paket baru muncul di halaman proyek.