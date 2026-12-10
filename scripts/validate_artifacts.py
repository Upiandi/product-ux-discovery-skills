#!/usr/bin/env python3
"""Validate a Product & UX Discovery dossier.

Usage:
    python3 scripts/validate_artifacts.py <discovery-folder> [--library <path>]

Checks, per artifact (00-index.md and 01 to 05):
  * the file exists
  * YAML frontmatter is present and carries the shared schema fields
  * status is one of draft, in-review, validated
  * stage and skill match the artifact
  * every required section heading is present, in template order
  * evidence label counts in the body match the frontmatter evidence_counts
  * every method named in methods_used exists in the validated methods library
  * artifact 03 lists at least three anti-scope items
  * artifact 04 carries the four mandatory edge case subsections

HTML comments are ignored for counting and for section-content checks, so the
guidance text inside the templates never counts as content.

Exit code 0 means no errors. Warnings never change the exit code.
Standard library only.
"""

import argparse
from datetime import date
import re
import sys
from pathlib import Path

LABELS = {
    "[USER-FACT]": "user_fact",
    "[FIELD-EVIDENCE]": "field_evidence",
    "[RESEARCH]": "research",
    "[HYPOTHESIS]": "hypothesis",
}

STATUSES = {"draft", "in-review", "validated"}

ARTIFACTS = {
    "00-index.md": {
        "stage": "index",
        "skill": "product-ux-discovery",
        "sections": [
            "Project Snapshot",
            "Stage Status",
            "Key Findings",
            "Gate Verdict",
            "Open Risks",
            "Build Handoff Brief",
        ],
    },
    "01-problem-framing.md": {
        "stage": "1",
        "skill": "problem-framing-validation",
        "sections": [
            "Problem Statement",
            "Business Context",
            "Who Experiences It",
            "Frequency and Severity",
            "Current Alternatives and Their Costs",
            "Real Workflow Map",
            "Validation Verdict",
            "Unchecked Assumptions and Smallest Tests",
            "Methods Used",
            "Open Risks",
        ],
    },
    "02-user-psychology.md": {
        "stage": "2",
        "skill": "user-psychology-mapping",
        "sections": [
            "Primary User",
            "Mental Model",
            "Motivations",
            "Pain Points",
            "Cognitive Friction in the Real Workflow",
            "Doubts and Trust Triggers",
            "Decision Triggers",
            "Methods Used",
            "Open Risks",
        ],
    },
    "03-business-ux-strategy.md": {
        "stage": "3",
        "skill": "business-ux-strategy",
        "sections": [
            "Business Goal and Success Metric",
            "Value Proposition Options and the Chosen One",
            "Differentiation",
            "Offer and Main Action",
            "Anti-Scope",
            "Hypothesis Risks",
            "Methods Used",
        ],
    },
    "04-journey-ia.md": {
        "stage": "4",
        "skill": "psych-driven-journey-ia",
        "sections": [
            "Primary Journey",
            "Information Architecture",
            "Edge Cases",
            "Content Requirements",
            "Methods Used",
            "Open Risks",
        ],
    },
    "05-ux-gate-report.md": {
        "stage": "5",
        "skill": "pre-build-ux-gate",
        "sections": [
            "Checklist per Artifact",
            "Evidence Counts",
            "Method Audit",
            "Verdict",
            "Blocking Issues",
            "Open Risks",
            "Override Record",
        ],
    },
}

EDGE_CASES = [
    "Incomplete Input or Interrupted Workflow",
    "Cost, Effort, or Switching Resistance",
    "Trust or Data Accuracy Doubt",
    "Repeat User and Integration Failure Recovery",
]


def strip_comments(text):
    return re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)


def split_frontmatter(text):
    """Return (frontmatter_text, body). Frontmatter must open the file."""
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return None, text
    return text[4:end], text[end + 5:]


def parse_frontmatter(fm_text):
    """Parse the small, fixed subset of YAML this schema uses.

    Supports top-level `key: value`, an inline list `key: [a, b]`, a block
    list under `methods_used`, and the nested `evidence_counts` mapping.
    """
    data = {}
    counts = {}
    in_counts = False
    in_methods = False
    for raw in fm_text.splitlines():
        if not raw.strip():
            continue
        if not raw.startswith((" ", "\t")):
            in_counts = raw.startswith("evidence_counts:")
            in_methods = raw.startswith("methods_used:")
            if in_counts or in_methods:
                value = raw.split(":", 1)[1].strip()
                if in_methods and value.startswith("["):
                    inner = value.strip("[]").strip()
                    data["methods_used"] = [
                        item.strip().strip('"').strip("'")
                        for item in inner.split(",")
                        if item.strip()
                    ]
                continue
            key, _, value = raw.partition(":")
            data[key.strip()] = value.strip().strip('"').strip("'")
        else:
            line = raw.strip()
            if in_counts and ":" in line:
                key, _, value = line.partition(":")
                try:
                    counts[key.strip()] = int(value.strip())
                except ValueError:
                    counts[key.strip()] = None
            elif in_methods and line.startswith("- "):
                data.setdefault("methods_used", []).append(
                    line[2:].strip().strip('"').strip("'")
                )
    data["evidence_counts"] = counts
    data.setdefault("methods_used", [])
    return data


def library_method_names(library_path):
    """Method names are the level-3 headings in the library file."""
    if library_path is None or not library_path.exists():
        return None
    names = set()
    for line in library_path.read_text(encoding="utf-8").splitlines():
        if line.startswith("### "):
            names.add(line[4:].strip())
    return names


def section_bodies(body):
    """Map each level-2 heading to the text under it (comments stripped)."""
    parts = re.split(r"(?m)^## ", body)
    sections = {}
    order = []
    for part in parts[1:]:
        title, _, rest = part.partition("\n")
        title = title.strip()
        sections[title] = rest
        order.append(title)
    return sections, order


def is_valid_iso_date(value):
    if not isinstance(value, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        return False
    try:
        date.fromisoformat(value)
        return True
    except ValueError:
        return False


def parse_index_stage_statuses(stage_status_body):
    """Extract {artifact_filename: status} from the Stage Status markdown table."""
    statuses = {}
    for line in stage_status_body.splitlines():
        stripped = line.strip()
        if not stripped.startswith("|") or stripped.startswith("| ---"):
            continue
        cells = [cell.strip() for cell in stripped.strip("|").split("|")]
        if len(cells) >= 3 and cells[1].endswith(".md"):
            statuses[cells[1]] = cells[2]
    return statuses


def validate_file(path, spec, library_names, report):
    name = path.name
    text = path.read_text(encoding="utf-8")
    fm_text, body = split_frontmatter(text)
    if fm_text is None:
        report.error(name, "missing YAML frontmatter")
        return None
    fm = parse_frontmatter(fm_text)
    body = strip_comments(body)

    for field in ("stage", "skill", "status", "created", "updated",
                  "primary_user", "main_action"):
        if field not in fm:
            report.error(name, f"frontmatter field missing: {field}")
    for date_field in ("created", "updated"):
        if date_field in fm and not is_valid_iso_date(fm.get(date_field)):
            report.error(
                name,
                f"{date_field} is {fm.get(date_field)!r}, expected YYYY-MM-DD",
            )
    if str(fm.get("stage")) != spec["stage"]:
        report.error(
            name,
            f"stage is {fm.get('stage')!r}, expected {spec['stage']!r}",
        )
    if fm.get("skill") != spec["skill"]:
        report.error(
            name,
            f"skill is {fm.get('skill')!r}, expected {spec['skill']!r}",
        )
    if fm.get("status") not in STATUSES:
        report.error(
            name,
            f"status is {fm.get('status')!r}, expected one of {sorted(STATUSES)}",
        )

    # Sections: presence, order, and non-empty content.
    sections, order = section_bodies(body)
    positions = []
    for wanted in spec["sections"]:
        if wanted not in sections:
            report.error(name, f"required section missing: {wanted}")
        else:
            positions.append(order.index(wanted))
            if not sections[wanted].strip():
                report.warn(name, f"section is empty: {wanted}")
    if positions != sorted(positions):
        report.error(name, "required sections are out of template order")

    # Evidence labels: body counts must match the frontmatter.
    # Ignore zero-count summary phrases like "0 [RESEARCH]" or "0 [FIELD-EVIDENCE]".
    zero_summary_re = re.compile(
        r"(?<!\d)\b0\s+\[(?:USER-FACT|FIELD-EVIDENCE|RESEARCH|HYPOTHESIS)(?::[^\]]*)?\]"
    )
    countable_body = zero_summary_re.sub("", body)
    counts = fm.get("evidence_counts", {})
    for label, key in LABELS.items():
        if label == "[RESEARCH]":
            actual = len(re.findall(r"\[RESEARCH(?::[^\]]*)?\]", countable_body))
        else:
            actual = countable_body.count(label)
        declared = counts.get(key)
        if declared is None:
            report.error(name, f"evidence_counts.{key} missing or not a number")
        elif declared != actual:
            report.error(
                name,
                f"evidence_counts.{key} is {declared}, body contains {actual} {label}",
            )

    # Every [RESEARCH] claim must carry a source URL on the same line.
    for lineno, line in enumerate(body.splitlines(), start=1):
        clean_line = zero_summary_re.sub("", line)
        if re.search(r"\[RESEARCH(?::[^\]]*)?\]", clean_line) and not re.search(r"https?://\S+", clean_line):
            report.error(
                name,
                f"[RESEARCH] claim on body line {lineno} is missing a source URL",
            )

    # Methods: every named method must exist in the library and appear in Methods Used.
    if library_names is not None:
        for method in fm.get("methods_used", []):
            if method not in library_names:
                report.error(
                    name,
                    f"method not in validated methods library: {method}",
                )
    elif fm.get("methods_used"):
        report.warn(name, "methods_used present but no library file found to check against")

    if name in ("01-problem-framing.md", "02-user-psychology.md",
                "03-business-ux-strategy.md", "04-journey-ia.md"):
        methods_body = sections.get("Methods Used", "")
        for method in fm.get("methods_used", []):
            if method not in methods_body:
                report.error(
                    name,
                    f"method in frontmatter missing from Methods Used section: {method}",
                )

    # Artifact-specific rules.
    if name == "03-business-ux-strategy.md" and "Anti-Scope" in sections:
        items = re.findall(r"(?m)^\s*(?:-|\d+\.)\s+\S", sections["Anti-Scope"])
        if len(items) < 3:
            report.error(
                name,
                f"Anti-Scope lists {len(items)} item(s), at least 3 are required",
            )
    if name == "04-journey-ia.md" and "Edge Cases" in sections:
        for case in EDGE_CASES:
            if f"### {case}" not in sections["Edge Cases"] and case not in sections["Edge Cases"]:
                report.error(name, f"mandatory edge case missing: {case}")
    if name == "05-ux-gate-report.md" and "Verdict" in sections:
        verdict_text = sections["Verdict"]
        if not any(v in verdict_text for v in ("PASS WITH RISKS", "PASS", "FAIL")):
            report.error(name, "Verdict section does not state PASS, PASS WITH RISKS, or FAIL")
    return {"fm": fm, "sections": sections}


class Report:
    def __init__(self):
        self.errors = []
        self.warnings = []

    def error(self, name, message):
        self.errors.append(f"ERROR {name}: {message}")

    def warn(self, name, message):
        self.warnings.append(f"WARN  {name}: {message}")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("discovery", type=Path, help="path to the discovery/ folder")
    parser.add_argument(
        "--library",
        type=Path,
        default=None,
        help="path to validated-methods.md (default: ../../references/validated-methods.md relative to this script)",
    )
    parser.add_argument(
        "--allow-partial",
        action="store_true",
        help="validate only the artifact files present instead of requiring all six",
    )
    args = parser.parse_args(argv)

    folder = args.discovery
    if not folder.is_dir():
        print(f"ERROR: not a directory: {folder}")
        return 2

    library = args.library
    if library is None:
        base = Path(__file__).resolve()
        for candidate in (
            base.parent.parent / "references" / "validated-methods.md",
            base.parent.parent.parent / "references" / "validated-methods.md",
            base.parent.parent.parent.parent / "references" / "validated-methods.md",
        ):
            if candidate.exists():
                library = candidate
                break
    library_names = library_method_names(library)

    report = Report()
    results = {}
    for filename, spec in ARTIFACTS.items():
        path = folder / filename
        if not path.exists():
            if not args.allow_partial:
                report.error(filename, "artifact file is missing")
            continue
        res = validate_file(path, spec, library_names, report)
        if res is not None:
            results[filename] = res

    if "00-index.md" in results and "Stage Status" in results["00-index.md"]["sections"]:
        table_statuses = parse_index_stage_statuses(
            results["00-index.md"]["sections"]["Stage Status"]
        )
        for filename, table_status in table_statuses.items():
            if filename in results:
                actual_status = results[filename]["fm"].get("status")
                if table_status != actual_status:
                    report.error(
                        "00-index.md",
                        f"Stage Status for {filename} is {table_status!r}, "
                        f"but {filename} has status {actual_status!r}",
                    )

    for line in report.errors + report.warnings:
        print(line)
    print(
        f"\n{len(report.errors)} error(s), {len(report.warnings)} warning(s) "
        f"in {folder}"
    )
    return 1 if report.errors else 0


if __name__ == "__main__":
    sys.exit(main())
