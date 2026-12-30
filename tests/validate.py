"""Validate the schema, synthetic examples and one or more skills directories."""
import json
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "examples/skills"


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def check_skill(folder, validator):
    data = read(folder / "metadata.json")
    validator.validate(data)
    lines = (folder / "SKILL.md").read_text(encoding="utf-8").splitlines()
    if not lines or lines[0] != "---":
        raise ValueError(f"{folder}: missing YAML front matter")
    end = lines.index("---", 1)
    header = yaml.safe_load("\n".join(lines[1:end]))
    if not isinstance(header, dict) or header.get("name") != folder.name or data["id"] != folder.name:
        raise ValueError(f"{folder}: name, id and folder must match")
    description = header.get("description")
    if not isinstance(description, str) or not description.strip() or len(description) > 1024:
        raise ValueError(f"{folder}: invalid description")
    if not any(line.strip() for line in lines[end + 1:]):
        raise ValueError(f"{folder}: missing instructions")
    print(f"{header['name']} {data['version']} — {description}")


def test_schema(validator):
    own = read(EXAMPLES / "demo-heading/metadata.json")
    other = read(EXAMPLES / "demo-list/metadata.json")
    upstream = other["upstream"]
    validator.validate(dict(other, version="1.0.0-rc.1+build.2", locallyModified=False,
                            upstream=dict(upstream, refType="branch", ref="main", version=None, path=".")))
    bad = [dict(own, **change) for change in [
        {"schemaVersion": "2.0.0"}, {"id": "bad--id"}, {"version": "01.2.3"},
        {"version": "1.0.0-01"}, {"origin": "unknown"}, {"upstream": upstream},
        {"locallyModified": True}, {"visibility": "private"}, {"name": "copy"},
        {"description": "copy"}, {"license": " "}, {"languages": ["en", "en"]},
        {"categories": []}, {"origin": "third-party"}]]
    bad.extend(dict(other, upstream=dict(upstream, **change)) for change in [
        {"repository": "invalid"}, {"path": "../demo"}, {"path": "a/../demo"},
        {"refType": "head"}, {"ref": ""}, {"commit": "abc1234"},
        {"importedAt": "2026-02-30"}, {"version": ""}])
    for key in other:
        bad.append({k: v for k, v in other.items() if k != key})
    for key in upstream:
        bad.append(dict(other, upstream={k: v for k, v in upstream.items() if k != key}))
    for sample in bad:
        if validator.is_valid(sample):
            raise AssertionError(f"Unexpectedly accepted {sample}")
    print(f"Schema OK, branch fixture OK, {len(bad)} invalid cases rejected")


if __name__ == "__main__":
    schema = read(ROOT / "schemas/metadata.schema.json")
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    test_schema(validator)
    for example in ("demo-heading", "demo-list"):
        check_skill(EXAMPLES / example, validator)
    seen = set()
    for directory in map(Path, sys.argv[1:] or [ROOT / "skills"]):
        for folder in sorted(directory.iterdir()):
            if folder.name == ".gitkeep":
                continue
            if not folder.is_dir() or folder.name in seen:
                raise ValueError(f"{folder}: expected a unique skill directory")
            check_skill(folder, validator)
            seen.add(folder.name)
    print(f"Validated {len(seen)} registry skills")
