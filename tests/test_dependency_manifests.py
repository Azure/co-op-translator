import re
import tomllib
from pathlib import Path

from packaging.requirements import Requirement
from packaging.utils import canonicalize_name
from packaging.version import Version
import yaml

REPO_ROOT = Path(__file__).resolve().parents[1]


def _poetry_dependency_names() -> tuple[set[str], set[str]]:
    config = tomllib.loads((REPO_ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    poetry = config["tool"]["poetry"]
    runtime = set(poetry["dependencies"])
    runtime.discard("python")
    development = set(poetry["group"]["dev"]["dependencies"])
    return (
        {canonicalize_name(name) for name in runtime},
        {canonicalize_name(name) for name in development},
    )


def _entries(path: Path):
    text = path.read_text(encoding="utf-8").replace("\\\n", "")
    for line in text.splitlines():
        if not line.strip() or line.lstrip().startswith(("#", "-r ")):
            continue
        spec, *hashes = line.split("--hash=")
        yield Requirement(spec.strip()), {value.strip() for value in hashes}


def _requirements(path: Path) -> dict[str, Requirement]:
    return {canonicalize_name(req.name): req for req, _ in _entries(path)}


def _pinned_version(requirement: Requirement) -> Version:
    pins = [
        Version(specifier.version)
        for specifier in requirement.specifier
        if specifier.operator == "=="
    ]
    assert len(pins) == 1, f"Expected one exact pin for {requirement.name}"
    return pins[0]


def test_exported_versions_and_hashes_match_poetry_lock():
    lock = tomllib.loads((REPO_ROOT / "poetry.lock").read_text(encoding="utf-8"))
    for group, filename in [
        ("main", "requirements.txt"),
        ("dev", "requirements-dev.txt"),
    ]:
        expected = {
            (canonicalize_name(package["name"]), Version(package["version"])): {
                file["hash"] for file in package["files"]
            }
            for package in lock["package"]
            if group in package["groups"]
        }
        exported = {
            (canonicalize_name(req.name), _pinned_version(req)): hashes
            for req, hashes in _entries(REPO_ROOT / filename)
        }
        assert exported == expected


def test_install_manifests_pin_artifacts_by_sha256():
    for path in REPO_ROOT.glob("requirements*.txt"):
        for req, hashes in _entries(path):
            _pinned_version(req)
            assert hashes and all(
                re.fullmatch(r"sha256:[0-9a-f]{64}", value) for value in hashes
            ), (path.name, req.name)


def test_direct_dependencies_are_present_in_requirements_files():
    runtime_names, development_names = _poetry_dependency_names()
    runtime_requirements = _requirements(REPO_ROOT / "requirements.txt")
    development_requirements = _requirements(REPO_ROOT / "requirements-dev.txt")

    assert runtime_names <= runtime_requirements.keys()
    assert development_names <= (
        runtime_requirements.keys() | development_requirements.keys()
    )


def test_supported_python_range_matches_ci_matrix():
    config = tomllib.loads((REPO_ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    workflow = yaml.safe_load(
        (REPO_ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
    )

    assert config["tool"]["poetry"]["dependencies"]["python"] == ">=3.11,<3.15"
    assert workflow["jobs"]["test"]["strategy"]["matrix"]["python-version"] == [
        "3.11",
        "3.12",
        "3.13",
        "3.14",
    ]


def test_export_uses_modern_numpy_release():
    numpy_requirement = _requirements(REPO_ROOT / "requirements.txt")["numpy"]

    assert _pinned_version(numpy_requirement) >= Version("2.0")


def test_typing_extensions_range_supports_semantic_kernel():
    typing_requirement = _requirements(REPO_ROOT / "requirements.txt")[
        "typing-extensions"
    ]

    assert _pinned_version(typing_requirement) >= Version("4.15.0")


def test_ai_sdk_exports_are_on_current_compatible_generations():
    requirements = _requirements(REPO_ROOT / "requirements.txt")

    assert Version("2.25") <= _pinned_version(requirements["openai"]) < Version("3")
    assert _pinned_version(requirements["semantic-kernel"]) >= Version("1.44.1")
    assert _pinned_version(requirements["agent-framework-core"]) >= Version("1.16.0")
    assert _pinned_version(requirements["agent-framework-openai"]) >= Version("1.14.1")


def test_agent_framework_provider_exports_match_runtime_support():
    runtime = _requirements(REPO_ROOT / "requirements.txt")
    development = _requirements(REPO_ROOT / "requirements-dev.txt")

    assert "agent-framework-anthropic" in runtime
    assert "agent-framework-ollama" not in runtime
    assert "agent-framework-ollama" in development


def test_runtime_export_preserves_required_extras():
    requirements = _requirements(REPO_ROOT / "requirements.txt")

    assert requirements["az-ai-healthcheck"].extras == {"vision"}
    assert requirements["pyjwt"].extras == {"crypto"}
