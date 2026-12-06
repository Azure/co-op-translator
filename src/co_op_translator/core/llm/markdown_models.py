"""Configuration and shared recovery-call budget for explicit Markdown routing."""

from dataclasses import dataclass, field


@dataclass(frozen=True)
class MarkdownModelOptions:
    """Choose two Azure OpenAI deployments in the same configured resource."""

    primary_deployment: str
    recovery_deployment: str
    max_recovery_calls: int = 20

    def __post_init__(self) -> None:
        primary = self.primary_deployment.strip()
        recovery = self.recovery_deployment.strip()
        if not primary or not recovery or primary == recovery:
            raise ValueError(
                "Markdown model deployments must be nonempty and distinct."
            )
        if type(self.max_recovery_calls) is not int or self.max_recovery_calls < 1:
            raise ValueError("max_recovery_calls must be a positive integer.")
        object.__setattr__(self, "primary_deployment", primary)
        object.__setattr__(self, "recovery_deployment", recovery)


@dataclass
class MarkdownModelRun:
    """Track the recovery budget across files, languages, and groups in one run."""

    options: MarkdownModelOptions
    language_codes: tuple[str, ...] = ()
    _recovery_calls: int = field(default=0, init=False)
    _calls_by_language: dict[str, int] = field(default_factory=dict, init=False)
    _limits_by_language: dict[str, int] = field(default_factory=dict, init=False)

    def __post_init__(self) -> None:
        if not self.language_codes:
            return
        share, remainder = divmod(
            self.options.max_recovery_calls, len(self.language_codes)
        )
        # With more languages than calls, any language can claim one call
        # while the run still has budget.
        self._limits_by_language = {
            code: max(1, share + (index < remainder))
            for index, code in enumerate(self.language_codes)
        }

    def reserve_recovery_call(self, language_code: str) -> bool:
        # The translation tasks share one event loop within each group, and
        # groups run sequentially. This reservation never suspends a task.
        if self._recovery_calls >= self.options.max_recovery_calls:
            return False
        if self._limits_by_language:
            calls = self._calls_by_language.get(language_code, 0)
            if calls >= self._limits_by_language.get(language_code, 0):
                return False
            self._calls_by_language[language_code] = calls + 1
        self._recovery_calls += 1
        return True
