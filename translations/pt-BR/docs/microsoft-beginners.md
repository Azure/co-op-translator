# Repositórios Microsoft para Iniciantes

Esta página é destinada aos mantenedores de repositórios Microsoft "For Beginners" que usam a seção compartilhada "Outros Cursos" do README.

A maioria dos usuários do Co-op Translator não precisa desta página.

## Sincronizar automaticamente a seção Outros Cursos

Adicione estes marcadores ao redor da seção "Outros Cursos" no README:

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

Sempre que o Co-op Translator é executado pela CLI ou pelo GitHub Actions, ele substitui o conteúdo entre os marcadores pelo modelo incluído no pacote.

## Atualizar o modelo compartilhado

O arquivo de origem do modelo está em:

```text
src/co_op_translator/templates/other_courses.md
```

Para atualizar o conteúdo compartilhado:

1. Edite o modelo.
2. Abra uma solicitação de pull para o Co-op Translator.
3. Depois que a alteração for lançada, execute o Co-op Translator no repositório de destino.

## Aviso sobre checkout esparso

Repositórios grandes de cursos podem se tornar caros de clonar quando incluem muitas saídas traduzidas. Você pode incluir este aviso nas seções de idioma geradas:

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