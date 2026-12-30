"""Tests of this repo's own setup: skills layout, ignore rule, APM pin, tasks, LID gate and hook."""

from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import subprocess
import tarfile
import tomllib
from dataclasses import dataclass
from typing import TYPE_CHECKING, Any

import pytest
import yaml

from tests.support import (
    OWN_RENOVATE,
    REPO_ROOT,
    files_git_would_track,
    git,
    git_repo,
    load_workflow,
    own_renovate_config,
    renovate_log,
    require_tool,
)

if TYPE_CHECKING:
    from pathlib import Path

SKILLS = REPO_ROOT / "skills"
CLAUDE_SKILLS = REPO_ROOT / ".claude" / "skills"
AGENTS_SKILLS = REPO_ROOT / ".agents" / "skills"
SKILL_DIRS = (".claude/skills", ".agents/skills")
APM_YML = REPO_ROOT / "apm.yml"
APM_LOCK = REPO_ROOT / "apm.lock.yaml"
MISE_TOML = REPO_ROOT / "mise.toml"
GITIGNORE = REPO_ROOT / ".gitignore"
AGENTS_MD = REPO_ROOT / "AGENTS.md"
HOOK = REPO_ROOT / ".claude" / "hooks" / "session-start.sh"
SETTINGS = REPO_ROOT / ".claude" / "settings.json"
WORKFLOWS = REPO_ROOT / ".github" / "workflows"

LID_DEPENDENCY = re.compile(r"jszmajda/lid/plugins/linked-intent-dev#v\d+\.\d+\.\d+")
DEPLOYED_SKILL = re.compile(r"\.claude/skills/([^/]+)")
EXACT_VERSION = re.compile(r"\d+\.\d+\.\d+")


# --- Shared readers ------------------------------------------------------------------------


def own_skills(root: Path = REPO_ROOT) -> list[str]:
    """Return the names of the skills developed in a repo: directories of `skills/` with a SKILL.md.

    Args:
        root: The repo root.

    Returns:
        The skill names, sorted.
    """
    skills = root / "skills"
    return sorted(p.name for p in skills.iterdir() if (p / "SKILL.md").is_file())


def lid_entries(lock: dict[str, Any]) -> list[dict[str, Any]]:
    """Return the lock file's entries for LID's linked-intent-dev package.

    Args:
        lock: A parsed `apm.lock.yaml`.

    Returns:
        Every matching entry.
    """
    return [
        entry
        for entry in lock.get("dependencies") or []
        if entry.get("repo_url") == "jszmajda/lid"
        and entry.get("virtual_path") == "plugins/linked-intent-dev"
    ]


def lid_skills(lock: dict[str, Any]) -> list[str]:
    """Return the names of the skills LID's lock entry deploys.

    Args:
        lock: A parsed `apm.lock.yaml` with exactly one LID entry.

    Returns:
        The skill names, sorted.
    """
    (entry,) = lid_entries(lock)
    names = (DEPLOYED_SKILL.fullmatch(path) for path in entry.get("deployed_files", []))
    return sorted(match.group(1) for match in names if match)


def _lock() -> dict[str, Any]:
    """Parse this repo's `apm.lock.yaml`."""
    return yaml.safe_load(APM_LOCK.read_text())


def _mise() -> dict[str, Any]:
    """Parse this repo's `mise.toml`."""
    return tomllib.loads(MISE_TOML.read_text())


def _mise_version() -> str:
    """Return the hook's `MISE_VERSION`."""
    match = re.search(r"^MISE_VERSION=(\S+)$", HOOK.read_text(), flags=re.MULTILINE)
    assert match, f"{HOOK.relative_to(REPO_ROOT)} has no MISE_VERSION= line"
    version = match.group(1)
    assert isinstance(version, str)
    return version


def _mise_action_steps() -> list[tuple[str, dict[str, Any]]]:
    """Return each workflow step that uses jdx/mise-action, with its workflow's file name."""
    steps = []
    for path in sorted(WORKFLOWS.glob("*.yml")):
        for job in load_workflow(path)["jobs"].values():
            steps.extend(
                (path.name, step)
                for step in job.get("steps", [])
                if str(step.get("uses", "")).startswith("jdx/mise-action@")
            )
    return steps


# --- Layout ----------------------------------------------------------------------------------


def _install_hint(link: Path, lid: list[str]) -> str:
    """Return the advice to install the skills, for a dangling link that would mend.

    Args:
        link: The dangling link.
        lid: The names of the skills LID's package deploys.

    Returns:
        The advice, or nothing for a link the `skills` task doesn't make.
    """
    made_by_task = link.name in lid and str(link.readlink()) == f"../../.claude/skills/{link.name}"
    return "; run `mise run skills`" if made_by_task else ""


def layout_problems(root: Path, own: list[str], lid: list[str]) -> list[str]:
    """Return each way a repo's skill directories differ from the layout the specs require.

    Args:
        root: The repo root.
        own: The names of the skills developed in the repo.
        lid: The names of the skills LID's package deploys.

    Returns:
        One message per problem; empty when the layout is right.
    """
    claude, agents = root / ".claude" / "skills", root / ".agents" / "skills"
    problems = [
        f"{d.relative_to(root)} must be a real directory, not a link or missing"
        for d in (claude, agents)
        if d.is_symlink() or not d.is_dir()
    ]
    if problems:
        return problems
    problems.extend(
        f"{name} is the name of both a skill in skills/ and one of LID's skills"
        for name in sorted(set(own) & set(lid))
    )
    wanted_claude = {name: f"../../skills/{name}" for name in own}
    wanted_agents = {name: f"../../.claude/skills/{name}" for name in lid}
    wanted_agents.update({name: f"../../skills/{name}" for name in own})
    for directory, wanted in ((claude, wanted_claude), (agents, wanted_agents)):
        for name, target in wanted.items():
            link = directory / name
            made_by_task = directory == agents and name not in own
            if not os.path.lexists(link):
                fix = "run `mise run skills`" if made_by_task else f"link it to {target}"
                problems.append(f"{link.relative_to(root)} is missing: {fix}")
            elif not link.is_symlink():
                problems.append(f"{link.relative_to(root)} isn't a link to {target}")
            elif str(link.readlink()) != target:
                problems.append(
                    f"{link.relative_to(root)} points to {link.readlink()}, not {target}"
                )
    for entry in sorted(claude.iterdir()):
        installed = entry.name in lid and entry.is_dir() and not entry.is_symlink()
        if entry.name not in wanted_claude and not installed:
            problems.append(f"{entry.relative_to(root)} is unexpected: delete it")
    problems.extend(
        f"{entry.relative_to(root)} is unexpected: delete it"
        for entry in sorted(agents.iterdir())
        if entry.name not in wanted_agents
    )
    problems.extend(
        f"{entry.relative_to(root)} doesn't resolve to a directory{_install_hint(entry, lid)}"
        for directory in (claude, agents)
        for entry in sorted(directory.iterdir())
        if entry.is_symlink() and not entry.is_dir()
    )
    return problems


# @spec SETUP-LAYOUT-001
def test_claude_skills_is_a_real_directory() -> None:
    """Installed skills sit beside the links as real files."""
    assert CLAUDE_SKILLS.is_dir()
    assert not CLAUDE_SKILLS.is_symlink()


# @spec SETUP-LAYOUT-002
def test_agents_skills_is_a_real_directory() -> None:
    """A skill can be offered to other agents without offering it to Claude Code."""
    assert AGENTS_SKILLS.is_dir()
    assert not AGENTS_SKILLS.is_symlink()


# @spec SETUP-LAYOUT-003, SETUP-LAYOUT-004, SETUP-LAYOUT-005, SETUP-LAYOUT-006, SETUP-LAYOUT-007
# @spec SETUP-LAYOUT-010
def test_skills_layout() -> None:
    """Every agent here sees the skills developed here and LID's, and nothing else."""
    own, lid = own_skills(), lid_skills(_lock())
    assert own, "skills/ has no skill"
    assert lid, "apm.lock.yaml's LID entry deploys no skill"
    problems = layout_problems(REPO_ROOT, own, lid)
    assert not problems, "\n".join(problems)


def _layout_fixture(root: Path, *, claude: dict[str, str], agents: dict[str, str]) -> Path:
    """Build a repo with one own skill `own`, LID skill `lid` installed, and the given links.

    Args:
        root: The directory to build in.
        claude: Link targets in `.claude/skills/`, by name.
        agents: Link targets in `.agents/skills/`, by name.

    Returns:
        `root`.
    """
    (root / "skills" / "own").mkdir(parents=True)
    (root / "skills" / "own" / "SKILL.md").write_text("---\nname: own\n---\n")
    (root / ".claude" / "skills" / "lid").mkdir(parents=True)
    (root / ".agents" / "skills").mkdir(parents=True)
    for base, links in (
        (root / ".claude" / "skills", claude),
        (root / ".agents" / "skills", agents),
    ):
        for name, target in links.items():
            (base / name).symlink_to(target)
    return root


GOOD_CLAUDE = {"own": "../../skills/own"}
GOOD_AGENTS = {"own": "../../skills/own", "lid": "../../.claude/skills/lid"}


def test_good_layout_fixture_passes(tmp_path: Path) -> None:
    """The fixture the layout tests break is itself a correct layout."""
    root = _layout_fixture(tmp_path, claude=GOOD_CLAUDE, agents=GOOD_AGENTS)
    assert layout_problems(root, ["own"], ["lid"]) == []


# @spec SETUP-LAYOUT-008
@pytest.mark.parametrize("directory", [".claude/skills", ".agents/skills"])
def test_dangling_own_link_is_named(tmp_path: Path, directory: str) -> None:
    """A link to a skill developed here isn't the install task's to fix, so no message says so."""
    root = _layout_fixture(tmp_path, claude=GOOD_CLAUDE, agents=GOOD_AGENTS)
    (root / "skills" / "own" / "SKILL.md").unlink()
    (root / "skills" / "own").rmdir()
    problems = layout_problems(root, ["own"], ["lid"])
    assert any(f"{directory}/own doesn't resolve" in p for p in problems), problems
    assert not any("mise run skills" in p for p in problems), problems


# @spec SETUP-LAYOUT-008, SETUP-LAYOUT-014
def test_uninstalled_lid_skill_says_to_install(tmp_path: Path) -> None:
    """A LID link whose skill isn't installed points the reader at the install task."""
    root = _layout_fixture(tmp_path, claude=GOOD_CLAUDE, agents=GOOD_AGENTS)
    (root / ".claude" / "skills" / "lid").rmdir()
    problems = layout_problems(root, ["own"], ["lid"])
    named = [p for p in problems if ".agents/skills/lid" in p]
    assert any("doesn't resolve" in p and "mise run skills" in p for p in named), problems


# @spec SETUP-LAYOUT-014
@pytest.mark.parametrize("installed", [True, False], ids=["installed", "fresh-checkout"])
def test_missing_lid_link_says_to_install(tmp_path: Path, *, installed: bool) -> None:
    """A checkout where the install task never ran is told to run it."""
    root = _layout_fixture(tmp_path, claude=GOOD_CLAUDE, agents={"own": GOOD_AGENTS["own"]})
    if not installed:
        (root / ".claude" / "skills" / "lid").rmdir()
    problems = layout_problems(root, ["own"], ["lid"])
    assert any(".agents/skills/lid" in p and "mise run skills" in p for p in problems), problems


# @spec SETUP-LAYOUT-009
@pytest.mark.parametrize("kind", ["link", "directory"])
def test_wrong_entry_for_a_lid_skill_is_only_named(tmp_path: Path, kind: str) -> None:
    """The install task leaves an entry it didn't make, so running it again wouldn't help."""
    agents = {"own": GOOD_AGENTS["own"]}
    if kind == "link":
        agents["lid"] = "../../skills/own"
    root = _layout_fixture(tmp_path, claude=GOOD_CLAUDE, agents=agents)
    if kind == "directory":
        (root / ".agents" / "skills" / "lid").mkdir()
    problems = layout_problems(root, ["own"], ["lid"])
    assert any(".agents/skills/lid" in p for p in problems), problems
    assert not any("mise run skills" in p for p in problems), problems


# @spec SETUP-LAYOUT-009
@pytest.mark.parametrize(
    ("claude", "agents", "named"),
    [
        ({}, GOOD_AGENTS, ".claude/skills/own"),
        ({"own": "../skills/own"}, GOOD_AGENTS, ".claude/skills/own"),
        (GOOD_CLAUDE, {"lid": "../../.claude/skills/lid"}, ".agents/skills/own"),
        (GOOD_CLAUDE, {"own": "../../skills/own"}, ".agents/skills/lid"),
        (GOOD_CLAUDE, {**GOOD_AGENTS, "own": "../skills/own"}, ".agents/skills/own"),
        ({**GOOD_CLAUDE, "extra": "../../skills/own"}, GOOD_AGENTS, ".claude/skills/extra"),
        (GOOD_CLAUDE, {**GOOD_AGENTS, "extra": "../../skills/own"}, ".agents/skills/extra"),
    ],
    ids=[
        "missing-claude-own",
        "wrong-claude-target",
        "missing-agents-own",
        "missing-agents-lid",
        "wrong-agents-target",
        "extra-claude",
        "extra-agents",
    ],
)
def test_layout_problem_is_named(
    tmp_path: Path, claude: dict[str, str], agents: dict[str, str], named: str
) -> None:
    """Each missing, mistargeted or extra link is reported by its path."""
    root = _layout_fixture(tmp_path, claude=claude, agents=agents)
    problems = layout_problems(root, ["own"], ["lid"])
    assert any(named in p for p in problems), problems


# @spec SETUP-LAYOUT-009
def test_every_unexpected_entry_is_named(tmp_path: Path) -> None:
    """A leftover skill, a link in place of an installed skill and a stray file are all named."""
    root = _layout_fixture(tmp_path, claude=GOOD_CLAUDE, agents=GOOD_AGENTS)
    claude = root / ".claude" / "skills"
    (claude / "dropped").mkdir()
    (claude / "lid").rmdir()
    (claude / "lid").symlink_to("../../skills/own")
    (root / ".agents" / "skills" / "notes.txt").write_text("x\n")
    problems = "\n".join(layout_problems(root, ["own"], ["lid"]))
    for named in (".claude/skills/dropped", ".claude/skills/lid", ".agents/skills/notes.txt"):
        assert named in problems, problems


# @spec SETUP-LAYOUT-010
def test_name_clash_is_named(tmp_path: Path) -> None:
    """A skill developed here can't share a name with one of LID's."""
    root = _layout_fixture(tmp_path, claude=GOOD_CLAUDE, agents=GOOD_AGENTS)
    problems = layout_problems(root, ["own", "lid"], ["lid"])
    assert any("lid is the name of both" in p for p in problems), problems


# --- Rule links ------------------------------------------------------------------------------


def skills_with_rules(root: Path = REPO_ROOT) -> list[str]:
    """Return the names of the skills developed in a repo that ship a `rules/` folder.

    Args:
        root: The repo root.

    Returns:
        The skill names, sorted.
    """
    return [name for name in own_skills(root) if (root / "skills" / name / "rules").is_dir()]


def rule_link_problems(root: Path) -> list[str]:
    """Return each way a repo's links in `.claude/rules/` differ from the specs.

    Args:
        root: The repo root.

    Returns:
        One message per problem; empty when every link is right.
    """
    rules = root / ".claude" / "rules"
    if rules.is_symlink() or not rules.is_dir():
        return [".claude/rules must be a real directory, not a link or missing"]
    problems = []
    for name in skills_with_rules(root):
        link, target = rules / name, f"../../skills/{name}/rules"
        if not link.is_symlink():
            problems.append(f".claude/rules/{name} is missing or not a link: link it to {target}")
        elif str(link.readlink()) != target:
            problems.append(f".claude/rules/{name} points to {link.readlink()}, not {target}")
    problems += [
        f".claude/rules/{entry.name} doesn't resolve: {entry.readlink()} doesn't exist"
        for entry in sorted(rules.iterdir())
        if entry.is_symlink() and not entry.exists()
    ]
    return problems


def _rule_link_fixture(root: Path, links: dict[str, str]) -> Path:
    """Build a repo with two skills that ship rules, `core` and `search`, and one that doesn't.

    Args:
        root: The directory to build in.
        links: The links to make in `.claude/rules/`, each name mapped to its target.

    Returns:
        `root`.
    """
    for name in ("core", "plain", "search"):
        (root / "skills" / name).mkdir(parents=True)
        (root / "skills" / name / "SKILL.md").write_text("x\n")
    for name in ("core", "search"):
        (root / "skills" / name / "rules").mkdir()
    (root / ".claude" / "rules").mkdir(parents=True)
    for name, target in links.items():
        (root / ".claude" / "rules" / name).symlink_to(target)
    return root


GOOD_RULE_LINKS = {
    "core": "../../skills/core/rules",
    "search": "../../skills/search/rules",
}


# @spec SETUP-LAYOUT-011
def test_rule_links_load_the_skills_rules() -> None:
    """This repo's sessions load the rule files its own skills ship."""
    problems = rule_link_problems(REPO_ROOT)
    assert not problems, "\n".join(problems)


def test_good_rule_link_fixture_passes(tmp_path: Path) -> None:
    """The fixture the rule-link tests break has only correct links."""
    assert rule_link_problems(_rule_link_fixture(tmp_path, GOOD_RULE_LINKS)) == []


# @spec SETUP-LAYOUT-012
@pytest.mark.parametrize(
    ("target", "wrong"),
    [
        (None, "is missing"),
        ("../../skills/search", "points to ../../skills/search,"),
        ("../../skills/search/gone", "points to"),
        ("../../skills/core/rules", "points to"),
    ],
    ids=["missing", "wrong-target", "dangling", "other-skill"],
)
def test_rule_link_problem_is_named(tmp_path: Path, target: str | None, wrong: str) -> None:
    """A missing or mistargeted link is reported by its path, and the right one isn't."""
    links = {name: link for name, link in GOOD_RULE_LINKS.items() if name != "search"}
    if target is not None:
        links["search"] = target
    problems = rule_link_problems(_rule_link_fixture(tmp_path, links))
    assert any(".claude/rules/search " in p and wrong in p for p in problems), problems
    assert not any(".claude/rules/core " in p for p in problems), problems


# @spec SETUP-LAYOUT-012
def test_dangling_rule_link_is_named(tmp_path: Path) -> None:
    """A link left behind by a skill that no longer ships rules is reported as not resolving."""
    root = _rule_link_fixture(tmp_path, GOOD_RULE_LINKS)
    (root / "skills" / "search" / "rules").rmdir()
    problems = rule_link_problems(root)
    assert any(".claude/rules/search " in p and "doesn't resolve" in p for p in problems), problems


# @spec SETUP-LAYOUT-012
def test_other_rule_entries_are_allowed(tmp_path: Path) -> None:
    """A repo's own rule files, and links of its own that resolve, aren't problems."""
    root = _rule_link_fixture(tmp_path, GOOD_RULE_LINKS)
    (root / "shared.md").write_text("x\n")
    (root / ".claude" / "rules" / "own.md").write_text("x\n")
    (root / ".claude" / "rules" / "shared.md").symlink_to("../../shared.md")
    assert rule_link_problems(root) == []


# @spec SETUP-LAYOUT-011
def test_rules_directory_must_be_real(tmp_path: Path) -> None:
    """A linked `.claude/rules/` would make every rule file in it come from elsewhere."""
    (tmp_path / "elsewhere").mkdir()
    (tmp_path / ".claude").mkdir()
    (tmp_path / ".claude" / "rules").symlink_to("../elsewhere")
    assert rule_link_problems(tmp_path) == [
        ".claude/rules must be a real directory, not a link or missing"
    ]


# --- Ignore rule -----------------------------------------------------------------------------


def _ignored(path: str) -> bool:
    """Whether `.gitignore`'s rules ignore `path`, whether or not git tracks it.

    Args:
        path: A path relative to the repo root.

    Returns:
        True when a rule ignores it.
    """
    completed = subprocess.run(  # noqa: S603
        ["git", "check-ignore", "-q", "--no-index", path],  # noqa: S607
        cwd=REPO_ROOT,
        check=False,
    )
    assert completed.returncode in {0, 1}, f"git check-ignore failed on {path}"
    return completed.returncode == 0


# @spec SETUP-IGNORE-001
def test_apm_cache_is_ignored() -> None:
    """APM's download cache never reaches a commit."""
    assert _ignored("apm_modules/jszmajda/lid")


# @spec SETUP-IGNORE-002
@pytest.mark.parametrize("directory", SKILL_DIRS)
def test_installed_lid_skills_are_ignored(directory: str) -> None:
    """Installed skills and their links are rebuilt from the lock file, so they're not committed."""
    names = lid_skills(_lock())
    assert names
    assert [name for name in names if not _ignored(f"{directory}/{name}")] == []


# @spec SETUP-IGNORE-003
@pytest.mark.parametrize("directory", SKILL_DIRS)
def test_own_skill_links_are_not_ignored(directory: str) -> None:
    """The links to skills developed here are committed."""
    names = own_skills()
    assert names
    assert [name for name in names if _ignored(f"{directory}/{name}")] == []


# @spec SETUP-IGNORE-005
@pytest.mark.parametrize("directory", SKILL_DIRS)
@pytest.mark.parametrize("name", ["a-later-lid-skill", ".hidden", "delivery-loop-2"])
def test_any_other_skill_entry_is_ignored(directory: str, name: str) -> None:
    """A skill a later LID release adds needs no edit to `.gitignore`."""
    assert _ignored(f"{directory}/{name}")


# @spec SETUP-LAYOUT-013
def test_rule_link_is_not_ignored() -> None:
    """The rule links are committed, so a fresh clone loads the skills' rules."""
    names = skills_with_rules()
    assert names
    assert [name for name in names if _ignored(f".claude/rules/{name}")] == []


# @spec SETUP-IGNORE-004
def test_every_negation_names_an_own_skill() -> None:
    """A stale `!` line can't let an installed skill of the same name into a commit."""
    prefixes = tuple(f"!/{directory}/" for directory in SKILL_DIRS)
    allowed = {f"{prefix}{name}" for prefix in prefixes for name in own_skills()}
    negations = [line for line in GITIGNORE.read_text().splitlines() if line.startswith(prefixes)]
    assert [line for line in negations if line not in allowed] == []


# --- Package ---------------------------------------------------------------------------------


def package_files() -> list[str]:
    """The files this repo's package holds: what a commit of the whole working tree would."""
    return [name for name in files_git_would_track() if os.path.lexists(REPO_ROOT / name)]


def package_link_problems(root: Path, files: list[str]) -> list[str]:
    """Return each link among a package's files that a commit of those files would leave broken.

    Args:
        root: The directory the files are in.
        files: The files' paths relative to `root`.

    Returns:
        One message per link; empty when every link leads to one of the files, or to a directory
        that holds one.
    """
    top = root.resolve()
    reachable = {top}
    for name in files:
        path = top / name
        reachable.update([path, *(parent for parent in path.parents if parent != top)])
    problems = []
    for name in files:
        link = top / name
        if not link.is_symlink():
            continue
        target = link.readlink()
        if target.is_absolute():
            problems.append(f"{name} points to {target}, which isn't relative")
        elif link.resolve() not in reachable or not link.resolve().is_relative_to(top):
            problems.append(f"{name} points to {target}, which isn't in the package")
    return problems


# @spec SETUP-PKG-001
def test_package_files_are_what_a_commit_would_hold(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The checks see an unstaged file and a dangling link, but no deleted or ignored file."""
    files = {"kept": "x\n", "deleted": "x\n", ".gitignore": "ignored\n"}
    root = git_repo(tmp_path / "repo", files, {"dangling": "nowhere"})
    (root / "deleted").unlink()
    (root / "new").write_text("x\n")
    (root / "ignored").write_text("x\n")
    monkeypatch.setattr("tests.support.REPO_ROOT", root)
    monkeypatch.setitem(globals(), "REPO_ROOT", root)
    assert package_files() == [".gitignore", "dangling", "kept", "new"]


# @spec SETUP-PKG-001
def test_package_links_stay_inside_the_package() -> None:
    """APM refuses a package that commits a link to something its commit doesn't hold."""
    files = package_files()
    assert any((REPO_ROOT / name).is_symlink() for name in files)
    problems = package_link_problems(REPO_ROOT, files)
    assert not problems, "\n".join(problems)


# @spec SETUP-PKG-001
@pytest.mark.parametrize(
    ("target", "problem"),
    [
        ("kept/file.txt", None),
        ("kept", None),
        ("through/file.txt", None),
        ("ignored", "isn't in the package"),
        ("ignored/file.txt", "isn't in the package"),
        ("gone", "isn't in the package"),
        ("..", "isn't in the package"),
        ("/etc", "isn't relative"),
    ],
)
def test_package_link_problem_is_named(tmp_path: Path, target: str, problem: str | None) -> None:
    """Only a relative link that ends at a file of the package, or a directory of one, passes."""
    root = tmp_path / "package"
    for directory in ("kept", "ignored"):
        (root / directory).mkdir(parents=True)
        (root / directory / "file.txt").write_text("x\n")
    (root / "through").symlink_to("kept")
    (root / "link").symlink_to(target)
    problems = package_link_problems(root, ["kept/file.txt", "link", "through"])
    if problem is None:
        assert problems == []
    else:
        (message,) = problems
        assert message.startswith("link points to")
        assert problem in message


@pytest.mark.network
# @spec SETUP-PKG-002
def test_package_installs_as_a_consumer_would(tmp_path: Path) -> None:
    """The pinned APM installs a commit of this package, and every skill it promises, elsewhere."""
    apm = require_tool("apm")
    package, consumer, home = (tmp_path / name for name in ("package", "consumer", "home"))
    for name in package_files():
        (package / name).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(REPO_ROOT / name, package / name, follow_symlinks=False)
    identity = ("-c", "user.name=t", "-c", "user.email=t@example.com")
    for args in (("init", "-q"), ("add", "-A", "-f"), (*identity, "commit", "-qm", "package")):
        done = git(package, *args)
        assert done.returncode == 0, done.stderr
    commit = git(package, "rev-parse", "HEAD").stdout.strip()

    # APM takes no file:// dependency, so git is told to find the GitHub repo in the local one.
    repo = "jmbowman/agentic_development"
    home.mkdir()
    (home / "gitconfig").write_text(
        f'[url "file://{package}/.git"]\n'
        f"\tinsteadOf = https://github.com/{repo}.git\n"
        f"\tinsteadOf = https://github.com/{repo}\n"
        '[protocol "file"]\n\tallow = always\n'
    )
    consumer.mkdir()
    manifest = {
        "name": "consumer",
        "version": "0.0.0",
        "targets": ["claude"],
        "dependencies": {"apm": [f"{repo}#{commit}"]},
    }
    (consumer / "apm.yml").write_text(yaml.safe_dump(manifest))
    env = {
        "PATH": os.environ["PATH"],
        "HOME": str(home),
        "GIT_CONFIG_GLOBAL": str(home / "gitconfig"),
        "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_TERMINAL_PROMPT": "0",
    }

    def run_apm(option: str) -> str:
        """Run APM in the consumer, and return what it prints."""
        done = subprocess.run(  # noqa: S603
            [apm, option],
            cwd=consumer,
            env=env,
            capture_output=True,
            text=True,
            check=False,
            timeout=120,
        )
        output = done.stdout + done.stderr
        assert done.returncode == 0, output
        return output

    pin = _mise()["tools"]["apm"]
    assert f"version {pin} " in run_apm("--version"), "run the tests through `mise run test`"
    run_apm("install")
    lock = yaml.safe_load((consumer / "apm.lock.yaml").read_text())
    assert commit in {entry.get("resolved_commit") for entry in lock["dependencies"]}
    skills = consumer / ".claude" / "skills"
    wanted = sorted([*own_skills(), *lid_skills(_lock())])
    assert sorted(path.parent.name for path in skills.glob("*/SKILL.md")) == wanted


# --- APM pin ---------------------------------------------------------------------------------


# @spec SETUP-APM-001
def test_apm_deploys_only_for_claude() -> None:
    """APM writes one copy of each skill, under `.claude/skills/`."""
    assert yaml.safe_load(APM_YML.read_text())["targets"] == ["claude"]


# @spec SETUP-APM-002
def test_apm_pins_only_lid_at_a_release_tag() -> None:
    """The manifest pins LID's core plugin at a release, and nothing else."""
    dependencies = yaml.safe_load(APM_YML.read_text())["dependencies"]
    assert {key: value for key, value in dependencies.items() if key != "apm" and value} == {}
    (dependency,) = dependencies["apm"]
    assert isinstance(dependency, str)
    assert LID_DEPENDENCY.fullmatch(dependency), dependency


# @spec SETUP-APM-003
def test_apm_tool_is_pinned_exactly() -> None:
    """Every install uses the same APM release."""
    pin = _mise()["tools"]["apm"]
    version = pin.get("version") if isinstance(pin, dict) else pin
    assert isinstance(version, str)
    assert EXACT_VERSION.fullmatch(version), version


# @spec SETUP-APM-004
def test_apm_tool_is_pinned_below_native_plugins() -> None:
    """APM 0.37 installs LID as a native plugin, which doesn't load in worktrees or `claude -p`."""
    pin = _mise()["tools"]["apm"]
    version = pin.get("version") if isinstance(pin, dict) else pin
    assert isinstance(version, str)
    assert EXACT_VERSION.fullmatch(version), version
    assert tuple(int(part) for part in version.split(".")) < (0, 37, 0), version


# @spec SETUP-APM-005
def test_renovate_holds_apm_below_native_plugins() -> None:
    """Renovate offers no APM release that would install LID as a native plugin."""
    rules = json.loads(OWN_RENOVATE.read_text()).get("packageRules", [])
    assert any(
        rule.get("matchManagers") == ["mise"]
        and rule.get("matchDepNames") == ["apm"]
        and rule.get("allowedVersions") == "<0.37.0"
        for rule in rules
    ), "no package rule in .github/renovate.json holds the mise apm tool below 0.37.0"


# --- Tasks -----------------------------------------------------------------------------------


# @spec SETUP-TASK-001
def test_skills_task_installs_from_the_lock() -> None:
    """The install task deploys exactly what the lock file records, from the repo root."""
    task = _mise()["tasks"]["skills"]
    assert task["run"][0] == "apm install --frozen"
    assert task.get("dir", "{{config_root}}") == "{{config_root}}"


# POSIX.1-2024 utilities a small script about links could want. The task runs with these and a stub
# `apm` alone on PATH, so one that called Python, or another pinned tool, would fail.
POSIX_UTILITIES = ("basename", "dirname", "find", "ln", "ls", "mkdir", "readlink", "rm", "test")


def _system_utility(name: str) -> str:
    """Return the system's own copy of a utility, past any wrapper earlier on PATH.

    A wrapper that looks its command up on PATH would find itself on the task's.
    """
    path = shutil.which(name, path=os.defpath)
    assert path is not None, f"{name} isn't in {os.defpath}"
    return path


@dataclass
class SkillsTask:
    """A directory laid out as this repo is after an install, to run the `skills` task's script in.

    Attributes:
        root: The directory, with skill `own` developed in it and skill `lid` installed.
        bin: The only directory on the script's PATH.
    """

    root: Path
    bin: Path

    @property
    def agents(self) -> Path:
        """The directory the task makes links in."""
        return self.root / ".agents" / "skills"

    def install(self, name: str) -> None:
        """Put an installed skill where APM would.

        Args:
            name: The skill's name.
        """
        skill = self.root / ".claude" / "skills" / name
        skill.mkdir()
        (skill / "SKILL.md").write_text(f"---\nname: {name}\n---\n")

    def stub(self, name: str, script: str) -> None:
        """Put a shell script on the task's PATH in place of a command.

        Args:
            name: The command's name.
            script: The script's body.
        """
        path = self.bin / name
        path.unlink(missing_ok=True)
        path.write_text(f"#!/bin/sh\n{script}\n")
        path.chmod(0o755)

    def run(self) -> subprocess.CompletedProcess[str]:
        """Run the task's commands in order, as mise does, stopping at the first that fails."""
        done = None
        for command in _mise()["tasks"]["skills"]["run"]:
            done = subprocess.run(  # noqa: S603
                ["/bin/sh", "-o", "errexit", "-c", command],
                cwd=self.root,
                env={"PATH": str(self.bin)},
                capture_output=True,
                text=True,
                check=False,
                timeout=30,
            )
            if done.returncode != 0:
                break
        assert done is not None, "the skills task runs nothing"
        return done

    def links(self) -> dict[str, str]:
        """Return the target of each link in `.agents/skills/`, by name."""
        return {p.name: str(p.readlink()) for p in self.agents.iterdir() if p.is_symlink()}


@pytest.fixture
def skills_task(tmp_path: Path) -> SkillsTask:
    """A repo whose own skill is linked, with one installed skill that isn't linked yet."""
    root = _layout_fixture(
        tmp_path / "repo", claude=GOOD_CLAUDE, agents={"own": GOOD_AGENTS["own"]}
    )
    (root / ".claude" / "skills" / "lid" / "SKILL.md").write_text("---\nname: lid\n---\n")
    task = SkillsTask(root, tmp_path / "bin")
    task.bin.mkdir()
    for name in POSIX_UTILITIES:
        (task.bin / name).symlink_to(_system_utility(name))
    task.stub("apm", 'test "$*" = "install --frozen"')
    return task


# @spec SETUP-TASK-006, SETUP-TASK-009
def test_skills_task_links_each_installed_skill(skills_task: SkillsTask) -> None:
    """Other agents see every skill the install deployed, under the layout the tests require."""
    skills_task.install("second skill")
    done = skills_task.run()
    assert done.returncode == 0, done.stderr
    assert skills_task.links() == {
        **GOOD_AGENTS,
        "second skill": "../../.claude/skills/second skill",
    }
    assert layout_problems(skills_task.root, ["own"], ["lid", "second skill"]) == []


# @spec SETUP-TASK-005
def test_skills_task_removes_the_link_of_a_dropped_skill(skills_task: SkillsTask) -> None:
    """Once a dropped skill's directory is gone, its link goes too."""
    (skills_task.agents / "dropped").symlink_to("../../.claude/skills/dropped")
    (skills_task.agents / "renamed").symlink_to("../../.claude/skills/dropped")
    done = skills_task.run()
    assert done.returncode == 0, done.stderr
    assert skills_task.links() == GOOD_AGENTS


# @spec SETUP-TASK-006, SETUP-TASK-007
def test_skills_task_leaves_other_entries_alone(skills_task: SkillsTask) -> None:
    """The task never replaces what a person put in `.agents/skills/`, nor a link that is right."""
    for name in ("copied", "relinked", "filed"):
        skills_task.install(name)
    agents = skills_task.agents
    (agents / "lid").symlink_to(GOOD_AGENTS["lid"])
    (agents / "relinked").symlink_to("../../skills/gone")
    (agents / "copied").mkdir()
    (agents / "filed").write_text("x\n")
    (agents / "loose").symlink_to("../../skills/gone")
    (agents / "alias").symlink_to("../../.claude/skills/lid")
    (agents / "elsewhere").symlink_to("../../.claude/gone")
    claude = skills_task.root / ".claude" / "skills"
    (claude / "unlinked").symlink_to("../../skills/own")
    (claude / "notes.txt").write_text("x\n")

    def state() -> dict[str, tuple[int, int, int]]:
        """Each entry's inode, mode and change time."""
        stats = {path.name: path.lstat() for path in agents.iterdir()}
        return {name: (s.st_ino, s.st_mode, s.st_ctime_ns) for name, s in stats.items()}

    before = state()
    done = skills_task.run()
    assert done.returncode == 0, done.stderr
    assert state() == before
    assert list((agents / "copied").iterdir()) == []


# @spec SETUP-TASK-008
def test_skills_task_stops_when_the_install_fails(skills_task: SkillsTask) -> None:
    """A failed install fails the task and leaves the links as they were."""
    (skills_task.agents / "dropped").symlink_to("../../.claude/skills/dropped")
    before = skills_task.links()
    skills_task.stub("apm", "exit 3")
    assert skills_task.run().returncode != 0
    assert skills_task.links() == before


# @spec SETUP-TASK-008
@pytest.mark.parametrize("command", ["ln", "rm"])
def test_skills_task_fails_when_a_link_cannot_change(skills_task: SkillsTask, command: str) -> None:
    """A link that can't be made or removed fails the task, so a cloud session's hook reports it."""
    (skills_task.agents / "dropped").symlink_to("../../.claude/skills/dropped")
    skills_task.install("zz-last")
    skills_task.stub(command, "echo denied >&2; exit 1")
    done = skills_task.run()
    assert done.returncode != 0
    assert "denied" in done.stderr


# @spec SETUP-TASK-008
@pytest.mark.parametrize("command", ["ln", "rm"])
def test_skills_task_accepts_a_link_another_run_changed(
    skills_task: SkillsTask, command: str
) -> None:
    """Two sessions can run the task at once: whichever changes a link first, both succeed."""
    (skills_task.agents / "dropped").symlink_to("../../.claude/skills/dropped")
    real = _system_utility(command)
    skills_task.stub(command, f'"{real}" "$@"\n"{real}" "$@"\nexit 1')
    done = skills_task.run()
    assert done.returncode == 0, done.stderr
    assert skills_task.links() == GOOD_AGENTS
    installed = skills_task.root / ".claude" / "skills" / "lid"
    assert [path.name for path in installed.iterdir()] == ["SKILL.md"]


# @spec SETUP-TASK-002
def test_setup_installs_tools_then_skills_then_hooks() -> None:
    """A fresh clone gets its tools, then its skills, then its git hooks."""
    assert _mise()["tasks"]["setup"]["run"] == [
        "mise install",
        "mise run skills",
        "prek install -c .config/prek.toml",
    ]


# @spec SETUP-TASK-003
def test_tests_install_the_skills_first() -> None:
    """`mise run check` installs the skills its layout tests read, in CI and locally alike."""
    assert "skills" in _mise()["tasks"]["test"]["depends"]


# @spec SETUP-TASK-004
def test_tests_run_in_parallel() -> None:
    """The suite runs across every CPU, locally and in CI, through pytest-xdist."""
    assert _mise()["tasks"]["test"]["run"] == "uv run --locked pytest -n auto"


# --- LID version gate ------------------------------------------------------------------------


def lid_version_problems(agents_md: str, lock: dict[str, Any]) -> list[str]:
    """Return why the instruction file's LID version disagrees with the locked LID package.

    Args:
        agents_md: The text of `AGENTS.md`.
        lock: A parsed `apm.lock.yaml`.

    Returns:
        One message per problem; empty when the versions agree.
    """
    entries = lid_entries(lock)
    if len(entries) != 1:
        return [f"apm.lock.yaml has {len(entries)} LID entries, not exactly one"]
    locked = entries[0].get("version")
    lines = agents_md.splitlines()
    starts = [i for i, line in enumerate(lines) if line == "## LID"]
    if len(starts) != 1:
        return [f"AGENTS.md has {len(starts)} `## LID` blocks, not exactly one"]
    block = []
    for line in lines[starts[0] + 1 :]:
        if line.startswith("#"):
            break
        block.append(line)
    versions = [
        line.removeprefix("- Version:").strip() for line in block if line.startswith("- Version:")
    ]
    if len(versions) != 1:
        return [f"AGENTS.md's `## LID` block has {len(versions)} `- Version:` bullets, not one"]
    recorded = versions[0]
    problems = unreadable_versions(recorded, locked)
    if problems or not isinstance(locked, str):
        return problems
    if major_minor(recorded) != major_minor(locked):
        return [
            (
                f"AGENTS.md records LID {recorded}, but apm.lock.yaml pins LID {locked}: "
                "run /update-lid"
            )
        ]
    return []


def unreadable_versions(recorded: str, locked: object) -> list[str]:
    """Return one message for each of the two LID versions that has no major.minor.

    Args:
        recorded: The `- Version:` bullet in `AGENTS.md`.
        locked: The `version` of LID's lock entry, as YAML parsed it.

    Returns:
        One message per unreadable version; empty when both are readable.
    """
    problems = []
    if major_minor(recorded) is None:
        problems.append(f"AGENTS.md's LID version {recorded!r} has no major.minor")
    if not isinstance(locked, str):
        problems.append(f"apm.lock.yaml's LID version {locked!r} isn't a string")
    elif major_minor(locked) is None:
        problems.append(f"apm.lock.yaml's LID version {locked!r} has no major.minor")
    return problems


MAJOR_MINOR = re.compile(r"([0-9]+)\.([0-9]+)(?:\.|\Z)")


def major_minor(version: str) -> str | None:
    """Return a version's first two dot-separated parts, as text, or None if it has none.

    Args:
        version: A version as written, such as `1.4.0`, `1.4` or `1.5.0-rc.1`.

    Returns:
        The major and minor parts (`1.4` for `1.4.0`); None for `v1.4.0`, `1` or `1.4-rc`.
    """
    match = MAJOR_MINOR.match(version)
    return f"{match[1]}.{match[2]}" if match else None


# @spec SETUP-GATE-001, SETUP-GATE-002, SETUP-GATE-003, SETUP-GATE-004, SETUP-GATE-005
def test_lid_version_matches_the_lock() -> None:
    """The docs conform to the LID release whose skills are installed."""
    problems = lid_version_problems(AGENTS_MD.read_text(), _lock())
    assert not problems, "\n".join(problems)


def _lid_lock(*versions: Any) -> dict[str, Any]:  # noqa: ANN401
    """Build a parsed lock file with one LID entry per version, beside an unrelated entry."""
    entries = [
        {"repo_url": "jszmajda/lid", "virtual_path": "plugins/linked-intent-dev", "version": v}
        for v in versions
    ]
    return {"dependencies": [{"repo_url": "jmbowman/agentic_development"}, *entries]}


GOOD_AGENTS_MD = "# Repo\n\n## LID\n- Mode: Full\n- Version: 1.4.0\n\n## Other\n- Version: 9.9.9\n"


def test_gate_passes_matching_versions() -> None:
    """Text after the next heading isn't part of the `## LID` block."""
    assert lid_version_problems(GOOD_AGENTS_MD, _lid_lock("1.4.0")) == []


# @spec SETUP-GATE-001
@pytest.mark.parametrize(
    ("recorded", "locked"),
    [("1.4.0", "1.4.5"), ("1.4", "1.4.5"), ("1.4.5", "1.4.0"), ("1.5.2", "1.5.0-rc.1")],
    ids=["patch-bump", "no-patch-part", "older-patch", "pre-release"],
)
def test_gate_passes_a_patch_difference(recorded: str, locked: str) -> None:
    """LID treats a patch difference as current, and so does the gate."""
    agents_md = GOOD_AGENTS_MD.replace("1.4.0", recorded)
    assert lid_version_problems(agents_md, _lid_lock(locked)) == []


# @spec SETUP-GATE-001
@pytest.mark.parametrize(
    ("recorded", "locked"),
    [
        ("1.4.0", "1.5.0"),
        ("1.4.0", "2.4.0"),
        ("1.4.0", "1.3.9"),
        ("1.4.0", "1.5.0-rc.1"),
        ("01.4.0", "1.4.1"),
        ("1.4.0", "1.40.0"),
    ],
    ids=["minor-bump", "major-bump", "bullet-newer", "pre-release", "as-text", "not-a-prefix"],
)
def test_gate_names_both_versions_and_the_walk(recorded: str, locked: str) -> None:
    """A minor or major difference fails, naming both versions as written and what to run."""
    agents_md = GOOD_AGENTS_MD.replace("1.4.0", recorded)
    (problem,) = lid_version_problems(agents_md, _lid_lock(locked))
    assert recorded in problem
    assert locked in problem
    assert "/update-lid" in problem


# @spec SETUP-GATE-005
@pytest.mark.parametrize("version", ["v1.4.0", "1", "1.4-rc", "1.x"], ids=str)
def test_gate_rejects_a_version_without_a_major_minor(version: str) -> None:
    """Two equal but unreadable versions still fail, naming the version."""
    agents_md = GOOD_AGENTS_MD.replace("1.4.0", version)
    problems = lid_version_problems(agents_md, _lid_lock(version))
    assert problems
    assert version in "\n".join(problems)


# @spec SETUP-GATE-005
def test_gate_names_each_unreadable_version() -> None:
    """One run shows every version that needs fixing."""
    agents_md = GOOD_AGENTS_MD.replace("1.4.0", "v1.4.0")
    report = "\n".join(lid_version_problems(agents_md, _lid_lock("x1.4")))
    assert "v1.4.0" in report
    assert "x1.4" in report


# @spec SETUP-GATE-005
@pytest.mark.parametrize(
    "locked", [1.4, None, "1.4\n"], ids=["yaml-number", "missing", "trailing-newline"]
)
def test_gate_needs_a_readable_lock_version(locked: float | str | None) -> None:
    """A lock version YAML reads as a number, or with a newline, can't pass by coincidence."""
    agents_md = GOOD_AGENTS_MD.replace("1.4.0", "1.4")
    (problem,) = lid_version_problems(agents_md, _lid_lock(locked))
    assert problem.startswith("apm.lock.yaml")
    assert repr(locked) in problem


# @spec SETUP-GATE-002
@pytest.mark.parametrize("versions", [(), ("1.4.0", "1.4.0")], ids=["none", "two"])
def test_gate_needs_exactly_one_lid_entry(versions: tuple[str, ...]) -> None:
    """Without a single LID entry, there's no pinned version to compare."""
    assert lid_version_problems(GOOD_AGENTS_MD, _lid_lock(*versions))


# @spec SETUP-GATE-003
@pytest.mark.parametrize(
    "agents_md",
    ["# Repo\n", "# Repo\n\n## LID\n- Mode: Full\n\n## Other\n- Version: 1.4.0\n"],
    ids=["no-block", "no-bullet"],
)
def test_gate_needs_a_version_bullet(agents_md: str) -> None:
    """A missing block or bullet fails rather than passing for want of a version."""
    assert lid_version_problems(agents_md, _lid_lock("1.4.0"))


# @spec SETUP-GATE-004
@pytest.mark.parametrize(
    "agents_md",
    [
        GOOD_AGENTS_MD + "\n## LID\n- Version: 1.4.0\n",
        "## LID\n- Version: 1.4.0\n- Version: 1.4.0\n",
    ],
    ids=["two-blocks", "two-bullets"],
)
def test_gate_rejects_duplicates(agents_md: str) -> None:
    """Two versions can't both be the one the docs conform to."""
    assert lid_version_problems(agents_md, _lid_lock("1.4.0"))


# --- Cloud-session hook ----------------------------------------------------------------------

STUB_MISE = """#!/bin/bash
# A stand-in for mise that logs each call and fails the one named in STUB_FAIL.
words=""
for arg in "$@"; do case "$arg" in -*) ;; *) words="$words $arg" ;; esac; done
words="${words# }"
if [ "$1" = "--version" ]; then echo "@VERSION@ linux-x64 (2026-10-15)"; exit 0; fi
echo "$PWD|${MISE_TASK_RUN_AUTO_INSTALL-unset}|$words" >> "$STUB_LOG"
if [ -n "${STUB_FAIL:-}" ] && [ "$words" = "$STUB_FAIL" ]; then echo "stub failure" >&2; exit 1; fi
if [ "$words" = "bin-paths" ]; then
  [ -n "${STUB_NO_PATHS:-}" ] || { echo /stub/one/bin; echo /stub/two/bin; }
  exit 0
fi
echo "stub mise output"
"""

BROKEN_MISE = "#!/bin/bash\nexit 1\n"

STUB_CURL = """#!/bin/bash
# A stand-in for curl that serves files from RELEASE_DIR by the URL's last path segment.
out="" url=""
while [ $# -gt 0 ]; do
  case "$1" in -o) out="$2"; shift 2 ;; -*) shift ;; *) url="$1"; shift ;; esac
done
echo "$url" >> "$CURL_LOG"
[ -f "$RELEASE_DIR/${url##*/}" ] || exit 22
cp "$RELEASE_DIR/${url##*/}" "$out"
"""

HOOK_STEPS = ["trust", "install apm", "run skills", "install"]
OTHER_ENV_LINE = "export UNRELATED=1"


@dataclass
class HookRun:
    """The result of running the hook against stubs."""

    returncode: int
    stdout: str
    calls: list[tuple[str, str, str]]
    urls: list[str]
    home: Path
    env_file: Path

    def output(self) -> dict[str, Any]:
        """Parse stdout, which must be exactly one JSON object and a newline.

        Returns:
            The object's `hookSpecificOutput`.
        """
        assert self.stdout.endswith("\n"), repr(self.stdout)
        assert self.stdout.count("\n") == 1, repr(self.stdout)
        return json.loads(self.stdout)["hookSpecificOutput"]

    def steps(self) -> list[str]:
        """Return the mise commands the hook ran, without flags, in order."""
        return [words for _, _, words in self.calls if words != "bin-paths"]


def _stub(path: Path, text: str) -> None:
    """Write an executable script, creating its directory."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)
    path.chmod(0o755)


def _release(directory: Path, version: str, checksums: str) -> None:
    """Write a fake mise release: its archive and a `SHASUMS256.txt` of the given kind.

    Args:
        directory: Where to write the release's files.
        version: The release's mise version.
        checksums: `good`, `no-line`, `bad-hash`, or `no-archive` (a good checksum file but
            no archive to download).
    """
    asset = f"mise-v{version}-linux-x64.tar.gz"
    staging = directory / "staging" / "mise" / "bin" / "mise"
    _stub(staging, STUB_MISE.replace("@VERSION@", version))
    with tarfile.open(directory / asset, "w:gz") as archive:
        archive.add(directory / "staging" / "mise", arcname="mise")
    digest = hashlib.sha256((directory / asset).read_bytes()).hexdigest()
    lines = {
        "good": f"{digest}  ./{asset}\n",
        "no-archive": f"{digest}  ./{asset}\n",
        "no-line": f"{digest}  ./mise-v{version}-macos-arm64.tar.gz\n",
        "bad-hash": f"{'0' * 64}  ./{asset}\n",
    }
    (directory / "SHASUMS256.txt").write_text(lines[checksums])
    if checksums == "no-archive":
        (directory / asset).unlink()


@dataclass
class HookSandbox:
    """A temporary home, project and stub set for running the hook, reusable across runs."""

    root: Path
    env: dict[str, str]

    @property
    def home(self) -> Path:
        """The hook's home directory."""
        return self.root / "home"

    @property
    def env_file(self) -> Path:
        """The file `CLAUDE_ENV_FILE` names, when it's set."""
        return self.root / "env"

    def run(self) -> HookRun:
        """Run the hook in this sandbox.

        Returns:
            What the hook printed and did.
        """
        for log in ("mise.log", "curl.log"):
            (self.root / log).unlink(missing_ok=True)
        completed = subprocess.run(  # noqa: S603
            ["/bin/bash", str(HOOK)],
            cwd=self.root,
            env=self.env,
            capture_output=True,
            text=True,
            check=False,
        )
        log, curl_log = self.root / "mise.log", self.root / "curl.log"
        lines = log.read_text().splitlines() if log.exists() else []
        calls = [(cwd, auto, words) for cwd, auto, words in (line.split("|", 2) for line in lines)]
        urls = curl_log.read_text().splitlines() if curl_log.exists() else []
        return HookRun(
            completed.returncode, completed.stdout, calls, urls, self.home, self.env_file
        )


def hook_sandbox(  # noqa: PLR0913
    tmp_path: Path,
    *,
    remote: str | None = "true",
    installed: str | None = None,
    checksums: str = "good",
    fail: str | None = None,
    env_file: bool = True,
) -> HookSandbox:
    """Set up a temporary home with a stub mise and curl for running the hook.

    The hook's environment holds only what's set here and the system `PATH`, behind the stubs.

    Args:
        tmp_path: A fresh directory for the sandbox.
        remote: The value of `CLAUDE_CODE_REMOTE`, or None to leave it unset.
        installed: The version of a mise already in `~/.local/bin`, `broken` for one whose
            `--version` fails, or None for none.
        checksums: The kind of release `_release` serves.
        fail: The flagless mise command the stub fails, such as `run skills`.
        env_file: Whether to set `CLAUDE_ENV_FILE`, to a file holding one unrelated line.

    Returns:
        The sandbox.
    """
    for name in ("home", "project", "stubs", "release"):
        (tmp_path / name).mkdir()
    if installed == "broken":
        _stub(tmp_path / "home" / ".local" / "bin" / "mise", BROKEN_MISE)
    elif installed is not None:
        _stub(
            tmp_path / "home" / ".local" / "bin" / "mise",
            STUB_MISE.replace("@VERSION@", installed),
        )
    _release(tmp_path / "release", _mise_version(), checksums)
    _stub(tmp_path / "stubs" / "curl", STUB_CURL)
    (tmp_path / "env").write_text(f"{OTHER_ENV_LINE}\n")
    env = {
        "HOME": str(tmp_path / "home"),
        "PATH": f"{tmp_path / 'stubs'}:{os.environ['PATH']}",
        "CLAUDE_PROJECT_DIR": str(tmp_path / "project"),
        "STUB_LOG": str(tmp_path / "mise.log"),
        "CURL_LOG": str(tmp_path / "curl.log"),
        "RELEASE_DIR": str(tmp_path / "release"),
    }
    if remote is not None:
        env["CLAUDE_CODE_REMOTE"] = remote
    if fail is not None:
        env["STUB_FAIL"] = fail
    if env_file:
        env["CLAUDE_ENV_FILE"] = str(tmp_path / "env")
    return HookSandbox(tmp_path, env)


# @spec SETUP-HOOK-001
def test_hook_is_registered_for_every_session_start() -> None:
    """The hook runs on startup, resume, clear and compact alike."""
    settings = json.loads(SETTINGS.read_text())
    (entry,) = settings["hooks"]["SessionStart"]
    assert "matcher" not in entry
    (hook,) = entry["hooks"]
    assert hook == {
        "type": "command",
        "command": "$CLAUDE_PROJECT_DIR/.claude/hooks/session-start.sh",
    }


# @spec SETUP-HOOK-002
@pytest.mark.parametrize("remote", [None, "false", "1"], ids=["unset", "false", "one"])
def test_hook_does_nothing_locally(tmp_path: Path, remote: str | None) -> None:
    """Local sessions keep the developer's own mise."""
    run = hook_sandbox(tmp_path, remote=remote).run()
    assert run.returncode == 0
    assert run.stdout == ""
    assert run.calls == []
    assert run.urls == []
    assert list(run.home.iterdir()) == []
    assert run.env_file.read_text() == f"{OTHER_ENV_LINE}\n"


# @spec SETUP-HOOK-003
def test_hook_installs_mise_from_its_release(tmp_path: Path) -> None:
    """A fresh container gets the pinned mise, verified against the release's checksums."""
    version = _mise_version()
    run = hook_sandbox(tmp_path).run()
    base = f"https://github.com/jdx/mise/releases/download/v{version}"
    assert sorted(run.urls) == sorted(
        [f"{base}/mise-v{version}-linux-x64.tar.gz", f"{base}/SHASUMS256.txt"]
    )
    installed = run.home / ".local" / "bin" / "mise"
    assert installed.read_text() == STUB_MISE.replace("@VERSION@", version)
    assert run.steps() == HOOK_STEPS


# @spec SETUP-HOOK-003
@pytest.mark.parametrize("installed", ["2000.1.1", "broken"], ids=["older", "broken"])
def test_hook_replaces_another_mise(tmp_path: Path, installed: str) -> None:
    """A container whose mise isn't the pinned one, or doesn't run, gets the pinned one."""
    run = hook_sandbox(tmp_path, installed=installed).run()
    assert len(run.urls) == 2
    assert _mise_version() in (run.home / ".local" / "bin" / "mise").read_text()


# @spec SETUP-HOOK-003
def test_hook_keeps_the_pinned_mise(tmp_path: Path) -> None:
    """A reused container doesn't download mise again."""
    run = hook_sandbox(tmp_path, installed=_mise_version()).run()
    assert run.urls == []
    assert run.steps() == HOOK_STEPS


# @spec SETUP-HOOK-004
@pytest.mark.parametrize("checksums", ["no-line", "bad-hash"])
def test_hook_rejects_an_unverified_mise(tmp_path: Path, checksums: str) -> None:
    """A download that doesn't match the release's checksums is never installed."""
    run = hook_sandbox(tmp_path, installed="2000.1.1", checksums=checksums).run()
    assert "2000.1.1" in (run.home / ".local" / "bin" / "mise").read_text()
    assert run.returncode == 0
    assert "installing mise" in run.output()["additionalContext"]
    assert run.calls == []


# @spec SETUP-HOOK-005
def test_hook_installs_skills_before_other_tools(tmp_path: Path) -> None:
    """Skills need only apm, so an unrelated tool's failure can't cost the session its skills."""
    run = hook_sandbox(tmp_path, installed=_mise_version()).run()
    assert run.steps() == HOOK_STEPS
    assert {cwd for cwd, _, _ in run.calls} == {str(tmp_path / "project")}
    auto_install = {words: auto for _, auto, words in run.calls}
    assert auto_install["run skills"] == "false"


# @spec SETUP-HOOK-006
def test_hook_puts_tools_on_path_once(tmp_path: Path) -> None:
    """Later commands find mise and its tools, and a resumed session doesn't stack lines."""
    sandbox = hook_sandbox(tmp_path, installed=_mise_version())
    line = f'export PATH="{sandbox.home / ".local" / "bin"}:/stub/one/bin:/stub/two/bin:$PATH"'
    for _ in range(2):
        sandbox.run()
        assert sandbox.env_file.read_text() == f"{OTHER_ENV_LINE}\n{line}\n"


# @spec SETUP-HOOK-007
def test_hook_fails_without_an_env_file(tmp_path: Path) -> None:
    """Without CLAUDE_ENV_FILE, later commands couldn't find the tools, so the agent is told."""
    run = hook_sandbox(tmp_path, installed=_mise_version(), env_file=False).run()
    assert run.returncode == 0
    assert "CLAUDE_ENV_FILE" in run.output()["additionalContext"]


# @spec SETUP-HOOK-008
@pytest.mark.parametrize(
    ("failing", "missing"),
    [
        ("trust", "LID skills"),
        ("install apm", "LID skills"),
        ("run skills", "LID skills"),
        ("install", "pinned tools"),
    ],
)
def test_hook_stops_at_a_failed_step_and_tells_the_agent(
    tmp_path: Path, failing: str, missing: str
) -> None:
    """A failed step stops the hook, and its notice says what failed and what's missing."""
    run = hook_sandbox(tmp_path, installed=_mise_version(), fail=failing).run()
    assert run.returncode == 0
    assert run.steps() == HOOK_STEPS[: HOOK_STEPS.index(failing) + 1]
    notice = run.output()["additionalContext"]
    assert re.search(rf"mise {failing}\b(?! apm)", notice), notice
    assert missing in notice, notice
    assert run.env_file.read_text() == f"{OTHER_ENV_LINE}\n"


# @spec SETUP-HOOK-008
@pytest.mark.parametrize("problem", ["bin-paths-fails", "no-paths", "unwritable-env-file"])
def test_hook_reports_a_failed_path_step(tmp_path: Path, problem: str) -> None:
    """A PATH line that couldn't be built or written is reported, not silently skipped."""
    sandbox = hook_sandbox(tmp_path, installed=_mise_version())
    if problem == "bin-paths-fails":
        sandbox.env["STUB_FAIL"] = "bin-paths"
    elif problem == "no-paths":
        sandbox.env["STUB_NO_PATHS"] = "1"
    else:
        sandbox.env["CLAUDE_ENV_FILE"] = str(tmp_path / "home")
    run = sandbox.run()
    assert run.returncode == 0
    assert run.steps() == HOOK_STEPS
    assert "PATH" in run.output()["additionalContext"]
    assert run.env_file.read_text() == f"{OTHER_ENV_LINE}\n"


# @spec SETUP-HOOK-008
@pytest.mark.parametrize("project", [None, "missing"], ids=["unset", "missing"])
def test_hook_needs_the_project_directory(tmp_path: Path, project: str | None) -> None:
    """Without a project directory, no mise command runs, and the agent is told why."""
    sandbox = hook_sandbox(tmp_path, installed=_mise_version())
    if project is None:
        del sandbox.env["CLAUDE_PROJECT_DIR"]
    else:
        sandbox.env["CLAUDE_PROJECT_DIR"] = str(tmp_path / project)
    run = sandbox.run()
    assert run.returncode == 0
    assert run.calls == []
    assert "project directory" in run.output()["additionalContext"]


# @spec SETUP-HOOK-008
def test_hook_stops_when_mise_can_not_be_downloaded(tmp_path: Path) -> None:
    """A failed download stops the hook before any mise command."""
    run = hook_sandbox(tmp_path, checksums="no-archive").run()
    assert run.returncode == 0
    assert run.calls == []
    assert "installing mise" in run.output()["additionalContext"]


# @spec SETUP-HOOK-009
def test_hook_mise_version_matches_ci() -> None:
    """Cloud sessions and GitHub's runners use one mise."""
    steps = _mise_action_steps()
    assert steps
    for workflow, step in steps:
        assert str(step.get("with", {}).get("version")) == _mise_version(), workflow


# @spec SETUP-HOOK-010
@pytest.mark.renovate
def test_renovate_bumps_the_hook_with_the_workflows(tmp_path: Path) -> None:
    """A mise release updates the hook and the workflows as one dependency."""
    files = {f".github/workflows/{p.name}": p.read_text() for p in WORKFLOWS.glob("*.yml")}
    files[".claude/hooks/session-start.sh"] = HOOK.read_text()
    repo = git_repo(tmp_path / "repo", files)
    hook_deps, version_deps = [], []
    for record in renovate_log(repo, "extract", own_renovate_config()):
        if record.get("msg") != "Extracted dependencies":
            continue
        for manager, package_files in record["packageFiles"].items():
            for package_file in package_files:
                for dep in package_file["deps"]:
                    key = (
                        dep.get("depName"),
                        dep.get("datasource"),
                        dep.get("versioning"),
                        dep.get("currentValue"),
                    )
                    if package_file["packageFile"] == ".claude/hooks/session-start.sh":
                        hook_deps.append(key)
                    elif (
                        manager == "github-actions"
                        and dep.get("depType") == "uses-with"
                        and dep.get("depName") == "jdx/mise"
                    ):
                        version_deps.append(key)
    assert len(hook_deps) == 1, hook_deps
    assert hook_deps[0][3] == _mise_version()
    assert len(version_deps) == len(_mise_action_steps())
    assert set(version_deps) == set(hook_deps)


# @spec SETUP-HOOK-011
def test_hook_prints_one_reload_object(tmp_path: Path) -> None:
    """Claude Code re-scans skills after the hook, and nothing else shares its stdout."""
    run = hook_sandbox(tmp_path, installed=_mise_version()).run()
    assert run.returncode == 0
    assert run.output() == {"hookEventName": "SessionStart", "reloadSkills": True}


# @spec SETUP-HOOK-011
@pytest.mark.parametrize("failing", ["run skills", "install"])
def test_hook_asks_for_a_reload_after_a_failure(tmp_path: Path, failing: str) -> None:
    """Skills installed before a failure are still loaded."""
    output = hook_sandbox(tmp_path, installed=_mise_version(), fail=failing).run().output()
    assert output["hookEventName"] == "SessionStart"
    assert output["reloadSkills"] is True


# @spec SETUP-HOOK-011
def test_hook_still_prints_its_object_when_it_aborts(tmp_path: Path) -> None:
    """An abort outside the defined steps still reaches the agent as a notice."""
    sandbox = hook_sandbox(tmp_path, installed=_mise_version())
    del sandbox.env["HOME"]
    run = sandbox.run()
    assert run.returncode == 0
    output = run.output()
    assert output["reloadSkills"] is True
    assert "unexpectedly" in output["additionalContext"]
