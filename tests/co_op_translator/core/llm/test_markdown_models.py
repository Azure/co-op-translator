from co_op_translator.api import translation
from co_op_translator.core.llm.markdown_models import (
    MarkdownModelOptions,
    MarkdownModelRun,
)


def test_recovery_limit_preserves_each_language_share():
    run = MarkdownModelRun(
        MarkdownModelOptions("primary", "recovery"), ("fa", "ar", "he")
    )

    for language, limit in [("fa", 7), ("ar", 7), ("he", 6)]:
        assert all(run.reserve_recovery_call(language) for _ in range(limit))
        assert not run.reserve_recovery_call(language)


def test_single_language_keeps_the_full_recovery_budget():
    run = MarkdownModelRun(MarkdownModelOptions("primary", "recovery"), ("fa",))

    assert all(run.reserve_recovery_call("fa") for _ in range(20))
    assert not run.reserve_recovery_call("fa")


def test_more_languages_than_calls_preserves_the_total_without_fixed_exclusions():
    run = MarkdownModelRun(
        MarkdownModelOptions("primary", "recovery", max_recovery_calls=2),
        ("fa", "ar", "he"),
    )

    assert run.reserve_recovery_call("he")
    assert not run.reserve_recovery_call("he")
    assert run.reserve_recovery_call("ar")
    assert not run.reserve_recovery_call("fa")


def test_run_translation_shares_budget_for_normalized_languages_across_groups(
    tmp_path, monkeypatch
):
    first = tmp_path / "first"
    second = tmp_path / "second"
    first.mkdir()
    second.mkdir()
    monkeypatch.setattr(translation.Config, "check_configuration", lambda: True)
    monkeypatch.setattr(
        translation.ProjectTranslator, "_initialize_translators", lambda self: None
    )

    model_runs = []

    def translate_project(project, *, update):
        assert project.language_codes == ["zh-TW", "es"]
        model_run = project._markdown_model_run
        model_runs.append(model_run)
        if project.root_dir == first:
            assert model_run.reserve_recovery_call("zh-TW")
        else:
            assert not model_run.reserve_recovery_call("zh-TW")
            assert model_run.reserve_recovery_call("es")
        return 0, []

    monkeypatch.setattr(
        translation.ProjectTranslator, "translate_project", translate_project
    )
    assert translation.run_translation(
        language_codes="tw es zh-TW",
        markdown=True,
        groups=[(str(first), None), (str(second), None)],
        markdown_models=MarkdownModelOptions("primary", "recovery", 2),
    ) == (0, 0)
    assert len(model_runs) == 2
    assert model_runs[0] is model_runs[1]
