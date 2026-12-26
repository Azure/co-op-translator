# Repositori Microsoft untuk Pemula

Halaman ini ditujukan kepada penyelenggara repositori Microsoft "For Beginners" yang menggunakan bahagian README "Other Courses" yang dikongsi.

Kebanyakan pengguna Co-op Translator tidak memerlukan halaman ini.

## Segerakkan Bahagian Other Courses Secara Automatik

Tambahkan penanda ini di sekeliling bahagian "Other Courses" dalam README anda:

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

Setiap kali Co-op Translator dijalankan melalui CLI atau GitHub Actions, kandungan antara penanda tersebut akan digantikan dengan templat yang disertakan.

## Kemas Kini Templat Dikongsi

Sumber templat terletak di:

```text
src/co_op_translator/templates/other_courses.md
```

Untuk mengemas kini kandungan yang dikongsi:

1. Edit templat.
2. Buka permintaan tarik kepada Co-op Translator.
3. Selepas perubahan dikeluarkan, jalankan Co-op Translator dalam repositori sasaran.

## Nasihat tentang Sparse Checkout

Repositori kursus yang besar mungkin memerlukan kos pengklonan yang tinggi apabila merangkumi banyak output terjemahan. Anda boleh menyertakan nasihat ini dalam bahagian bahasa yang dijana:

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