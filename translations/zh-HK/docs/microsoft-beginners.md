# Microsoft 初學者存放庫

此頁面適用於使用共用「其他課程」README 區段的 Microsoft「For Beginners」存放庫維護者。

大部分 Co-op Translator 使用者都不需要此頁面。

## 自動同步其他課程區段

在 README 的「其他課程」區段前後加入以下標記：

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

每次透過 CLI 或 GitHub Actions 執行 Co-op Translator 時，它都會以隨附的範本取代標記之間的內容。

## 更新共用範本

範本來源位於：

```text
src/co_op_translator/templates/other_courses.md
```

如要更新共用內容：

1. 編輯範本。
2. 向 Co-op Translator 提交提取要求。
3. 變更發佈後，在目標存放庫中執行 Co-op Translator。

## 稀疏簽出提示

大型課程存放庫若包含許多翻譯輸出，複製時可能會耗費大量資源。你可以在產生的語言區段中加入此提示：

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