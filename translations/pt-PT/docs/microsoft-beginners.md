# Repositórios Microsoft Beginners

Esta página destina-se aos responsáveis pela manutenção dos repositórios Microsoft «For Beginners» que utilizam a secção partilhada «Outros cursos» do README.

A maioria dos utilizadores do Co-op Translator não precisa desta página.

## Sincronizar automaticamente a secção «Outros cursos»

Adicione estes marcadores à volta da secção «Outros cursos» no seu README:

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

Sempre que o Co-op Translator é executado através da CLI ou do GitHub Actions, substitui o conteúdo entre os marcadores pelo modelo incluído no pacote.

## Atualizar o modelo partilhado

O código-fonte do modelo encontra-se em:

```text
src/co_op_translator/templates/other_courses.md
```

Para atualizar o conteúdo partilhado:

1. Edite o modelo.
2. Abra um pedido de integração para o Co-op Translator.
3. Depois de a alteração ser lançada, execute o Co-op Translator no repositório de destino.

## Aviso sobre o checkout esparso

Os repositórios de cursos de grandes dimensões podem ser dispendiosos de clonar quando incluem muitos resultados traduzidos. Pode incluir este aviso nas secções de idiomas geradas:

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