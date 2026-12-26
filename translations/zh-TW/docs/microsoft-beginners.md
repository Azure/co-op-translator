# Microsoft 初學者儲存庫

本頁適用於維護 Microsoft「For Beginners」儲存庫，且使用共用「Other Courses」README 區段的維護者。

大多數 Co-op Translator 使用者不需要閱讀本頁。

## 自動同步 Other Courses 區段

在 README 的「Other Courses」區段周圍加入以下標記：

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

每次透過 CLI 或 GitHub Actions 執行 Co-op Translator 時，它都會以套件內附的範本取代標記之間的內容。

## 更新共用範本

範本來源位於：

```text
src/co_op_translator/templates/other_courses.md
```

若要更新共用內容：

1. 編輯範本。
2. 向 Co-op Translator 提交提取要求（pull request）。
3. 變更發布後，在目標儲存庫中執行 Co-op Translator。

## 稀疏簽出注意事項

包含許多翻譯輸出的大型課程儲存庫，複製時可能成本高昂。您可以在產生的語言區段中加入這項注意事項：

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