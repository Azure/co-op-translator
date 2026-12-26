# GitHub Actions

Gunakan GitHub Actions jika Anda ingin repositori menerjemahkan dokumentasi yang berubah secara otomatis dan membuka pull request berisi hasil terjemahan.

Mulailah dengan `GITHUB_TOKEN` penyiapan standar, termasuk untuk repositori organisasi jika kebijakan mengizinkannya. Lihat [Penyiapan GitHub App](#github-app-setup) jika organisasi Anda mewajibkan identitas App atau Anda memerlukan workflow hilir berjalan secara otomatis.

**Suntingan manusia:** workflow ini menerjemahkan ulang seluruh file sumber yang berubah dan dapat menimpa teks yang disunting dalam terjemahannya. Tinjau setiap PR sebelum menggabungkannya. Pelestarian suntingan yang disetujui pada tingkat blok Markdown memerlukan integrasi khusus dengan [penyedia status terjemahan API Python](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## PR terjemahan README pertama Anda

Mulailah dengan satu file `README.md` di root dan satu bahasa target. Workflow ini hanya menerjemahkan Markdown, jadi Azure AI Vision tidak diperlukan.

1. Salin [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([lihat templatnya di GitHub](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) ke `.github/workflows/translate-readme.yml` repositori yang ingin Anda terjemahkan, lalu commit ke cabang default repositori tersebut. Templat ini menggunakan Action root di `Azure/co-op-translator@main`, yang memasang CLI dari ref sumber yang sama. Tetapkan commit yang telah ditinjau agar eksekusi dapat direproduksi.
2. Buka **Actions > Translate README > Run workflow**, pilih bahasa, lalu biarkan **Preview only** dicentang. Tinjau perkiraan token pada langkah pratinjau. Pratinjau tidak memanggil penyedia model, menulis terjemahan, atau membuat PR.
3. Tambahkan secret untuk satu [penyedia teks](#prerequisites), lalu aktifkan **Allow GitHub Actions to create and approve pull requests** di **Settings > Actions > General**. Templat ini meminta `contents: write` dan `pull-requests: write` untuk job-nya; Anda tidak perlu mengubah izin default untuk setiap workflow. Jika kebijakan organisasi memblokir izin ini atau pengaturan tersebut, mintalah administrator untuk menyetujui [GitHub App](#github-app-setup).
4. Jalankan workflow lagi dengan **Preview only** tidak dicentang. Workflow akan melakukan pratinjau, menerjemahkan, menjalankan `co-op-review --readme-only`, lalu membuat atau memperbarui PR terjemahan hanya setelah penerjemahan dan peninjauan berhasil. Ringkasan workflow menyertakan tautan ke PR.
5. Tinjau teks dan perubahan file dalam PR, lalu gabungkan jika sudah siap. Workflow tidak menggabungkan PR secara otomatis.

PR hanya berisi file `translations/<language>/README.md` dan file metadata bahasanya. README sumber tidak berubah, dan tautan ke dokumen lain tetap mengarah ke dokumen sumber. Isi PR mencantumkan file yang berubah dan hasil peninjauan struktur. Jika penerjemahan atau peninjauan gagal, periksa ringkasan workflow dan log langkah yang gagal; PR tidak akan dibuat. Jika tidak ada perubahan, PR baru tidak diperlukan.

**Catatan organisasi dan CI:** GitHub App bersifat opsional, bukan persyaratan kepemilikan organisasi. Dengan `GITHUB_TOKEN`, workflow pull request untuk membuka, memperbarui, atau membuka kembali PR memerlukan pengguna dengan akses tulis untuk memilih **Approve workflows to run**. Workflow push tidak dipicu oleh token ini. Untuk CI hilir tanpa pengawasan, lihat [Penyiapan GitHub App](#github-app-setup) dan [aturan pemicu workflow GitHub](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## Prasyarat

Sebelum membuat workflow, konfigurasikan secret layanan AI yang diperlukan untuk penerjemahan Anda.

Penerjemahan teks memerlukan satu penyedia model bahasa:

- Azure OpenAI: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI: `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`, serta opsional `OPENAI_ORG_ID` dan `OPENAI_BASE_URL`
- Anthropic: `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`, serta opsional `ANTHROPIC_BASE_URL`

Penerjemahan gambar secara default menggunakan GPT-6.1 Terra. [Periksa langkah migrasi](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) sebelum meningkatkan versi workflow yang tidak menyertakan `CO_OP_TRANSLATOR_VISION_PROVIDER`. Tetapkan penyedia di bagian `env` langkah penerjemahan untuk menggantinya.

- `azure_document_intelligence` menggunakan `AZURE_AI_SERVICE_API_KEY` dan `AZURE_AI_SERVICE_ENDPOINT` secret bersama penyedia teks Anda.
- `azure_openai` (default) menggunakan secret Azure OpenAI di atas. Tetapkan `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` untuk deployment Terra khusus yang terpisah dari model chat.
- `azure_computer_vision` sudah tidak digunakan lagi. Image Analysis 4.0 akan dihentikan pada 25 September 2028.

Lihat [Konfigurasi](configuration.md) dan [Penyiapan Azure AI](azure-ai-setup.md) untuk detail konfigurasi lokal.

## Penyiapan Standar

Setelah mencoba workflow README, gunakan penyiapan ini untuk menerjemahkan file Markdown repositori ke beberapa bahasa. Workflow ini menjalankan peninjauan Markdown sebelum membuka PR dan tidak memerlukan Azure AI Vision.

### Langkah 1: Tambahkan Secret Repositori

Di repositori target, buka **Settings** > **Secrets and variables** > **Actions**, lalu tambahkan secret penyedia yang akan digunakan workflow Anda.

![Pilih Actions secrets](../../../docs/assets/github-actions/select-setting-action.png)

### Langkah 2: Aktifkan Izin Workflow

Buka **Settings** > **Actions** > **General**.

Di bagian **Workflow permissions**:

1. Aktifkan **Allow GitHub Actions to create and approve pull requests**.
2. Simpan pengaturan.

Job di bawah ini secara eksplisit meminta `contents: write` dan `pull-requests: write` . Biarkan izin workflow default repositori tidak berubah. Jika kebijakan organisasi memblokir pembuatan PR, mintalah administrator untuk menyetujui [GitHub App](#github-app-setup).

### Langkah 3: Tambahkan Workflow

Buat `.github/workflows/co-op-translator.yml`:

```yaml
name: Co-op Translator

on:
  push:
    branches:
      - main

jobs:
  co-op-translator:
    runs-on: ubuntu-latest
    env:
      TARGET_LANGUAGES: "es fr de"

    permissions:
      contents: write
      pull-requests: write

    steps:
      - name: Checkout repository
        uses: actions/checkout@v4
        with:
          fetch-depth: 0

      - name: Set up Python
        uses: actions/setup-python@v7
        with:
          python-version: "3.11"

      - name: Install Co-op Translator
        run: |
          python -m pip install --upgrade pip
          pip install co-op-translator

      - name: Run Co-op Translator
        env:
          PYTHONIOENCODING: utf-8
          AZURE_OPENAI_API_KEY: ${{ secrets.AZURE_OPENAI_API_KEY }}
          AZURE_OPENAI_ENDPOINT: ${{ secrets.AZURE_OPENAI_ENDPOINT }}
          AZURE_OPENAI_MODEL_NAME: ${{ secrets.AZURE_OPENAI_MODEL_NAME }}
          AZURE_OPENAI_CHAT_DEPLOYMENT_NAME: ${{ secrets.AZURE_OPENAI_CHAT_DEPLOYMENT_NAME }}
          AZURE_OPENAI_API_VERSION: ${{ secrets.AZURE_OPENAI_API_VERSION }}
          OPENAI_API_KEY: ${{ secrets.OPENAI_API_KEY }}
          OPENAI_ORG_ID: ${{ secrets.OPENAI_ORG_ID }}
          OPENAI_CHAT_MODEL_ID: ${{ secrets.OPENAI_CHAT_MODEL_ID }}
          OPENAI_BASE_URL: ${{ secrets.OPENAI_BASE_URL }}
          ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
          ANTHROPIC_MODEL: ${{ secrets.ANTHROPIC_MODEL }}
          ANTHROPIC_BASE_URL: ${{ secrets.ANTHROPIC_BASE_URL }}
        run: |
          translate -l "$TARGET_LANGUAGES" -md -y

      - name: Review Markdown translations
        run: |
          python - <<'PY'
          import os
          from co_op_translator.api import run_review

          run_review(
              language_codes=os.environ["TARGET_LANGUAGES"].split(),
              markdown=True,
              notebook=False,
              output_format="github",
          )
          PY

      - name: Create Pull Request with translations
        uses: peter-evans/create-pull-request@v5
        with:
          token: ${{ secrets.GITHUB_TOKEN }}
          commit-message: "Update translations via Co-op Translator"
          title: "Update translations via Co-op Translator"
          body: |
            This PR updates translations for recent changes to the main branch.
            Markdown structure, freshness, and local links were reviewed.
            Review translation wording before merging.

            Generated by Co-op Translator.
          branch: update-translations
          base: main
          labels: translation, automated-pr
          delete-branch: true
          add-paths: |
            translations/
```

Ubah `TARGET_LANGUAGES` menjadi bahasa yang diperlukan proyek Anda. Peninjauan menggunakan API Python untuk memeriksa Markdown saja, sama seperti langkah penerjemahan. Kesalahan penerjemahan atau peninjauan menghentikan job sebelum PR dibuat. Workflow tidak menggabungkan PR secara otomatis. Untuk repositori besar, tambahkan `paths:` filter di bagian `on.push` agar workflow hanya berjalan saat dokumentasi berubah.

### Opsional: notebook dan gambar

Untuk notebook, tambahkan `-nb` ke perintah penerjemahan dan tetapkan `notebook=True` pada langkah peninjauan. Untuk teks pada gambar, berikan [pemilih penyedia dan secret yang diperlukan](#prerequisites) di bagian `env`langkah penerjemahan, tambahkan `-img` ke perintah, lalu tambahkan `translated_images/` ke bagian `add-paths`langkah PR. Tinjau gambar terjemahan secara visual; peninjauan deterministik tidak memastikan ketepatan teks pada gambar maupun akurasi linguistik.

## Penyiapan GitHub App

Gunakan GitHub App yang disetujui jika organisasi Anda mewajibkan identitas App, atau jika PR yang dihasilkan perlu memicu CI hilir tanpa langkah persetujuan `GITHUB_TOKEN` . App tidak mengesampingkan kebijakan organisasi; administrator tetap mengendalikan pemasangan dan izinnya.

### Langkah 1: Buat atau Pasang GitHub App

Jika tersedia, gunakan App yang disediakan organisasi, atau buat App dengan akses baca/dan tulis ke **Contents** dan **Pull requests**. Pasang App pada repositori target dengan persetujuan organisasi yang diperlukan.

Catat:

- ID App
- isi kunci privat

Simpan semuanya sebagai secret repositori:

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### Langkah 2: Buat Token App

Tambahkan langkah ini tepat sebelum langkah pull request yang sudah ada. Untuk templat README, gunakan kondisi keberhasilan yang sama agar pratinjau dan penerjemahan yang gagal tidak meminta token App:

```yaml
      - name: Authenticate GitHub App
        id: generate_token
        if: ${{ !inputs.preview && steps.translate.outcome == 'success' && steps.review.outcome == 'success' }}
        uses: actions/create-github-app-token@v2
        with:
          app-id: ${{ secrets.GH_APP_ID }}
          private-key: ${{ secrets.GH_APP_PRIVATE_KEY }}
          permission-contents: write
          permission-pull-requests: write
```

Kemudian, ubah hanya masukan `token` langkah pull request yang sudah ada menjadi `${{ steps.generate_token.outputs.token }}`. Pertahankan kondisi keberhasilan, cabang, isi PR, dan `add-paths` agar tetap sama. Secara default, cakupan token terbatas pada repositori saat ini. Jika menyesuaikan penyiapan standar, bukan templat README, hilangkan bagian `if` di atas: workflow tersebut menggunakan kondisi keberhasilan default, sehingga pembuatan token dan PR hanya berjalan setelah penerjemahan dan peninjauan berhasil.

Lihat [Action create-github-app-token resmi](https://github.com/actions/create-github-app-token/tree/v2) untuk izin pemasangan dan token.

## Batas Runner

Runner yang di-host GitHub memiliki durasi job maksimum. Repositori besar atau banyak bahasa target dapat melampaui batas tersebut.

Untuk beban kerja penerjemahan besar:

- Terjemahkan lebih sedikit bahasa dalam setiap eksekusi.
- Gunakan flag konten seperti `-md`, `-nb`, atau `-img`.
- Gunakan runner yang di-host sendiri jika ukuran repositori atau latensi model membuat runner yang di-host tidak andal.

## Peninjauan di CI

Gunakan `co-op-review` saat pull request perlu memvalidasi terjemahan yang dihasilkan tanpa memanggil penyedia LLM atau Vision.

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` adalah perintah peninjauan deterministik versi beta. Pemeriksaan dan skema keluarannya dapat berubah, tetapi perintah ini dirancang agar aman untuk CI karena tidak menulis file atau memanggil penyedia model.