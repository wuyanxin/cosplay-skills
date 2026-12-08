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
        raise ValueError("角色规格必须是 JSON 对象")
    expected = set(TEXT_FIELDS + LIST_FIELDS)
    missing, unknown = expected - spec.keys(), spec.keys() - expected
    if missing or unknown:
        raise ValueError(f"字段不匹配；缺失：{sorted(missing)}；未知：{sorted(unknown)}")
    for field in TEXT_FIELDS:
        if not isinstance(spec[field], str) or not spec[field].strip():
            raise ValueError(f"{field} 必须是非空字符串")
        if spec[field] != spec[field].strip():
            raise ValueError(f"{field} 不应有首尾空白")
    name = spec["name"]
    if len(name) > 63 or not re.fullmatch(r"cos-[a-z0-9]+(?:-[a-z0-9]+)*", name):
        raise ValueError("name 必须为 cos- 开头的小写英文、数字和连字符，最多 63 字符")
    for field in ("title", "description", "domain"):
        if "\n" in spec[field] or "\r" in spec[field]:
            raise ValueError(f"{field} 必须为单行")
    if len(spec["description"]) > 1024 or any(c in spec["description"] for c in "<>"):
        raise ValueError("description 最多 1024 字符且不能含尖括号")
    for field in LIST_FIELDS:
        value = spec[field]
        if not isinstance(value, list) or not value:
            raise ValueError(f"{field} 必须是非空字符串数组")
        if any(not isinstance(x, str) or not x.strip() for x in value):
            raise ValueError(f"{field} 不能包含空项或非字符串")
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
            '  short_description: "按自定义领域、任务与验收标准工作，提供可复用的专业角色协作能力"\n'
            f"  default_prompt: {q('请使用 $' + spec['name'] + '，根据当前任务和材料完成专业工作，交付可验收成果。')}\n"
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
    parser.add_argument("--spec", required=True, type=Path, help="UTF-8 JSON 角色规格")
    parser.add_argument("--output-dir", required=True, type=Path, help="技能父目录")
    args = parser.parse_args()
    try:
        with args.spec.open(encoding="utf-8") as source:
            spec = json.load(source)
        target = create_role(spec, args.output_dir)
    except (ValueError, OSError) as error:
        parser.exit(1, f"创建失败：{error}\n")
    print(target)


if __name__ == "__main__":
    main()
