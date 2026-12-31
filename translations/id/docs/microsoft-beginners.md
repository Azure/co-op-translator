# Repositori Microsoft untuk Pemula

Halaman ini ditujukan bagi pengelola repositori Microsoft "For Beginners" yang menggunakan bagian README bersama "Other Courses".

Sebagian besar pengguna Co-op Translator tidak memerlukan halaman ini.

## Sinkronkan Bagian Other Courses Secara Otomatis

Tambahkan penanda ini di sekitar bagian "Other Courses" dalam README Anda:

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

Setiap kali Co-op Translator dijalankan melalui CLI atau GitHub Actions, konten di antara penanda tersebut akan diganti dengan templat yang disertakan dalam paket.

## Perbarui Templat Bersama

Sumber templat berada di:

```text
src/co_op_translator/templates/other_courses.md
```

Untuk memperbarui konten bersama:

1. Edit templat.
2. Ajukan pull request ke Co-op Translator.
3. Setelah perubahan dirilis, jalankan Co-op Translator di repositori target.

## Pemberitahuan Sparse Checkout

Repositori kursus yang besar dapat memerlukan biaya kloning yang tinggi jika mencakup banyak keluaran terjemahan. Anda dapat menyertakan pemberitahuan ini di bagian bahasa yang dihasilkan:

```markdown
> **Prefer to Clone Locally?**
>
> This repository includes many language translations, which can significantly increase download size. To clone without translations, use sparse checkout:
>
> ```bash
> git clone --filter=blob:none --sparse https://github.com/org/repo.git
> cd repo
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
```