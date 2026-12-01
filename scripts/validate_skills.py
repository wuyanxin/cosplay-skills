#!/usr/bin/env python3
"""Validate the portable skill collection and its local documentation links."""

import re
import sys
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]


def validate(root=ROOT):
    errors = []
    bundles = {
        "en": root / "skills",
        "zh": root / "locales" / "zh-CN" / "skills",
    }
    skills_by_language = {
        language: sorted(bundle.glob("*/SKILL.md"))
        for language, bundle in bundles.items()
    }
    for language, skills in skills_by_language.items():
        if not skills:
            errors.append(f"No {language} skills found")
    en_names = {path.parent.name for path in skills_by_language["en"]}
    zh_names = {path.parent.name for path in skills_by_language["zh"]}
    if en_names != zh_names:
        errors.append(f"Language bundles differ: English-only {sorted(en_names - zh_names)}, Chinese-only {sorted(zh_names - en_names)}")
    names = set()
    for skill in skills_by_language["en"] + skills_by_language["zh"]:
        label = str(skill.relative_to(root))
        text = skill.read_text(encoding="utf-8")
        match = re.match(r"\A---\n(.*?)\n---\n", text, re.S)
        if not match:
            errors.append(f"{label}: 缺少 YAML frontmatter")
            continue
        try:
            meta = yaml.safe_load(match[1])
            if not isinstance(meta, dict):
                raise ValueError("frontmatter 必须是映射")
            name, desc = meta.get("name"), meta.get("description")
            if not isinstance(name, str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) or len(name) > 63:
                raise ValueError("技能名称不合法")
            if name != skill.parent.name or (skill.parent.parent, name) in names:
                raise ValueError("Skill name is duplicated or differs from its folder")
            names.add((skill.parent.parent, name))
            if not isinstance(desc, str) or not desc.strip() or len(desc) > 1024 or any(c in desc for c in "<>"):
                raise ValueError("description 不合法")
            if re.search(r"\[TODO:|\{\{[a-z_]+\}\}", text):
                raise ValueError("有未替换的模板占位符")
            ui_path = skill.parent / "agents" / "openai.yaml"
            ui = yaml.safe_load(ui_path.read_text(encoding="utf-8"))
            if not isinstance(ui, dict) or not isinstance(ui.get("interface"), dict):
                raise ValueError("UI 元数据缺少 interface 映射")
            interface = ui["interface"]
            for field in ("display_name", "short_description", "default_prompt"):
                if not isinstance(interface.get(field), str) or not interface[field].strip():
                    raise ValueError(f"UI 元数据缺少 {field}")
            if not 25 <= len(interface["short_description"]) <= 64:
                raise ValueError("short_description 长度应为 25–64")
            if f"${name}" not in interface["default_prompt"]:
                raise ValueError("default_prompt 未引用本技能")
            if skill.parent.parent == bundles["en"]:
                if re.search(r"[\u3400-\u9fff]", text + ui_path.read_text(encoding="utf-8")):
                    raise ValueError("Default English skill still contains Chinese prose")
        except (ValueError, OSError, yaml.YAMLError) as error:
            errors.append(f"{label}: {error}")
    for doc in sorted(root.rglob("*.md")):
        if any(part.startswith(".") for part in doc.relative_to(root).parts):
            continue
        for link in re.findall(r"\[[^\]\n]+\]\(([^)\n]+)\)", doc.read_text(encoding="utf-8")):
            if re.match(r"[a-z]+://|#", link):
                continue
            target = doc.parent / link.split("#", 1)[0]
            if not target.is_file():
                errors.append(f"{doc.relative_to(root)}: 无效本地链接 {link}")
    return sum(map(len, skills_by_language.values())), errors


if __name__ == "__main__":
    count, errors = validate()
    for error in errors:
        print(error, file=sys.stderr)
    if errors:
        sys.exit(1)
    print(f"Passed: {count} skills across English and Chinese; names, metadata, parity, placeholders, and local links")
