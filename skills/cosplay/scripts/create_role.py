#!/usr/bin/env python3
"""Create a standalone role skill from an explicit JSON specification; never overwrite."""

import argparse
import json
import re
import shutil
from pathlib import Path


TEXT_FIELDS = ("name", "title", "description", "mission", "domain")
LIST_FIELDS = (
    "inputs", "workflow", "toolkit", "verification", "deliverables", "acceptance", "boundaries",
    "handoffs", "style", "examples",
)


def validate_spec(spec):
    if not isinstance(spec, dict):
        raise ValueError("Role specification must be a JSON object")
    expected = set(TEXT_FIELDS + LIST_FIELDS)
    missing, unknown = expected - spec.keys(), spec.keys() - expected
    if missing or unknown:
        raise ValueError(f"Field mismatch; missing: {sorted(missing)}; unknown: {sorted(unknown)}")
    for field in TEXT_FIELDS:
        if not isinstance(spec[field], str) or not spec[field].strip():
            raise ValueError(f"{field} must be a nonempty string")
        if spec[field] != spec[field].strip():
            raise ValueError(f"{field} must not have surrounding whitespace")
    name = spec["name"]
    if len(name) > 63 or not re.fullmatch(r"cos-[a-z0-9]+(?:-[a-z0-9]+)*", name):
        raise ValueError("name must start with cos-, use lowercase letters, digits, and hyphens, and have at most 63 characters")
    for field in ("title", "description", "domain"):
        if "\n" in spec[field] or "\r" in spec[field]:
            raise ValueError(f"{field} must be a single line")
    if len(spec["description"]) > 1024 or any(c in spec["description"] for c in "<>"):
        raise ValueError("description must have at most 1024 characters and no angle brackets")
    for field in LIST_FIELDS:
        value = spec[field]
        if not isinstance(value, list) or not value:
            raise ValueError(f"{field} must be a nonempty array of strings")
        if any(not isinstance(x, str) or not x.strip() for x in value):
            raise ValueError(f"{field} must not contain empty or non-string entries")
    return spec


def render(spec):
    template = Path(__file__).resolve().parent.parent / "assets" / "role-skill.md.tpl"
    values = {key: spec[key] for key in TEXT_FIELDS}
    values["description_yaml"] = json.dumps(spec["description"], ensure_ascii=False)
    for field in LIST_FIELDS:
        rows = []
        for i, value in enumerate(spec[field], 1):
            prefix = f"{i}. " if field == "workflow" else "- "
            rows.append(prefix + value.strip().replace("\n", "\n" + " " * len(prefix)))
        values[field] = "\n".join(rows)
    return re.sub(r"\{\{([a-z_]+)\}\}", lambda m: values[m[1]], template.read_text(encoding="utf-8"))


def create_role(spec, output_dir):
    spec = validate_spec(spec)
    content = render(spec)
    output_dir = Path(output_dir).expanduser()
    target = output_dir / spec["name"]
    # mkdir is exclusive, so existing directories and symlinks are never replaced.
    output_dir.mkdir(parents=True, exist_ok=True)
    target.mkdir(exist_ok=False)
    try:
        (target / "agents").mkdir()
        (target / "references").mkdir()
        (target / "SKILL.md").write_text(content, encoding="utf-8")
        q = lambda value: json.dumps(value, ensure_ascii=False)
        metadata = (
            "interface:\n"
            f"  display_name: {q(spec['name'] + ' · ' + spec['title'])}\n"
            '  short_description: "Apply a custom role with domain-specific outputs, evidence, checks, and handoffs"\n'
            f"  default_prompt: {q('Use $' + spec['name'] + ' to complete this task from the available materials and deliver a verifiable result.')}\n"
        )
        (target / "agents" / "openai.yaml").write_text(metadata, encoding="utf-8")
        (target / "references" / "role-profile.json").write_text(
            json.dumps(spec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
    except Exception:
        # Only remove the fresh directory owned by this invocation.
        shutil.rmtree(target)
        raise
    return target.resolve()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--spec", required=True, type=Path, help="UTF-8 JSON role specification")
    parser.add_argument("--output-dir", required=True, type=Path, help="Parent directory for the skill")
    args = parser.parse_args()
    try:
        with args.spec.open(encoding="utf-8") as source:
            spec = json.load(source)
        target = create_role(spec, args.output_dir)
    except (ValueError, OSError) as error:
        parser.exit(1, f"Creation failed: {error}\n")
    print(target)


if __name__ == "__main__":
    main()
