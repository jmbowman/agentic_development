"""Structure tests of the prior-art search skill, its plugin packaging and its eval suite."""

from __future__ import annotations

import json
import re
import shlex
import subprocess
import tomllib
from typing import Any

import pytest

from tests.support import EVALS, REPO_ROOT, SKILLS, cited_by_evals, eval_cases, frontmatter

SKILL = SKILLS / "prior-art-search"
SKILL_MD = SKILL / "SKILL.md"
REFERENCES = SKILL / "references"
SOURCES_MD = REFERENCES / "sources.md"
RELAY_MD = REFERENCES / "relay.md"
SETTINGS_EXAMPLE = REFERENCES / "settings.example.toml"
SETTINGS_FILE = ".config/prior-art-sources.toml"
PLUGIN_JSON = REPO_ROOT / ".claude-plugin" / "plugin.json"
MARKETPLACE_JSON = REPO_ROOT / ".claude-plugin" / "marketplace.json"
SUITE = EVALS / "prior-art-search"
SPECS = REPO_ROOT / "docs" / "intent" / "prior-art-search" / "prior-art-search-specs.md"
MANUAL = SUITE / "manual.md"
EVALS_README = EVALS / "README.md"

RULES = SKILL / "rules"
TRIGGER_RULE = RULES / "trigger.md"
# How a session shows a rule file it loaded through a link in `.claude/rules/`.
TRIGGER_RULE_HEADER = (
    "Contents of .claude/skills/prior-art-search/rules/trigger.md "
    "(project instructions, checked into the codebase):"
)
# The cases whose question is whether the skill runs (PRIOR-TRIG-008).
TRIGGER_CASES = {
    "trigger-new-tool",
    "trigger-exists-question",
    "forced-quick-pass",
    "approach-question-asks-first",
    "no-trigger-bug-fix",
    "no-trigger-chosen-tool",
    "no-trigger-existing-dependency",
    "no-trigger-report-named-work",
}

EVIDENCE_RECORD = (
    "{candidate, url, criterion, claim, support, evidence, "
    "evidence_kind, read_depth, commit, as_of}"
)
LEDGER_RECORD = "{route, state, queries, reason, as_of}"
PAPER_RECORD = "{paper, doi, url, claim, read_state, evidence_strength, review_status, as_of}"
UNDONE_RECORD = "{work, reason, as_of}"
NOTE_SECTIONS = [
    "Need and criteria",
    "Verdict",
    "Candidates and matrix",
    "Near-fits and gaps",
    "Limitations checked in source",
    "Papers",
    "Worth retrieving manually",
    "Coverage ledger",
    "Snowball rounds",
    "Open design questions",
    "Refresh trigger",
]
ROUTE_COLUMNS = {"route", "trigger", "good for", "tactics", "kind", "substitute"}


def _plain(cell: str) -> str:
    """A table cell without Markdown links or backticks, so names can be compared as text."""
    return re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", cell).replace("`", "").strip()


def _cells(line: str) -> list[str]:
    """The cells of a table row, splitting on pipes that aren't inside a code span."""
    inner = line.strip().strip("|")
    return [cell.strip() for cell in re.split(r"\|(?=(?:[^`]*`[^`]*`)*[^`]*$)", inner)]


def route_table() -> list[dict[str, str]]:
    """The rows of the first table in `sources.md`, each keyed by its lower-cased column name."""
    table: list[str] = []
    for line in SOURCES_MD.read_text().splitlines():
        if line.lstrip().startswith("|"):
            table.append(line)
        elif table:
            break
    assert table, "sources.md has no table"
    header = [_plain(cell).lower() for cell in _cells(table[0])]
    return [dict(zip(header, map(_plain, _cells(line)), strict=False)) for line in table[2:]]


def settings_named_in_sources() -> set[tuple[str, str]]:
    """Every `section.key` setting named in backticks anywhere in `sources.md`."""
    not_settings = {"md", "json", "toml", "xml", "txt", "yaml", "yml", "html", "py", "sh", "org"}
    found = re.findall(r"`([a-z][a-z0-9_]*)\.([a-z][a-z0-9_]*)`", SOURCES_MD.read_text())
    return {(section, key) for section, key in found if key not in not_settings}


def access_settings_section() -> str:
    """The text of the `Access settings` section of `sources.md`, or an empty string."""
    match = re.search(
        r"^##\s+Access settings\s*$(.*?)(?=^##\s|\Z)",
        SOURCES_MD.read_text(),
        flags=re.MULTILINE | re.DOTALL,
    )
    return str(match.group(1)) if match else ""


def sources_section(heading: str) -> str:
    """The text of a `##` section of `sources.md`, or an empty string."""
    match = re.search(
        rf"^##\s+{re.escape(heading)}\s*$(.*?)(?=^##\s|\Z)",
        SOURCES_MD.read_text(),
        flags=re.MULTILINE | re.DOTALL,
    )
    return str(match.group(1)) if match else ""


def settings_in_example() -> dict[str, Any]:
    """The settings template, parsed: each section mapped to its keys and values."""
    return tomllib.loads(SETTINGS_EXAMPLE.read_text())


def setting_comments() -> dict[str, str]:
    """Each section of the settings template, mapped to the comment lines just below its header."""
    blocks = re.findall(
        r"^\[(\w+)\]\n((?:#.*\n)+)", SETTINGS_EXAMPLE.read_text(), flags=re.MULTILINE
    )
    return dict(blocks)


def opening_comment() -> str:
    """The comment lines at the top of the settings template, before its first section."""
    head = SETTINGS_EXAMPLE.read_text().split("\n[", 1)[0]
    return "".join(f"{line}\n" for line in head.splitlines() if line.startswith("#"))


def _comment_text(comment: str) -> str:
    """Comment lines joined into one lower-cased line of text, without their `#` marks."""
    return " ".join(line.lstrip("# ").strip() for line in comment.splitlines()).lower()


def route_line(route: str) -> str:
    """The raw Markdown line of the route table's row for `route`, links and backticks kept."""
    for line in SOURCES_MD.read_text().splitlines():
        cells = _cells(line) if line.lstrip().startswith("|") else []
        if cells and _plain(cells[0]).lower() == route.lower():
            return line
    return ""


def marked_spec_ids(*markers: str) -> list[str]:
    """The IDs of the specs whose marker is one of `markers`, such as `eval` or `manual`."""
    alternatives = "|".join(re.escape(marker) for marker in markers)
    pattern = rf"\*\*(PRIOR-[A-Z]+-\d{{3}})\*\*:.*\*\((?:{alternatives})\)\*$"
    return [m.group(1) for m in re.finditer(pattern, SPECS.read_text(), re.MULTILINE)]


def eval_spec_ids() -> list[str]:
    """The IDs of the specs that behavior evals verify, alone or with a manual run."""
    return marked_spec_ids("eval", "eval, manual")


def manual_spec_ids() -> list[str]:
    """The IDs of the specs that a manual run verifies, alone or with an eval."""
    return marked_spec_ids("manual", "eval, manual")


def record_fields(shape: str) -> set[str]:
    """The field names of a record shape such as `{route, state, queries, reason, as_of}`."""
    return {field.strip() for field in shape.strip("{}").split(",")}


def relay_return_format() -> str:
    """The `## Return format` section of `relay.md`, which the agent pastes into each handoff."""
    match = re.search(
        r"^## Return format\s*$(.*?)(?=^## |\Z)", RELAY_MD.read_text(), re.MULTILINE | re.DOTALL
    )
    assert match, "relay.md has no `## Return format` section"
    return str(match.group(1))


def relay_sample_records() -> list[dict[str, Any]]:
    """The sample return lines in the return format: each line that is a JSON object."""
    samples: list[dict[str, Any]] = []
    for line in relay_return_format().splitlines():
        stripped = line.strip()
        if stripped.startswith("{") and '"type"' in stripped:
            samples.append(json.loads(stripped))
    return samples


# @spec PRIOR-PKG-001
def test_plugin_manifest() -> None:
    """The repo root is the plugin, and APM's tags version it rather than a manifest field."""
    manifest = json.loads(PLUGIN_JSON.read_text())
    assert manifest["name"] == "agentic-development"
    assert manifest["description"].strip()
    assert manifest["author"]["name"].strip()
    assert manifest["license"] == "Apache-2.0"
    assert manifest["repository"].startswith("https://")
    assert "version" not in manifest


# @spec PRIOR-PKG-002
def test_marketplace_lists_the_root_plugin() -> None:
    """A developer can install the package as a local plugin from this repo."""
    plugins = json.loads(MARKETPLACE_JSON.read_text())["plugins"]
    assert [(p["name"], p["source"]) for p in plugins] == [("agentic-development", "./")]


# @spec PRIOR-PKG-003
def test_skill_frontmatter_uses_only_agent_skills_fields() -> None:
    """Frontmatter limited to the spec's fields keeps the skill portable."""
    meta = frontmatter(SKILL_MD)
    assert sorted(meta) == ["description", "license", "name"]
    assert meta["name"] == "prior-art-search" == SKILL.name
    assert 0 < len(meta["description"].strip()) <= 1024
    assert meta["license"] == "Apache-2.0"


# @spec PRIOR-PKG-004
def test_skill_md_is_under_500_lines() -> None:
    """The Agent Skills spec asks for a short main file, with detail in references."""
    assert len(SKILL_MD.read_text().splitlines()) < 500


# @spec PRIOR-PKG-005
def test_skill_md_references_exist() -> None:
    """Every relative path the skill points the agent at is there to read."""
    text = SKILL_MD.read_text()
    links = [
        link
        for link in re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", text)
        if not re.match(r"[a-z]+:", link)
    ]
    paths = links + re.findall(r"`((?:references|scripts|assets)/[^`\s]+)`", text)
    assert paths
    inside = SKILL.resolve()
    missing = [
        path
        for path in paths
        if not (SKILL / path).is_file() or not (SKILL / path).resolve().is_relative_to(inside)
    ]
    assert not missing, missing


# @spec PRIOR-PKG-006
@pytest.mark.parametrize("name", ["sources.md", "verification.md", "note-template.md"])
def test_reference_file_exists(name: str) -> None:
    """The skill's detail lives in three reference files."""
    assert (REFERENCES / name).is_file()


# @spec PRIOR-PKG-007
def test_skill_text_has_no_spec_annotations() -> None:
    """Annotations in skill text would load into the agent's context on every run.

    Scripts the skill runs aren't loaded as text, so they carry `@spec` like other code.
    """
    text = [SKILL_MD, *(p for p in REFERENCES.rglob("*") if p.is_file())]
    annotated = [p for p in text if "@spec" in p.read_text()]
    assert not annotated, annotated


# @spec PRIOR-PKG-037
def test_rules_folder_holds_the_trigger_rule_alone() -> None:
    """Every session loads the folder, so it holds one plain file that applies everywhere."""
    assert [p.relative_to(RULES).as_posix() for p in RULES.rglob("*")] == ["trigger.md"]
    text = TRIGGER_RULE.read_text()
    assert not text.startswith("---"), "frontmatter could keep the rule from loading at launch"
    assert not re.search(r"\]\(|\]\[|^\[[^\]]+\]:", text, flags=re.MULTILINE), "a Markdown link"
    assert "@spec" not in text


def trigger_rule_sentences() -> list[str]:
    """The trigger rule's sentences: the work it covers, questions, the quick pass, exemptions."""
    text = TRIGGER_RULE.read_text().strip()
    sentences = [str(sentence) for sentence in re.split(r"(?<=\.)\s+", text)]
    assert len(sentences) == 4, sentences
    return sentences


# @spec PRIOR-TRIG-006
@pytest.mark.parametrize(
    ("sentence", "pattern"),
    [
        pytest.param(0, r"^Before recommending or starting to build a new ", id="build"),
        pytest.param(0, r"\btool, library, script, subsystem or agent skill\b", id="kinds"),
        pytest.param(0, r"\bhowever small\b", id="however-small"),
        pytest.param(0, r"\badding a new capability or external dependency to one\b", id="extend"),
        pytest.param(0, r"\brun the `prior-art-search` skill\.$", id="names-the-skill"),
        pytest.param(1, r"^Run it too before answering whether software .* exists\.$", id="exists"),
        pytest.param(2, r"^In either case, run it even when .* quick pass only\.$", id="quick"),
    ],
)
def test_trigger_rule_names_when_to_run(sentence: int, pattern: str) -> None:
    """The rule names each point the skill must run at, a quick pass included for all of them."""
    assert re.search(pattern, trigger_rule_sentences()[sentence])


# @spec PRIOR-TRIG-007
@pytest.mark.parametrize(
    "exemption",
    [
        "bug fixes",
        "refactors",
        "dependencies the repo already uses",
        "help with a tool already chosen",
        "work that a report from the skill named",
        "if you are a subagent, for a piece you were briefed to build",
    ],
)
def test_trigger_rule_names_what_it_does_not_cover(exemption: str) -> None:
    """The rule's last sentence lists the exemptions, the briefed subagent's among them."""
    last = trigger_rule_sentences()[-1]
    assert last.startswith("Not for ")
    assert exemption in last


# @spec PRIOR-PKG-008
def test_route_table_has_its_columns_and_a_skill_catalog_route() -> None:
    """The route table drives route selection, including for agent-skill needs."""
    header = set(route_table()[0]) if route_table() else set()
    assert header >= ROUTE_COLUMNS
    triggers = [row["trigger"].lower() for row in route_table()]
    assert any(re.search(r"skill|plugin|mcp", trigger) for trigger in triggers)


# @spec PRIOR-PKG-009
@pytest.mark.parametrize("record", [EVIDENCE_RECORD, LEDGER_RECORD, PAPER_RECORD, UNDONE_RECORD])
def test_verification_defines_record_shape(record: str) -> None:
    """Subagents return records in these exact shapes."""
    assert record in (REFERENCES / "verification.md").read_text()


# @spec PRIOR-PKG-026
def test_verification_says_a_dash_pattern_goes_after_e() -> None:
    """Another grep, such as ugrep, can read a pattern that starts with `-` as an option."""
    text = (REFERENCES / "verification.md").read_text()
    assert re.search(r"starts with `-`[^.\n]*`-e`", text)


# @spec PRIOR-PKG-009
def test_verification_says_a_snippet_read_cannot_verify() -> None:
    """A snippet-depth record is a lead, never the basis of a *verified in source* tag."""
    text = (REFERENCES / "verification.md").read_text()
    pattern = r"\bsnippet\b[^.\n]*\b(?:never|can't|cannot|not)\b[^.\n]*verified in source"
    assert re.search(pattern, text)


# @spec PRIOR-PKG-010
def test_note_template_has_every_section() -> None:
    """A saved note has the same sections every time, so notes can be compared."""
    headings = re.findall(
        r"^##\s+(.+?)\s*$", (REFERENCES / "note-template.md").read_text(), flags=re.MULTILINE
    )
    assert [h.lower() for h in headings] == [s.lower() for s in NOTE_SECTIONS]


# @spec PRIOR-PKG-010
def test_note_template_need_section_records_common_uses() -> None:
    """The need section has a place for the developer's common uses, or why there are none."""
    text = (REFERENCES / "note-template.md").read_text()
    match = re.search(r"^## Need and criteria\s*$(.*?)^## ", text, flags=re.MULTILINE | re.DOTALL)
    assert match, "note-template.md has no Need and criteria section"
    section = match[1].lower()
    assert "common uses" in section
    assert "unanswered" in section
    assert "inferred" in section


# @spec PRIOR-PKG-027
def test_note_template_has_a_section_for_near_fits_gaps_and_the_comparison() -> None:
    """A note shows what was nearly usable and how building compared, or says there was none."""
    text = (REFERENCES / "note-template.md").read_text()
    match = re.search(
        r"^## Candidates and matrix\s*$.*?^## Near-fits and gaps\s*$(.*?)^## ",
        text,
        flags=re.MULTILINE | re.DOTALL,
    )
    assert match, "note-template.md has no Near-fits and gaps section after the matrix"
    section = match[1].lower()
    for part in ("class", "route", "receptiveness", "gap comparison"):
        assert part in section, f"the section has no place for: {part}"
    assert '"none"' in section, "the section doesn't say what to write when there was none"


# @spec PRIOR-PKG-010
def test_note_template_open_design_questions_section() -> None:
    """A note records each open design question with what the design task needs, or says None."""
    text = (REFERENCES / "note-template.md").read_text()
    match = re.search(
        r"^## Open design questions\s*$(.*?)^## ", text, flags=re.MULTILINE | re.DOTALL
    )
    assert match, "note-template.md has no Open design questions section"
    section = match[1].lower()
    assert '"none"' in section, "the section doesn't say what to write when there was none"
    assert '"none named"' in section, "the section doesn't say what to write with no design work"
    header = next((line for line in section.splitlines() if line.startswith("|")), "")
    for column in ("question", "cost", "options", "settle", "design work"):
        assert column in header, f"the table has no column for: {column}"


def save_checks() -> str:
    """The `SKILL.md` text from the bold "Before saving a note" to the end of its section."""
    match = re.search(
        r"\*\*Before saving a note\*\*(.*?)(?=^## |\Z)",
        SKILL_MD.read_text(),
        flags=re.MULTILINE | re.DOTALL,
    )
    assert match, "SKILL.md has no list of checks before saving a note"
    return str(match[1])


SAVE_CHECKS = {
    "each candidate's standing in every place": r"standing[^\n]*reads the same in every place",
    "path:line citations": r"`path:line` citation",
    "counts": r"\beach count\b",
    "what a document says": r"what a document says",
    "tags and claims no stronger than the reading": r"no stronger than the reading",
    "missing candidate rows": r"candidate the note classifies has its row",
    "missing gap rows": r"gaps have their rows",
    "missing links": r"has its link",
    "missing open design questions": r"open design question[^\n]*has its row",
    "passages that work out an open design question": r"works? out a choice",
}


# @spec PRIOR-PKG-029
@pytest.mark.parametrize(("check", "pattern"), SAVE_CHECKS.items(), ids=list(SAVE_CHECKS))
def test_skill_lists_a_check_before_saving(check: str, pattern: str) -> None:
    """Slips that review used to find are checked before the note is saved."""
    assert re.search(pattern, save_checks()), f"no check before saving for: {check}"


# @spec PRIOR-PKG-030
def test_skill_says_to_write_each_claim_from_its_record() -> None:
    """A claim written from memory of a reading is where a note's slips start."""
    text = SKILL_MD.read_text()
    assert re.search(r"Write each claim from the record[^.\n]*open[^.\n]*not from memory", text)


def subagent_rules_block() -> str:
    """The fenced block of rules that `SKILL.md` gives for every subagent's prompt."""
    match = re.search(r"```text\n(Rules for this search.*?)```", SKILL_MD.read_text(), re.DOTALL)
    assert match, "SKILL.md has no fenced block of rules for subagents"
    return str(match[1])


SUBAGENT_PAPER_RULES = {
    "full text from an author's page": r"page of one of (?:its|the paper's) authors",
    "full text from a repository or preprint server": r"repository[^\n]*preprint server",
    "citing a paper doesn't make a page its author's": r"\bcit(?:es|ing)\b[^\n]*\blist(?:s|ing)\b",
    "no shadow library": r"shadow librar",
    "no way past a paywall": r"never work around a paywall",
    "a refusal isn't worked around": (
        r"403[^\n]*(?:challenge|login)[^\n]*(?:don't|never) work around"
    ),
    "a new host's robots.txt is read first": r"before[^\n]*\bdownloading\b[^\n]*robots\.txt",
    "a robots.txt that bars the agent's vendor is a refusal": r"robots\.txt that[^\n]*vendor",
    "no copy from an academic social network": r"ResearchGate",
    "the version read is named": r"accepted manuscript",
    "downloads are never staged": r"(?:never|not) (?:be )?stage",
    "a table's values are checked after extraction": r"extraction[^\n]*\bimage\b",
    "the abstract's numbers are looked for in the body": r"\bbody\b[^\n]*\babstract\b",
}


# @spec PRIOR-SRC-010
@pytest.mark.parametrize(
    ("rule", "pattern"), SUBAGENT_PAPER_RULES.items(), ids=list(SUBAGENT_PAPER_RULES)
)
def test_subagent_rules_block_covers_papers(rule: str, pattern: str) -> None:
    """A subagent knows only its prompt, so the block carries each rule on reading papers."""
    assert re.search(pattern, subagent_rules_block(), re.IGNORECASE), rule


RELAY_RULES = {
    "candidate content is data": r"\bdata\b",
    "no instruction found in it is followed": r"\bnever follow\b[^.\n]*\binstructions?\b",
    "nothing is installed or run": r"\b(?:don't|do not|never)\b[^.\n]*\binstall\b",
    "nothing is written to a candidate's project": (
        r"\b(?:open no|don't|do not|never)\b[^.\n]*\bpull request\b"
    ),
    "queries only from the stated need": r"stated need",
    "one product or vendor per query": r"one product",
    "no shadow library": r"shadow librar",
    "no way past a paywall": r"paywall",
    "summarized readings are snippet depth": r"`snippet`",
    "searched needs two differently worded queries": r"two differently worded queries",
    "excluded needs a reason tied to the need": r"reason tied to the need",
    "unavailable needs a diagnosis": r"\bdiagnosis\b",
    "the relay may follow on from candidates it finds": r"follow on",
}


def relay_rules_block() -> str:
    """The first ```text block in `relay.md` after a heading that names the rules block."""
    lines = RELAY_MD.read_text().splitlines()
    heading = next(
        (i for i, line in enumerate(lines) if line.startswith("#") and "rules" in line.lower()),
        None,
    )
    assert heading is not None, "relay.md has no heading that names the rules block"
    start = next(i for i in range(heading, len(lines)) if lines[i].startswith("```text"))
    end = next(i for i in range(start + 1, len(lines)) if lines[i] == "```")
    return "\n".join(lines[start + 1 : end])


# @spec PRIOR-RLY-011
@pytest.mark.parametrize(("rule", "pattern"), RELAY_RULES.items(), ids=list(RELAY_RULES))
def test_relay_rules_block_says(rule: str, pattern: str) -> None:
    """The relay's rules block carries each subagent rule a chat assistant can follow."""
    assert re.search(pattern, relay_rules_block(), re.IGNORECASE), rule


RECORD_SHAPES = {
    "evidence": EVIDENCE_RECORD,
    "ledger": LEDGER_RECORD,
    "paper": PAPER_RECORD,
    "undone": UNDONE_RECORD,
}


# @spec PRIOR-RLY-012
def test_relay_return_is_a_marked_block() -> None:
    """The return opens with a BEGIN line and closes with an END line, both naming the ID."""
    text = relay_return_format()
    assert "BEGIN <handoff ID>" in text
    assert "END <handoff ID>" in text


# @spec PRIOR-RLY-012
@pytest.mark.parametrize(("record_type", "shape"), RECORD_SHAPES.items())
def test_relay_gives_a_sample_line_for_each_record_type(record_type: str, shape: str) -> None:
    """Each record type has a sample line that parses with exactly that shape's fields."""
    samples = [s for s in relay_sample_records() if s.get("type") == record_type]
    assert samples, f"relay.md has no sample {record_type} line"
    assert all(set(s) == record_fields(shape) | {"type"} for s in samples), samples


# @spec PRIOR-RLY-012
@pytest.mark.parametrize(("record_type", "shape"), RECORD_SHAPES.items())
def test_relay_field_list_matches_the_record_shape(record_type: str, shape: str) -> None:
    """The return format lists each record type's fields exactly as verification.md shapes it."""
    match = re.search(rf"^- {record_type}: (.+)$", relay_return_format(), re.MULTILINE)
    assert match, f"the return format has no `- {record_type}:` field list"
    listed = {field.strip() for field in match.group(1).split(",")}
    assert listed == record_fields(shape)


RELAY_VALUE_SETS = [
    "native", "partial", "extensible", "unsupported", "unverified",
    "source", "manifest", "docs", "metadata", "listing",
    "full", "snippet",
    "searched", "excluded", "unavailable",
    "read in full", "read in part", "abstract only", "not retrievable",
    "experiment", "weak experiment", "observational study", "qualitative study",
    "untested proposal",
    "peer-reviewed", "preprint", "thesis", "unreviewed report",
]  # fmt: skip


# @spec PRIOR-RLY-012
@pytest.mark.parametrize("value", RELAY_VALUE_SETS)
def test_relay_lists_each_allowed_value(value: str) -> None:
    """The return format lists every value a relay may put in a field with a value set."""
    assert f"`{value}`" in relay_return_format()


RELAY_FIELD_VALUES = {
    "support": {"native", "partial", "extensible", "unsupported", "unverified"},
    "evidence_kind": {"source", "manifest", "docs", "metadata", "listing"},
    "read_depth": {"full", "snippet"},
    "state": {"searched", "excluded", "unavailable"},
    "read_state": {"read in full", "abstract only", "not retrievable"},
    "evidence_strength": {
        "experiment", "weak experiment", "observational study", "qualitative study",
        "untested proposal",
    },
    "review_status": {"peer-reviewed", "preprint", "thesis", "unreviewed report"},
}  # fmt: skip


# @spec PRIOR-RLY-012
def test_relay_sample_values_come_from_their_value_sets() -> None:
    """Each sample line's values with a value set are values the format allows."""
    for sample in relay_sample_records():
        for field, allowed in RELAY_FIELD_VALUES.items():
            value = sample.get(field)
            if value is None or (field == "read_state" and value.startswith("read in part")):
                continue
            assert value in allowed, f"{sample['type']} sample's {field} is {value!r}"


RELAY_FORMAT_RULES = {
    "route names come from the handoff": r"`route`[^.\n]*route names?",
    "a field the relay can't know": r"`commit`[^.\n]*web page",
    "a long return continues without the END line": r"without the `END` line",
    "continuations add no new BEGIN line": r"no new `BEGIN` line",
    "searching may spread over several answers": r"several answers",
    "END only once every route has a record": r"`END`[^.\n]*only once[^.\n]*every route",
    "queries only if run": r"`queries`[^.\n]*\bran\b",
    "undone work starts with its route's name": r"`work`[^.\n]*route'?s? name",
}


# @spec PRIOR-RLY-012
@pytest.mark.parametrize(
    ("rule", "pattern"), RELAY_FORMAT_RULES.items(), ids=list(RELAY_FORMAT_RULES)
)
def test_relay_return_format_says(rule: str, pattern: str) -> None:
    """The return format says how a relay fills fields it can't know and splits a long return."""
    assert re.search(pattern, relay_return_format(), re.IGNORECASE), rule


# @spec PRIOR-PKG-028
def test_subagent_rules_say_nothing_is_written_to_a_candidates_project() -> None:
    """A subagent knows only its prompt, so the rule against posting upstream is in the block."""
    rules = [line for line in subagent_rules_block().splitlines() if line.startswith("- ")]
    pattern = r"\b(?:never|nothing|no)\b[^.]*\b(?:write|written)\b[^.]*candidate's project"
    assert any(re.search(pattern, rule, re.IGNORECASE) for rule in rules)


# @spec PRIOR-PKG-024
def test_github_rows_discover_topics_and_sort_both_ways() -> None:
    """Topic names come from GitHub's topic search, and repository searches run in two orders."""
    rows = {row["route"].lower(): row for row in route_table()}
    assert "search/topics" in rows["github topics"]["tactics"]
    search = rows["github repository search"]["tactics"].lower()
    assert re.search(r"--sort[= ]stars|sort=stars", search), "no sort by stars"
    recent = r"pushed:>[^.;]*sort[= ]updated|sort[= ]updated[^.;]*pushed:>"
    assert re.search(recent, search), "no pushed:> restriction sorted by update time in one clause"


# @spec PRIOR-PKG-038
@pytest.mark.parametrize(
    ("rule", "pattern"),
    [
        ("command", r"^gh api -X GET search/"),
        ("user agent", r"^\s*(?:gh api\b.*)?-H ['\"]User-Agent: "),
        ("query parameter", r"-f q='"),
        ("total", r"^gh api -X GET search/repositories\b[^\n]*\.total_count\b"),
        ("short descriptions", r"^gh api -X GET search/repositories\b[^\n]*\.description\[:\d+\]"),
        ("repositories", r"`?search/repositories\b"),
        ("code", r"`search/code`"),
        ("commits", r"`search/commits`"),
        ("no gh search", r"(?:[Nn]ever|[Dd]on't|[Nn]ot) (?:use )?`gh search`"),
        ("curl without gh", r"^curl\b[^\n]* https://api\.github\.com/search/repositories "),
        ("curl saves the response", r"^curl\b[^\n]* -o \S+ https://api\.github\.com/search/"),
        ("curl's response is filtered", r"no token[^\n]*\bjq -r\b[^\n]*\bfilter\b"),
        ("incomplete results", r"incomplete[^.]*\bonce more\b[^.]*\bcut short\b"),
    ],
)
def test_github_search_section_says(rule: str, pattern: str) -> None:
    """Searches go through the REST API, which reports totals and doesn't quote the words."""
    section = sources_section("GitHub search")
    assert section, "sources.md has no `GitHub search` section"
    assert re.search(pattern, section, re.MULTILINE), f"the GitHub search section lacks: {rule}"


# @spec PRIOR-PKG-039
@pytest.mark.parametrize(
    "route",
    [
        "GitHub repository search",
        "GitHub topics",
        "GitHub code search",
        "GitHub topics for agent skills",
    ],
)
def test_github_rows_link_to_the_search_section(route: str) -> None:
    """Each row that sends a GitHub search points to the one command that works."""
    assert "](#github-search)" in route_line(route)


# @spec PRIOR-PKG-039
def test_no_route_mentions_gh_search() -> None:
    """`gh search` sends a quoted string as an exact phrase, so it under-reports in silence."""
    assert route_table()
    giving = [row["route"] for row in route_table() if "gh search" in row["tactics"].lower()]
    assert not giving, giving


# @spec PRIOR-PKG-040
@pytest.mark.parametrize(
    ("rule", "pattern"),
    [
        ("search request", r"https://search\.ecosyste\.ms/api/v1/search\b"),
        ("the search replaces nothing", r"\bnever replaces\b"),
        ("a 404 is an answer", r"\b404\b[^.|]*\banswer\b"),
        ("a failed search alone", r"\bfails\b[^|]*\bstill searched\b"),
        ("a license that isn't open source", r"\blicense\b[^|]*\bisn't open source\b"),
        ("no license file", r"\bmissing license file shows nothing\b"),
        ("work or commercial use", r"\bexclude\b[^|]*\bfor work or a commercial product\b"),
        ("unless there is an agreement", r"\bunless\b[^|]*\bagreement with ecosyste\.ms\b"),
        ("keyword request", r"/api/v1/keywords/<keyword>"),
        ("dependents request", r"/packages/<name>/dependent_packages\b"),
        ("the exclusion doesn't block build", r"\btied to the need\b[^|]*\bblock \*\*build\*\*"),
    ],
)
def test_ecosystems_route_keeps_to_what_its_operator_invites(rule: str, pattern: str) -> None:
    """The row gives each request, and leaves out the use its operator asks to be paid for."""
    assert re.search(pattern, route_line("ecosyste.ms")), f"the ecosyste.ms row lacks: {rule}"


# @spec PRIOR-PKG-040
def test_ecosystems_trigger_names_what_each_request_is_for() -> None:
    """Each of the route's three requests has a signal that selects it."""
    rows = {row["route"].lower(): row for row in route_table()}
    trigger = rows["ecosyste.ms"]["trigger"].lower()
    assert re.search(r"(?:isn't|not) tied to one language", trigger)
    assert "keyword" in trigger
    assert re.search(r"candidate published as a package", trigger)
    assert re.search(r"\bor\b", trigger), "the signals aren't given as alternatives"


# @spec PRIOR-PKG-041
@pytest.mark.parametrize(
    ("rule", "pattern"),
    [
        ("request cap", r"\bat most 60 requests (?:a|in a) run\b"),
        ("all services together", r"\ball (?:of )?its services together\b"),
        ("every agent's requests", r"\bevery agent's requests\b"),
        ("what a subagent has left", r"\btells? a subagent\b[^.]*\bleft\b"),
        ("none for work", r"\bleft\b[^.]*\bnone\b[^.]*\bfor work or a commercial product\b"),
        ("documented APIs only", r"\bonly (?:to )?(?:its|their) documented APIs?\b"),
        ("the free plan's limit", r"\b300 requests an hour\b"),
        ("where it is stated", r"\]\(https://ecosyste\.ms/pricing\)"),
        ("credit", r"\bcredit ecosyste\.ms\b"),
    ],
)
def test_ecosystems_rate_limit_entry_says(rule: str, pattern: str) -> None:
    """The entry goes into the prompt of whichever agent holds the service."""
    bullet = rate_limit_bullet("ecosyste.ms")
    assert bullet, "the Rate limits section has no ecosyste.ms entry"
    assert re.search(pattern, bullet), f"the ecosyste.ms entry lacks: {rule}"


# @spec PRIOR-PKG-042
@pytest.mark.parametrize(
    ("rule", "pattern"),
    [
        ("lists naming a repository", r"awesome\.ecosyste\.ms/api/v1/projects/[^`|]*/lists\b"),
        ("lists on a topic", r"awesome\.ecosyste\.ms/api/v1/lists\?topic="),
        ("no list names it", r"\b404\b[^.|]*\bno (?:indexed )?list\b"),
        ("names and URLs only", r"\bjq\b[^|]*\bname\b[^|]*\burl\b"),
        ("not for work", r"\bfor work or a commercial product\b"),
        ("whichever routes are selected", r"\bwhether or not\b[^|]*\bselected\b"),
        ("when the service fails", r"\bthe service fails\b"),
        ("web search", r"\b[Ww]eb search\b"),
        ("GitHub code search", r"\bGitHub code search\b"),
    ],
)
def test_awesome_lists_row_uses_the_index_and_can_do_without_it(rule: str, pattern: str) -> None:
    """One request finds the lists that name a candidate, and its outage stops nothing."""
    assert re.search(pattern, route_line("Awesome lists")), f"the Awesome lists row lacks: {rule}"


# @spec PRIOR-SRC-010
def test_subagents_that_search_github_get_the_search_section() -> None:
    """The GitHub rows only link to the command, and a subagent can't follow the link."""
    pattern = r"subagent that will search GitHub[^.]*\]\(references/sources\.md#github-search\)"
    assert re.search(pattern, SKILL_MD.read_text())


def _names_route(text: str, route: str) -> bool:
    """Whether `text` names `route` as a whole name, not inside a longer word or host."""
    return re.search(rf"(?<![\w.-]){re.escape(route)}(?![\w-])", text) is not None


# @spec PRIOR-PKG-025
def test_routes_that_block_scripted_clients_name_an_alternative() -> None:
    """A blocked route says so, and points to another route that reaches the same projects."""
    rows = {row["route"].lower(): row["tactics"].lower() for row in route_table()}
    blocked = "blocks scripted clients"
    for name in ("codeberg search", "lib.rs"):
        assert name in rows, f"sources.md has no {name} route"
        assert rows[name].startswith(blocked), f"{name}'s tactics don't start with {blocked!r}"
    assert "pypi" in rows, "sources.md has no PyPI route"
    assert f"search page {blocked}" in rows["pypi"], f"PyPI doesn't say its search page {blocked}"
    fully_blocked = {name for name, tactics in rows.items() if tactics.startswith(blocked)}
    for name, tactics in rows.items():
        if blocked not in tactics:
            continue
        marker = re.search(r"\b(?:instead|use|search with)\b", tactics)
        assert marker, f"{name} blocks scripted clients but says nothing to use instead"
        after = tactics[marker.end() :]
        named = {other for other in rows if other != name and _names_route(after, other)}
        assert named, f"{name} blocks scripted clients but names no other route to use instead"
        assert not named & fully_blocked, (
            f"{name}'s alternative {named & fully_blocked} also blocks"
        )


# @spec PRIOR-PKG-016
def test_literature_routes_exist_and_each_names_a_different_substitute() -> None:
    """A literature outage has a named substitute, so one failing API doesn't end the search."""
    literature = [row for row in route_table() if row.get("kind", "").lower() == "literature"]
    assert any(re.search(r"approach|technique", row["trigger"].lower()) for row in literature)
    names = {row["route"].lower() for row in literature}
    for row in literature:
        own = row["route"].lower()
        named = {name for name in names - {own} if name in row["substitute"].lower()}
        assert named, f"{row['route']} names no other literature route as its substitute"
        assert own not in row["substitute"].lower(), f"{row['route']} names itself"


# @spec PRIOR-PKG-023
def test_openalex_and_semantic_scholar_substitutes_and_tactics() -> None:
    """OpenAlex falls back to OpenAIRE, and Semantic Scholar only recommends and looks up titles."""
    rows = {row["route"].lower(): row for row in route_table()}
    openalex = rows["openalex"]["substitute"].lower()
    assert "openaire" in openalex
    assert "semantic scholar" not in openalex
    s2 = rows["semantic scholar"]
    assert "openalex" in s2["substitute"].lower()
    tactics = s2["tactics"].lower()
    assert "recommend" in tactics
    assert re.search(r"exact[- ]title|search/match", tactics)
    assert not re.search(r"paper/search(?!/match)", tactics), "keyword search is not a tactic"
    for other in ("/citations", "/references"):
        assert other not in tactics, f"{other} is not a tactic"


# @spec PRIOR-PKG-015
def test_skill_carries_its_license() -> None:
    """A copy of the skill in another repo keeps the license text Apache-2.0 requires."""
    assert (SKILL / "LICENSE.txt").read_text() == (REPO_ROOT / "LICENSE").read_text()


# @spec PRIOR-PKG-017
def test_settings_template_values_are_all_empty() -> None:
    """The template ships blank, so copying it can never publish someone's key."""
    sections = settings_in_example()
    assert sections
    values = [(s, k, v) for s, keys in sections.items() for k, v in keys.items()]
    assert values
    assert all(value == "" for _, _, value in values), values


# @spec PRIOR-PKG-017
def test_every_setting_that_sources_names_is_in_the_template() -> None:
    """A setting the route table points at can be found, and filled in, in the template."""
    named = settings_named_in_sources()
    assert named, "sources.md names no `section.key` setting"
    in_template = {(s, k) for s, keys in settings_in_example().items() for k in keys}
    assert named <= in_template, sorted(named - in_template)


# @spec PRIOR-PKG-018
def test_each_setting_is_marked_and_says_where_to_register_and_its_terms() -> None:
    """Each setting's comment gives its mark, where to register, and its terms."""
    blocks = setting_comments()
    assert blocks
    for section, comment in blocks.items():
        text = _comment_text(comment)
        assert text.startswith(("required", "optional", "conditional")), f"[{section}] isn't marked"
        assert "https://" in comment, f"[{section}] gives no address"
        assert re.search(
            r"terms read|terms:\s*https?://|(?:not|n't) (?:yet )?(?:been )?read", text
        ), f"[{section}] says neither where its terms are nor that they weren't read"
        assert re.search(r"register|sign[ -]?up|no registration|account page", text), (
            f"[{section}] says neither where to register nor that no registration is needed"
        )
    assert set(blocks) == set(settings_in_example())
    assert all(len(keys) == 1 for keys in settings_in_example().values()), (
        "one comment block per setting means one setting per section"
    )


# @spec PRIOR-PKG-034
def test_bigquery_project_is_conditional_and_in_the_sandbox() -> None:
    """The BigQuery project is part of an optional set-up, and costs nothing."""
    assert "project" in settings_in_example().get("bigquery", {}), "no `bigquery.project`"
    text = _comment_text(setting_comments()["bigquery"])
    assert text.startswith("conditional"), "`bigquery.project` isn't marked conditional"
    assert "bigquery sandbox" in text
    assert re.search(r"(?:without|no) (?:a )?billing account", text)


# @spec PRIOR-PKG-035
def test_opening_comment_tells_undecided_from_declined() -> None:
    """A developer can see how to say "not now" and "never" apart."""
    text = _comment_text(opening_comment())
    blank = re.search(r"\bblank\b[^.]*(?:\bnot|n't) (?:yet )?decided\b[^.]*\bask", text)
    assert blank, "the opening comment doesn't say a blank value is undecided, so a run asks"
    declined = re.search(
        r"\bfalse\b[^.]*\bchose not to set\b[^.]*\b(?:doesn't|does not|won't|never) ask", text
    )
    assert declined, "the opening comment doesn't say `false` declines, so a run doesn't ask"


# @spec PRIOR-PKG-031
def test_pypi_route_searches_pipseeks_index_with_its_fallbacks() -> None:
    """PyPI's keyword search goes to a downloaded index, kept out of the repo, with fallbacks."""
    rows = {row["route"].lower(): row for row in route_table()}
    assert "pypi" in rows, "sources.md has no PyPI route"
    tactics = rows["pypi"]["tactics"]
    assert "pipseek" in tactics.lower()
    assert "pypi-index.tsv.gz" in tactics, "the index file isn't named"
    assert "pypi-index.tsv.gz.sha256" in tactics, "the checksum file isn't named"
    assert re.search(r"never staged, committed or redistributed", tactics), (
        "the tactics don't say the index is never staged, committed or redistributed"
    )
    fallbacks = re.search(r"fall(?:s)? back\b|fallbacks?\b", tactics, re.IGNORECASE)
    assert fallbacks, "the tactics name no fallback"
    after = tactics[fallbacks.start() :].lower()
    for route in ("pypi's bigquery table", "general web search"):
        assert route in rows, f"sources.md has no {route} route"
        assert _names_route(after, route), f"{route} isn't named as a fallback"


# @spec PRIOR-PKG-032
def test_pypi_bigquery_table_route() -> None:
    """BigQuery's PyPI table is a route of its own, with its filters, condition and access link."""
    rows = {row["route"].lower(): row for row in route_table()}
    assert "pypi's bigquery table" in rows, "sources.md has no PyPI's BigQuery table route"
    row = rows["pypi's bigquery table"]
    trigger = row["trigger"]
    assert "python" in trigger.lower()
    filters = [r"\bclassifiers?\b", r"\bupload (?:date|time)", r"\bdepend"]
    found = [re.search(pattern, trigger, re.IGNORECASE) for pattern in filters]
    assert all(found), f"the trigger lacks a filter: {trigger}"
    first, last = min(m.start() for m in found if m), max(m.start() for m in found if m)
    assert re.search(r"\bor\b", trigger[first:last]), "the filters aren't given as alternatives"
    assert "gcloud" in trigger, "the trigger doesn't name gcloud as its condition"
    assert "bigquery.project" in trigger, "the trigger doesn't name the bigquery.project setting"
    tactics = row["tactics"]
    assert "bigquery-public-data.pypi.distribution_metadata" in tactics
    lower = tactics.lower()
    assert "requires_dist" in tactics
    assert re.search(r"whole name[^.]*normali[sz]|normali[sz][^.]*whole name", lower), (
        "the dependents tactic doesn't match the whole name as PyPI normalizes it"
    )
    assert re.search(r"\bstart of each\b[^.]*requires_dist|requires_dist[^.]*\bstart\b", lower)
    assert "](#bigquery-access)" in route_line("PyPI's BigQuery table"), (
        "the row doesn't link to the BigQuery access section"
    )


# @spec PRIOR-PKG-036
@pytest.mark.parametrize("template", ["note-template.md", "report-template.md"])
def test_coverage_ledger_has_a_setup_column(template: str) -> None:
    """The ledger table gives each route's undecided or declined settings a place of their own."""
    text = (REFERENCES / template).read_text()
    match = re.search(r"^## Coverage ledger\s*\n\s*\n(\|.*\|)\s*$", text, flags=re.MULTILINE)
    assert match, f"{template} has no table under `## Coverage ledger`"
    header = [_plain(cell).lower() for cell in _cells(match.group(1))]
    assert header == ["route", "state", "queries or reason", "setup"], header


# @spec PRIOR-PKG-033
@pytest.mark.parametrize(
    ("rule", "pattern"),
    [
        ("sign in", r"`gcloud auth application-default login`"),
        ("no service-account key", r"(?:not|never|n't)\b[^.]*\bservice[- ]account key"),
        ("token", r"`gcloud auth application-default print-access-token`"),
        ("quota project header", r"`x-goog-user-project`"),
        ("dry run", r"\bdry[- ]run"),
        ("byte cap", r"`maximumBytesBilled`"),
        ("20 GB a query", r"\b20 GB\b"),
        ("50 GB a run", r"\b50 GB\b"),
        ("sandbox", r"\bBigQuery sandbox\b"),
        ("no bq", r"`bq`[^.]*\b(?:isn't|is not|not) used|(?:never|don't) use `bq`"),
        ("never relayed", r"\bnever relayed\b|\bnever relay\b"),
    ],
)
def test_bigquery_access_section_says(rule: str, pattern: str) -> None:
    """Every BigQuery route shares one set of access rules, in a section of its own."""
    section = sources_section("BigQuery access")
    assert section, "sources.md has no `BigQuery access` section"
    assert re.search(pattern, section), f"the BigQuery access section doesn't give: {rule}"


# @spec PRIOR-PKG-019
def test_git_ignores_the_real_settings_file() -> None:
    """A filled-in settings file can't be committed by accident in this repo."""
    result = subprocess.run(  # noqa: S603
        ["git", "check-ignore", "-q", SETTINGS_FILE],  # noqa: S607
        cwd=REPO_ROOT,
        check=False,
    )
    assert result.returncode == 0


# @spec PRIOR-PKG-020
def test_sources_has_an_access_settings_section() -> None:
    """The route table's companion says which route uses which setting, and how to ignore it."""
    section = access_settings_section()
    assert section, "sources.md has no `Access settings` section"
    assert SETTINGS_FILE in section
    assert ".gitignore" in section
    routes = [row["route"].lower() for row in route_table()]
    in_template = {f"{s}.{k}" for s, keys in settings_in_example().items() for k in keys}
    for name in sorted(in_template | {f"{s}.{k}" for s, k in settings_named_in_sources()}):
        lines = [line.lower() for line in section.splitlines() if f"`{name}`" in line]
        assert lines, f"the Access settings section doesn't name `{name}`"
        assert any(route in line for line in lines for route in routes), (
            f"`{name}` isn't paired with the route that uses it"
        )


# @spec PRIOR-PKG-021
def test_rate_limits_section_names_every_queried_route() -> None:
    """Every route the agent queries has its stated rate limit, or a note that none is stated."""
    section = sources_section("Rate limits").lower()
    assert section, "sources.md has no `Rate limits` section"
    assert "default" in section
    queried = [row["route"] for row in route_table() if row.get("kind", "").lower() != "local"]
    missing = [route for route in queried if route.lower() not in section]
    assert not missing, f"no rate limit given for: {missing}"


# Each settings section in the template, and the name its service's bullet uses in `sources.md`.
SETTING_SERVICES = {
    "openalex": "OpenAlex",
    "crossref": "Crossref",
    "semanticscholar": "Semantic Scholar",
    "bigquery": "BigQuery",
}
# The services whose setting's value buys a limit of its own (a key, or Crossref's polite-pool
# address). BigQuery's project sets no rate: its quotas are far above a search's needs.
KEYED_LIMIT_SERVICES = {s: name for s, name in SETTING_SERVICES.items() if s != "bigquery"}


def rate_limit_bullet(service: str) -> str:
    """The Rate limits bullet whose bold name is `service`, or an empty string."""
    for bullet in re.split(r"\n(?=- )", sources_section("Rate limits")):
        if re.match(rf"- \*\*{re.escape(service)}:?\*\*", bullet.strip()):
            return str(bullet)
    return ""


def value_carriers(text: str) -> set[str]:
    """Backticked names that `text` calls a parameter or header, other than the user agent.

    Matches "the `x-api-key` header", "the `api_key` query parameter", "header `x-api-key`".
    """
    after = re.findall(r"`([^`]+)`\s+(?:[\w-]+\s+)?(?:parameter|header)\b", text)
    before = re.findall(r"\b(?:parameter|header)\s+`([^`]+)`", text)
    return {name for name in after + before if name.lower() != "user-agent"}


@pytest.mark.parametrize(
    ("text", "carriers"),
    [
        ("sent in the `x-api-key` request header", {"x-api-key"}),
        ("as the `api_key` query parameter", {"api_key"}),
        ("the header `Authorization`", {"Authorization"}),
        ("Crossref also asks for a `User-Agent` header", set()),
    ],
)
def test_value_carriers(text: str, carriers: set[str]) -> None:
    """The carrier check accepts the usual phrasings and ignores the user agent."""
    assert value_carriers(text) == carriers


# @spec PRIOR-PKG-020
@pytest.mark.parametrize(
    "setting",
    sorted(f"{s}.{k}" for s, keys in settings_in_example().items() for k in keys),
)
def test_access_settings_name_how_each_value_is_sent(setting: str) -> None:
    """An agent can send each setting's value the way its service expects, without guessing."""
    lines = [line for line in access_settings_section().splitlines() if f"`{setting}`" in line]
    assert lines, f"the Access settings section doesn't name `{setting}`"
    assert value_carriers(" ".join(lines)), (
        f"`{setting}` doesn't say which parameter or header carries its value"
    )


def test_every_template_setting_has_a_service_name() -> None:
    """The service-name mapping covers every setting the template has."""
    assert set(settings_in_example()) == set(SETTING_SERVICES)


# PRIOR-PKG-022 applies to each service that states a limit for requests that carry its setting's
# value, which is every service with a setting but BigQuery.
# @spec PRIOR-PKG-022
@pytest.mark.parametrize(("section", "service"), sorted(KEYED_LIMIT_SERVICES.items()))
def test_rate_limits_give_the_limit_with_each_setting(section: str, service: str) -> None:
    """A run with a key or contact address set paces to the limit for requests that carry it."""
    bullet = rate_limit_bullet(service)
    assert bullet, f"the Rate limits section has no bullet for {service}"
    with_value = r"\bwith (?:a|an|its|the|one)\b[^.;]*\b(?:key|address)\b|polite pool|\bper key\b"
    clauses = [c for c in re.split(r";|\.\s", bullet) if re.search(with_value, c, re.IGNORECASE)]
    assert any(re.search(r"\d", clause) for clause in clauses), (
        f"the {service} bullet gives no limit for requests that carry `{section}`'s value"
    )
    assert "https://" in bullet, f"the {service} bullet doesn't say where its limit is stated"


def test_eval_citations_name_eval_specs() -> None:
    """Eval cases cite only specs that the specs file marks as verified by evals."""
    stray = sorted(set(cited_by_evals(SUITE)) - set(eval_spec_ids()))
    assert not stray, stray


@pytest.mark.parametrize("spec", eval_spec_ids())
def test_eval_spec_is_exercised_by_an_eval_case(spec: str) -> None:
    """Every eval-verified spec has at least one eval case that exercises it."""
    assert spec in cited_by_evals(SUITE)


# @spec PRIOR-TRIG-008
@pytest.mark.parametrize("name", sorted(TRIGGER_CASES))
def test_trigger_case_appends_the_trigger_rule(name: str) -> None:
    """The appended system prompt is the rule under a session's header, and nothing else.

    The runner loads no `.claude/` folder, so a copy that drifts tests a rule nobody loads.
    """
    appended = frontmatter(SUITE / name / "prompt.md").get("append_system_prompt", "")
    assert appended.strip() == f"{TRIGGER_RULE_HEADER}\n\n{TRIGGER_RULE.read_text().strip()}"


# @spec PRIOR-TRIG-008
def test_no_other_case_carries_the_trigger_rule() -> None:
    """The other cases test the description, so none of the rule's sentences reaches them."""
    pieces = [TRIGGER_RULE_HEADER, *trigger_rule_sentences()]
    carrying = [
        case.name
        for case in eval_cases(SUITE)
        if case.name not in TRIGGER_CASES
        and any(piece in (case / "prompt.md").read_text() for piece in pieces)
    ]
    assert not carrying, carrying


# @spec PRIOR-TRIG-009
def test_trigger_tag_marks_the_trigger_cases() -> None:
    """The tag selects the eight cases, so one command runs them all and nothing else."""
    tagged = {
        case.name
        for case in eval_cases(SUITE)
        if "trigger" in frontmatter(case / "prompt.md").get("tags", [])
    }
    assert tagged == TRIGGER_CASES


def suite_run_command(tag: str) -> list[str]:
    """The arguments of the one command in the evals README that runs the suite's cases by a tag."""
    commands = [
        shlex.split(command)
        for block in re.findall(r"```bash\n(.*?)```", EVALS_README.read_text(), re.DOTALL)
        for command in block.replace("\\\n", " ").splitlines()
        if "--eval-dir evals/prior-art-search " in command and f"--tag {tag} " in command
    ]
    assert len(commands) == 1, commands
    return commands[0]


# @spec PRIOR-TRIG-009
def test_trigger_run_command_has_no_baseline_arm() -> None:
    """Without the plugin the rule names a skill that isn't there, so that arm shows nothing."""
    command = suite_run_command("trigger")
    assert command[command.index("--ablation") + 1] == "none"


def test_trigger_run_command_grants_what_the_online_one_does() -> None:
    """Half the trigger cases are online, so a host missing from the copy breaks their routes."""
    trigger, online = suite_run_command("trigger"), suite_run_command("online")
    granted = trigger[trigger.index("--allow-tools") :]
    assert granted == online[online.index("--allow-tools") :]


def manual_script_names() -> set[str]:
    """The spec IDs that the `##` headings of the suite's `manual.md` name."""
    headings = re.findall(r"^## (.+)$", MANUAL.read_text(), re.MULTILINE)
    return {spec for heading in headings for spec in re.findall(r"PRIOR-[A-Z]+-\d{3}", heading)}


# lidc reads no citation from `manual.md`, so this test carries one for every manual-verified spec.
# @spec PRIOR-RLY-001, PRIOR-RLY-002, PRIOR-RLY-003, PRIOR-RLY-004
# @spec PRIOR-RLY-006, PRIOR-RLY-007, PRIOR-RLY-008, PRIOR-RLY-009, PRIOR-RLY-010
# @spec PRIOR-RLY-013, PRIOR-RLY-014, PRIOR-RLY-015, PRIOR-RLY-016, PRIOR-RLY-017
# @spec PRIOR-RLY-018, PRIOR-RLY-019, PRIOR-RLY-020, PRIOR-RLY-021, PRIOR-RLY-022
# @spec PRIOR-RLY-023, PRIOR-RLY-024, PRIOR-RLY-025, PRIOR-RLY-026, PRIOR-RLY-027
# @spec PRIOR-RLY-028, PRIOR-RLY-029
# @spec PRIOR-LIT-021, PRIOR-LIT-029, PRIOR-LIT-030, PRIOR-LIT-031
# @spec PRIOR-ACC-017, PRIOR-ACC-019, PRIOR-ACC-022, PRIOR-ACC-023, PRIOR-ACC-025
# @spec PRIOR-BQ-002, PRIOR-BQ-003, PRIOR-BQ-004, PRIOR-BQ-005, PRIOR-BQ-006, PRIOR-BQ-007
# @spec PRIOR-BQ-008, PRIOR-BQ-009, PRIOR-BQ-010, PRIOR-BQ-011, PRIOR-BQ-012, PRIOR-BQ-013
# @spec PRIOR-BQ-014, PRIOR-BQ-015, PRIOR-BQ-016, PRIOR-BQ-017
@pytest.mark.parametrize("spec", manual_spec_ids())
def test_manual_spec_is_named_by_a_manual_script(spec: str) -> None:
    """Every manual-verified spec is named in the heading of a script in `manual.md`."""
    assert spec in manual_script_names()
