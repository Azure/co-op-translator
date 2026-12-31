# Menyumbang kepada Co-op Translator

## Sumbangan pertama anda: tiada pengekodan diperlukan

Tahu sesuatu bahasa dan menemui masalah terjemahan? Anda boleh membantu tanpa memasang Python, mengkonfigurasi API atau menulis prompt.

Buka [laporan maklum balas terjemahan](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml) dan kongsikan:

1. Bahasa apakah yang anda semak?
2. Di manakah anda menemui masalah itu? Sertakan pautan dokumen dan bahagiannya.
3. Apakah teks asal dan terjemahan semasa?
4. Apakah yang akan anda ubah dan mengapa? Jika tidak pasti, terangkan perkara yang mengelirukan.

Anda juga boleh menyemak cadangan orang lain: terangkan sama ada cadangan itu mengekalkan makna, berikan konteks dan nyatakan perbezaan serantau atau istilah. Contoh ringkas sudah memadai untuk bermula. Gunakan petikan awam dan jangan sertakan kelayakan log masuk atau dokumen peribadi.

Untuk pembetulan perkataan yang khusus kepada sesuatu kursus, gunakan proses sumbangan kursus tersebut. Untuk tingkah laku terjemahan yang berulang, struktur yang rosak atau peraturan bahasa yang boleh digunakan semula, laporkannya di sini dan pautkan sebarang isu kursus yang berkaitan dan bukannya menyalin keseluruhan perbincangan. Jika tidak pasti, nyatakannya; penyelenggara boleh membantu menentukan skopnya.

Lihat [Menyumbang penambahbaikan bahasa](docs/language-contributions.md) untuk laporan komuniti Jepun dan contoh peraturan bahasa sedia ada. Melaporkan dan menyemak contoh ialah sumbangan yang bernilai walaupun anda tidak menghantar perubahan kod. Penyelenggara patut mengiktiraf pelapor dan penyemak apabila menerangkan pembaikan yang dihasilkan.

## Perjanjian permintaan tarik

Projek ini mengalu-alukan sumbangan dan cadangan. Kebanyakan sumbangan memerlukan anda bersetuju dengan
Perjanjian Lesen Penyumbang (CLA) yang menyatakan bahawa anda berhak untuk, dan benar-benar memberikan kepada kami
hak untuk menggunakan sumbangan anda. Untuk butiran, lawati https://cla.opensource.microsoft.com.

Apabila anda menghantar permintaan tarik, bot CLA akan menentukan secara automatik sama ada anda perlu memberikan
CLA dan menandakan PR dengan sewajarnya (cth., semakan status, komen). Ikut sahaja arahan
yang diberikan oleh bot. Anda hanya perlu melakukannya sekali untuk semua repositori yang menggunakan CLA kami.

## Persediaan persekitaran pembangunan

Untuk menyediakan persekitaran pembangunan bagi projek ini, kami mengesyorkan penggunaan Poetry untuk mengurus kebergantungan. Kami menggunakan `pyproject.toml` untuk mengurus kebergantungan projek, oleh itu, untuk memasang kebergantungan, anda patut menggunakan Poetry.

### Cipta persekitaran maya

#### Menggunakan pip

```bash
python -m venv .venv
```

#### Menggunakan Poetry

Poetry mencipta dan mengurus persekitaran maya projek apabila kebergantungan dipasang:

```bash
poetry install
```

### Aktifkan persekitaran maya

#### Untuk pip dan Poetry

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

### Memasang Pakej dan Pakej yang Diperlukan

#### Menggunakan Poetry (daripada pyproject.toml)

```bash
poetry install
```

### Ujian manual

Sebelum menghantar PR, penting untuk menguji fungsi terjemahan dengan dokumentasi sebenar:

1. Cipta direktori ujian dalam direktori akar:
    ```bash
    mkdir test_docs
    ```

2. Salin dokumentasi markdown dan imej yang ingin diterjemahkan ke dalam direktori ujian. Contohnya:
    ```bash
    cp /path/to/your/docs/*.md test_docs/
    cp /path/to/your/images/*.png test_docs/
    ```

3. Pasang pakej secara setempat:
    ```bash
    pip install -e .
    ```

4. Jalankan Co-op Translator pada dokumen ujian anda:
    ```bash
    python -m co_op_translator --language-codes ko --root-dir test_docs
    ```

5. Semak fail yang diterjemahkan dalam `test_docs/translations` dan `test_docs/translated_images` untuk mengesahkan:
   - Kualiti terjemahan
   - Komen metadata adalah betul
   - Struktur markdown asal dikekalkan
   - Pautan dan imej berfungsi dengan betul

Ujian manual ini membantu memastikan perubahan anda berfungsi dengan baik dalam situasi sebenar.

### Pemboleh ubah persekitaran

1. Cipta fail `.env` dalam direktori akar dengan menyalin fail `.env.template` yang disediakan.
1. Isikan pemboleh ubah persekitaran mengikut panduan.

> [!TIP]
>
> ### Pilihan persekitaran pembangunan tambahan
>
> Selain menjalankan projek secara setempat, anda juga boleh menggunakan GitHub Codespaces atau VS Code Dev Containers sebagai pilihan persediaan persekitaran pembangunan yang lain.
>
> #### GitHub Codespaces
>
> Anda boleh menjalankan sampel ini secara maya menggunakan GitHub Codespaces tanpa memerlukan tetapan atau persediaan tambahan.
>
> Butang ini akan membuka tika VS Code berasaskan web dalam pelayar anda:
>
> 1. Buka templat (ini mungkin mengambil masa beberapa minit):
>
>     [![Buka dalam GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/azure/co-op-translator)
>
> #### Menjalankan secara setempat menggunakan VS Code Dev Containers
>
> ⚠️ Pilihan ini hanya berfungsi jika Docker Desktop anda diperuntukkan sekurang-kurangnya 16 GB RAM. Jika RAM anda kurang daripada 16 GB, anda boleh mencuba pilihan [GitHub Codespaces](#github-codespaces) atau [menyediakannya secara setempat](#development-environment-setup).
>
> Pilihan berkaitan ialah VS Code Dev Containers, yang akan membuka projek dalam VS Code setempat anda menggunakan [sambungan Dev Containers](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers):
>
> 1. Mulakan Docker Desktop (pasangnya jika belum dipasang)
> 2. Buka projek:
>
>    [![Buka dalam Dev Containers](https://img.shields.io/static/v1?style=for-the-badge&label=Dev%20Containers&message=Open&color=blue&logo=visualstudiocode)](https://vscode.dev/redirect?url=vscode://ms-vscode-remote.remote-containers/cloneInVolume?url=https://github.com/azure/co-op-translator)


### Gaya Kod

Kami menggunakan [Black](https://github.com/psf/black) sebagai pemformat kod Python untuk mengekalkan gaya kod yang konsisten di seluruh projek. Black ialah pemformat kod yang tegas dan memformat semula kod Python secara automatik agar mematuhi gaya kod Black.

Bagi modul eksport semula pakej seperti `__init__.py`, utamakan import yang jelas dan senarai `__all__` berbanding import kad bebas.

#### Konfigurasi

Konfigurasi Black dinyatakan dalam `pyproject.toml`:

```toml
[tool.black]
line-length = 88
target-version = ['py311']
include = '\.pyi?$'
```

#### Memasang Black

Anda boleh memasang Black menggunakan Poetry (disyorkan) atau pip:

##### Menggunakan Poetry

Black dipasang secara automatik apabila anda menyediakan persekitaran pembangunan:
```bash
poetry install
```

##### Menggunakan pip

Jika anda menggunakan pip, anda boleh memasang Black secara terus:
```bash
pip install black
```

#### Menggunakan Black

##### Dengan Poetry

1. Formatkan semua fail Python dalam projek:
    ```bash
    poetry run black .
    ```

2. Formatkan fail atau direktori tertentu:
    ```bash
    poetry run black path/to/file_or_directory
    ```

##### Dengan pip

1. Formatkan semua fail Python dalam projek:
    ```bash
    black .
    ```

2. Formatkan fail atau direktori tertentu:
    ```bash
    black path/to/file_or_directory
    ```

> [!TIP]
> Kami mengesyorkan agar editor anda dikonfigurasikan untuk memformat kod secara automatik dengan Black apabila disimpan. Kebanyakan editor moden menyokong ciri ini melalui sambungan atau pemalam.

## Menjalankan Co-op Translator

Untuk menjalankan Co-op Translator menggunakan Poetry dalam persekitaran anda, ikuti langkah berikut:

1. Pergi ke direktori tempat anda ingin menjalankan ujian terjemahan atau cipta folder sementara untuk tujuan ujian.

2. Jalankan arahan berikut. Gantikan `-l ko` dengan kod bahasa yang ingin anda terjemahkan. Bendera `-d` menunjukkan mod nyahpepijat.

    ```bash
    poetry run co-op-translator translate -l ko -d
    ```

> [!NOTE]
> Pastikan persekitaran Poetry anda diaktifkan (poetry shell) sebelum menjalankan arahan.

## Menyumbang bahasa baharu

Kami mengalu-alukan sumbangan yang menambah sokongan untuk bahasa baharu. Sebelum membuka PR, lengkapkan langkah-langkah di bawah untuk memastikan semakan berjalan lancar.

1. Tambahkan bahasa pada pemetaan fon
   - Sunting `src/co_op_translator/fonts/font_language_mappings.yml`
   - Tambahkan entri dengan:
     - `code`: kod bahasa seakan ISO (cth., `vi`)
     - `name`: nama paparan yang mudah difahami
     - `font`: fon yang disertakan dalam `src/co_op_translator/fonts/` yang menyokong sistem tulisan tersebut
     - `rtl`: `true` jika tulisan dari kanan ke kiri; jika tidak, gunakan `false`

2. Sertakan fail fon yang diperlukan (jika perlu)
   - Jika fon baharu diperlukan, sahkan keserasian lesennya untuk pengedaran sumber terbuka
   - Tambahkan fail fon ke `src/co_op_translator/fonts/`

3. Pengesahan setempat
   - Jalankan terjemahan untuk sampel kecil (Markdown, imej dan buku nota mengikut kesesuaian)
   - Sahkan bahawa output dipaparkan dengan betul, termasuk fon dan sebarang susun atur RTL jika berkenaan

4. Kemas kini dokumentasi
   - Pastikan bahasa itu disenaraikan dalam `docs/supported-languages.md`
   - Tiada perubahan pada `docs/readme-languages-template.md` diperlukan; ia dijana daripada senarai bahasa yang disokong

5. Buka PR
   - Huraikan bahasa yang ditambahkan dan sebarang pertimbangan/pelesenan fon
   - Lampirkan tangkapan skrin output yang dipaparkan jika boleh

Contoh entri YAML:

```yaml
new_lang(code):
  name: "New Language"
  font: "NotoSans-Medium.ttf"
  rtl: false
```

### Uji bahasa baharu

Anda boleh menguji bahasa baharu dengan menjalankan arahan berikut:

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

## Penyelenggara

### Mesej komit dan strategi penggabungan

Untuk memastikan sejarah komit projek kami konsisten dan jelas, kami mengikut format mesej komit tertentu **untuk mesej komit akhir** apabila menggunakan strategi **Squash and Merge** .

Apabila permintaan tarik (PR) digabungkan, komit individu akan diringkaskan menjadi satu komit. Mesej komit akhir hendaklah mengikut format di bawah untuk mengekalkan sejarah yang kemas dan konsisten.

#### Format mesej komit (untuk squash and merge)

Kami menggunakan format berikut untuk mesej komit:

```bash
<type>: <description> (#<PR number>)
```

- **jenis**: Menentukan kategori komit. Kami menggunakan jenis berikut:
  - `Docs`: Untuk kemas kini dokumentasi.
  - `Build`: Untuk perubahan berkaitan sistem binaan atau kebergantungan, termasuk kemas kini pada fail konfigurasi, aliran kerja CI atau Dockerfile.
  - `Core`: Untuk pengubahsuaian pada fungsi atau ciri teras projek, terutamanya yang melibatkan fail dalam direktori `src/co_op_translator/core` .

- **perihalan**: Ringkasan perubahan yang padat.
- **nombor PR**: Nombor permintaan tarik yang dikaitkan dengan komit tersebut.

**Contoh**:

- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

> [!NOTE]
> Pada masa ini, awalan **`Docs`**, **`Core`**, dan **`Build`** ditambahkan secara automatik pada tajuk PR berdasarkan label yang dikenakan pada kod sumber yang diubah suai. Selagi label yang betul digunakan, anda biasanya tidak perlu mengemas kini tajuk PR secara manual. Anda hanya perlu mengesahkan bahawa semuanya betul dan awalan telah dijana dengan sewajarnya.

#### Strategi penggabungan

Kami menggunakan **Squash and Merge** sebagai strategi lalai untuk permintaan tarik. Strategi ini memastikan mesej komit mengikut format kami, walaupun komit individu tidak mengikutnya.

**Sebab**:

- Sejarah projek yang kemas dan linear.
- Konsistensi dalam mesej komit.
- Mengurangkan hingar daripada komit kecil (cth., "betulkan kesilapan taip").

Semasa menggabungkan, pastikan mesej komit akhir mengikut format mesej komit yang diterangkan di atas.

**Contoh Squash and Merge**
Jika PR mengandungi komit berikut:

- `fix typo`
- `update README`
- `adjust formatting`

Komit-komit itu hendaklah diringkaskan menjadi:
`Docs: Improve documentation clarity and formatting (#65)`

### Proses keluaran

Bahagian ini menerangkan cara paling mudah untuk penyelenggara menerbitkan keluaran baharu Co-op Translator.

#### 1. Naikkan versi dalam `pyproject.toml`

1. Tentukan nombor versi seterusnya (kami mengikut pemversian semantik: `MAJOR.MINOR.PATCH`).
2. Sunting `pyproject.toml` dan kemas kini medan `version` di bawah `[tool.poetry]`.
3. Buka permintaan tarik khusus yang hanya mengubah versi (dan sebarang fail kunci yang dikemas kini secara automatik/serta fail metadata, jika ada).
4. Selepas semakan, gunakan **Squash and Merge** dan pastikan mesej komit akhir mengikut format yang diterangkan di atas.

#### 2. Cipta Keluaran GitHub

Sebelum penerbitan dipercayai pertama daripada repositori ini, konfigurasikan PyPI Trusted Publishing untuk projek ini supaya aliran kerja GitHub Actions dapat menukar identiti GitHub OIDC kepada muat naik PyPI. Ini menggantikan token API khusus repositori dalam aliran kerja penerbitan.

1. Pergi ke halaman repositori GitHub dan buka **Releases** → **Draf keluaran baharu**.
2. Cipta teg baharu (contohnya, `v0.13.0`) daripada cabang `main` .
3. Tetapkan tajuk keluaran kepada versi yang sama (contohnya, `v0.13.0`).
4. Klik **Generate release notes** untuk mengisi log perubahan secara automatik.
5. Edit teks secara pilihan (contohnya, untuk mengetengahkan bahasa yang baru disokong atau perubahan penting).
6. Terbitkan keluaran.
7. Sahkan bahawa aliran kerja penerbitan PyPI berjaya dan pakej baharu muncul pada halaman projek.