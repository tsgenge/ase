#!/usr/bin/env python3
"""Validate per-repo ASE skill options files.

Checks every skills/*/references/options.json against the schema for the
owning skill. Values may be null (unset); set values must match the
expected type, and repo-relative paths must point at an existing directory.
"""

import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = REPO_ROOT / "skills"

# key -> expected JSON type; None means the option is unset
SCHEMAS = {
    "ase-mission-brief": {
        "commitAfterAseAction": "bool",
        "selfApproval": "bool",
        "mentorshipPackPath": "path",
        "workflowRunbookPath": "path",
        "missionsPath": "path",
    },
    "ase-mentorship-pack": {
        "commitAfterAseAction": "bool",
        "mentorshipPackPath": "path",
        "missionsPath": "path",
    },
    "ase-workflow-runbook": {
        "commitAfterAseAction": "bool",
        "workflowRunbookPath": "path",
        "missionsPath": "path",
    },
    "ase-merge-readiness": {
        "commitAfterAseAction": "bool",
        "selfApproval": "bool",
        "createPrAtMergeReadiness": "bool",
        "mergePrOnAccept": "bool",
        "missionsPath": "path",
    },
    "ase-continuity-pack": {
        "commitAfterAseAction": "bool",
        "missionsPath": "path",
    },
    "ase-consultation-request": {
        "commitAfterAseAction": "bool",
        "missionsPath": "path",
    },
    "ase-resolution-record": {
        "commitAfterAseAction": "bool",
        "selfApproval": "bool",
        "missionsPath": "path",
    },
}

errors = []
warnings = []


def check_path(value, where):
    p = Path(value)
    if p.is_absolute() or ".." in p.parts:
        errors.append(f"{where}: path must be repo-relative without '..': {value!r}")
        return
    if not (REPO_ROOT / value).is_dir():
        errors.append(f"{where}: path does not exist in repo: {value!r}")


def main():
    files = sorted(SKILLS_DIR.glob("*/references/options.json"))
    if not files:
        print("No skills/*/references/options.json files found.")
        return 0

    for f in files:
        skill = f.parent.parent.name
        rel = f.relative_to(REPO_ROOT)
        schema = SCHEMAS.get(skill)
        if schema is None:
            warnings.append(f"{rel}: no options schema for skill {skill!r}; skipping")
            continue
        try:
            data = json.loads(f.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            errors.append(f"{rel}: invalid JSON: {e}")
            continue
        if not isinstance(data, dict):
            errors.append(f"{rel}: top level must be a JSON object")
            continue
        for key, value in data.items():
            if key not in schema:
                errors.append(f"{rel}: unknown option {key!r}")
                continue
            if value is None:
                continue
            expected = schema[key]
            where = f"{rel}:{key}"
            if expected == "bool" and not isinstance(value, bool):
                errors.append(f"{where}: expected true/false, got {value!r}")
            elif expected == "path":
                if not isinstance(value, str) or not value.strip():
                    errors.append(f"{where}: expected a non-empty path string")
                else:
                    check_path(value, where)

    for w in warnings:
        print(f"WARNING: {w}")
    for e in errors:
        print(f"ERROR: {e}")
    print(f"Checked {len(files)} options file(s): {len(errors)} error(s), {len(warnings)} warning(s).")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
