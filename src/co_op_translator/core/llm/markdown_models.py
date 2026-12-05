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
    _recovery_calls: int = field(default=0, init=False)

    def reserve_recovery_call(self) -> bool:
        # The translation tasks share one event loop within each group, and
        # groups run sequentially. This reservation never suspends a task.
        if self._recovery_calls >= self.options.max_recovery_calls:
            return False
        self._recovery_calls += 1
        return True
