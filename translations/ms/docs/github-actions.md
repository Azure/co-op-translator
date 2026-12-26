# GitHub Actions

Gunakan GitHub Actions apabila anda mahu repositori menterjemah dokumentasi yang diubah secara automatik dan membuka permintaan tarik dengan output yang dijana.

Mulakan dengan `GITHUB_TOKEN` persediaan standard, termasuk untuk repositori organisasi yang membenarkannya menurut dasar. Lihat [Persediaan GitHub App](#github-app-setup) apabila organisasi anda memerlukan identiti App atau anda memerlukan pelaksanaan aliran kerja hiliran secara automatik.

**Suntingan manusia:** aliran kerja ini menterjemah semula fail sumber yang berubah sepenuhnya dan boleh menimpa teks yang disunting dalam terjemahannya. Semak setiap PR sebelum menggabungkannya. Pengekalan peringkat blok Markdown bagi suntingan yang diterima memerlukan integrasi tersuai dengan [penyedia keadaan terjemahan Python API](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## PR terjemahan README pertama anda

Mulakan dengan satu fail akar `README.md` dan satu bahasa sasaran. Aliran kerja ini hanya menterjemah Markdown, jadi Azure AI Vision tidak diperlukan.

1. Salin [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([lihat templat di GitHub](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) ke `.github/workflows/translate-readme.yml` dalam repositori yang hendak anda terjemahkan, kemudian komitkannya ke cawangan lalai repositori itu. Templat ini menggunakan Action akar dalam `Azure/co-op-translator@main`, yang memasang CLI daripada rujukan sumber yang sama. Tetapkan komit yang telah disemak untuk memastikan pelaksanaan boleh dihasilkan semula.
2. Buka **Actions > Translate README > Run workflow**, pilih bahasa dan biarkan **Preview only** ditandakan. Semak anggaran token dalam langkah pratonton. Pratonton tidak memanggil penyedia model, menulis terjemahan atau mencipta PR.
3. Tambahkan rahsia untuk satu [penyedia teks](#prerequisites), dan dayakan **Allow GitHub Actions to create and approve pull requests** di bawah **Settings > Actions > General**. Templat ini meminta `contents: write` dan `pull-requests: write` untuk tugasnya; anda tidak perlu mengubah kebenaran lalai bagi setiap aliran kerja. Jika dasar organisasi menyekat kebenaran atau tetapan ini, minta pentadbir tentang [GitHub App](#github-app-setup).
4. Jalankan aliran kerja sekali lagi dengan **Preview only** tidak ditandakan. Aliran kerja ini membuat pratonton, menterjemah, menjalankan `co-op-review --readme-only`, dan hanya mencipta atau mengemas kini PR terjemahan selepas terjemahan dan semakan berjaya. Ringkasan aliran kerja memautkan ke PR tersebut.
5. Semak teks dan perubahan fail dalam PR, kemudian gabungkannya apabila bersedia. Aliran kerja ini tidak menggabungkannya secara automatik.

PR itu hanya mengandungi `translations/<language>/README.md` dan fail metadata bahasanya. README sumber kekal tidak berubah, dan pautan ke dokumen lain terus menuju ke dokumen sumber. Isi PR menyenaraikan fail yang berubah dan hasil semakan struktur. Jika terjemahan atau semakan gagal, periksa ringkasan aliran kerja dan log langkah yang gagal; PR tidak akan dicipta. Jika tiada perubahan, PR baharu tidak diperlukan.

**Nota organisasi dan CI:** GitHub App ialah pilihan, bukan syarat pemilikan organisasi. Dengan `GITHUB_TOKEN`, aliran kerja pull request untuk membuka, mengemas kini atau membuka semula PR memerlukan pengguna yang mempunyai akses tulis untuk memilih **Approve workflows to run**. Aliran kerja push tidak dicetuskan oleh token ini. Untuk CI hiliran tanpa pengawasan, lihat [Persediaan GitHub App](#github-app-setup) dan [peraturan pencetusan aliran kerja GitHub](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## Prasyarat

Sebelum mencipta aliran kerja, konfigurasikan rahsia perkhidmatan AI yang diperlukan untuk pelaksanaan terjemahan anda.

Terjemahan teks memerlukan satu penyedia model bahasa:

- Azure OpenAI: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI: `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`, serta pilihan `OPENAI_ORG_ID` dan `OPENAI_BASE_URL`
- Anthropic: `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`, serta pilihan `ANTHROPIC_BASE_URL`

Terjemahan imej menggunakan GPT-6.1 Terra secara lalai. [Semak langkah migrasi](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) sebelum menaik taraf aliran kerja yang tidak menyertakan `CO_OP_TRANSLATOR_VISION_PROVIDER`. Tetapkan penyedia dalam langkah terjemahan `env` untuk menggantikannya.

- `azure_document_intelligence` menggunakan `AZURE_AI_SERVICE_API_KEY` dan `AZURE_AI_SERVICE_ENDPOINT` rahsia bersama penyedia teks anda.
- `azure_openai` (lalai) menggunakan rahsia Azure OpenAI di atas. Tetapkan `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` untuk penempatan Terra tersuai yang berasingan daripada model sembang.
- `azure_computer_vision` telah ditamatkan. Image Analysis 4.0 akan dihentikan pada 25 September 2028.

Lihat [Konfigurasi](configuration.md) dan [Persediaan Azure AI](azure-ai-setup.md) untuk butiran konfigurasi setempat.

## Persediaan Standard

Selepas mencuba aliran kerja README, gunakan persediaan ini untuk menterjemah fail Markdown repositori ke dalam beberapa bahasa. Persediaan ini menjalankan semakan Markdown sebelum membuka PR dan tidak memerlukan Azure AI Vision.

### Langkah 1: Tambahkan Rahsia Repositori

Dalam repositori sasaran anda, buka **Settings** > **Secrets and variables** > **Actions**, kemudian tambahkan rahsia penyedia yang akan digunakan oleh aliran kerja anda.

![Pilih Actions secrets](../../../docs/assets/github-actions/select-setting-action.png)

### Langkah 2: Dayakan Kebenaran Aliran Kerja

Buka **Settings** > **Actions** > **General**.

Di bawah **Workflow permissions**:

1. Dayakan **Allow GitHub Actions to create and approve pull requests**.
2. Simpan tetapan tersebut.

Tugas di bawah meminta `contents: write` dan `pull-requests: write` secara jelas. Kekalkan kebenaran aliran kerja lalai repositori tanpa perubahan. Jika dasar organisasi menyekat penciptaan PR, minta pentadbir tentang [GitHub App](#github-app-setup).

### Langkah 3: Tambahkan Aliran Kerja

Cipta `.github/workflows/co-op-translator.yml`:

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

Tukar `TARGET_LANGUAGES` kepada bahasa yang diperlukan oleh projek anda. Semakan ini menggunakan Python API untuk menyemak Markdown sahaja, selaras dengan langkah terjemahan. Ralat terjemahan atau semakan akan menghentikan tugas sebelum PR dicipta. Aliran kerja ini tidak menggabungkan PR secara automatik. Untuk repositori besar, tambahkan `paths:` penapis di bawah `on.push` supaya aliran kerja hanya berjalan apabila dokumentasi berubah.

### Pilihan: buku nota dan imej

Untuk buku nota, tambahkan `-nb` pada arahan terjemahan dan tetapkan `notebook=True` dalam langkah semakan. Untuk teks imej, berikan [pemilih penyedia dan rahsia yang diperlukan](#prerequisites) dalam langkah terjemahan `env`, tambahkan `-img` pada arahan, dan tambahkan `translated_images/` pada langkah PR `add-paths`. Semak imej terjemahan secara visual; semakan deterministik tidak mengesahkan teks imej atau ketepatan linguistik.

## Persediaan GitHub App

Gunakan GitHub App yang diluluskan apabila organisasi anda memerlukan identiti App, atau apabila PR yang dijana perlu mencetuskan CI hiliran tanpa langkah `GITHUB_TOKEN` kelulusan. App tidak memintas dasar organisasi; pentadbir masih mengawal pemasangan dan kebenarannya.

### Langkah 1: Cipta atau Pasang GitHub App

Gunakan App sedia ada yang disediakan oleh organisasi jika ada, atau cipta App dengan akses baca/tulis kepada **Contents** dan **Pull requests**. Pasangkannya pada repositori sasaran dengan sebarang kelulusan organisasi yang diperlukan.

Rekodkan:

- ID App
- kandungan kunci peribadi

Simpan semuanya sebagai rahsia repositori:

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### Langkah 2: Jana Token App

Tambahkan langkah ini sejurus sebelum langkah pull request sedia ada. Untuk templat README, gunakan syarat kejayaan yang sama supaya pratonton dan terjemahan yang gagal tidak meminta token App:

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

Kemudian ubah hanya `token` input langkah pull request sedia ada kepada `${{ steps.generate_token.outputs.token }}`. Kekalkan syarat kejayaan, cawangan, isi PR dan `add-paths` tanpa perubahan. Secara lalai, token ini dihadkan kepada repositori semasa. Apabila menyesuaikan persediaan standard dan bukannya templat README, gugurkan `if` di atas: aliran kerja itu menggunakan syarat kejayaan lalai, jadi penciptaan token dan PR hanya berjalan selepas terjemahan dan semakan berjaya.

Lihat [Action create-github-app-token rasmi](https://github.com/actions/create-github-app-token/tree/v2) untuk kebenaran pemasangan dan token.

## Had Pelaksana

Pelaksana yang dihoskan GitHub mempunyai tempoh maksimum bagi sesuatu tugas. Repositori besar atau banyak bahasa sasaran mungkin melebihi had itu.

Untuk beban kerja terjemahan yang besar:

- Terjemahkan lebih sedikit bahasa bagi setiap pelaksanaan.
- Gunakan bendera kandungan seperti `-md`, `-nb`, atau `-img`.
- Gunakan pelaksana hos sendiri apabila saiz repositori atau kependaman model menyebabkan pelaksana yang dihoskan tidak boleh diharap.

## Semakan dalam CI

Gunakan `co-op-review` apabila permintaan tarik perlu mengesahkan terjemahan yang dijana tanpa memanggil penyedia LLM atau Vision.

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` ialah arahan semakan deterministik beta. Semakan dan skema outputnya mungkin berubah, tetapi ia direka agar selamat untuk CI kerana tidak menulis fail atau memanggil penyedia model.