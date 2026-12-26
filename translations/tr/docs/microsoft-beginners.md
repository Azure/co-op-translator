# Microsoft Beginners Depoları

Bu sayfa, paylaşılan "Other Courses" README bölümünü kullanan Microsoft "For Beginners" depolarının bakımını yapanlar içindir.

Co-op Translator kullanıcılarının çoğunun bu sayfaya ihtiyacı yoktur.

## Other Courses Bölümünü Otomatik Eşitleme

README dosyanızdaki "Other Courses" bölümünün çevresine şu işaretçileri ekleyin:

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

Co-op Translator CLI veya GitHub Actions aracılığıyla her çalıştığında, işaretçiler arasındaki içeriği paketlenmiş şablonla değiştirir.

## Paylaşılan Şablonu Güncelleme

Şablonun kaynağı şuradadır:

```text
src/co_op_translator/templates/other_courses.md
```

Paylaşılan içeriği güncellemek için:

1. Şablonu düzenleyin.
2. Co-op Translator'a bir pull request açın.
3. Değişiklik yayımlandıktan sonra Co-op Translator'ı hedef depoda çalıştırın.

## Sparse Checkout Hakkında Uyarı

Çok sayıda çevrilmiş çıktı içeren büyük kurs depolarını klonlamak maliyetli olabilir. Bu uyarıyı oluşturulan dil bölümlerine ekleyebilirsiniz:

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